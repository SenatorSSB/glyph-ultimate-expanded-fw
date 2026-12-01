#include "comms/GamecubeBackend.hpp"
#include "comms/RoutedUsbSession.hpp"
#include "modes/Ultimate.hpp"
#include "core/NativeTargetMetrics.hpp"
#include <chrono>
#include <iomanip>
#include <pb_decode.h>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <iterator>
#include <vector>

namespace profile_selection {
uint32_t Pending() { return 0; }
uint32_t GamecubeSelectionPending() { return 0; }
}
static bool mounted = false;
extern "C" bool tud_mounted() { return mounted; }
extern "C" void tud_mount_cb();
namespace {
void require(bool ok, const char *message) {
    if (!ok) { std::cerr << message << '\n'; std::exit(1); }
}
uint64_t button(Button b) { return uint64_t{1} << (b - 1); }
class UsbBackend : public CommunicationBackend {
  public:
    using CommunicationBackend::CommunicationBackend;
    CommunicationBackendId BackendId() override { return COMMS_BACKEND_XINPUT; }
    bool SupportsRoutedGameplay() const override { return true; }
#if GLYPH_NATIVE_TARGET_METRICS
    mutable unsigned session_reads = 0;
    bool measure_session = false;
#endif
    uint32_t RoutedSession() const override {
#if GLYPH_NATIVE_TARGET_METRICS
        if (measure_session && ++session_reads == 2) {
            for (unsigned i = 0; i < 10; ++i) native_metrics::Now();
        }
#endif
        return routed_usb_session();
    }
    void SendReport() override { UpdateOutputs(); }
};
class UnqualifiedBackend : public CommunicationBackend {
  public:
    using CommunicationBackend::CommunicationBackend;
    // An enum match on another platform does not supply an attachment.
    CommunicationBackendId BackendId() override { return COMMS_BACKEND_GAMECUBE; }
    void SendReport() override { UpdateOutputs(); }
};
class SessionFaultMode : public Ultimate {
  public:
    bool replace_session = false;
#if GLYPH_NATIVE_TARGET_METRICS
    uint32_t *replace_generation = nullptr;
    CommunicationBackend *reattach = nullptr;
#endif
    void UpdateDirections(bool l, bool r, bool d, bool u, bool rl, bool rr, bool rd, bool ru,
                          uint8_t lo, uint8_t mid, uint8_t hi, OutputState &out) override {
        ControllerMode::UpdateDirections(l,r,d,u,rl,rr,rd,ru,lo,mid,hi,out);
        if (replace_session) { replace_session = false; tud_mount_cb(); }
#if GLYPH_NATIVE_TARGET_METRICS
        if (replace_generation) ++*replace_generation;
        if (reattach) reattach->SetGameMode(this);
#endif
    }
};
void expect(CommunicationBackend &backend, uint64_t held, uint8_t x, bool a) {
    backend.GetInputs().buttons = held;
    backend.SendReport();
    const auto &out = backend.GetOutputs();
    require(out.leftStickX == x && out.a == a, "final A/LS X mismatch");
    require(out.leftStickLeft == (x == 28) && out.leftStickRight == (x == 228),
            "digital/analog Left/Right disagreement");
}
}
#include "../ultimate_abi3/benchmark.inc"
#include "../ultimate_abi3/receiver.inc"

