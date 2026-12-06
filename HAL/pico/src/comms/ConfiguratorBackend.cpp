/*
 * This file is part of HayBox
 * Copyright (C) 2024 Jonathan Haylett
 *
 * HayBox is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License version 3 as
 * published by the Free Software Foundation.
 *
 * This software is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this software. If not, see <http://www.gnu.org/licenses/>.
 */

#include "comms/ConfiguratorBackend.hpp"
#include <new>

#include "core/InputSource.hpp"
#include "core/Persistence.hpp"
#include "core/ProfileStore.hpp"
#include "core/PackageOwnership.hpp"
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
#include "core/PackageRequestWire.hpp"
#include "core/RichProfileReadWire.hpp"
#endif
#include "core/ConfigWriteCandidate.hpp"
#include "core/ProfileStoreRequestIdentity.hpp"
#include "core/ResourceDiagnostics.hpp"
#include "core/ProfileStoreFaultControls.hpp"
#include "core/RuntimeIdentityWire.hpp"
#include "core/config_validation.hpp"
#include "reboot.hpp"
#include "arduino/Adafruit_USBD_Device.h"

#include <pb_arduino.h>
#include <pb_decode.h>
#include "modes/UltimateNativeProfile.hpp"
#include <pb_encode.h>
#include "core/ProfileStoreReadTrace.hpp"
#include <cstdio>
#include <cstring>

namespace {
bool ReferencesProfile(const Config &config, uint32_t id) {
    for (size_t i = 0; i < config.game_mode_configs_count; ++i) {
        const GameModeConfig &mode = config.game_mode_configs[i];
        if (mode.mode_id == MODE_ULTIMATE && mode.ultimate_profile_id == id) return true;
    }
    return false;
}

// TinyUSB's ordinary write can wait forever while a connected host stops
// draining TX. Only hand it bytes already admitted by its FIFO. The single
// core0 producer owns this response; USB IRQs can only increase free space.
class ProfilePacketWriter final : public Print {
  public:
    explicit ProfilePacketWriter(CoordinatedCdcStream &stream) : _stream(stream), _start(millis()) {}
    size_t write(uint8_t byte) override { return write(&byte, 1); }
    size_t write(const uint8_t *bytes, size_t length) override {
        size_t sent = 0;
        while (sent < length && static_cast<uint32_t>(millis() - _start) < 2000u) {
            const int available = _stream.availableForWrite();
            if (available > 0) {
                const size_t count = length - sent < static_cast<size_t>(available)
                    ? length - sent : static_cast<size_t>(available);
                const size_t written = _stream.writeAvailable(bytes + sent, count);
                sent += written;
                _accepted += written;
                _stream.serviceTx();
                if (written != 0) continue;
            }
            _stream.serviceTx();
            delay(1);
        }
        return sent;
    }
    size_t accepted() const { return _accepted; }
    bool finish() {
        while (static_cast<uint32_t>(millis() - _start) < 2000u) {
            _stream.serviceTx();
            if (_stream.txSubmitted()) return true;
            delay(1);
        }
        return false;
    }
  private:
    size_t _accepted = 0;
    CoordinatedCdcStream &_stream;
    uint32_t _start;
};
}

bool ConfiguratorBackend::WriteProfilePacket(Command command, const uint8_t *bytes, size_t length, size_t *accepted, bool *flushRequested) {
    ProfilePacketWriter writer(_base_stream);
    // A failed packet may have left a prefix on the wire. Delimit it before
    // starting a fresh COBS encoder; do not retain failed encoder state.
    if (_profile_tx_needs_sync && writer.write(uint8_t{0}) != 1) return false;
    packetio::COBSPrint packet(writer);
    const bool encoded = packet.write(static_cast<uint8_t>(command)) == 1 &&
        packet.write(bytes, length) == length && packet.end();
    if (accepted) *accepted = writer.accepted();
    if (flushRequested) *flushRequested = encoded;
    const bool ok = encoded && writer.finish();
    _profile_tx_needs_sync = !ok;
    return ok;
}

#if GLYPH_STRICT_HARDENING_CANDIDATE
// Small candidate-only frames are emitted before the suspected synchronous
// phases. The host journals these before waiting for the final response. No
// flash writes, watchdog, IRQ/core1 instrumentation, or stack-sized protobuf.
bool ConfiguratorBackend::TraceProfileStage(const ProfileStoreRequest &request, uint32_t stage, uint32_t value) {
    if (!kStrictHardeningCandidate || !request.liveness_trace) return true;
    uint8_t bytes[32]; size_t count = 0;
    auto varint = [&](uint64_t value) {
        do { bytes[count++] = uint8_t(value & 127u) | (value > 127u ? 128u : 0u); value >>= 7; } while(value);
    };
    varint(8); varint(request.protocol_version);
    varint(16); varint(request.request_token);
    varint(42u << 3); varint(stage);
    varint(43u << 3); varint(value);
    return WriteProfilePacket(CMD_PROFILE_STORE, bytes, count);
}

#endif

ConfiguratorBackend::ConfiguratorBackend(
    InputState &inputs,
    InputSource **input_sources,
    size_t input_source_count,
    Config &config,
    Stream &stream
)
    : CommunicationBackend(inputs, input_sources, input_source_count),
      _coordinated_stream(stream),
      _in(_coordinated_stream),
      _out(_coordinated_stream),
      _base_stream(_coordinated_stream),
      _config(config) {

    TinyUSBDevice.setID(0x2E8A, 0x1092);
}

CommunicationBackendId ConfiguratorBackend::BackendId() {
    return COMMS_BACKEND_CONFIGURATOR;
}

// Delimiter-writer scratch ends before command dispatch enters storage.
static __attribute__((noinline)) bool SendProfileDelimiter(CoordinatedCdcStream &stream) {
    ProfilePacketWriter writer(stream);
    return writer.write(uint8_t{0}) == 1;
}
void ConfiguratorBackend::SendReport() {
    int data = ReadByte();
    if (data < 0) {
        if (data == _in.EOP) {
            SkipToNextPacket();
        }
        return;
    }

    Command command = (Command)data;
    if (_profile_tx_needs_sync && command != CMD_PROFILE_STORE) {
        // Legacy command responses share the physical stream. They must also
        // terminate a partial ProfileStore frame before using their encoder.
        if (!SendProfileDelimiter(_base_stream)) {
            SkipToNextPacket();
            return;
        }
        _profile_tx_needs_sync = false;
    }
    switch (command) {
        case CMD_GET_DEVICE_INFO:
            HandleGetDeviceInfo();
            break;
        case CMD_GET_CONFIG:
            HandleGetConfig();
            break;
        case CMD_SET_CONFIG:
            HandleSetConfig();
            break;
        case CMD_PROFILE_STORE:
            // HandleProfileStore consumes the complete framed request through
            // ReadPacket(), which advances the PacketIO reader after EOP (or
            // starts its documented delimiter-based resynchronization).
            // Returning here avoids advancing a second time and dropping the
            // following valid request. Other configurator commands retain
            // their existing packet-ownership lifecycle below.
            HandleProfileStore();
            return;
        case CMD_RUNTIME_IDENTITY:
            HandleRuntimeIdentity();
            return;
        case CMD_REBOOT_FIRMWARE:
            reboot_firmware();
            break;
        case CMD_REBOOT_BOOTLOADER:
            reboot_bootloader();
            break;
        case CMD_UNSPECIFIED:
        default:
            HandleUnknownCommand(command);
            break;
    }

    SkipToNextPacket();
}

bool ConfiguratorBackend::HandleRuntimeIdentity() {
    uint8_t request[runtime_identity::kRequestBytes + 1];
    const size_t length = ReadPacket(request, sizeof(request));
    uint64_t token = 0;
    if (_packet_timed_out || !runtime_identity::DecodeRequest(request, length, token)) return false;
    runtime_identity::Snapshot snapshot;
    snapshot.status = _recovery_service ? runtime_identity::Status::Recovery
                                        : runtime_identity::Status::Configurator;
    snapshot.backend = static_cast<uint8_t>(COMMS_BACKEND_CONFIGURATOR);
    uint8_t response[runtime_identity::kResponseBytes];
    runtime_identity::EncodeResponse(token, snapshot, response);
    return WriteProfilePacket(CMD_RUNTIME_IDENTITY, response, sizeof(response));
}

