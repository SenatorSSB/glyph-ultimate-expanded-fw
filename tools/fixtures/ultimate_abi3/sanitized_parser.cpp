// Each input is an exact allocation under ASan/UBSan, including truncations.
#include "modes/UltimateNativeProfile.hpp"
#include <iostream>
#include <vector>

int main() {
    GameModeConfig row{};
    row.mode_id = MODE_ULTIMATE;
    unsigned cases = 0;
    for (;;) {
        const int low = std::cin.get();
        if (low < 0) break;
        const int high = std::cin.get(), expected = std::cin.get();
        if (high < 0 || expected < 0 || expected > 1) return 1;
        std::vector<uint8_t> bytes(low + 256*high);
        if (!std::cin.read(reinterpret_cast<char *>(bytes.data()), bytes.size())) return 1;
        ultimate_native::PreparedView view{};
        const bool ok = ultimate_native::Prepare(bytes.data(), bytes.size(), 1, view) &&
                        ultimate_native::ContextMatches(view,row);
        if (ok != bool(expected)) return 2;
        ++cases;
    }
    std::cout << cases << '\n';
}
