#!/usr/bin/env python3
"""Cross-check the routed wire contract and pure kernel against the linked C++ implementation."""
from collections import deque
import copy
import ctypes
import hashlib
from itertools import product
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest

import glyph_routed_native as routed

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / 'tools/fixtures/routed_stick'
B = ctypes.c_ubyte
PTR = ctypes.POINTER(B)


def load_probe(out):
    nanopb = ROOT / '.pio/libdeps/glyph_mk6/Nanopb'
    schema = ROOT / 'schema/haybox'
    def run(*command):
        subprocess.run(command, check=True, cwd=out)
    run(sys.executable, nanopb/'generator/nanopb_generator.py', '-I', schema, '-f', schema/'config.options',
        '--error-on-unmatched', '--no-timestamp', '-D', out, schema/'config.proto')
    includes = [out, nanopb, ROOT/'tools/fixtures/stage_c_ultimate_profiles_host/include', ROOT/'include',
                ROOT/'HAL/pico/include', ROOT/'config/glyph/common/include', ROOT/'config/glyph/glyph_mk6/include']
    flags = ['-O2', '-fPIC', '-fshort-enums', *[arg for directory in includes for arg in ('-I', directory)]]
    objects = []
    for source in (out/'config.pb.c', nanopb/'pb_common.c', nanopb/'pb_decode.c', nanopb/'pb_encode.c'):
        obj = out / (source.stem+'.o')
        run('cc', '-std=c11', *flags, '-c', source, '-o', obj)
        objects.append(obj)
    library = out / 'routed.so'
    run('c++', '-std=c++17', *flags, '-shared', FIXTURE/'codec_probe.cpp',
        ROOT/'src/modes/UltimateNativeProfile.cpp', *objects, '-o', library)
    probe = ctypes.CDLL(str(library))
    probe.axis_step.argtypes = [B, B, B]
    probe.axis_step.restype = ctypes.c_uint16
    probe.admits.argtypes = [PTR, ctypes.c_uint, PTR, ctypes.c_uint, ctypes.c_uint, PTR]
    probe.admits.restype = ctypes.c_bool
    probe.encode_rf1_fixture.argtypes = [PTR, PTR, ctypes.c_size_t]
    probe.encode_rf1_fixture.restype = ctypes.c_size_t
    return probe


def cbytes(value):
    return (B * len(value)).from_buffer_copy(value)


def axis(policy, state, held):
    """Reference two Boolean holds, remembered winning side, and logical release locks."""
    previous, winner, locks = state
    newly_held = held - previous
    locks &= held
    if policy < 4:
        out = held if len(held) != 2 else (held, frozenset(), {0}, {1})[policy]
        return (held, None, frozenset()), frozenset(out)
    if len(held) == 2:
        if len(newly_held) == 2:
            winner = None
        elif newly_held:
            winner = next(iter(newly_held))
            if policy == 5:
                locks |= held - {winner}
    else:
        winner = next(iter(held - locks), None)
    return (held, winner, locks), frozenset() if winner is None else frozenset((winner,))


EMPTY = (frozenset(), None, frozenset())
SIDES = [frozenset(i for i in range(2) if mask & (1 << i)) for mask in range(4)]