int main(int argc, char **argv) {
    if (argc == 3 && std::string(argv[1]) == "capture") {
        capture_gamecube(argv[2]);
        return 0;
    }
    if (argc == 4 && std::string(argv[1]) == "benchmark") {
        benchmark_profile(argv[2], argv[3]);
        return 0;
    }
    require(argc == 3 || argc == 4, "expected Last and NR standalone RF1/LT3 profiles");
    std::ifstream input(argv[1], std::ios::binary);
    const std::vector<uint8_t> wire{std::istreambuf_iterator<char>(input), {}};
    UltimateProfile profile{};
    ultimate_native::PayloadLease borrowed{}, owned{};
    ultimate_native::OwnedProgram published{};
    require(ultimate_native::DecodeProfile(wire.data(), wire.size(), profile, borrowed) &&
            ultimate_native::ValidProfile(profile), "standalone fixture admission");
    auto publish = [&](uint32_t gen) {
        require(ultimate_native::CopyProgram(ultimate_native::CandidateView(), published, gen, true) &&
                ultimate_native::BindOwned(profile, published, owned), "profile publication");
    };
    GameModeConfig row{};
    row.mode_id = MODE_ULTIMATE;
    row.ultimate_profile_engine = 1;
    row.ultimate_profile_id = 27;
    SessionFaultMode mode;
    publish(1);
    mode.SetConfig(row, &profile, &published.view);
    const auto engine = published.view.engine_abi == ultimate_native::kBundleAbi
        ? Ultimate::Engine::NativeAbi3 : Ultimate::Engine::NativeAbi2;
    require(mode.ActiveEngine() == engine, "positive routed dispatch");
    const auto left = button(BTN_LF3), rf = button(BTN_RF1), right = rf | button(BTN_LT3);
    const auto both = left | right;
    InputState gc_in{}, usb_in{};
    GamecubeBackend gc(gc_in, nullptr, 0, 8);
    UsbBackend usb(usb_in, nullptr, 0);
    InputState unsupported_in{};
    UnqualifiedBackend unsupported(unsupported_in, nullptr, 0);
#if GLYPH_NATIVE_TARGET_METRICS
    if (argc == 4) {
        const std::string fault = argv[3];
        native_metrics::Calibrate();
        native_metrics::RecordActivation(0, 1, 1, true, false);
        usb.SetGameMode(&mode);
        mounted = true;
        tud_mount_cb();
        expect(usb, right, 228, false);
        uint32_t flags = 0, count = 1;
        if (fault == "unsupported") {
            unsupported.SetGameMode(&mode);
            expect(unsupported, right, 128, false);
        } else if (fault == "direct") {
            OutputState out{};
            mode.UpdateOutputs(usb_in, out, COMMS_BACKEND_XINPUT);
            require(!out.buttons && out.leftStickX == 128, "unattached timing control");
        } else if (fault == "bracket") {
            usb.measure_session = true;
            expect(usb, right, 228, false);
            count = 2;
        } else {
            flags = 0x80; // refused frame
            if (fault == "entry") ++published.view.generation;
            else if (fault == "view") mode.replace_generation = &published.view.generation;
            else if (fault == "session") mode.replace_session = true;
            else if (fault == "detached") mounted = false;
            else if (fault == "reattach") mode.reattach = &usb;
            else require(false, "unknown timing control");
            if (fault == "entry" || fault == "view") flags |= 0x100;
            expect(usb, right, 128, false);
        }
        const auto *response = native_metrics::Snapshot(0, mode.DiagnosticNativeGeneration());
        auto word = [&](unsigned i) { return uint32_t(response[i]) | (uint32_t(response[i+1]) << 8) |
                                             (uint32_t(response[i+2]) << 16) | (uint32_t(response[i+3]) << 24); };
        require(word(48) == count && (response[154] | (uint32_t(response[155]) << 8)) == flags,
                "accepted frame count/refusal flags");
        if (fault == "bracket") require(word(56) >= 10, "timer excludes backend commit check");
        std::cout << "PASS routed timing " << fault << '\n';
        return 0;
    }
#endif
    unsupported.SetGameMode(&mode);
    expect(unsupported, right, 128, false);
    require(!unsupported.SupportsRoutedGameplay() && gc.SupportsRoutedGameplay(), "backend capability");
    gc.SetGameMode(&mode);
    usb.SetGameMode(&mode);
    mounted = true;
    tud_mount_cb();
    // Two actual stream owners share the same published mode and generation.
    expect(gc, left | rf, 28, true);
    expect(usb, right, 228, false);
    expect(gc, both, 228, false);
    expect(usb, both, 28, false);
    for (unsigned i = 0; i < 4; ++i) require(gc.GetOutputs().leftStickX == 228, "mirror read");
    const unsigned reports = report_count;
    next_poll = PollStartStatus::IDLE;
    gc.SendReport();
    require(report_count == reports, "idle emitted a new report");
    next_poll = PollStartStatus::POLL;
    expect(gc, both, 228, false);
    require(receiver.stick_x == 228 && !receiver.a, "GameCube receiver A/X");
    gc.SetGameMode(nullptr);
    gc.SetGameMode(&mode);
    expect(gc, both, 128, false);
    expect(usb, both, 28, false);
    // A fresh backend and a reattachment with continuous LR both start tied.
    GamecubeBackend fresh(gc_in, nullptr, 0, 8);
    fresh.SetGameMode(&mode);
    expect(fresh, both, 128, false);
    expect(gc, left, 28, false);
    expect(gc, both, 228, false);
    next_tail = PollStatus::ERROR;
    const unsigned good = report_count;
    expect(gc, both, 128, false);
    require(report_count == good, "malformed poll published");
    next_tail = PollStatus::RUMBLE_OFF;
    expect(gc, both, 128, false);
    // A USB unmount + remount can occur entirely between gameplay calls.
    mounted = false;
    mounted = true;
    tud_mount_cb();
    expect(usb, both, 128, false);
    expect(usb, right, 228, false);
    expect(usb, both, 28, false);
    mode.replace_session = true;
    expect(usb, both, 128, false);
    expect(usb, both, 128, false);
    mounted = false;
    expect(usb, right, 128, false);
    mounted = true;
    tud_mount_cb();
    expect(usb, both, 128, false);
    // SetConfig is the rebind boundary, even for the same row object and ID.
    expect(gc, left, 28, false);
    expect(gc, both, 228, false);
    mode.SetConfig(row, &profile, &published.view);
    expect(gc, both, 128, false);
    expect(gc, left, 28, false);
    expect(gc, both, 228, false);
    auto next_row = row;
    mode.SetConfig(next_row, &profile, &published.view);
    expect(gc, both, 128, false);
    expect(gc, left, 28, false);
    expect(gc, both, 228, false);
    publish(2);
    expect(gc, right, 128, false);
    mode.SetConfig(row, &profile, &published.view);
    expect(gc, both, 128, false);
    // A direct caller has no gameplay session to own routed state.
    OutputState output{};
    gc_in.buttons = right;
    mode.UpdateOutputs(gc_in, output, COMMS_BACKEND_GAMECUBE);
    require(!output.buttons && output.leftStickX == 128, "unattached evaluation");
    // NR locks persist across a WUP-028 polling gap and clear on a real
    // attachment, same-ID reload, or USB session replacement.
    std::ifstream nr_input(argv[2], std::ios::binary);
    const std::vector<uint8_t> nr{std::istreambuf_iterator<char>(nr_input), {}};
    require(ultimate_native::DecodeProfile(nr.data(), nr.size(), profile, borrowed) &&
            ultimate_native::ValidProfile(profile), "NR admission");
    publish(3);
    mode.SetConfig(row, &profile, &published.view);
    auto lock_right = [&](CommunicationBackend &backend) {
        expect(backend, right, 228, false);
        expect(backend, both, 28, false);
        expect(backend, right, 128, false);
    };
    lock_right(gc);
    next_poll = PollStartStatus::IDLE;
    gc.SendReport();
    next_poll = PollStartStatus::POLL;
    expect(gc, right, 128, false);
    gc.SetGameMode(&mode);
    lock_right(gc);
    mode.SetConfig(row, &profile, &published.view);
    expect(gc, right, 228, false);
    lock_right(usb);
    tud_mount_cb();
    expect(usb, right, 228, false);
    std::cout << "PASS owner A/LS X, two streams, WUP-028 polling resume, "
              << "attachment/reboot/invalid GC poll, USB reconnect, mid-frame invalidation, "
              << "row/same-ID/generation reload, NR lock resets and unsupported-target refusal\n";
}