size_t ConfiguratorBackend::ReadPacket(uint8_t *buffer, size_t max_len) {
    size_t bytes_read = 0;
    _packet_timed_out = false;
    const uint32_t started = millis();
#if GLYPH_STRICT_HARDENING_CANDIDATE
    const uint32_t raw_start = _base_stream.RxConsumed();
    const uint32_t fetched_start = _base_stream.RxFetched();
    const uint32_t tasks_start = _base_stream.RxTaskPasses();
    _rx = {}; _rx.phase = 1;
    auto sample = [&]() {
        const uint32_t raw = _base_stream.RxConsumed() - raw_start;
        _rx.elapsed = millis() - started;
        if (raw != _rx.raw) _rx.last_progress = _rx.elapsed;
        _rx.raw = raw; _rx.decoded = bytes_read;
        _rx.fetched = _base_stream.RxFetched() - fetched_start;
        _rx.task_passes = _base_stream.RxTaskPasses() - tasks_start;
    };
    _rx.phase = 2;
#endif
    while (true) {
#if GLYPH_STRICT_HARDENING_CANDIDATE
        sample();
#endif
        if (static_cast<uint32_t>(millis() - started) >= 5000u) {
            _packet_timed_out = true;
#if GLYPH_STRICT_HARDENING_CANDIDATE
            _rx.phase = 10; _rx.flags |= 2;
#endif
            _in.next();
            return 0;
        }
        if (!_in.available()) {
            delay(1);
            continue;
        }
        int result = _in.read();
        if (result == _in.EOF) continue;
        if (result == _in.EOP) {
#if GLYPH_STRICT_HARDENING_CANDIDATE
            sample(); _rx.phase = 4; _rx.flags |= 1;
#endif
            break;
        }
        buffer[bytes_read++] = result;
        if (bytes_read >= max_len) {
#if GLYPH_STRICT_HARDENING_CANDIDATE
            sample(); _rx.phase = 11; _rx.flags |= 4;
#endif
            _in.next();
            return bytes_read;
        }
    }
    _in.next();
    return bytes_read;
}

int ConfiguratorBackend::ReadByte() {
    if (!_base_stream.available()) {
        return -1;
    }
    return _in.read();
}

void ConfiguratorBackend::SkipToNextPacket() {
    _in.next();
}

bool ConfiguratorBackend::WritePacket(Command command_id, uint8_t *buffer, size_t len) {
    _out.write((uint8_t)command_id);
    for (size_t i = 0; i < len; i++) {
        _out.write(buffer[i]);
    }
    return _out.end();
}

bool ConfiguratorBackend::HandleGetDeviceInfo() {
    static const DeviceInfo device_info = {
        FIRMWARE_NAME,
        FIRMWARE_VERSION,
        DEVICE_NAME,
    };

    // Ensure device info encodes correctly.
    size_t size;
    if (!pb_get_encoded_size(&size, DeviceInfo_fields, &device_info)) {
        char errmsg[] = "Failed to encode device info";
        WritePacket(CMD_ERROR, (uint8_t *)errmsg, sizeof(errmsg));
        return false;
    }

    _out.write(CMD_SET_DEVICE_INFO);
    pb_ostream_t ostream = as_pb_ostream(_out);
    pb_encode(&ostream, DeviceInfo_fields, &device_info);
    return _out.end();
}

bool ConfiguratorBackend::HandleGetConfig() {
    if (!_recovery_storage_available || _recovery_config_invalid) {
        static const char error[] = "Config unavailable in recovery";
        return WritePacket(CMD_ERROR, (uint8_t *)error, sizeof(error));
    }
    if (!persistence.CheckSavedConfig()) {
        char errmsg[] = "Config file is invalid";
        WritePacket(CMD_ERROR, (uint8_t *)errmsg, sizeof(errmsg));
        return false;
    }

    // Write raw config data to output stream.
    _out.write(CMD_SET_CONFIG);
    persistence.LoadConfigRaw(_out, false);
    return _out.end();
}

namespace {
struct SetReceipt {uint64_t token;uint8_t digest[32],migration[32];uint32_t id,generation,mode,root;};
using SetOwner=ConfiguratorBackend *;
union SetPhase { SetReceipt receipt{}; SetOwner owner; } set_phase{};
#define set_receipt set_phase.receipt
__attribute__((noinline)) void ResetSetPhase() {
    ::new (&set_phase.receipt) SetReceipt{};
    std::memset(&set_phase,0,sizeof(set_phase));
}
}
__attribute__((noinline)) void ConfiguratorBackend::CaptureSetReceipt() {
    set_receipt={};const auto &candidate=ConfigWriteCandidate();
    if(_config.ultimate_profile_store_format==ProfileStore::kCompactConfigFormat){
        set_receipt.token=candidate.profile_reference_token;std::memcpy(set_receipt.digest,candidate.profile_reference_digest,32);
        set_receipt.id=candidate.profile_reference_result_id;set_receipt.generation=candidate.profile_reference_result_store_generation;
        set_receipt.mode=candidate.profile_reference_result_mode_index;set_receipt.root=candidate.ultimate_profile_root_format;
        std::memcpy(set_receipt.migration,candidate.ultimate_profile_migration_receipt,32);
    }
}
__attribute__((noinline)) ConfiguratorBackend::SetConfigPreparation ConfiguratorBackend::ReportSetDecodeError(const char *message) {
    char errmsg[100];size_t errmsg_len=snprintf(errmsg,sizeof(errmsg),"Failed to decode config: %s",message);
    WritePacket(CMD_ERROR,(uint8_t*)errmsg,errmsg_len);return SetConfigPreparation::ReturnedFalse;
}
__attribute__((noinline)) ConfiguratorBackend::SetConfigPreparation ConfiguratorBackend::DecodeIncomingSetConfig() {
    auto stream=as_pb_istream(_in);
    if(!pb_decode(&stream,Config_fields,&ConfigWriteCandidate()))return ReportSetDecodeError(stream.errmsg);
    return SetConfigPreparation::Ready;
}
__attribute__((noinline)) bool ConfiguratorBackend::ValidateSetCandidate() {
    ConfigValidationError error;
    if(!persistence.ValidateConfig(ConfigWriteCandidate(),error)){WritePacket(CMD_ERROR,(uint8_t*)error.message,error.length);return false;}
    return true;
}
__attribute__((noinline)) ConfiguratorBackend::SetConfigPreparation ConfiguratorBackend::PrepareSetConfig() {
    if (_recovery_service || _recovery_config_invalid || !_recovery_storage_available ||
        _reference_unknown || persistence.IsMutationFenced() || profile_store.IsTransactionUncertain() ||
        profile_store.MigrationPending()) {
        static const char error[] = "Recovery state is read-only";
        return WritePacket(CMD_ERROR, (uint8_t *)error, sizeof(error)) ? SetConfigPreparation::ReturnedTrue : SetConfigPreparation::ReturnedFalse;
    }
    return SetConfigPreparation::Ready;
}

__attribute__((noinline)) ConfiguratorBackend::SetConfigPreparation ConfiguratorBackend::DecodeSetConfig() {
    Config &candidate = ConfigWriteCandidate();
    // Reset config defaults first, so config is completely replaced rather than merged.
    candidate = Config_init_default;

    ultimate_native::RejectEmbedded(candidate);
    const auto decoded=DecodeIncomingSetConfig();if(decoded!=SetConfigPreparation::Ready)return decoded;

    ultimate_native::ClearEmbeddedCallbacks(candidate);

    // Whole-Config SET is the legacy protocol.  Once a compact profile-store
    // Config is active, accepting an older client's decoded default marker
    // would silently sever stable per-mode references.  Store mutations must
    // use the negotiated profile-store protocol instead.
    if (_config.ultimate_profile_store_format == ProfileStore::kCompactConfigFormat &&
        candidate.ultimate_profile_store_format != ProfileStore::kCompactConfigFormat) {
        static const char errmsg[] = "Profile store requires negotiated protocol";
        WritePacket(CMD_ERROR, (uint8_t *)errmsg, sizeof(errmsg));
        return SetConfigPreparation::ReturnedFalse;
    }

    candidate.ultimate_profile_root_format = set_receipt.root;
    candidate.profile_reference_token = set_receipt.token;
    std::memcpy(candidate.profile_reference_digest, set_receipt.digest, 32);
    candidate.profile_reference_result_id = set_receipt.id;
    candidate.profile_reference_result_store_generation = set_receipt.generation;
    candidate.profile_reference_result_mode_index = set_receipt.mode;
    std::memcpy(candidate.ultimate_profile_migration_receipt, set_receipt.migration, 32);
    if(!ValidateSetCandidate())return SetConfigPreparation::ReturnedFalse;

    // A whole-Config client cannot change the expected engine of a known
    // selected record. Missing native records remain loadable but unavailable.
    for (size_t i = 0; i < candidate.game_mode_configs_count; ++i) {
        const auto &mode = candidate.game_mode_configs[i];
        if (mode.mode_id != MODE_ULTIMATE || !mode.ultimate_profile_id) continue;
        UltimateProfile &selected = candidate.ultimate_profiles[0];
        if (profile_store.Read(mode.ultimate_profile_id, selected) == ProfileStore::Status::Ok &&
            mode.ultimate_profile_engine != (selected.schema_version == ultimate_native::kSchema ? 1 : 0)) {
            static const char message[] = "Selected Ultimate engine mismatch";
            return WritePacket(CMD_ERROR, (uint8_t *)message, sizeof(message)) ? SetConfigPreparation::ReturnedTrue : SetConfigPreparation::ReturnedFalse;
        }
    }
    if (candidate.ultimate_profiles_count == 0) candidate.ultimate_profiles[0] = UltimateProfile_init_default;
    return SetConfigPreparation::Ready;
}

