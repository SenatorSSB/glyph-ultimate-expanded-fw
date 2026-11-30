#include "core/CommunicationBackend.hpp"

#include "core/ControllerMode.hpp"
#include "core/InputSource.hpp"
#include "core/state.hpp"

#include <config.pb.h>

CommunicationBackend::CommunicationBackend(
    InputState &inputs,
    InputSource **input_sources,
    size_t input_source_count
)
    : _inputs(inputs) {
    _gamemode = nullptr;
    _input_sources = input_sources;
    _input_source_count = input_source_count;
}

InputState &CommunicationBackend::GetInputs() {
    return _inputs;
}

OutputState &CommunicationBackend::GetOutputs() {
    return _outputs;
}

void CommunicationBackend::ScanInputs() {
    for (size_t i = 0; i < _input_source_count; i++) {
        _input_sources[i]->UpdateInputs(_inputs);
        _inputs.counter++;
    }
}

void CommunicationBackend::ScanInputs(InputScanSpeed input_source_filter) {
    for (size_t i = 0; i < _input_source_count; i++) {
        InputSource *input_source = _input_sources[i];
        if (input_source->ScanSpeed() == input_source_filter) {
            input_source->UpdateInputs(_inputs);
        }
        _inputs.counter++;
    }
}

void CommunicationBackend::ResetOutputs() {
    _outputs = OutputState();
}

void CommunicationBackend::UpdateOutputs() {
    InputMode *mode = _gamemode.load(std::memory_order_acquire);
    if (!mode || !mode->UsesRoutedStream()) {
        DiscardFailedGameplayFrame();
        if (mode) mode->UpdateOutputs(_inputs, _outputs, BackendId());
        return;
    }

    // Only the audited gameplay receivers advance a routed stream. Display,
    // physical input viewer and LED readers never evaluate a routed frame.
    const uint32_t session = RoutedSession();
    if (!session) {
        _routed.Retire();
        ResetOutputs();
        return;
    }
    if (_routed.attachment_changed.load(std::memory_order_acquire)) {
        _routed.attachment_changed.store(false, std::memory_order_release);
        _routed.Retire();
    }
    if (_routed.session != session) {
        _routed.Retire();
        _routed.session = session;
    }
    mode->UpdateRoutedOutputs(_inputs, _outputs, _routed);
    if (_routed.attachment_changed.load(std::memory_order_acquire) ||
        _gamemode.load(std::memory_order_acquire) != mode || RoutedSession() != session) {
        _routed.Retire();
        ResetOutputs();
    }
}

void CommunicationBackend::DiscardFailedGameplayFrame() {
    if (_routed.activation) {
        _routed.Retire();
        ResetOutputs();
    }
}

CommunicationBackendId CommunicationBackend::BackendId() {
    return COMMS_BACKEND_UNSPECIFIED;
}

void CommunicationBackend::SetGameMode(InputMode *gamemode) {
    _gamemode.store(gamemode, std::memory_order_release);
    _routed.attachment_changed.store(true, std::memory_order_release);
}

InputMode *CommunicationBackend::CurrentGameMode() {
    return _gamemode.load(std::memory_order_acquire);
}
