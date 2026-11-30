"""Exercise production Ultimate, CommunicationBackend and GamecubeBackend with finite host I/O."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import check_glyph_profile_native_ultimate as native
import glyph_routed_native as routed


def main():
    native.NANOPB = Path(os.environ.get("NANOPB_DIR", native.NANOPB)).resolve()
    for default in (False, True):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder)
            # The production host gate owns compiler flags, protobuf generation,
            # ABI layout, warnings and Nanopb object selection.
            _, _, flags, objects = native.compile_runner(out, default=default, metrics=not default)
            for path in ("pico/stdlib.h", "hardware/pio.h", "hardware/timer.h"):
                shim = out / path
                shim.parent.mkdir(exist_ok=True)
                shim.touch()
            sources = ["src/modes/Ultimate.cpp", "src/modes/UltimateNativeProfile.cpp",
                       "src/modes/UltimateNativeEvaluator.cpp", "src/core/ControllerMode.cpp",
                       "src/core/CommunicationBackend.cpp", "src/core/InputMode.cpp", "src/core/socd.cpp",
                       "HAL/pico/src/comms/GamecubeBackend.cpp", "HAL/pico/src/comms/RoutedUsbSession.cpp"]
            exe = out / "stream"
            subprocess.run(["c++", "-std=c++17", "-I", HERE, "-I", out, "-I",
                            ROOT / "lib/glyph-joybus-pio/include", *flags, HERE / "stream_probe.cpp",
                            *(ROOT / path for path in sources), *objects, "-o", exe], check=True)
            nr = routed.legacy.load_json(HERE / "rf1-lt3.profile.json")
            nr["axisPolicies"]["lsHorizontal"] = "lastNoReactivation"
            nr_wire = out / "nr.pb"
            nr_wire.write_bytes(routed.wrap(routed.compile_body(nr)))
            command = [exe, HERE / "rf1-lt3.pb", nr_wire]
            subprocess.run(command, check=True)
            if not default:
                for case in ("entry", "view", "session", "detached", "reattach", "direct", "unsupported", "bracket"):
                    subprocess.run([*command, case], check=True)


if __name__ == "__main__":
    main()