__attribute__((noinline)) bool ConfiguratorBackend::ReportDurableLoadError() {
    static const char error[]="Failed to load durable Config";
    return WritePacket(CMD_ERROR,(uint8_t*)error,sizeof(error));
}
__attribute__((noinline)) ConfiguratorBackend::SetConfigPreparation ConfiguratorBackend::PrepareDecodedSetConfig() {
    ResetSetPhase();
    const auto prepared=PrepareSetConfig();
    if(prepared!=SetConfigPreparation::Ready)return prepared;
    if(_config.ultimate_profile_store_format==ProfileStore::kCompactConfigFormat&&persistence.LoadConfigChecked(ConfigWriteCandidate())!=Persistence::LoadResult::Loaded)
        return ReportDurableLoadError()?SetConfigPreparation::ReturnedTrue:SetConfigPreparation::ReturnedFalse;
    CaptureSetReceipt();
    const auto decoded=DecodeSetConfig();
    if(decoded!=SetConfigPreparation::Ready)return decoded;
    set_phase.receipt.~SetReceipt();
    ::new (&set_phase.owner) SetOwner(this);
    return SetConfigPreparation::Ready;
}
__attribute__((noinline)) bool ConfiguratorBackend::FinishSetPhase(bool result) {
    ResetSetPhase();
    return result;
}
bool ConfiguratorBackend::HandleSetConfig() {
    const auto prepared=PrepareDecodedSetConfig();
    if(prepared!=SetConfigPreparation::Ready)return FinishSetPhase(prepared==SetConfigPreparation::ReturnedTrue);
    const bool saved=persistence.SaveConfig(ConfigWriteCandidate());
    return FinishSetPhase(set_phase.owner->FinalizeSetConfig(saved));
}

__attribute__((noinline)) bool ConfiguratorBackend::FinalizeSetConfig(bool saved) {
    Config &candidate = ConfigWriteCandidate();
    if (!saved) {
        char errmsg[] = "Failed to save config to memory";
        WritePacket(CMD_ERROR, (uint8_t *)errmsg, sizeof(errmsg));
        return false;
    }

    // Reference receipts are firmware-owned. A whole-Config client cannot
    // forge a successful transaction receipt or erase its query evidence.
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    if (!_package_reboot_pending)
#endif
        _config = candidate;

    WritePacket(CMD_SUCCESS, nullptr, 0);
    return true;
}

#if GLYPH_STRICT_HARDENING_CANDIDATE
bool ConfiguratorBackend::PrepareProfileMutation(const ProfileStoreRequest &request) {
    _last_profile_rx.phase = 7;
    if (!TraceProfileStage(request, 39, request.fault_ticket)) return false;
    if (request.fault_ticket && !ProfileStoreFaultControls::BeginMutation(request.fault_ticket)) return false;
    _last_profile_rx.phase = 8;
    return TraceProfileStage(request, 40, request.fault_ticket);
}

bool ConfiguratorBackend::TraceProfileDispatch(const ProfileStoreRequest &request) {
    // Entered this operation branch; this does not prove a storage call ran.
    _last_profile_rx.phase = 9;
    return TraceProfileStage(request, 41, request.operation);
}

#endif

