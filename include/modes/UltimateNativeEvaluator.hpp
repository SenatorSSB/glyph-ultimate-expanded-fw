#pragma once
#include "modes/UltimateNativeProfile.hpp"
#include "core/ControllerMode.hpp"
#include "modes/UltimateRoutedAxis.hpp"

namespace ultimate_native {
// Fixed finite frame state. Canonical immutable program bytes are the semantic
// input; no parser, allocation, filesystem or publication occurs in Evaluate.
struct FrameState {
    const PreparedView *program;
    uint32_t generation;
    uint32_t role_bits[3] = {};
    bool Role(unsigned index) const {
        return (role_bits[index / 32] & (uint32_t{1} << (index % 32))) != 0;
    }
    void ActivateRole(unsigned index) {
        role_bits[index / 32] |= uint32_t{1} << (index % 32);
    }
    bool cardinal_activations[8] = {};
    int8_t x=0,y=0,cx=0,cy=0;
    uint32_t buttons=0;
    uint16_t table_priority=256,ls_priority=256,rs_priority=256,
             left_trigger_priority=256,right_trigger_priority=256;
    uint8_t selected_table=0;
    bool ls_route_bypass=false;
};
void Neutral(OutputState &);
bool Evaluate(const PreparedView &, const ResolvedInputContext &, ControllerMode &, OutputState &);
bool EvaluateRouted(const PreparedView &, const ResolvedInputContext &, ControllerMode &, OutputState &,
                    ultimate_routed::AxisState (&axes)[4]);
} // namespace ultimate_native
