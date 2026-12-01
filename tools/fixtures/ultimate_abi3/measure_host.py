"""Measure the host backend update and parser/context admission of frozen profiles."""
import hashlib
import json
from pathlib import Path
import platform
import statistics
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "tools"), str(HERE.parent / "routed_stick")]
from glyph_serial_config_tool import load_runtime_proto_modules
from fixtures import capacity
import glyph_native_profile_json as abi1
import glyph_routed_native as abi2
from run_stream import build_stream


def measurements(samples):
    ordered = sorted(samples)
    return {"median": statistics.median(ordered), "p95": ordered[48], "batches": samples}


def main():
    pb, _, _ = load_runtime_proto_modules(ROOT)
    seed = abi1.load_json(ROOT / "profiles/examples/SyntheticSingle.v1.profile.json")
    assert seed["preprocessing"] == {"mode": "MODE_ULTIMATE", "remaps": [], "socd": []}
    fixtures = {"ABI1 small": abi1.compile_profile(seed),
                "ABI2 routed": (HERE.parent / "routed_stick/rf1-lt3.pb").read_bytes()}
    for name in ("minimal", "capacity", "maximum"):
        fixtures["ABI3 " + name] = abi2.wrap((HERE / (name + ".gnp5")).read_bytes())
    report = {
        "platform": platform.platform(),
        "compiler": subprocess.check_output(["c++", "--version"], text=True).splitlines()[0],
        "flags": "-O3 -DNDEBUG -fshort-enums",
        "clock": "std::chrono::steady_clock", "batches": 51, "warmup_batches": 1,
        "frames_per_batch": 32768, "admissions_per_batch": 64,
        "frame_boundary": "host deterministic input generation, attached CommunicationBackend update, final session check, output checksum",
        "admission_boundary": "target Prepare plus ContextMatches",
        "physical_timing": "NOT_MEASURED", "profiles": {},
    }
    with tempfile.TemporaryDirectory() as folder:
        out = Path(folder)
        binary = build_stream(out, extra_flags=("-O3", "-DNDEBUG"))
        for name, wire in fixtures.items():
            (out / "profile.pb").write_bytes(wire)
            row = pb.GameModeConfig(mode_id=pb.MODE_ULTIMATE, ultimate_profile_id=27, ultimate_profile_engine=1)
            if name == "ABI3 capacity":
                for remap in capacity()["preprocessing"]["remaps"]:
                    row.button_remapping.add(physical_button=abi1.INPUTS.index(remap["physical"]) + 1,
                                             activates=0 if remap["activates"] == "none" else abi1.INPUTS.index(remap["activates"]) + 1)
            (out / "row.pb").write_bytes(row.SerializeToString(deterministic=True))
            result = subprocess.check_output([binary, "benchmark", out / "profile.pb", out / "row.pb"], text=True)
            samples = [line.split() for line in result.splitlines()]
            assert len(samples) == 51
            report["profiles"][name] = {
                "wrapper_sha256": hashlib.sha256(wire).hexdigest(),
                "ns_per_frame": measurements([float(v[0]) for v in samples]),
                "ns_per_admission": measurements([float(v[1]) for v in samples]),
                "checksum": int(samples[-1][2]),
            }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
