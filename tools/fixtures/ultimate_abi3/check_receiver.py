"""Cross-check every retained dummy checkpoint at the production GameCube report boundary."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / 'tools'), str(HERE.parent / 'routed_stick')]
from glyph_native_profile_json import INPUTS
from run_stream import build_stream


def expected(row):
    digital = row['digital']
    face = (digital & 15) | (((digital >> 8) & 1) << 4)
    shoulder = (((digital >> 5) & 1) << 4) | (((digital >> 7) & 1) << 5) | (digital & 64)
    return bytes([face, 128 | shoulder | row['dpad'], *row['ls'], *row['rs'], *row['triggers']]).hex()


def main():
    report = {'boundary': 'production GamecubeBackend with finite host receiver', 'physicalTests': 0, 'profiles': {}}
    with tempfile.TemporaryDirectory() as temp:
        runner = build_stream(Path(temp))
        for name in ('multi', 'last', 'nr', 'sparse', 'fixed'):
            rows = json.loads((HERE / (name + '.trace.json')).read_text())
            wrapper = HERE / (name + '.pb')
            masks = [sum(1 << INPUTS.index(key) for key in row['held']) for row in rows]
            actual = subprocess.check_output([runner, 'capture', wrapper], text=True,
                                             input=''.join(f'{mask:x}\n' for mask in masks)).splitlines()
            assert actual == [expected(row) for row in rows], (name, actual)
            report['profiles'][name] = {
                'wrapper_sha256': hashlib.sha256(wrapper.read_bytes()).hexdigest(),
                'samples': [{'held': row['held'], 'gamecube_report_hex': raw} for row,raw in zip(rows,actual)],
            }
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