// Keep pure identity/capacity phases off the later filesystem call stack.
// The existing handler is synchronous core0 and already owns static RX/TX state.
static __attribute__((noinline)) bool PrepareStoreIdentity(ProfileStoreRequest &request, ProfileStoreTransactionIdentity &identity) {
    return ProfileStoreRequestIdentity(request, identity);
}
static __attribute__((noinline)) void CaptureStoreCapacity(ProfileStore::CapacityInfo &capacity) {
    capacity = profile_store.Capacity();
}
namespace {
constexpr size_t kFrameLimit = 8192;
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
union RequestOwner {
    ProfileStoreRequest legacy;
    glyph_package::EnvelopePhase package;
};
union ResponseOwner {
    ProfileStoreResponse legacy;
    PackageResponse package;
};
static_assert(sizeof(RequestOwner) == sizeof(ProfileStoreRequest), "request owner grew");
static_assert(sizeof(ResponseOwner) == sizeof(ProfileStoreResponse), "response owner grew");
#if defined(__arm__) || defined(__thumb__)
static_assert(sizeof(RequestOwner) == 2312 && sizeof(ResponseOwner) == 3032,
              "package owner target layout drift");
#endif
static RequestOwner request_owner = {ProfileStoreRequest_init_default};
static ResponseOwner response_owner = {ProfileStoreResponse_init_default};
static size_t package_received_bytes;
#else
static ProfileStoreRequest request;
static ProfileStoreResponse response;
#endif
static uint8_t frame[kFrameLimit];
static ultimate_native::PayloadLease incoming_native;
static bool profile_received;
static bool dispatch_handled, dispatch_pending;
static ProfileStoreTransactionIdentity identity;
static ProfileStore::TransactionResult result;
static Persistence::LoadResult dispatch_loaded;
}
static __attribute__((always_inline)) inline void LoadStoreCandidate() {dispatch_loaded=persistence.LoadConfigChecked(ConfigWriteCandidate());}
static __attribute__((noinline)) bool InvalidProfileTicket(const ProfileStoreRequest &request) {
#if GLYPH_STRICT_HARDENING_CANDIDATE
    const bool mutation=request.operation>=PROFILE_STORE_CREATE&&request.operation<=PROFILE_STORE_SET_MODE_REFERENCE;
    return request.fault_ticket&&(!mutation||request.protocol_version!=2||!kStrictHardeningCandidate);
#else
    return request.fault_kind||request.fault_operation||request.fault_phase||request.fault_result||request.fault_path_class||request.fault_skip||request.fault_clear||request.fault_ticket||request.liveness_trace;
#endif
}
static __attribute__((noinline)) void ReleaseIncomingProfile() {
    incoming_native.Release();
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    request_owner.legacy.profile.native_payload = {};
#endif
}
__attribute__((always_inline)) inline bool ConfiguratorBackend::HandleProfileStore() {
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    auto &request = request_owner.legacy;
#endif
    dispatch_loaded=Persistence::LoadResult::Absent;
    incoming_native.Release();
    struct IncomingScope {
        ~IncomingScope() { ReleaseIncomingProfile(); }
    } incoming_scope;
    profile_received = false;
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    package_received_bytes = 0;
#endif
    const bool received = ReceiveProfileStore();
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    // The receive/decode frame must end before any package writer begins.
    if (package_received_bytes) return HandlePackageRequest(package_received_bytes);
#endif
    if (!profile_received) return received;
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    if(request.include_authoring_metadata)return HandleRichProfileRead();
#endif
    {
        struct DispatchReset {
            ~DispatchReset() { dispatch_handled = dispatch_pending = false; dispatch_loaded=Persistence::LoadResult::Absent; }
        } dispatch_reset;
#if GLYPH_STRICT_HARDENING_CANDIDATE
        struct FaultScope { ~FaultScope(){ProfileStoreFaultControls::EndMutation();} } fault_scope;
#endif
        if(!PrepareProfileDispatch())return false;
        if(ReconcileProfileDispatch()&&persistence.ReconcileConfig(ConfigWriteCandidate())==Persistence::SaveResult::Saved)_reference_unknown=false;
        if (!DispatchProfileStore()) return false;
        if(request.operation==PROFILE_STORE_STATUS&&!InvalidProfileTicket(request)) {
            if(_recovery_storage_available&&!_recovery_config_invalid)LoadStoreCandidate();
            if(!CompleteStatusDispatch())return false;
        }
        if(dispatch_pending) {
            dispatch_pending=false;LookupStoreMutation();LoadStoreCandidate();
            const unsigned admission=PrepareStoreMutation();
            if(admission==2)dispatch_handled=true;else if(admission==1)dispatch_pending=true;
        }
        if (!ExecuteProfileStoreMutation()) return false;
        if (!FinalizeProfileStore()) return false;
    } // original fault scope ends before response encoding/TX
    return RespondProfileStore();
}
__attribute__((noinline)) bool ConfiguratorBackend::ReceiveProfileStore() {
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    auto &request = request_owner.legacy;
#endif
    const size_t length = ReadPacket(frame, sizeof(frame));
    if (_packet_timed_out) {
#if GLYPH_STRICT_HARDENING_CANDIDATE
        _last_profile_rx = _rx;
        {
            // Reuse the abandoned frame storage; bounded metadata only.
            const int count = snprintf(reinterpret_cast<char *>(frame), 192,
                "Profile store frame timeout phase=%lu raw=%lu decoded=%lu elapsed_ms=%lu tasks=%lu last_ms=%lu fetched=%lu eop=0",
                (unsigned long)_rx.phase, (unsigned long)_rx.raw, (unsigned long)_rx.decoded,
                (unsigned long)_rx.elapsed, (unsigned long)_rx.task_passes,
                (unsigned long)_rx.last_progress, (unsigned long)_rx.fetched);
            return count > 0 && count < 192 && WriteProfilePacket(CMD_ERROR, frame, count);
        }
#endif
        static constexpr char timeout[] = "Profile store frame timeout";
        return WriteProfilePacket(CMD_ERROR, (const uint8_t *)timeout, sizeof(timeout) - 1);
    }
    if (length == sizeof(frame)) {
#if GLYPH_STRICT_HARDENING_CANDIDATE
        _last_profile_rx = _rx;
#endif
        return WriteProfilePacket(CMD_ERROR, (const uint8_t *)"Profile store frame too large", 29);
    }
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    const auto route = glyph_package::RouteProtocol(frame, length);
    if (route == glyph_package::ProtocolRoute::Malformed) return false;
    if (route == glyph_package::ProtocolRoute::Package) {
        // Leave the receive frame before entering publication. No legacy
        // reconciliation/admission/Config I/O runs for this request.
        package_received_bytes = length;
        return true;
    }
#endif
    request = ProfileStoreRequest_init_default;
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    if(glyph_package::HasRichReadField(frame,length) && !glyph_package::ScanRichRead(frame,length))
        return WriteProfilePacket(CMD_ERROR,(const uint8_t *)"Invalid rich READ request",25);
#endif
    if (!ultimate_native::PrepareRequest(frame, length, request, incoming_native))
        return WriteProfilePacket(CMD_ERROR, (const uint8_t *)"Invalid profile store request", 29);
#if GLYPH_STRICT_HARDENING_CANDIDATE
    _rx.phase = 5; // record before decode, with no competing USB trace traffic
#endif
    static pb_istream_t input; input = pb_istream_from_buffer(frame, length);
    if (!pb_decode(&input, ProfileStoreRequest_fields, &request) || (request.protocol_version != 1 && request.protocol_version != 2)) {
#if GLYPH_STRICT_HARDENING_CANDIDATE
        _rx.phase = 12; _rx.flags |= 8; _last_profile_rx = _rx;
#endif
        return WriteProfilePacket(CMD_ERROR, (const uint8_t *)"Invalid profile store request", 29);
    }
    if (incoming_native.live) ultimate_native::Bind(request.profile, incoming_native);
    else request.profile.native_payload = {};
#if GLYPH_STRICT_HARDENING_CANDIDATE
    _rx.phase = 6;
    const bool mutationTrace = request.operation >= PROFILE_STORE_CREATE &&
        request.operation <= PROFILE_STORE_SET_MODE_REFERENCE;
    if (request.operation != PROFILE_STORE_LIVENESS) _last_profile_rx = _rx;
    // Retrospective receive evidence, emitted only AFTER EOP and decode.
    // No diagnostic TX competes with a still-arriving mutation body.
    if (mutationTrace && (!TraceProfileStage(request, 30, 1) ||
        !TraceProfileStage(request, 31, 1) ||
        !TraceProfileStage(request, 32, _rx.raw) ||
        !TraceProfileStage(request, 33, _rx.decoded) ||
        !TraceProfileStage(request, 34, _rx.task_passes) ||
        !TraceProfileStage(request, 35, _rx.flags & 1) ||
        !TraceProfileStage(request, 36, _rx.elapsed) ||
        !TraceProfileStage(request, 37, _rx.last_progress) ||
        !TraceProfileStage(request, 38, 1))) return false;
#endif
    if (!TraceProfileStage(request, 1)) return false; // decoded; before Config CRC
    profile_received = true;
    return true;
}
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
// No independent owner bytes: package phases borrow the existing request and
// response unions. The storage driver owns its separate initializer/body union.
namespace {
struct PackageOwnerScope {
    bool request_live = true;
    PackageOwnerScope() = default;
    void ReleaseRequest() {
        if (!request_live) return;
        request_owner.package.Release();
        request_owner.package.~EnvelopePhase();
        ::new (&request_owner.legacy) ProfileStoreRequest{};
        request_live = false;
    }
    ~PackageOwnerScope() {
        ReleaseRequest();
        ::new (&response_owner.legacy) ProfileStoreResponse{};
    }
};
}
enum class PackageDecode { Drop, Invalid, Valid };
static __attribute__((noinline)) PackageDecode DecodePackageFrame(size_t length) {
    request_owner.legacy.profile.native_payload = {};
    ::new (&request_owner.package) glyph_package::EnvelopePhase{};
    ::new (&response_owner.package) PackageResponse{};
    if(glyph_package::DecodeCanonicalRequest(frame, length, request_owner.package))return PackageDecode::Valid;
    return glyph_package::TrustedOuterHeader(frame,length,request_owner.package)?PackageDecode::Invalid:PackageDecode::Drop;
}
__attribute__((noinline)) bool ConfiguratorBackend::HandlePackageRequest(size_t length) {
    PackageOwnerScope owners;
    auto &phase = request_owner.package;
    auto &package_response = response_owner.package;
    // Invalid/untrusted outer bytes are dropped. Never fall back to the legacy
    // parser after any protocol3 field was found by the bounded routing probe.
    const auto decoded=DecodePackageFrame(length);
    if(decoded==PackageDecode::Drop)return false;
    if(decoded==PackageDecode::Invalid) {
        // A trustworthy correlation header permits only a read-only storage
        // observation and a receipt-free INVALID refusal.
        phase.request.operation=PackageOperation_PACKAGE_STATUS;
        if(!profile_store.DispatchPackage(phase,package_response))return false;
        package_response.status=PROFILE_STORE_INVALID;
        owners.ReleaseRequest();
        return RespondPackage();
    }
    if (!profile_store.DispatchPackage(phase, package_response)) return false;
    if (package_response.protocol_version != phase.request.protocol_version ||
        package_response.request_token != phase.request.request_token) return false;
    if ((glyph_package::LifecycleOperation(phase.request.operation) ||
         phase.request.operation == PackageOperation_SET_PACKAGE_DEFAULT) &&
        package_response.logical == PackageLogicalDisposition_COMMITTED)
        _package_reboot_pending = true;
    if (phase.request.operation == PackageOperation_CREATE_PACKAGE &&
        package_response.status == PROFILE_STORE_OK &&
        package_response.logical == PackageLogicalDisposition_COMMITTED &&
        !package_response.write_fenced && !RefreshPackageConfig()) return false;
    // DispatchPackage has ended every body/native callback lifetime. End the
    // envelope lifetime before response encoding overwrites immutable RX bytes.
    owners.ReleaseRequest();
    return RespondPackage();
}
// A successful CREATE refreshes the saved Config snapshot without selecting a
// mode, reloading the active program or changing any backend/default destination.
// The read/hash workspace ends before response encoding and never spans a writer.
__attribute__((noinline)) bool ConfiguratorBackend::RefreshPackageConfig() {
    const auto &observed = response_owner.package;
    Persistence::PackageConfigFacts facts;
    bool valid = false;
    auto &candidate = ConfigWriteCandidate();
    if (!observed.has_config_sha ||
        persistence.ObservePackageConfig(Persistence::PackageConfigFile::Current, candidate, facts, valid) != Persistence::LoadResult::Loaded ||
        !valid || facts.crc != observed.config_generation ||
        std::memcmp(facts.sha, observed.config_sha, sizeof(facts.sha))) return false;
    // Runtime mode objects retain pointers into _config. Following lifecycle
    // compaction or replacement even a later CREATE must leave those rows
    // untouched until boot. GET_CONFIG always streams the persisted image.
    if (!_package_reboot_pending) _config = candidate;
    return true;
}
// Encoding scratch is not retained through any persistent writer call.
__attribute__((noinline)) bool ConfiguratorBackend::RespondPackage() {
    auto &package_response = response_owner.package;
    // Conservative protobuf caps; safe COBS model includes command+delimiter.
    const size_t kPackageResponseLimit = package_response.protocol_version==4 ? 262 : 250;
    auto output = pb_ostream_from_buffer(frame, kPackageResponseLimit);
    if (!pb_encode(&output, PackageResponse_fields, &package_response)) return false;
    return WriteProfilePacket(CMD_PROFILE_STORE, frame, output.bytes_written);
}
#endif
__attribute__((noinline)) void ConfiguratorBackend::LookupStoreMutation() {
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    auto &request = request_owner.legacy;
#endif
    const bool query=request.operation==PROFILE_STORE_QUERY_TRANSACTION;
    // Both receipt domains share tokens. Look them up BEFORE checking any
    // stale expectations: exact completed requests replay their result.
    result = query ? profile_store.QueryTransaction(request.request_token)
                   : profile_store.QueryTransaction(identity);
}
__attribute__((noinline)) unsigned ConfiguratorBackend::PrepareStoreMutation() {
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    auto &request = request_owner.legacy;
    auto &response = response_owner.legacy;
#endif
    const bool query = request.operation == PROFILE_STORE_QUERY_TRANSACTION;
    Config &candidate = ConfigWriteCandidate();
    const auto loaded=dispatch_loaded;
    const uint64_t high_water = loaded == Persistence::LoadResult::Loaded &&
        candidate.profile_reference_token > profile_store.LastTransactionToken() ?
        candidate.profile_reference_token : profile_store.LastTransactionToken();
    response.transaction_token_high_water = high_water;
    if (loaded == Persistence::LoadResult::Loaded &&
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
        persistence.SelectedConfig() == Persistence::ConfigSelection::Current &&
#endif
        candidate.profile_reference_token == request.request_token) {
        if (!query && std::memcmp(candidate.profile_reference_digest, identity.digest, 32) != 0)
            result.status = ProfileStore::Status::Conflict;
        else {
            result = {ProfileStore::Status::Ok, candidate.profile_reference_result_id, 0,
                candidate.profile_reference_result_store_generation};
            response.transaction_operation = PROFILE_STORE_SET_MODE_REFERENCE;
        }
    }
    if (result.status != ProfileStore::Status::NotFound) {
        // Durable replay, conflict, or unresolved store result wins.
    } else if (_reference_unknown || persistence.IsMutationFenced() || profile_store.IsTransactionUncertain()) {
        result.status = ProfileStore::Status::UnknownOutcome;
    } else if (query) {
        if (loaded != Persistence::LoadResult::Loaded) result.status = ProfileStore::Status::IoFailure;
        else if (request.request_token <= high_water) {
            response.status = PROFILE_STORE_TRANSACTION_EXPIRED;
            return 2;
        }
    } else if (profile_store.MigrationPending()) {
        result.status = ProfileStore::Status::MigrationFenced;
    } else if (_recovery_service || _recovery_config_invalid || profile_store.IsReadOnlyRecovery()) {
        result.status = ProfileStore::Status::ReadOnlyRecovery;
    } else if (loaded != Persistence::LoadResult::Loaded) {
        result.status = ProfileStore::Status::IoFailure;
    } else if (!package_ownership::SupportedLayout(candidate)) {
        result.status = ProfileStore::Status::ReadOnlyRecovery;
    } else if (request.request_token <= high_water) {
        result.status = ProfileStore::Status::Conflict;
    } else if ((request.expected_store_incarnation && request.expected_store_incarnation != profile_store.Incarnation()) ||
               request.expected_store_generation > UINT32_MAX ||
               request.expected_profile_revision > UINT32_MAX ||
               request.expected_store_generation != profile_store.Generation()) {
        result.status = ProfileStore::Status::Conflict;
    } else if (!PrepareProfileMutation(request)) {
        result.status = ProfileStore::Status::Invalid;
    } else return 1;
    return 0;
}
__attribute__((noinline)) void ConfiguratorBackend::PerformCheckedReference() {
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    auto &request = request_owner.legacy;
    auto &response = response_owner.legacy;
#endif
    Config &candidate = ConfigWriteCandidate();
    if (!profile_store.IsReady()) result.status = ProfileStore::Status::IoFailure;
    else if (request.expected_config_generation != persistence.ConfigGeneration(candidate) ||
             candidate.ultimate_profile_store_format != ProfileStore::kCompactConfigFormat ||
             candidate.ultimate_profile_store_incarnation != profile_store.Incarnation() ||
             request.mode_config_index >= candidate.game_mode_configs_count)
        result.status = ProfileStore::Status::Conflict;
    else if (package_ownership::Managed(candidate.game_mode_configs[request.mode_config_index]) ||
             package_ownership::ManagedId(profile_store, request.profile_id))
        result.status = ProfileStore::Status::Conflict;
    else if (candidate.game_mode_configs[request.mode_config_index].mode_id != MODE_ULTIMATE)
        result.status = ProfileStore::Status::Invalid;
    else {
        // Reuse the response's unpublished profile slot for validation;
        // reference responses keep has_profile false. No third payload.
        const auto selected_status = request.profile_id == 0 ? ProfileStore::Status::Ok :
            profile_store.Read(request.profile_id, response.profile);
        if (selected_status != ProfileStore::Status::Ok && selected_status != ProfileStore::Status::RecoveredPrevious)
            result.status = ProfileStore::Status::NotFound;
        else {
            GameModeConfig &mode = candidate.game_mode_configs[request.mode_config_index];
            mode.ultimate_profile_id = request.profile_id;
            mode.ultimate_profile_engine = request.profile_id && response.profile.schema_version == ultimate_native::kSchema ? 1 : 0;
            mode.ultimate_profile_config = 0;
            candidate.profile_reference_token = identity.token;
            std::memcpy(candidate.profile_reference_digest, identity.digest, 32);
            candidate.profile_reference_result_id = request.profile_id;
            candidate.profile_reference_result_store_generation = profile_store.Generation();
            candidate.profile_reference_result_mode_index = request.mode_config_index;
            // Same synchronous workspace lifetime as the request/response; validation
            // resets it before use, and no filesystem call retains a pointer.
            static ConfigValidationError error; error = {};
            if (!persistence.ValidateConfig(candidate, error)) result.status = ProfileStore::Status::Invalid;
            else {
                const auto saved = persistence.SaveConfigIfGenerationMatches(candidate, request.expected_config_generation);
                if (saved == Persistence::SaveResult::Conflict) result.status = ProfileStore::Status::Conflict;
                else if (saved == Persistence::SaveResult::Uncertain) {
                    _reference_unknown = true; result.status = ProfileStore::Status::UnknownOutcome;
                } else if (saved != Persistence::SaveResult::Saved) result.status = ProfileStore::Status::IoFailure;
                else result = {ProfileStore::Status::Ok, request.profile_id, 0, profile_store.Generation()};
            }
        }
    }
}
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
// No normal dispatch, prior-record substitution, mutation reconciliation or
// telemetry enters the explicitly guarded rich observation.
__attribute__((noinline)) bool ConfiguratorBackend::PrepareRichProfileRead(ProfileStore::RichReadView &view) {
    auto &request=request_owner.legacy;auto &response=response_owner.legacy;
    response=ProfileStoreResponse_init_default;
    response.protocol_version=2;response.request_token=request.request_token;
    response.mutation_protocol_version=2;response.status=PROFILE_STORE_CONFLICT;
    response.store_generation=profile_store.Generation();response.store_incarnation=profile_store.Incarnation();
    response.profile_id=request.profile_id;response.profile_revision=request.expected_profile_revision;
    if(!_recovery_storage_available || _recovery_config_invalid || _reference_unknown || persistence.IsMutationFenced()) {
        response.status=PROFILE_STORE_IO_FAILURE;return false;
    }
    if(request.expected_store_generation!=profile_store.Generation() || request.expected_store_incarnation!=profile_store.Incarnation())return false;
    Persistence::PackageConfigFacts before;bool valid=false;
    auto &config=ConfigWriteCandidate();
    const auto observed=persistence.ObservePackageConfig(Persistence::PackageConfigFile::Current,config,before,valid);
    if(observed!=Persistence::LoadResult::Loaded || !valid) {
        response.status=observed==Persistence::LoadResult::StorageFailure?PROFILE_STORE_IO_FAILURE:PROFILE_STORE_INVALID;return false;
    }
    response.config_generation=before.crc;
    if(request.expected_config_generation!=before.crc)return false;
    const ProfileStore::Entry *entry=nullptr;
    for(size_t i=0;i<profile_store.Count();++i)if(profile_store.EntryAt(i)->id==request.profile_id)entry=profile_store.EntryAt(i);
    if(!entry || !entry->managed_format || entry->revision!=request.expected_profile_revision ||
       !entry->owned_row1 || entry->owned_row1>config.game_mode_configs_count)return false;
    const auto &row=config.game_mode_configs[entry->owned_row1-1];
    if(row.managed_format!=1 || row.mode_id!=MODE_ULTIMATE || row.ultimate_profile_id!=entry->id ||
       row.ultimate_profile_engine!=1 || row.rgb_config!=entry->owned_rgb1)return false;
    const auto read=profile_store.ReadRich(request.profile_id,uint32_t(request.expected_profile_revision),response.profile,view);
    if(read!=ProfileStore::Status::Ok) {
        response.status=read==ProfileStore::Status::Conflict?PROFILE_STORE_CONFLICT:
            read==ProfileStore::Status::ReadOnlyRecovery?PROFILE_STORE_IO_FAILURE:PROFILE_STORE_INVALID;
        return false;
    }
    if(!ultimate_native::ContextMatches(ultimate_native::CandidateView(),row)){response.status=PROFILE_STORE_INVALID;return false;}
    Persistence::PackageConfigFacts after;valid=false;
    const auto reobserved=persistence.ObservePackageConfig(Persistence::PackageConfigFile::Current,config,after,valid);
    if(reobserved!=Persistence::LoadResult::Loaded || !valid) {
        response.status=reobserved==Persistence::LoadResult::StorageFailure?PROFILE_STORE_IO_FAILURE:PROFILE_STORE_INVALID;return false;
    }
    if(before.crc!=after.crc || before.bytes!=after.bytes || std::memcmp(before.sha,after.sha,32) ||
       request.expected_store_generation!=profile_store.Generation() || request.expected_store_incarnation!=profile_store.Incarnation() ||
       entry->revision!=request.expected_profile_revision)return false;
    response.has_profile=true;response.status=PROFILE_STORE_OK;
    return true;
}
__attribute__((noinline)) bool ConfiguratorBackend::HandleRichProfileRead() {
    auto &response=response_owner.legacy;
    ProfileStore::RichReadView view;
    struct LeaseScope {
        ProfileStore::RichReadView &view;
        ~LeaseScope(){response_owner.legacy.profile.native_payload={};profile_store.ReleaseRichRead();view={};}
    } lease{view};
    const bool success=PrepareRichProfileRead(view);
    if(!success){response.has_profile=false;response.profile.native_payload={};view={};}
    auto output=pb_ostream_from_buffer(frame,3816);
    if(!pb_encode(&output,ProfileStoreResponse_fields,&response) ||
       (success&&!glyph_package::AppendRichReadTail(output,view.format,view.metadata,view.metadata_bytes,view.sha)))return false;
    return WriteProfilePacket(CMD_PROFILE_STORE,frame,output.bytes_written);
}
#endif
__attribute__((noinline)) bool ConfiguratorBackend::ReadStoreProfile() {
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    auto &request = request_owner.legacy;
    auto &response = response_owner.legacy;
#endif
#if GLYPH_STRICT_HARDENING_CANDIDATE
    struct TraceContext { ConfiguratorBackend *backend; const ProfileStoreRequest *request; } context{this, &request};
    ProfileStoreReadTrace::Scope trace(kStrictHardeningCandidate && request.liveness_trace
        ? +[](void *opaque, uint32_t stage, uint32_t value) {
            auto &c = *static_cast<TraceContext *>(opaque);
            return c.backend->TraceProfileStage(*c.request, stage, value);
          } : nullptr, &context);
#endif
    uint32_t revision = 0;
    const auto status = profile_store.Read(request.profile_id, response.profile, &revision);
    response.has_profile = status == ProfileStore::Status::Ok || status == ProfileStore::Status::RecoveredPrevious;
    if (ProfileStoreReadTrace::Failed() || !TraceProfileStage(request, 19, response.has_profile)) return false;
    result = {status, request.profile_id, revision, profile_store.Generation()};
    return true;
}
__attribute__((noinline)) bool ConfiguratorBackend::PrepareProfileDispatch() {
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    auto &request = request_owner.legacy;
    auto &response = response_owner.legacy;
#endif
    response = ProfileStoreResponse_init_default;
    response.protocol_version = request.protocol_version;
    response.mutation_protocol_version = 2;
    response.store_incarnation = _recovery_storage_available ? profile_store.Incarnation() : 0;
    response.request_token = request.request_token;
    response.store_generation = profile_store.Generation();
    const bool pulse = request.operation == PROFILE_STORE_LIVENESS;
    response.config_generation = pulse ? 0 : persistence.ConfigGeneration(_config);
    response.status = PROFILE_STORE_UNSUPPORTED;
    profile_store.ResetDiagnostic();
    identity = {};
    result = {};
    dispatch_handled = dispatch_pending = false;
    if (!TraceProfileStage(request, 2)) return false; // CRC complete; before reconciliation

    return true;
}
__attribute__((noinline)) bool ConfiguratorBackend::ReconcileProfileDispatch() {
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    auto &request = request_owner.legacy;
#endif
    const bool mutation=request.operation>=PROFILE_STORE_CREATE&&request.operation<=PROFILE_STORE_SET_MODE_REFERENCE;
    const bool query=request.operation==PROFILE_STORE_QUERY_TRANSACTION;
    const bool ticket_invalid=InvalidProfileTicket(request);
    // Reconcile durable publications before using RAM for replay or admitting
    // another mutation. A failed authoritative reread leaves the fence intact.
    if (!ticket_invalid && _recovery_storage_available && (mutation || query)) {
        if (profile_store.IsTransactionUncertain()) profile_store.ReconcileTransaction();
        return _reference_unknown||persistence.IsMutationFenced();
    }
    return false;
}
__attribute__((noinline)) bool ConfiguratorBackend::CompleteStatusDispatch() {
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    auto &request = request_owner.legacy;
    auto &response = response_owner.legacy;
#endif
        if (_recovery_storage_available && !_recovery_config_invalid) {
            Config &durable = ConfigWriteCandidate();
            if (dispatch_loaded == Persistence::LoadResult::Loaded) {
                if (durable.profile_reference_token > response.transaction_token_high_water)
                    response.transaction_token_high_water = durable.profile_reference_token;
                if (!package_ownership::SupportedLayout(durable)) {
                    response.mutation_feasible = false;
                    response.recovery_flags |= 1u << 20;
                }
            }
        }
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
        // STATUS health requires the fresh selected current Config read to
        // complete. Cached startup health cannot hide a checked read failure.
        if(_recovery_storage_available && !_recovery_config_invalid &&
           dispatch_loaded!=Persistence::LoadResult::Loaded) {
            response.status=PROFILE_STORE_IO_FAILURE;
            response.mutation_feasible=false;
            if(response.diagnostic[0])strlcat(response.diagnostic,"; config.read_failed",sizeof(response.diagnostic));
            else strlcpy(response.diagnostic,"config.read_failed",sizeof(response.diagnostic));
        } else if(response.status==PROFILE_STORE_OK &&
                  persistence.SelectedConfig()!=Persistence::ConfigSelection::Current) {
            response.status=PROFILE_STORE_IO_FAILURE;
            response.mutation_feasible=false;
            strlcpy(response.diagnostic,"config.not_current",sizeof(response.diagnostic));
        }
        // Independent observations only; these bits grant no storage authority.
        if(persistence.IsConfigMutationFenced()) response.recovery_flags |= 1u << 21;
        if(PackageStorageFence::MutationFenced()) response.recovery_flags |= 1u << 22;
        if(!PackageStorageFence::Available()) response.recovery_flags |= 1u << 23;
        if(PackageStorageFence::StickyFenced()) response.recovery_flags |= 1u << 27;
        const auto classified=PackageStorageFence::ObservedClassification();
        if(classified==PackageStorageFence::Classification::Unclassified) response.recovery_flags |= 1u << 28;
        if(classified==PackageStorageFence::Classification::Unsupported) response.recovery_flags |= 1u << 29;
        if(classified==PackageStorageFence::Classification::Unresolved) response.recovery_flags |= 1u << 30;
        const auto selected=persistence.SelectedConfig();
        if(response.status!=PROFILE_STORE_OK && selected==Persistence::ConfigSelection::Current) response.recovery_flags |= 1u << 24;
        if(response.status!=PROFILE_STORE_OK && selected==Persistence::ConfigSelection::Prior) response.recovery_flags |= 1u << 25;
        if(response.status!=PROFILE_STORE_OK && selected==Persistence::ConfigSelection::Legacy) response.recovery_flags |= 1u << 26;
#endif
        if (!TraceProfileStage(request, 6)) return false; // Config complete; before diagnostics
#if GLYPH_STRICT_HARDENING_CANDIDATE
        const auto resources = ReadResourceDiagnostics();
        if (!TraceProfileStage(request, 7)) return false; // diagnostics complete
        response.core0_stack_min_free_bytes = resources.core0_stack_min_free_bytes;
        response.core1_stack_min_free_bytes = resources.core1_stack_min_free_bytes;
        response.heap_arena_peak_bytes = resources.heap_arena_peak_bytes;
        response.heap_arena_current_bytes = resources.heap_arena_current_bytes;
        response.heap_arena_capacity_bytes = resources.heap_arena_capacity_bytes;
        response.resource_diagnostics_enabled = resources.resource_diagnostics_enabled;
        response.strict_hardening_candidate = kStrictHardeningCandidate;
#endif
        dispatch_handled = true;
    return true;
}
__attribute__((noinline)) bool ConfiguratorBackend::DispatchProfileStore() {
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    auto &request = request_owner.legacy;
    auto &response = response_owner.legacy;
#endif
    const bool pulse=request.operation==PROFILE_STORE_LIVENESS;
    const bool mutation=request.operation>=PROFILE_STORE_CREATE&&request.operation<=PROFILE_STORE_SET_MODE_REFERENCE;
    const bool query=request.operation==PROFILE_STORE_QUERY_TRANSACTION;
    const bool ticket_invalid=InvalidProfileTicket(request);
    if (ticket_invalid) {
        response.status = PROFILE_STORE_INVALID;
        dispatch_handled = true;
    } else if (pulse) {
        response.status = kStrictHardeningCandidate && request.protocol_version == 2 ? PROFILE_STORE_OK : PROFILE_STORE_UNSUPPORTED;
#if GLYPH_STRICT_HARDENING_CANDIDATE
        response.strict_hardening_candidate = kStrictHardeningCandidate;
        if (kStrictHardeningCandidate) {
            response.rx_phase = _last_profile_rx.phase;
            response.rx_raw_bytes = _last_profile_rx.raw;
            response.rx_decoded_bytes = _last_profile_rx.decoded;
            response.rx_elapsed_ms = _last_profile_rx.elapsed;
            response.rx_task_passes = _last_profile_rx.task_passes;
            response.rx_last_progress_ms = _last_profile_rx.last_progress;
            response.rx_fetched_bytes = _last_profile_rx.fetched;
            response.rx_flags = _last_profile_rx.flags;
        }
#endif
        dispatch_handled = true;
#if !GLYPH_STRICT_HARDENING_CANDIDATE
    } else if (request.operation == PROFILE_STORE_ARM_STORAGE_FAULT) {
        response.status = PROFILE_STORE_UNSUPPORTED;
        dispatch_handled = true;
#endif
    } else if (mutation && request.protocol_version != 2) {
        response.status = PROFILE_STORE_UNSUPPORTED;
        dispatch_handled = true;
    } else if (request.operation == PROFILE_STORE_STATUS) {
        response.status = _recovery_storage_available && profile_store.IsReady() &&
            !profile_store.IsReadOnlyRecovery() && !_recovery_config_invalid &&
            !persistence.IsMutationFenced() && !_reference_unknown &&
            !profile_store.IsTransactionUncertain() ? PROFILE_STORE_OK : PROFILE_STORE_IO_FAILURE;
        if (!_recovery_storage_available) strlcpy(response.diagnostic, "filesystem.unavailable", sizeof(response.diagnostic));
        else if (_recovery_config_invalid) strlcpy(response.diagnostic, "config.invalid", sizeof(response.diagnostic));
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
        else if (_reference_unknown) strlcpy(response.diagnostic, "config.reference_unknown", sizeof(response.diagnostic));
        else if (persistence.IsConfigMutationFenced()) strlcpy(response.diagnostic, "config.local_fence", sizeof(response.diagnostic));
        else if (PackageStorageFence::MutationFenced()) {
            strlcpy(response.diagnostic, "package: ", sizeof(response.diagnostic));
            strlcat(response.diagnostic, profile_store.FenceDiagnostic(), sizeof(response.diagnostic));
        }
#else
        else if (persistence.IsMutationFenced() || _reference_unknown) strlcpy(response.diagnostic, "config.commit_unknown", sizeof(response.diagnostic));
#endif
        else if (profile_store.IsTransactionUncertain()) strlcpy(response.diagnostic, "directory.commit_unknown", sizeof(response.diagnostic));
        else if (profile_store.MigrationPending()) strlcpy(response.diagnostic, "migration.fenced", sizeof(response.diagnostic));
        else if (profile_store.IsReadOnlyRecovery()) strlcpy(response.diagnostic, "directory.recovery", sizeof(response.diagnostic));
        if (_recovery_storage_available) {
            if (!TraceProfileStage(request, 3)) return false; // before filesystem capacity
            static ProfileStore::CapacityInfo capacity; CaptureStoreCapacity(capacity);
            if (!TraceProfileStage(request, 4)) return false; // capacity complete
            response.filesystem_total_bytes = capacity.total_bytes;
            response.filesystem_used_bytes = capacity.used_bytes;
            response.filesystem_free_bytes = capacity.free_bytes;
            response.filesystem_block_bytes = capacity.block_size;
            response.filesystem_program_bytes = capacity.page_size;
            response.reserved_bytes = capacity.reserve_bytes;
            response.protected_bytes = capacity.protected_bytes;
            response.staging_bytes = capacity.staging_bytes;
            response.admissible_profiles = capacity.admissible_profiles;
            response.mutation_feasible = capacity.mutation_feasible && !_recovery_service && !_recovery_config_invalid &&
                !_reference_unknown && !persistence.IsMutationFenced();
        }
        response.transaction_token_high_water = profile_store.LastTransactionToken();
        if(_recovery_storage_available&&!_recovery_config_invalid&&!TraceProfileStage(request,5))return false;
        return true;

    } else if (!_recovery_storage_available) {
        result.status = ProfileStore::Status::IoFailure;
        strlcpy(response.diagnostic, "filesystem.unavailable", sizeof(response.diagnostic));
    } else if (request.operation == PROFILE_STORE_ARM_STORAGE_FAULT) {
#if GLYPH_STRICT_HARDENING_CANDIDATE
        if (!kStrictHardeningCandidate || request.protocol_version != 2)
            response.status = PROFILE_STORE_UNSUPPORTED;
        else if (_recovery_service) response.status = PROFILE_STORE_IO_FAILURE;
        else response.status = ProfileStoreFaultControls::Arm(request.fault_kind,request.fault_operation,
            request.fault_phase,request.fault_result,request.fault_path_class,request.fault_skip,request.fault_clear)
                ? PROFILE_STORE_OK : PROFILE_STORE_INVALID;
#else
        response.status = PROFILE_STORE_UNSUPPORTED;
#endif
        dispatch_handled = true;
    } else if (request.operation == PROFILE_STORE_LIST) {
        const size_t cursor = request.page_cursor;
        const size_t count = request.page_size == 0 ? 8 : request.page_size;
        if (!profile_store.IsReady()) response.status = PROFILE_STORE_IO_FAILURE;
        else if (count > 8 || cursor > profile_store.Count()) response.status = PROFILE_STORE_INVALID;
        else {
            const size_t end = cursor + count < profile_store.Count() ? cursor + count : profile_store.Count();
            for (size_t i = cursor; i < end; ++i) {
                const ProfileStore::Entry *entry = profile_store.EntryAt(i);
                ProfileStoreEntry &out = response.entries[response.entries_count++];
                out.profile_id = entry->id; out.revision = entry->revision; out.display_rank = entry->rank;
                out.payload_version = entry->payload_version;
                strlcpy(out.name, entry->name, sizeof(out.name));
                // Zero means uninspected. Enumeration never reads payloads.
            }
            response.next_page_cursor = end < profile_store.Count() ? end : 0;
            response.status = PROFILE_STORE_OK;
        }
        dispatch_handled = true;
    } else if (request.operation == PROFILE_STORE_INSPECT_HEALTH) {
        response.profile_id = request.profile_id;
        response.profile_health = static_cast<uint32_t>(profile_store.Health(request.profile_id)) + 1;
        response.status = PROFILE_STORE_OK;
        dispatch_handled = true;
    } else if (request.operation == PROFILE_STORE_READ) {
        if (!ReadStoreProfile()) return false;
    } else if (!mutation && !query) {
        response.status = PROFILE_STORE_UNSUPPORTED;
        dispatch_handled = true;
    } else if (!request.request_token || !PrepareStoreIdentity(request, identity)) {
        result.status = ProfileStore::Status::Invalid;
    } else {
        dispatch_pending=true;
    }
    return true;

}

