#!/usr/bin/env python3
"""Host codec for the schema-5 GNP5 routed Ultimate body. All I/O is local."""
import argparse
import copy
import hashlib
import json
import struct
from dataclasses import dataclass
from pathlib import Path

import glyph_native_profile_json as legacy
from convert_glyph_native_ultimate_profile import validate_native_body

AXES = ('lsHorizontal', 'lsVertical', 'rsHorizontal', 'rsVertical')
POLICIES = ('off', 'neutral', 'preferNegative', 'preferPositive', 'last', 'lastNoReactivation')
ACTIONS = ('none', *legacy.OUTPUTS, *legacy.DIRECTIONS)
LOGIC = ('all', 'any', 'none')
DOMAIN = b'Glyph.Native.Authoring.v2\0'
HEADER_BYTES = 96
MAX_BODY = 3336
MENU = legacy.INPUTS.index('MB1') + 1


def require(ok, message):
    if not ok:
        raise ValueError(message)


def canonical_json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def checked_name(value, choices, label):
    if value not in choices:
        raise ValueError(f'unknown {label} {value!r}')
    return choices.index(value)


def ordered_predicates(predicates, earlier=()):
    """A stable topological sort inside one stage, preserving the stage boundary."""
    known = set(earlier)
    by_name = {}
    for item in predicates:
        name = item['name']
        require(name not in by_name and name not in known, 'duplicate predicate name')
        by_name[name] = item
    ordered = []
    while by_name:
        for name in sorted(by_name):
            item = by_name[name]
            dependencies = {token[10:] for k in LOGIC for token in item[k] if token.startswith('condition:')}
            if dependencies <= known:
                break
        else:
            raise ValueError('predicate has a cycle or unavailable dependency')
        ordered.append(by_name.pop(name))
        known.add(name)
    return ordered


@dataclass(frozen=True)
class Group:
    physical: int
    base: int
    alternatives: tuple


@dataclass(frozen=True)
class Routing:
    policies: tuple
    predicates: int
    groups: tuple


def normalize(profile):
    source = copy.deepcopy(profile)
    require(type(source) is dict and type(source.get('formatVersion')) is int and source['formatVersion'] == 2,
            'expected explicitly opted-in formatVersion 2')
    require(source.get('provenance') == {'kind': 'authoredSourceV2'}, 'expected routed source provenance')
    require(set(source['axisPolicies']) == set(AXES), 'four named axis policies required')
    policies = tuple(checked_name(source['axisPolicies'][a], POLICIES, 'policy') for a in AXES)
    require(not source['preprocessing']['socd'], 'routed profile requires empty SOCD pairs')
    route = source['routingPredicates']
    require(type(route) is list and len(route) <= 16, 'routing predicate limit')
    for p in route:
        require(p.keys() == {'name', *LOGIC}, 'routing predicate shape')
    for p in (*route, *source['conditions']):
        for kind in LOGIC:
            p[kind].sort()
    route = ordered_predicates(route)
    source['routingPredicates'] = route
    routing_names = [p['name'] for p in route]
    known = list(routing_names)
    conditions = []
    for stage in ('early', 'late'):
        subset = [p for p in source['conditions'] if p['stage'] == stage]
        conditions.extend(ordered_predicates(subset, known))
        known.extend(p['name'] for p in subset)
    require(len(conditions) == len(source['conditions']), 'unknown downstream condition stage')
    source['conditions'] = conditions
    groups = []
    assignments = source['assignments']
    require(type(assignments) is list and len(assignments) <= 32, 'group count')
    assignments.sort(key=lambda g: checked_name(g['physical'], legacy.INPUTS, 'physical source'))
    for g in assignments:
        require(g.keys() == {'physical', 'base', 'overrides'}, 'assignment shape')
        ident = legacy.INPUTS.index(g['physical']) + 1
        overrides = g['overrides']
        require(type(overrides) is list and len(overrides) <= 8, 'override count per group')
        for o in overrides:
            require(o.keys() == {'predicate', 'priority', 'action'} and type(o['priority']) is int and
                    0 <= o['priority'] <= 65535, 'invalid override or priority')
        require(len({o['priority'] for o in overrides}) == len(overrides), 'duplicate override priority')
        overrides.sort(key=lambda o: o['priority'])
        alternatives = tuple((checked_name(o['predicate'], routing_names, 'routing predicate'),
                              checked_name(o['action'], ACTIONS, 'action')) for o in overrides)
        groups.append(Group(ident, checked_name(g['base'], ACTIONS, 'base action'), alternatives))
    require(sum(len(g.alternatives) for g in groups) <= 64, 'total override count')
    # The two typed source IDs belong to the declared left and right sticks.
    source_ids = [source['leftStickSource'], source['rightStickSource']]
    require(len(set(source_ids)) == 2 and len(source['directionSources']) == 2, 'two distinct stick sources required')
    source['directionSources'].sort(key=lambda entry: checked_name(entry['name'], source_ids, 'stick source'))
    source['tableRules'].sort(key=lambda r: r['priority'])
    for binding in source['digitalBindings']:
        binding['outputs'].sort()
    source['digitalBindings'].sort(key=canonical_json)
    source['analogEffects'].sort(key=lambda e: (e['target'], e['priority']))
    source['digitalPostMask']['set'].sort()
    source['digitalPostMask']['clear'].sort()
    return source, Routing(policies, len(route), tuple(groups))


