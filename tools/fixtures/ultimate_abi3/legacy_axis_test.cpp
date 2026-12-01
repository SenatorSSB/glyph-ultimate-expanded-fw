#include "core/InputMode.hpp"
#include <cassert>
#include <initializer_list>

class Probe : public InputMode {
 public:
    using InputMode::HandleSocd;
    void UpdateOutputs(const InputState &, OutputState &, CommunicationBackendId) override {}
};
int main() {
    Probe probe;
    GameModeConfig row{};
    // RF1/RF2 are B/X in Melee; RT1/RF1 are A/B. LT1 is its modifier.
    for (unsigned mode = 0; mode < MODE_NUM_VALUES; ++mode) {
        row.mode_id = static_cast<GameModeId>(mode);
        for (auto pair : {SocdPair{BTN_RT1, BTN_RF1, SOCD_2IP},
                          SocdPair{BTN_RF1, BTN_RF2, SOCD_2IP_NO_REAC},
                          SocdPair{BTN_LT1, BTN_RF1, SOCD_DIR1_PRIORITY}}) {
            row.socd_pairs_count = 1;
            row.socd_pairs[0] = pair;
            probe.SetConfig(row);
            InputState held{};
            held.buttons = uint64_t{1} << (pair.button_dir1-1);
            probe.HandleSocd(held);
            held.buttons |= uint64_t{1} << (pair.button_dir2-1);
            const uint64_t both = held.buttons;
            probe.HandleSocd(held);
            assert(held.buttons == both);
        }
    }
    row.mode_id = MODE_MELEE;
    row.socd_pairs[0] = {BTN_LF3, BTN_LF1, SOCD_NEUTRAL};
    probe.SetConfig(row);
    InputState held{};
    held.lf3 = held.lf1 = true;
    probe.HandleSocd(held);
    assert(!held.lf3 && !held.lf1);
    // Duplicate and mixed lists disable all cleaning for the row.
    row.socd_pairs_count = 2;
    for (auto other : {row.socd_pairs[0], SocdPair{BTN_RF1, BTN_RF2, SOCD_2IP}}) {
        row.socd_pairs[1] = other;
        probe.SetConfig(row);
        held.lf3 = held.lf1 = true;
        probe.HandleSocd(held);
        assert(held.lf3 && held.lf1);
    }
}
