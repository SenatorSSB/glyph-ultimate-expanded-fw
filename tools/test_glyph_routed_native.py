#!/usr/bin/env python3
"""Cross-check the routed wire contract and pure kernel against the linked C++ implementation."""
from collections import deque
import copy
import ctypes
import hashlib
import os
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
    nanopb = Path(os.environ.get('NANOPB_DIR', ROOT / '.pio/libdeps/glyph_mk6/Nanopb'))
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
        ROOT/'src/modes/UltimateNativeProfile.cpp', ROOT/'src/modes/UltimateNativeEvaluator.cpp',
        ROOT/'src/core/ControllerMode.cpp', ROOT/'src/core/InputMode.cpp', ROOT/'src/core/socd.cpp', *objects, '-o', library)
    probe = ctypes.CDLL(str(library))
    probe.axis_step.argtypes = [B, B, B]
    probe.axis_step.restype = ctypes.c_uint16
    probe.admits.argtypes = [PTR, ctypes.c_uint, PTR, ctypes.c_uint, ctypes.c_uint, PTR]
    probe.admits.restype = ctypes.c_bool
    probe.encode_rf1_fixture.argtypes = [PTR, PTR, ctypes.c_size_t]
    probe.encode_rf1_fixture.restype = ctypes.c_size_t
    probe.evaluate_sample.argtypes = [PTR, ctypes.c_uint, PTR, ctypes.c_uint64, ctypes.c_uint64, B,
                                      ctypes.c_int8, ctypes.c_int8, B, ctypes.POINTER(ctypes.c_uint32), PTR]
    probe.evaluate_sample.restype = ctypes.c_bool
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

    def frame(self, body, state, buttons, *, remapped=None, tail=0, fault=0):
        def mask(names):
            return sum(1 << routed.legacy.INPUTS.index(n) for n in names.split())
        words = (B*4)(*state)
        outputs = ctypes.c_uint32()
        coordinates = (B*6)()
        ok = self.probe.evaluate_sample(cbytes(body),len(body),words,mask(buttons),
                                        mask(buttons if remapped is None else remapped),
                                        tail,-37,91,fault,ctypes.byref(outputs),coordinates)
        self.assertEqual(ok, not fault)
        state[:] = words
        return outputs.value, tuple(coordinates)

    def check_horizontal(self, body, sequence):
        state = [0]*4
        for sample, expected_x, expected_a, expected_lr in sequence:
            with self.subTest(sample=sample):
                flags, coords = self.frame(body,state,sample)
                self.assertEqual(coords,(expected_x,128,128,128,0,0))
                self.assertEqual(flags,0xa0030000 | expected_a | (expected_lr << 18))

    def test_owner_layer_alias_and_tie(self):
        self.check_horizontal(self.body,[
            ('RF1',128,1,0), ('RF1 LT3',228,0,2), ('',128,0,0),
            ('LF3',28,0,1), ('LF3 RF1',28,1,1), ('LF3 RF1 LT3',228,0,2),
            ('LF3 RF1',28,1,1), ('RF1',128,1,0), ('RF1 LT3',228,0,2),
            ('RF1 LT3 LF3',28,0,1), ('RF1 RF2 LT3 LF3',28,0,1),
            ('RF2 LT3 LF3',28,0,1), ('RF1 LT3 LF3',28,0,1), ('RF1 LT3',228,0,2),
            ('',128,0,0), ('RF1 LT3 LF3',128,0,0), ('RF2 LT3 LF3',128,0,0), ('LF3',28,0,1)])
        p=copy.deepcopy(self.profile)
        p['assignments'].append(dict(physical='RF3',base='buttonA',overrides=[]))
        self.check_horizontal(routed.compile_body(p),[
            ('RF1 RF3',128,1,0),('RF1 RF3 LT3',228,1,2),('RF1 LT3',228,0,2)])

    def test_actual_nr_layer_and_alias_release(self):
        p=copy.deepcopy(self.profile)
        p['axisPolicies']['lsHorizontal']='lastNoReactivation'
        self.check_horizontal(routed.compile_body(p),[
            ('RF1 LT3',228,0,2),('RF1 LT3 LF3',28,0,1),('RF1 LT3',128,0,0),
            ('RF1 RF2 LT3',128,0,0),('RF2 LT3',128,0,0),('RF1 LT3',128,0,0),
            ('RF1',128,1,0),('RF1 LT3',228,0,2),('LF3 RF1 LT3',28,0,1),
            ('RF1 LT3',128,0,0),('LT3',128,0,0),('RF1 LT3',228,0,2),
            ('',128,0,0),('RF1 LF3 LT3',128,0,0),('RF2 LF3 LT3',128,0,0),('RF2 LT3',228,0,2)])

    def test_layer_reassignment_and_local_priority(self):
        p=copy.deepcopy(self.profile)
        p['routingPredicates'] += [dict(name='layerB',all=['preSocd:LT4'],any=[],none=[]),
                                    dict(name='reverse',all=['original:LT5'],any=[],none=[])]
        p['assignments'][1]['overrides'] += [dict(predicate='layerB',priority=2,action='leftStickRight'),
                                              dict(predicate='reverse',priority=0,action='leftStickLeft')]
        self.check_horizontal(routed.compile_body(p),[
            ('RF1 LT3',228,0,2),('RF1 LT3 LF3',28,0,1),('RF1 LT4 LF3',28,0,1),
            ('RF1 LT4',228,0,2),('RF1 LT4 LT5',28,0,1),('RF1 LT4',228,0,2)])

    def test_stick_independence_and_nunchuk_tails(self):
        p=copy.deepcopy(self.profile)
        p['assignments'] += [dict(physical=physical,base=base,overrides=[]) for physical,base in
                             [('RF4','leftStickDown'),('RF5','leftStickUp'),('RF6','rightStickLeft'),
                              ('RF7','rightStickRight'),('RF8','rightStickDown'),('RF9','rightStickUp')]]
        p['axisPolicies'].update(lsVertical='lastNoReactivation',rsHorizontal='last',rsVertical='last')
        p['dpad']['routeToDpad']=True
        p['gates']['dpad']='true'
        body=routed.compile_body(p)
        state=[0]*4
        self.frame(body,state,'LF3 RF4 RF6 RF8')
        flags,coords=self.frame(body,state,'RF1 LT3 LF3 RF4 RF5 RF6 RF7 RF8 RF9')
        self.assertEqual(coords,(228,228,228,228,0,0))
        self.assertEqual(flags,0xa0030000 | (1<<19) | (1<<20) | (1<<23) | (1<<24) | (1<<12) | (1<<15))
        flags,coords=self.frame(body,state,'LF3 RF4 RF6 RF8',tail=2)
        self.assertEqual(coords,(28,128,128,128,0,0))
        self.assertEqual(flags,0xa0030000 | (1<<18) | (1<<22) | (1<<25) | (1<<14) | (1<<13))
        flags,coords=self.frame(body,state,'LF3 RF4 RF6 RF8',tail=1)
        self.assertEqual(coords,(219,91,28,28,0,0))
        self.assertEqual(flags,0xa0030000 | (1<<18) | (1<<22) | (1<<25) | (1<<14))

    def test_all_effect_lookups(self):
        for mode in ('selectedTable','table','inline','fixed'):
            p=copy.deepcopy(self.profile)
            effect=p['analogEffects'][0]
            grid=[[i+45,i+65] for i in range(9)]
            if mode in ('selectedTable','table'):
                p['tables']['Alt']={'slot':3,'directions':{str(i+1):v for i,v in enumerate(grid)}}
                if mode=='selectedTable':
                    p['tableRules']=[dict(priority=3,table='Alt',when='original:LT3')]
                else:
                    p['gates']['mode']='original:LT3'
                    effect['coordinates']=dict(mode='table',normalTable='Grid',modeTable='Alt')
            elif mode=='inline':
                effect['coordinates']=dict(mode='inline',points=grid)
            else:
                effect['coordinates']=dict(mode='fixed',point=[87,170])
            body=routed.compile_body(p)
            state=[0]*4
            for sample,index,expected_lr in [('LF3',3,1),('LF3 RF1 LT3',5,2),('RF1 LT3',5,2),
                                             ('RF1 LT3 LF3',3,1)]:
                with self.subTest(mode=mode,sample=sample):
                    flags,coords=self.frame(body,state,sample)
                    point=grid[index]
                    if mode=='fixed': point=[87,170]
                    if mode in ('selectedTable','table') and sample=='LF3': point=[28,128]
                    self.assertEqual(coords[:2],tuple(point))
                    self.assertEqual((flags>>18)&3,expected_lr)

    def test_stale_frame_cannot_commit(self):
        for fault in (1,2):
            state=[0]*4
            self.frame(self.body,state,'LF3')
            old=state.copy()
            flags,coords=self.frame(self.body,state,'LF3 RF1 LT3',fault=fault)
            self.assertEqual((flags,coords),(0,(128,128,128,128,0,0)))
            self.assertEqual(state,old)
            # Caller discards the retired stream; both held on new attach tie.
            fresh=[0]*4
            flags,coords=self.frame(self.body,fresh,'LF3 RF1 LT3')
            self.assertEqual((flags,coords),(0xa0030000,(128,128,128,128,0,0)))

    def test_routing_capacity_wire_boundaries(self):
        p=copy.deepcopy(self.profile)
        p['routingPredicates']=[dict(name=f'p{i}',all=[],any=['original:LT1','original:LT2','original:LT3','original:LT4'],none=[])
                                for i in range(16)]
        p['conditions']=[dict(name='downstream',stage='early',all=[],any=[],none=[])]
        p['assignments']=[dict(physical=n,base='leftStickLeft' if i==0 else 'leftStickRight',
                               overrides=[dict(predicate='p0',priority=j,action='none') for j in range(8)]
                               if i<8 else []) for i,n in enumerate(routed.legacy.INPUTS[:32])]
        body=routed.compile_body(p)
        self.agreement(body,True)
        route=len(body)-8-32*3-64*2
        groups=route+8
        alternatives=groups+32*3
        def resized(candidate):
            struct.pack_into('<H',candidate,8,len(candidate))
            self.agreement(bytes(candidate),False)
        candidate=bytearray(body)
        candidate[route+4]=17
        resized(candidate)
        candidate=bytearray(body)
        candidate[route+5]=33
        candidate[alternatives:alternatives]=bytes((33,0,0))
        resized(candidate)
        candidate=bytearray(body)
        candidate[route+6]=65
        candidate[groups+3*8+2]=1
        candidate.extend((0,0))
        resized(candidate)
        candidate=bytearray(body)
        candidate[groups+2]=9
        candidate[groups+5]=7
        resized(candidate)
        candidate=bytearray(body)
        # Move one new token into the first prefix condition's NONE set. All
        # common lengths, condition references and the overall body still fit.
        candidate[601]+=32
        struct.pack_into('<H',candidate,92,65)
        first_token=600+17*3
        candidate[first_token+8:first_token+8]=bytes((0,0))
        resized(candidate)

    def test_opaque_history_and_transitive_sinks(self):
        p=copy.deepcopy(self.profile)
        p['conditions']=[dict(name='origin',stage='late',any=['original:LT4'],all=[],none=[]),
                         dict(name='relay',stage='late',all=['condition:origin'],any=[],none=[])]
        p['tableRules']=[dict(priority=1,table='Grid',when='condition:relay')]
        p['digitalBindings']=[dict(when='condition:relay',outputs=['buttonB'],winnerTable='Grid')]
        body=routed.compile_body(p)
        self.agreement(body,True)
        pos=600+3*body[10]+2 # second condition, after LT3 in the routing prefix
        for token in (0x4001,0x4008,17,0x1011,0x2011):
            amended=bytearray(body);struct.pack_into('<H',amended,pos,token)
            self.agreement(bytes(amended),False)
        p['analogEffects']=[dict(target='triggerL',priority=1,activation='finalDigital:buttonB',
                                  gate='true',gateInverted=False,skipWhenDpadBypass=False,winnerTable='any',value=23)]
        body=routed.compile_body(p)
        self.agreement(body,True)
        flags,coords=self.frame(body,[0]*4,'LT4')
        self.assertEqual((flags&3,coords[4:]),(2,(23,0)))
        # The effect reads ordinary independent B. A is owned by an assignment.
        pos=600+3*body[10]+2*struct.unpack_from('<H',body,92)[0]+18+4+6+2
        for token in (0x5001,0x4001,0x4008,17):
            amended=bytearray(body);struct.pack_into('<H',amended,pos,token)
            self.agreement(bytes(amended),False)

    def test_typed_source_identity(self):
        p=copy.deepcopy(self.profile)
        p['directionSources'][0]['name']='z'
        p['directionSources'][1]['name']='a'
        p['leftStickSource']='z'
        p['rightStickSource']='a'
        p['analogEffects'][0]['source']='z'
        self.agreement(routed.compile_body(p),True)
        p['analogEffects'][0]['source']='a'
        with self.assertRaisesRegex(ValueError,'owned stick'):
            routed.compile_body(p)

    def test_maximum_and_one_over(self):
        p=copy.deepcopy(self.profile)
        test_tokens=['original:LT'+str(i) for i in range(1,9)]
        p['routingPredicates']=[dict(name=f'p{i:02}',all=[],any=test_tokens[:4],none=[]) for i in range(16)]
        p['conditions']=[dict(name=f'c{i:02}',stage='early',all=[],any=[],none=test_tokens[:8 if i<55 else 7])
                         for i in range(80)]
        p['assignments']=[dict(physical=name,base=('leftStickLeft','leftStickRight')[i%2],
                               overrides=[dict(predicate=f'p{j:02}',priority=j,action='none')
                                          for j in range(8)] if i<8 else [])
                          for i,name in enumerate(routed.legacy.INPUTS[:32])]
        p['tableRules']=[dict(priority=i+1,table='Grid',when='true') for i in range(32)]
        p['digitalBindings']=[dict(when='true',outputs=['buttonA'],winnerTable='any') for i in range(32)]
        p['analogEffects']=[dict(p['analogEffects'][0],priority=i+1) for i in range(16)]
        maximum=routed.compile_body(p)
        self.assertEqual(len(maximum),3336)
        self.agreement(maximum,True)
        self.assertEqual(len(routed.wrap(maximum)),3341)
        for label,change in [
            ('group', lambda q: q['assignments'].append(dict(physical='LT1',base='none',overrides=[]))),
            ('group overrides', lambda q: q['assignments'][0]['overrides'].append(dict(predicate='p01',priority=9,action='none'))),
            ('total overrides', lambda q: q['assignments'][8]['overrides'].append(dict(predicate='p01',priority=9,action='none'))),
            ('predicates', lambda q: q['routingPredicates'].append(dict(name='more',all=[],any=[],none=[]))),
            ('prefix tokens', lambda q: q['routingPredicates'][0]['all'].append('true')),
            ('body', lambda q: q['conditions'][-1]['none'].append(test_tokens[-1]))]:
            with self.subTest(limit=label),self.assertRaises(ValueError):
                q=copy.deepcopy(p)
                change(q)
                routed.compile_body(q)
        # Mutate an otherwise valid routed length/header together.
        too_large=bytearray(maximum+b'\0')
        struct.pack_into('<H',too_large,8,len(too_large))
        self.agreement(bytes(too_large),False)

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
        mutations = [(4,1),(6,3),(94,1),(600,2),(603,61),(606,1),(629,2),(663,6),
                     (667,2),(668,33),(669,65),(670,1),(671,0),(671,17),(672,21),
                     (673,9),(674,3),(674,49),(677,61),(679,0),(680,1),(681,21)]
        for at,value in mutations:
            with self.subTest(at=at,value=value):
                amended = bytearray(b); amended[at] = value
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
