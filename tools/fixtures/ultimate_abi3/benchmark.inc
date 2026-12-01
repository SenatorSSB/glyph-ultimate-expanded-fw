// Host-only measurements around admission and one complete routed backend update.
// A finite mock provides the receiver attachment. No device I/O is possible.
static void benchmark_profile(const char *profile_path, const char *row_path) {
    auto read = [](const char *path) {
        std::ifstream input(path, std::ios::binary);
        require(input.is_open(), "missing benchmark input");
        return std::vector<uint8_t>{std::istreambuf_iterator<char>(input), {}};
    };
    const auto wire = read(profile_path);
    const auto config_bytes = read(row_path);
    GameModeConfig row{};
    pb_istream_t config_stream = pb_istream_from_buffer(config_bytes.data(), config_bytes.size());
    require(pb_decode(&config_stream, GameModeConfig_fields, &row), "benchmark row");
    UltimateProfile profile{};
    ultimate_native::PayloadLease lease{}, published_lease{};
    ultimate_native::OwnedProgram program{};
    require(ultimate_native::DecodeProfile(wire.data(), wire.size(), profile, lease) &&
            ultimate_native::ValidProfile(profile) &&
            ultimate_native::CopyProgram(ultimate_native::CandidateView(), program, 1, true) &&
            ultimate_native::BindOwned(profile, program, published_lease), "benchmark publication");
    Ultimate mode;
    mode.SetConfig(row, &profile, &program.view);
    require(mode.HasNativeEngine(), "benchmark requires active gameplay");
    InputState inputs{};
    UsbBackend backend(inputs, nullptr, 0);
    mounted = true;
    tud_mount_cb();
    backend.SetGameMode(&mode);
    uint64_t pattern = 0x1234feedc0defaceULL;
    uint32_t checksum = 0;
    ultimate_native::PreparedView prepared{};
    auto timed = [&](auto operation, unsigned count) {
        const auto begin = std::chrono::steady_clock::now();
        for (unsigned i = 0; i < count; ++i) operation();
        return std::chrono::duration<double, std::nano>(std::chrono::steady_clock::now() - begin).count()/count;
    };
    auto frame = [&] {
        pattern ^= pattern << 13;
        pattern ^= pattern >> 7;
        pattern ^= pattern << 17;
        inputs.buttons = pattern;
        backend.SendReport();
        const auto &out = backend.GetOutputs();
        checksum += out.buttons + out.leftStickX + out.rightStickY;
    };
    auto admit = [&] {
        require(ultimate_native::Prepare(lease.bytes, lease.size, 1, prepared) &&
                ultimate_native::ContextMatches(prepared, row), "benchmark parser or context refusal");
    };
    constexpr unsigned frames = 32768, admissions = 64;
    timed(frame, frames);
    timed(admit, admissions);
    for (unsigned batch = 0; batch < 51; ++batch) {
        const auto frame_ns = timed(frame, frames);
        const auto admit_ns = timed(admit, admissions);
        std::cout << frame_ns << ' ' << admit_ns << ' ' << checksum << '\n';
    }
}