__attribute__((noinline)) bool ConfiguratorBackend::ExecuteProfileStoreMutation() {
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    auto &request = request_owner.legacy;
#endif
    if (!dispatch_pending) return true;
    Config &candidate = ConfigWriteCandidate();
    if (request.operation == PROFILE_STORE_CREATE) {
        if (!TraceProfileDispatch(request)) return false;
        if (request.has_profile) ::new (&result) ProfileStore::TransactionResult(profile_store.Create(request.profile, request.name,
            request.display_rank, identity)); else result = {ProfileStore::Status::Invalid};
    } else if (request.operation == PROFILE_STORE_UPDATE) {
        if (!TraceProfileDispatch(request)) return false;
        if (request.has_profile) ::new (&result) ProfileStore::TransactionResult(profile_store.Update(request.profile_id, request.profile,
            static_cast<uint32_t>(request.expected_profile_revision), identity)); else result = {ProfileStore::Status::Invalid};
    } else if (request.operation == PROFILE_STORE_DUPLICATE) {
        if (!TraceProfileDispatch(request)) return false;
        ::new (&result) ProfileStore::TransactionResult(profile_store.Duplicate(request.profile_id,
            static_cast<uint32_t>(request.expected_profile_revision), request.name, request.display_rank, identity));
    } else if (request.operation == PROFILE_STORE_RENAME) {
        if (!TraceProfileDispatch(request)) return false;
        ::new (&result) ProfileStore::TransactionResult(profile_store.Rename(request.profile_id, request.name,
            static_cast<uint32_t>(request.expected_store_generation), identity));
    } else if (request.operation == PROFILE_STORE_REORDER) {
        if (!TraceProfileDispatch(request)) return false;
        ::new (&result) ProfileStore::TransactionResult(profile_store.Reorder(request.profile_id, request.display_rank,
            static_cast<uint32_t>(request.expected_store_generation), identity));
    } else if (request.operation == PROFILE_STORE_DELETE) {
        if (!TraceProfileDispatch(request)) return false;
        const uint32_t referenced = ReferencesProfile(_config, request.profile_id) ||
            ReferencesProfile(candidate, request.profile_id) ? request.profile_id : 0;
        ::new (&result) ProfileStore::TransactionResult(profile_store.Delete(request.profile_id,
            static_cast<uint32_t>(request.expected_store_generation), referenced, identity));
    } else if (request.operation == PROFILE_STORE_SET_MODE_REFERENCE) {
        if (!TraceProfileDispatch(request)) return false;
        PerformCheckedReference();
    }
    return true;
}