def encode_section(routing):
    alternatives = [o for g in routing.groups for o in g.alternatives]
    header = bytes((*routing.policies, routing.predicates, len(routing.groups), len(alternatives), 0))
    groups = b''.join(bytes((g.physical, g.base, len(g.alternatives))) for g in routing.groups)
    return header + groups + b''.join(bytes(pair) for pair in alternatives)


def compile_body(profile):
    source, routing = normalize(profile)
    base = dict(source)
    for field in ('routingPredicates', 'assignments', 'axisPolicies'):
        del base[field]
    base['formatVersion'] = 1
    base['provenance'] = {'kind': 'authoredSourceV1'}
    base['conditions'] = [dict(p, stage='early') for p in source['routingPredicates']] + base['conditions']
    # Only the finite, unchanged downstream sections are shared with the v1 compiler.
    body = bytearray(legacy.unwrap_profile(legacy.compile_profile(base)))
    semantic = {k: v for k, v in source.items() if k not in ('name', 'provenance', 'metadata')}
    body[60:92] = hashlib.sha256(DOMAIN + canonical_json(semantic)).digest()
    body.extend(encode_section(routing))
    require(len(body) <= MAX_BODY, 'routed body too large')
    struct.pack_into('<HHH', body, 4, 2, 2, len(body))
    result = bytes(body)
    decode_body(result, source['preprocessing'])
    return result


def wrap(body):
    require(128 <= len(body) <= MAX_BODY, 'body size')
    return bytes((8, 5, 66, 128 | (len(body) & 127), len(body) >> 7)) + body


def decode_section(section, early):
    require(len(section) >= 8, 'truncated routing section')
    policies = tuple(section[:4])
    count, ng, no, reserved = section[4:8]
    require(all(p < 6 for p in policies) and reserved == 0, 'axis policy or reserved byte')
    require(count <= min(16, early) and ng <= 32 and no <= 64, 'routing count')
    require(len(section) == 8 + ng * 3 + no * 2, 'routing section length')
    groups, actions = [], set()
    pos = 8 + ng * 3
    for i in range(ng):
        physical, base, n = section[8+i*3:11+i*3]
        require(1 <= physical <= 60 and physical != MENU and
                (not groups or groups[-1].physical < physical), 'group source or order')
        require(base < len(ACTIONS) and n <= 8 and pos + n*2 <= len(section), 'group bounds')
        alternatives = tuple(struct.iter_unpack('BB', section[pos:pos+n*2]))
        require(all(pred < count and act < len(ACTIONS) for pred, act in alternatives), 'override predicate/action')
        groups.append(Group(physical, base, alternatives))
        actions.add(base)
        actions.update(act for _, act in alternatives)
        pos += n * 2
    require(pos == len(section), 'unused overrides')
    for i, policy in enumerate(policies):
        if policy >= 4:
            require({13 + 2*i, 14 + 2*i} <= actions, 'stateful axis requires both assigned directions')
    return Routing(policies, count, tuple(groups))