class RoutedHost(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.probe = load_probe(Path(cls.temp.name))
        cls.profile = routed.legacy.load_json(FIXTURE / 'rf1-lt3.profile.json')
        cls.body = routed.compile_body(cls.profile)

    def agreement(self, body, ok, context=None):
        ctx = self.profile['preprocessing'] if context is None else context
        try:
            routed.decode_body(body, ctx)
        except ValueError:
            python_ok = False
        else:
            python_ok = True
        self.assertEqual(ok, python_ok)
        pairs = bytes(v for r in ctx['remaps'] for v in (
            routed.legacy.INPUTS.index(r['physical']) + 1,
            0 if r['activates'] == 'none' else routed.legacy.INPUTS.index(r['activates']) + 1))
        digest = (B * 32)()
        self.assertEqual(self.probe.admits(cbytes(body), len(body), cbytes(pairs), len(pairs)//2,
                                          len(ctx['socd']), digest), ok)
        if ok:
            self.assertEqual(bytes(digest), hashlib.sha256(body).digest())

    def test_independent_golden_encoders(self):
        output = (B * 3336)()
        # This fixed source SHA identifies the normalized authored profile.
        # C++ independently constructs both fixed and variable sections.
        digest = bytes.fromhex('7e2c03ad6b1c0576eed80bd84b4620976fe2a5e2da9abef3469b4bbdacf8b280')
        n = self.probe.encode_rf1_fixture(cbytes(digest), output, len(output))
        self.assertEqual(bytes(output[:n]), self.body)
        self.assertEqual(routed.wrap(self.body), (FIXTURE/'rf1-lt3.pb').read_bytes())
        self.agreement(self.body, True)
        decoded = routed.decode_body(self.body, self.profile['preprocessing'])
        self.assertEqual(decoded.groups, (routed.Group(3, 13, ()), routed.Group(17, 1, ((0,14),)),
                                          routed.Group(18, 0, ((0,14),))))
        self.assertEqual(decoded.policies, (4,0,0,0))

    def test_exhaustive_kernel(self):
        transitions = []
        for policy in range(6):
            pending = deque([(EMPTY, 0)])
            visited = set()
            while pending:
                old, firmware = pending.popleft()
                if (old, firmware) in visited:
                    continue
                visited.add((old, firmware))
                for mask, held in enumerate(SIDES):
                    new, out = axis(policy, old, held)
                    result = self.probe.axis_step(policy, firmware, mask)
                    state, cleaned = divmod(result, 256)
                    self.assertEqual(SIDES[cleaned], out)
                    self.assertTrue(out <= held)
                    self.assertFalse(out & new[2])
                    self.assertTrue(policy == 0 or len(out) < 2)
                    self.assertEqual(self.probe.axis_step(policy, state, mask), result)
                    pending.append((new, state))
            transitions.append(4 * len(visited))
        self.assertEqual(transitions, [16,16,16,16,24,32])

    def test_hold_histories(self):
        def check(policy, masks, expected):
            state = 0
            outputs = []
            for mask in masks:
                state, cleaned = divmod(self.probe.axis_step(policy, state, mask), 256)
                outputs.append(cleaned)
            self.assertEqual(outputs, expected)
        # Duplicate aliases / same-sample swaps leave the aggregate unchanged.
        for policy in (4,5):
            check(policy, [2,3,3,3], [2,1,1,1])
            check(policy, [1,0,3,3,2], [1,0,0,0,2])
            check(policy, [2,0,3,3,1], [2,0,0,0,1])
            check(policy, [2,3,1,3,2], [2,1,1,2,2])
            check(policy, [1,3,3,1], [1,2,2,1 if policy==4 else 0])
        check(5,[2,3,2,2,2,0,2],[2,1,0,0,0,0,2])
        check(5,[2,3,1,3,3,2],[2,1,1,2,2,2])

    def test_exact_frame_independence(self):
        policies = (4,5,3,2)
        states = [0]*4
        oracle = [EMPTY]*4
        for masks in product(range(4),repeat=4):
            for i,mask in enumerate(masks):
                states[i],actual = divmod(self.probe.axis_step(policies[i],states[i],mask),256)
                oracle[i],expected = axis(policies[i],oracle[i],SIDES[mask])
                self.assertEqual(SIDES[actual],expected)

    def test_malformed_bytes(self):
        b = self.body
        for cut in range(len(b)):
            with self.subTest(cut=cut):
                self.agreement(b[:cut], False)
        # One change per fixed-field domain and each routed subrecord.
        mutations = [(4,1),(6,3),(94,1),(600,2),(603,0),(606,1),(629,2),(663,6),
                     (667,2),(668,33),(669,65),(670,1),(671,0),(671,17),(672,21),
                     (673,9),(674,3),(674,49),(677,60),(679,0),(680,1),(681,21)]
        for at,value in mutations:
            with self.subTest(at=at,value=value):
                amended = bytearray(b); amended[at] = value
                # source60 replacing source18 is valid, change to invalid 61.
                if at == 677:
                    amended[at] = 61
                # Constant false is a valid predicate input. Make its ID 61.
                if at == 603:
                    amended[at] = 61
                self.agreement(bytes(amended),False)
        for at,values in ((603,(0x2001,0x3001,0x3002,0x4001,0x5001,0x0031,0x1031,0x6001)),
                          (22,(17,0x1011,0x2011,0x4001)),
                          (625,(17,0x1011,0x2011,0x4001,0x5001)), (657,(1,)), (659,(1,))):
            for value in values:
                with self.subTest(at=at,value=value):
                    amended=bytearray(b);struct.pack_into('<H',amended,at,value)
                    self.agreement(bytes(amended),False)
        self.agreement(b+b'\0',False)

    def test_source_canonicality(self):
        p=copy.deepcopy(self.profile)
        p['routingPredicates'].append(dict(name='also',all=['condition:layer'],any=[],none=[]))
        p['assignments'][1]['overrides'].append(dict(priority=7,predicate='also',action='none'))
        golden=routed.compile_body(p)
        p['assignments'].reverse()
        for g in p['assignments']:
            g['overrides'].reverse()
        p['routingPredicates'].reverse()
        p['directionSources'].reverse()
        self.assertEqual(golden,routed.compile_body(p))
        self.agreement(golden,True)
        p['assignments'][1]['overrides'][0]['priority']=1
        with self.assertRaises(ValueError):
            routed.compile_body(p)

    def test_remap_and_transitive_consumers(self):
        p=copy.deepcopy(self.profile)
        p['conditions']=[dict(name='first',stage='early',all=['preSocd:RF8'],any=[],none=[]),
                         dict(name='second',stage='early',all=['condition:first'],any=[],none=[])]
        p['digitalBindings']=[dict(when='condition:second',outputs=['buttonB'],winnerTable='any')]
        body=routed.compile_body(p)
        self.agreement(body,True)
        def rebind(context):
            rebound=bytearray(body)
            rebound[28:60]=hashlib.sha256(routed.legacy.context_bytes(context)).digest()
            return bytes(rebound)
        for source,ok in [('RF1',False),('RF4',True)]:
            context=copy.deepcopy(p['preprocessing'])
            context['remaps']=[dict(physical=source,activates='RF8')]
            self.agreement(rebind(context),ok,context)
        context=copy.deepcopy(p['preprocessing'])
        context['socd']=[dict(first='LF3',second='LF1',policy='unspecified')]
        self.agreement(rebind(context),False,context)
        p['routingPredicates'][0]['all']=['preSocd:LT3']
        body=routed.compile_body(p)
        context=copy.deepcopy(p['preprocessing'])
        context['remaps']=[dict(physical='MB1',activates='LT3')]
        self.agreement(rebind(context),False,context)

    def test_invalid_graphs(self):
        for kind in ('postSocd:LF3','condition:layer','condition:later','direction:leftStickLeft','finalDigital:buttonA'):
            with self.subTest(kind=kind),self.assertRaises(ValueError):
                p=copy.deepcopy(self.profile)
                p['routingPredicates'][0]['all']=[kind]
                routed.compile_body(p)
        p=copy.deepcopy(self.profile)
        p['routingPredicates'][0]['all']=['condition:second']
        p['routingPredicates'].append(dict(name='second',all=['condition:layer'],any=[],none=[]))
        with self.assertRaises(ValueError):
            routed.compile_body(p)
        p=copy.deepcopy(self.profile)
        p['routingPredicates'][0]['all']=['original:RF1']
        p['gates']['dpad']='condition:layer'
        with self.assertRaises(ValueError):
            routed.compile_body(p)


if __name__ == '__main__':
    unittest.main()