__attribute__((noinline)) bool ConfiguratorBackend::FinalizeProfileStore() {
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    auto &response = response_owner.legacy;
#endif
    if (!dispatch_handled) {
        response.profile_id = result.id;
        response.profile_revision = result.revision;
        response.store_generation = result.status == ProfileStore::Status::Ok ? result.generation : profile_store.Generation();
        response.config_generation = persistence.ConfigGeneration(_config);
        switch (result.status) {
            case ProfileStore::Status::Ok:
            case ProfileStore::Status::RecoveredPrevious: response.status = PROFILE_STORE_OK; break;
            case ProfileStore::Status::NotFound: response.status = PROFILE_STORE_NOT_FOUND; break;
            case ProfileStore::Status::Referenced: response.status = PROFILE_STORE_REFERENCED; break;
            case ProfileStore::Status::Conflict: response.status = PROFILE_STORE_CONFLICT; break;
            case ProfileStore::Status::Full: response.status = PROFILE_STORE_FULL; break;
            case ProfileStore::Status::Aborted: response.status = PROFILE_STORE_TRANSACTION_ABORTED; break;
            case ProfileStore::Status::UnknownOutcome: response.status = PROFILE_STORE_COMMIT_UNKNOWN; break;
            case ProfileStore::Status::IoFailure:
            case ProfileStore::Status::ReadOnlyRecovery:
            case ProfileStore::Status::MigrationFenced: response.status = PROFILE_STORE_IO_FAILURE; break;
            default: response.status = PROFILE_STORE_INVALID; break;
        }
        if (!response.diagnostic[0] && (response.status == PROFILE_STORE_IO_FAILURE || response.status == PROFILE_STORE_COMMIT_UNKNOWN))
            strlcpy(response.diagnostic, profile_store.LastDiagnostic(), sizeof(response.diagnostic));
    }
#if GLYPH_STRICT_HARDENING_CANDIDATE
    ProfileStoreFaultControls::EndMutation();
    response.storage_fault_ticket = ProfileStoreFaultControls::Current().ticket;
    response.storage_fault_pending = ProfileStoreFaultControls::Current().pending;
    response.fault_control_version = kStrictHardeningCandidate ? 2 : 0;
    response.storage_fault_capable = kStrictHardeningCandidate;
    response.storage_fault_armed = ProfileStoreFaultControls::Current().armed;
    response.storage_fault_triggered = ProfileStoreFaultControls::Current().triggered;
    response.storage_fault_operation = ProfileStoreFaultControls::Current().operation;
#endif
    response.recovery_flags |= _recovery_storage_available ? profile_store.HealthFlags() : 0;
    // Bits 16+ are the Configurator layer; store flags occupy the low 16 bits.
    if (_recovery_config_invalid) response.recovery_flags |= 1u << 16;
    if (_recovery_service) response.recovery_flags |= 1u << 19;
    if (!_recovery_storage_available) response.recovery_flags |= 1u << 17;
    if (_reference_unknown || persistence.IsMutationFenced()) response.recovery_flags |= 1u << 18;
    return true;
}
__attribute__((noinline)) bool ConfiguratorBackend::RespondProfileStore() {
#if defined(GLYPH_PACKAGE_V1) && GLYPH_PACKAGE_V1
    auto &request = request_owner.legacy;
    auto &response = response_owner.legacy;
#endif
    // Release the borrowed immutable RX bytes after all identity/transaction
    // work, before response encoding reuses that same frame. READ leases use
    // the separate record wire and remain synchronous through this encode.
    incoming_native.Release();
    request.profile.native_payload = {};
    // The request is decoded into owned static fields before reusing frame.
    // Encoding and transport are separate bounded stages, with no FS frames
    // alive during either stage.
    if (!TraceProfileStage(request, 8)) return false; // before bounded protobuf encode
    static pb_ostream_t output; output = pb_ostream_from_buffer(frame, sizeof(frame));
    if (!pb_encode(&output, ProfileStoreResponse_fields, &response)) {
        return false;
    }
    if (!TraceProfileStage(request, 9, output.bytes_written)) return false;
    const bool traceRead = kStrictHardeningCandidate && request.liveness_trace && request.operation == PROFILE_STORE_READ;
    if (traceRead && !TraceProfileStage(request, 20, output.bytes_written)) return false;
    size_t accepted = 0; bool flushRequested = false;
    const bool sent = WriteProfilePacket(CMD_PROFILE_STORE, frame, output.bytes_written, &accepted, &flushRequested);
    // Never interleave diagnostic frames inside a COBS response. These trailing
    // observations describe that attempt; a failed prefix is delimited first.
    if (traceRead) {
        if (!TraceProfileStage(request, 21, accepted)) return false;
        if (!TraceProfileStage(request, 22, flushRequested)) return false;
        // Completed means FIFO submitted to endpoint, not host ACK observed.
        if (!TraceProfileStage(request, 23, sent)) return false;
        if (!TraceProfileStage(request, sent ? 24 : 25, accepted)) return false;
    }
    return sent;
}

// Error formatting scratch must not remain live during unrelated storage commands.
__attribute__((noinline)) bool ConfiguratorBackend::HandleUnknownCommand(Command command) {
    char errmsg[50];
    size_t errmsg_len =
        snprintf(errmsg, sizeof(errmsg), "Unknown command ID: %d", (uint8_t)command);
    return WritePacket(CMD_ERROR, (uint8_t *)errmsg, errmsg_len);
}
