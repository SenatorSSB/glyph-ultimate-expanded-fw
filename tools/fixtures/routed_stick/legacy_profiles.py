"""Replay recovered ID27 and ordered legacy pairs using the production native runner."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'tools'))
import glyph_native_profile_json as codec
from check_glyph_profile_native_ultimate import compile_runner
from glyph_serial_config_tool import load_runtime_proto_modules

GOLDEN = ROOT / 'tools/fixtures/native_profile_json/Ultimate.pb'
VECTORS = Path(__file__).with_name('legacy_frames.json')


def replay(runner, config_module, samples, profile, out):
    wire = codec.compile_profile(profile)
    row = config_module.GameModeConfig(mode_id=config_module.MODE_ULTIMATE)
    preprocessing = profile['preprocessing']
    for remap in preprocessing['remaps']:
        row.button_remapping.add(physical_button=codec.INPUTS.index(remap['physical']) + 1,
                                 activates=codec.INPUTS.index(remap['activates']) + 1)
    for pair in preprocessing['socd']:
        row.socd_pairs.add(button_dir1=codec.INPUTS.index(pair['first']) + 1,
                           button_dir2=codec.INPUTS.index(pair['second']) + 1,
                           socd_type=codec.POLICIES.index(pair['policy']))
    (out / 'profile.pb').write_bytes(wire)
    (out / 'context.pb').write_bytes(row.SerializeToString(deterministic=True))
    masks = [sum(1 << codec.INPUTS.index(key) for key in sample.split()) for sample in samples]
    (out / 'frames').write_text(''.join(f'{mask:x}\n' for mask in masks))
    return subprocess.check_output([runner, out/'profile.pb', 'sequence', out/'context.pb', out/'frames'],
                                   text=True).splitlines()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--default-enum', action='store_true')
    parser.add_argument('--runner', type=Path, help='reuse native-runner from this enum layout')
    args = parser.parse_args()
    pb, _, _ = load_runtime_proto_modules(ROOT)
    profile = codec.load_json(ROOT / 'profiles/ultimate/Ultimate.profile.json')
    assert codec.compile_profile(profile) == GOLDEN.read_bytes()
    assert hashlib.sha256(GOLDEN.read_bytes()).hexdigest() == '30d43278fee3a835ca006f4b5df67963c8e9b11ef059ab3b49329b65c7934c6b'
    vectors = json.loads(VECTORS.read_text())
    with tempfile.TemporaryDirectory() as temp:
        out = Path(temp)
        runner = args.runner or compile_runner(out, args.default_enum)[0]
        for case in vectors['cases']:
            if 'pairs' in case:
                profile = codec.load_json(ROOT / 'profiles/examples/SyntheticSingle.v1.profile.json')
                profile['preprocessing']['socd'] = case['pairs']
            expected = case['frames']
            actual = replay(runner, pb, [line[0] for line in expected], profile, out)
            assert len(actual) == len(expected)
            for (sample, wanted), observed in zip(expected, actual):
                expected = '00000000 128 128 128 128 0 0' if profile['preprocessing']['socd'] else wanted
                assert observed == expected, (case['name'], sample, expected, observed)
            print(f"PASS {case['name']} {len(actual)} stored legacy frames; pair-bearing profiles neutral/refused")


if __name__ == '__main__':
    main()