def decode_body(body, context):
    """Validate the body and the exact Config row's pre-SOCD input ownership."""
    require(isinstance(body, bytes) and 608 <= len(body) <= MAX_BODY, 'body extent')
    u16 = lambda offset: struct.unpack_from('<H', body, offset)[0]
    require(body[:4] == b'GNP5' and (u16(4), u16(6), u16(8)) == (2, 2, len(body)), 'routed header')
    context = legacy._context(context)
    require(not context['socd'] and hashlib.sha256(legacy.context_bytes(context)).digest() == body[28:60],
            'mixed SOCD or mismatched context')
    nc, early, ns, nr, nb, ne = body[10:16]
    table_end = 608 + 3*nc + 2*u16(92) + 9*ns + 4*nr + 6*nb + 32*ne
    require(table_end + 8 <= len(body), 'truncated downstream program')
    shared = bytearray(body[:table_end])
    struct.pack_into('<HHH', shared, 4, 1, 1, table_end)
    validate_native_body(bytes(shared))
    routing = decode_section(body[table_end:], early)
    validate_ownership(body, context, routing)
    return routing


def validate_ownership(body, context, routing):
    u16 = lambda offset: struct.unpack_from('<H', body, offset)[0]
    nc, early, ns, nr, nb, ne = body[10:16]
    require((ns, body[17], body[18]) == (2, 1, 2), 'routed stick sources must be LS=1, RS=2')

    # The first static remap per physical input wins, including disable (zero).
    mapping = {i: i for i in range(1, 61)}
    for remap in reversed(context['remaps']):
        src = legacy.INPUTS.index(remap['physical']) + 1
        dest = remap['activates']
        mapping[src] = 0 if dest == 'none' else legacy.INPUTS.index(dest) + 1
    claimed = {g.physical for g in routing.groups}
    mapped_claimed = {mapping[i] for i in claimed} - {0}
    actions = {g.base for g in routing.groups}
    actions.update(act for g in routing.groups for _, act in g.alternatives)
    digital = {a for a in actions if 1 <= a <= 12}
    digital_mask = sum(1 << (a-1) for a in digital)
    roles = []

    def claimed_dependency(t, route=False):
        if t in (0, 65535):
            return False
        kind, ident = divmod(t, 4096)
        if kind == 3:
            return roles[ident-1]
        if kind == 5:
            require(not route and ident not in digital, 'effect reads an assigned digital output')
            return False
        require(kind in ((0, 1) if route else (0, 1, 2)), 'forbidden token in routing or downstream graph')
        if route:
            require(ident != (MENU if kind == 0 else mapping[MENU]), 'menu button used for routing')
        return ident in (claimed if kind == 0 else mapped_claimed)

    def sink(t):
        require(not claimed_dependency(t), 'downstream sink reads a claimed contributor')

    offset = 600 + 3 * nc
    prefix_tokens = 0
    for i in range(nc):
        shape = u16(601 + 3*i)
        count = (shape & 3) + ((shape >> 2) & 7) + ((shape >> 5) & 15)
        route = i < routing.predicates
        if route:
            prefix_tokens += count
        dependencies = [claimed_dependency(u16(offset + 2*j), route) for j in range(count)]
        roles.append(any(dependencies))
        offset += 2*count
    require(prefix_tokens <= 64, 'routing prefix token limit')
    for i in (1, 2):
        require(body[offset:offset+9] == bytes((i,)) + bytes(8), 'raw direction source')
        offset += 9
    for _ in range(nr):
        sink(u16(offset+2))
        offset += 4
    for _ in range(nb):
        sink(u16(offset))
        offset += 6
    for _ in range(ne):
        target, source, mode = body[offset], body[offset+6], body[offset+7]
        if target in (1, 2, 5):
            require(source == (2 if target == 2 else 1) and (target != 5 or mode == 3),
                    'effect must index its owned stick')
        sink(u16(offset+2))
        sink(u16(offset+4))
        offset += 32
    sink(u16(offset))
    require(not ((u16(offset+2) | u16(offset+4)) & digital_mask), 'post-mask writes assigned action')
    for offset in range(20, 28, 2):
        sink(u16(offset))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--body', type=Path, help='write the canonical native body')
    parser.add_argument('--wrapper', type=Path, help='write the schema-5 standalone profile')
    args = parser.parse_args()
    body = compile_body(legacy.load_json(args.source))
    wrapper = wrap(body)
    if args.body:
        args.body.write_bytes(body)
    if args.wrapper:
        args.wrapper.write_bytes(wrapper)
    for label, data in (('body', body), ('wrapper', wrapper)):
        print(f'{label}: {len(data)} bytes, SHA256 {hashlib.sha256(data).hexdigest()}')


if __name__ == '__main__':
    main()
