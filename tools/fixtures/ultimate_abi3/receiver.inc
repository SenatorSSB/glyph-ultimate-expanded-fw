// Populate the actual GameCube report struct through the production backend.
static void capture_gamecube(const char *profile_path) {
    std::ifstream input(profile_path, std::ios::binary);
    const std::vector<uint8_t> wire{std::istreambuf_iterator<char>(input), {}};
    UltimateProfile profile{};
    ultimate_native::PayloadLease lease{}, published_lease{};
    ultimate_native::OwnedProgram program{};
    require(ultimate_native::DecodeProfile(wire.data(), wire.size(), profile, lease) &&
            ultimate_native::ValidProfile(profile) &&
            ultimate_native::CopyProgram(ultimate_native::CandidateView(), program, 1, true) &&
            ultimate_native::BindOwned(profile, program, published_lease), "capture publication");
    GameModeConfig row{};
    row.mode_id = MODE_ULTIMATE;
    row.ultimate_profile_engine = 1;
    row.ultimate_profile_id = 27;
    Ultimate mode;
    mode.SetConfig(row, &profile, &program.view);
    require(mode.ActiveEngine() == Ultimate::Engine::NativeAbi3, "capture ABI3 dispatch");
    InputState inputs{};
    GamecubeBackend gc(inputs, nullptr, 0, 8);
    gc.SetGameMode(&mode);
    uint64_t held;
    static_assert(sizeof(receiver) == 8, "GameCube receiver report size");
    while (std::cin >> std::hex >> held) {
        const unsigned before = report_count;
        inputs.buttons = held;
        gc.SendReport();
        require(report_count == before + 1, "expected exactly one report");
        const auto *raw = reinterpret_cast<const unsigned char *>(&receiver);
        for (size_t i = 0; i < sizeof(receiver); ++i)
            std::cout << std::hex << std::setw(2) << std::setfill('0') << unsigned(raw[i]);
        std::cout << '\n';
    }
}
