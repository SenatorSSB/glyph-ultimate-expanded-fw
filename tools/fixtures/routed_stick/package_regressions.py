"""Compare accepted and routed firmware on the same LittleFS host images.

Build both package-fault-harness executables with transaction/build.py --boot-probe.
The old executable must come from 7396b7b1 or its source-identical PR #2 merge.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import zlib

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'tools/fixtures/glyph_authoring_metadata'))
from regressions import batch, dump_namespace, frames, load_namespace, program


def pack(message):
    return message.SerializeToString(deterministic=True)


def generation(disk):
    return max(struct.unpack_from('<I', disk[f'/ultimate-v2-{i}.bin'], 8)[0] for i in (0, 1))


def seed_namespace(cfg):
    config = cfg.Config(ultimate_profile_root_format=2, ultimate_profile_store_format=1,
                        ultimate_profile_store_incarnation=42, default_usb_backend_config=1,
                        profile_reference_digest=bytes(32), ultimate_profile_migration_receipt=bytes(32))
    config.communication_backend_configs.add(backend_id=cfg.COMMS_BACKEND_XINPUT)
    raw = pack(config)
    root = bytearray(3904)
    struct.pack_into('<4sHHII', root, 0, b'PDS2', 2, 0, 1, 42)
    root = bytes(root) + struct.pack('<I', zlib.crc32(root))
    control = struct.pack('<4sII', b'PSC2', 2, len(root))
    control += struct.pack('<I', zlib.crc32(control) ^ zlib.crc32(root)) + root
    return {'/config-v2.bin': struct.pack('<II', len(raw), zlib.crc32(raw)) + raw,
            '/ultimate-v2-0.bin': root, '/ultimate-v2-1.bin': root,
            '/ultimate-v2.ctrl': control, '/keep.bin': b'unrelated immutable bytes'}


def package_request(pkg, cfg, disk, profile, name, token, key=0, revision=0, mixed=False):
    body = pkg.PackageBody(version=1, name=name)
    body.row.name = name
    body.row.layout_plate = cfg.LAYOUT_PLATE_FGC
    if mixed:
        body.row.socd_pairs.add(button_dir1=cfg.BTN_LF3, button_dir2=cfg.BTN_LF1,
                                socd_type=cfg.SOCD_2IP)
    body.native_body = profile.native_payload
    raw = disk['/config-v2.bin'][8:]
    return pkg.PackageEnvelope(protocol_version=4 if key else 3, request_token=token,
                               operation=17 if key else 15, expected_store_generation=generation(disk),
                               expected_store_incarnation=42, expected_config_generation=zlib.crc32(raw),
                               expected_config_sha256=hashlib.sha256(raw).digest(), target_id=key,
                               expected_revision=revision, package_body=pack(body))


class Harness:
    def __init__(self, binary, out, cfg, pkg, defaults):
        self.binary = binary
        self.out = out
        self.cfg = cfg
        self.pkg = pkg
        self.defaults = defaults

    def invoke(self, *args):
        subprocess.run([str(self.binary), *map(str, args)], check=True,
                       env={**os.environ, 'ASAN_OPTIONS': 'detect_leaks=0',
                            'UBSAN_OPTIONS': 'halt_on_error=1:print_stacktrace=1'})

    def work(self, name):
        directory = self.out / name
        directory.mkdir(parents=True)
        return directory

    def execute(self, label, nor, request, expected=None, cut=-1):
        work = self.work(label)
        path = work / 'request.pb'
        path.write_bytes(pack(request))
        self.invoke('execute', nor, path, work, cut)
        result = self.pkg.PackageResponse.FromString((work / 'response.pb').read_bytes())
        if expected is not None:
            assert result.status == expected, (label, result)
            if expected != self.cfg.PROFILE_STORE_OK:
                assert nor.read_bytes() == (work / 'unwound.nor').read_bytes(), label
                counts = json.loads((work / 'summary.json').read_text())
                assert counts['programs'] == counts['erases'] == 0 and not result.profile_id, label
        return work / 'unwound.nor', load_namespace(work / 'namespace.bin'), result

    def boot(self, label, nor, recovery):
        work = self.work(label)
        self.invoke('boot', nor, self.defaults, work)
        state = json.loads((work / 'boot.json').read_text())
        assert bool(state['recovery_visible']) == recovery and state['unchanged'], (label, state)
        assert state['outcome'] == (6 if recovery else 1), (label, state)
        assert state['backend_initializations'] == (0 if recovery else 1), (label, state)

    def transport(self, label, nor, request, response_type, readonly=True):
        work = self.work(label)
        path = work / 'batch'
        path.write_bytes(batch([pack(request)]))
        self.invoke('transport', nor, path, work)
        status = json.loads((work / 'transport.json').read_text())
        if readonly:
            assert status['unchanged'] and status['programs'] == status['erases'] == 0, (label, status)
        command, payload = frames((work / 'responses.cobs').read_bytes())[0]
        assert command == 9
        return response_type.FromString(payload), work / 'after.nor'

    def read(self, label, nor, disk, key, revision, expected):
        request = self.cfg.ProfileStoreRequest(
            protocol_version=2, request_token=999, operation=self.cfg.PROFILE_STORE_READ,
            profile_id=key, expected_profile_revision=revision, expected_store_generation=generation(disk),
            expected_store_incarnation=42, expected_config_generation=zlib.crc32(disk['/config-v2.bin'][8:]),
            include_authoring_metadata=True)
        result, _ = self.transport(label, nor, request, self.cfg.ProfileStoreResponse)
        assert result.status == self.cfg.PROFILE_STORE_OK and pack(result.profile) == pack(expected), label
        name = f'/ultpkg-{key:08x}-{revision:08x}.bin'
        assert result.record_sha256 == hashlib.sha256(disk[name]).digest(), label

    def status(self, label, nor, version):
        request = self.pkg.PackageEnvelope(protocol_version=version, request_token=5, operation=1)
        result, _ = self.transport(label, nor, request, self.pkg.PackageResponse)
        assert result.status == self.cfg.PROFILE_STORE_OK, (label, result)
        return result.capability_bits


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--old-binary', required=True, type=Path)
    parser.add_argument('--binary', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    gen = out / 'generated'
    gen.mkdir()
    schema = ROOT / 'schema/haybox'
    subprocess.run([sys.executable, '-m', 'grpc_tools.protoc', '-I'+str(schema), '--python_out='+str(gen),
                    str(schema/'config.proto'), str(schema/'package.proto')], check=True)
    sys.path.insert(0, str(gen))
    import config_pb2 as cfg
    import package_pb2 as pkg
    disk = seed_namespace(cfg)
    defaults = out / 'defaults.pb'
    defaults.write_bytes(disk['/config-v2.bin'][8:])
    seed = out / 'seed.namespace'
    dump_namespace(disk, seed)
    nor = out / 'seed.nor'
    old = Harness(args.old_binary.resolve(), out/'old', cfg, pkg, defaults)
    new = Harness(args.binary.resolve(), out/'candidate', cfg, pkg, defaults)
    old.invoke('seed', seed, nor)
    abi1 = program(cfg, cfg.GameModeConfig(mode_id=cfg.MODE_ULTIMATE), [])
    routed = cfg.UltimateProfile.FromString((Path(__file__).parent/'rf1-lt3.pb').read_bytes())
    assert routed.native_payload[4:8] == b'\2\0\2\0'
    bad = cfg.UltimateProfile.FromString(pack(routed))
    bad.native_payload = bad.native_payload[:6] + b'\3\0' + bad.native_payload[8:]
    def request(profile, token, key=0, rev=0, name='Target', mixed=False):
        return package_request(pkg, cfg, disk, profile, name, token, key, rev, mixed)

    # Independent accepted firmware writes the old records used by both readers.
    for version in (3, 4):
        assert old.status(f'status-{version}', nor, version) == 1023
    old.execute('refuse-create', nor, request(routed, 100), cfg.PROFILE_STORE_INVALID)
    nor, disk, _ = old.execute('unrelated-abi1', nor, request(abi1, 101, name='Preserved'), cfg.PROFILE_STORE_OK)
    preserved_name = '/ultpkg-00000001-00000001.bin'
    preserved = disk[preserved_name]
    nor, disk, _ = old.execute('abi1-target', nor, request(abi1, 102), cfg.PROFILE_STORE_OK)
    old.read('abi1-read', nor, disk, 2, 1, abi1)
    old.execute('refuse-update', nor, request(routed, 103, 2, 1), cfg.PROFILE_STORE_INVALID)
    old.boot('abi1-boot', nor, False)
    new.boot('abi1-boot', nor, False)
    new.read('abi1-read', nor, disk, 2, 1, abi1)
    reported_bits = [new.status(f'status-{version}', nor, version) for version in (3, 4)]
    assert reported_bits[0] == reported_bits[1] and reported_bits[0] & 2047 == 2047
    nor, disk, _ = new.execute('abi1-update', nor, request(abi1, 104, 2, 1), cfg.PROFILE_STORE_OK)
    new.read('updated-abi1', nor, disk, 2, 2, abi1)
    raw_create = cfg.ProfileStoreRequest(protocol_version=2, request_token=105, operation=cfg.PROFILE_STORE_CREATE,
                     expected_store_incarnation=42, expected_store_generation=generation(disk), name='Raw', profile=routed)
    denied, _ = new.transport('raw-create-refused', nor, raw_create, cfg.ProfileStoreResponse)
    assert denied.status == cfg.PROFILE_STORE_INVALID, denied
    raw_create.profile.CopyFrom(abi1)
    created, raw_nor = new.transport('raw-abi1-control', nor, raw_create, cfg.ProfileStoreResponse, readonly=False)
    assert created.status == cfg.PROFILE_STORE_OK, created
    raw_update = cfg.ProfileStoreRequest(protocol_version=2, request_token=106, operation=cfg.PROFILE_STORE_UPDATE,
                     expected_store_incarnation=42, expected_store_generation=created.store_generation,
                     expected_profile_revision=created.profile_revision, profile_id=created.profile_id, profile=routed)
    denied, _ = new.transport('raw-update-refused', raw_nor, raw_update, cfg.ProfileStoreResponse)
    assert denied.status == cfg.PROFILE_STORE_INVALID, denied
    for op, key, rev in [('create',0,0),('update',2,2)]:
        new.execute('future-'+op, nor, request(bad, 201, key, rev), cfg.PROFILE_STORE_INVALID)
        new.execute('mixed-'+op, nor, request(routed, 201, key, rev, mixed=True), cfg.PROFILE_STORE_INVALID)

    # Begin from an existing ABI1 edition. Older and newer images see exactly
    # the same persisted revision. An older reader must enter visible recovery.
    input_nor = nor
    update = request(routed, 202, 2, 2)
    before = cfg.Config.FromString(disk['/config-v2.bin'][8:])
    nor, disk, _ = new.execute('routed-update', nor, update, cfg.PROFILE_STORE_OK)
    after = cfg.Config.FromString(disk['/config-v2.bin'][8:])
    assert pack(after.game_mode_configs[0]) == pack(before.game_mode_configs[0])
    assert after.managed_sequence == before.managed_sequence + 1
    after.managed_sequence = before.managed_sequence
    assert pack(after) == pack(before)
    assert disk[preserved_name] == preserved and disk['/keep.bin'] == b'unrelated immutable bytes'
    assert '/ultpkg-00000002-00000002.bin' not in disk
    new.boot('routed-boot', nor, False)
    old.boot('routed-downgrade', nor, True)
    new.read('routed-read', nor, disk, 2, 3, routed)
    new.read('preserved-read', nor, disk, 1, 1, abi1)
    snapshot = out/'activation.bin'
    new.invoke('native-snapshot', nor, 2, snapshot)
    assert snapshot.read_bytes().startswith(routed.native_payload)
    nor, disk, _ = new.execute('routed-create', nor, request(routed, 203, name='New'), cfg.PROFILE_STORE_OK)
    new.read('routed-create-read', nor, disk, 3, 1, routed)
    assert disk[preserved_name] == preserved and disk['/keep.bin'] == b'unrelated immutable bytes'

    # The current row's wrapper remains well formed and both record CRCs cover
    # the modified bytes. A separate supported record remains in the namespace.
    record_name = '/ultpkg-00000002-00000003.bin'
    for engine in (2, 3):
        stored = bytearray(disk[record_name])
        assert stored[128:] == pack(routed)
        offset = stored.index(routed.native_payload, 128)
        struct.pack_into('<H', stored, offset + 6, engine)
        struct.pack_into('<I', stored, 28, zlib.crc32(stored[128:]))
        struct.pack_into('<I', stored, 112, 0)
        struct.pack_into('<I', stored, 112, zlib.crc32(stored[:128]))
        assert (stored == disk[record_name]) == (engine == 2)
        work = new.work(f'installed-header-{engine}')
        dump_namespace({**disk, record_name: bytes(stored)}, work/'files')
        new.invoke('seed', work/'files', work/'fixture.nor')
        new.boot(f'reboot-installed-header-{engine}', work/'fixture.nor', engine == 3)

    # Sample both ends of each publication phase on real byte-level mock NOR.
    # A still-pristine baseline is allowed. Once the phase is visible, old
    # firmware cannot select the superseded ABI1 or unhide the pending ID.
    events = json.loads((out/'candidate/routed-update/trace.json').read_text())
    phases = {}
    for event in events:
        phases.setdefault((event['call_phase'], event['intent_phase']), []).append(event['index'])
    indices = sorted({i for values in phases.values() for i in (values[0], values[-1])})
    old_config = load_namespace(input_nor.parent/'namespace.bin')
    recovery_count = 0
    for index in indices:
        image, cut_disk, _ = new.execute(f'cut-{index}', input_nor, update, cut=index)
        status = json.loads((image.parent/'summary.json').read_text())
        assert status['fault_hit'] and status['unchanged']
        assert cut_disk[preserved_name] == preserved and cut_disk['/keep.bin'] == b'unrelated immutable bytes'
        recovery = cut_disk != old_config
        old.boot(f'cut-{index}', image, recovery)
        recovery_count += recovery
        if cut_disk == old_config:
            new.boot(f'reboot-cut-{index}', image, False)
        else:
            # Exactly terminal means normal operation of the routed revision;
            # all unfinished publication states must enter visible recovery.
            terminal = cut_disk == load_namespace(out/'candidate/routed-update/namespace.bin')
            new.boot(f'reboot-cut-{index}', image, not terminal)
    print(json.dumps(dict(old_abi=1, tested_abi=2, capability_bits=reported_bits[0],
                          update_cut_indices=indices, old_recovery_cuts=recovery_count,
                          old_and_candidate_boot_checks=2*len(indices)+6,
                          hardware_operations=0, status='PASS')))

if __name__ == '__main__':
    main()
