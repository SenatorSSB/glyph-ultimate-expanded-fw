"""Cross-version ABI3 publication and recovery on the production LittleFS host mount."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import sys
import zlib

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT/"tools"), str(ROOT/"tools/fixtures/routed_stick")]
from glyph_bundle_package import guarded_request
from package_regressions import Harness, dump_namespace, generation, load_namespace, pack, program, seed_namespace
from build import verify_build

OLD_COMMIT = "b188147a37faafc436f78a8760317573416175f4"


def assert_rejected(f):
    try:
        f()
    except ValueError:
        return
    raise AssertionError("host unexpectedly constructed a mutation request")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("old-repo", "old-binary", "binary", "out"):
        parser.add_argument("--"+name, required=True, type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)
    assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=args.old_repo, text=True).strip() == OLD_COMMIT
    # Each reader verifies the source closure declared by its own revision.
    subprocess.run(["git", "diff", "--quiet", OLD_COMMIT, "--"], cwd=args.old_repo, check=True)
    old_build = subprocess.check_output(
        [sys.executable, "-c", "from build import verify_build; import sys; print(verify_build(*sys.argv[1:]))",
         str(args.old_repo.resolve()), str(args.old_binary.resolve().parent)],
        cwd=args.old_repo/"tools/fixtures/glyph_package_v1/transaction", text=True).strip()
    new_build = verify_build(ROOT, args.binary.parent)
    generated = args.out / "generated"
    generated.mkdir()
    schema = ROOT/"schema/haybox"
    subprocess.run([sys.executable, "-m", "grpc_tools.protoc", "-I"+str(schema),
                    "--python_out="+str(generated), schema/"config.proto", schema/"package.proto"], check=True)
    sys.path.insert(0, str(generated))
    import config_pb2 as cfg
    import package_pb2 as pkg
    defaults = args.out/"defaults.pb"
    disk = seed_namespace(cfg)
    defaults.write_bytes(disk["/config-v2.bin"][8:])
    nor = args.out/"seed.nor"
    seed = args.out/"seed.namespace"
    dump_namespace(disk, seed)
    old = Harness(args.old_binary.resolve(), args.out/"abi2", cfg, pkg, defaults)
    new = Harness(args.binary.resolve(), args.out/"abi3", cfg, pkg, defaults)
    old.invoke("seed", seed, nor)

    def status(harness, label, version):
        req = pkg.PackageEnvelope(protocol_version=version, operation=pkg.PACKAGE_STATUS, request_token=9)
        result, _ = harness.transport(label, nor, req, pkg.PackageResponse)
        return result

    def plain_request(body, token, key=0, rev=0):
        raw = disk["/config-v2.bin"][8:]
        return pkg.PackageEnvelope(protocol_version=4 if key else 3, request_token=token,
                                   operation=pkg.UPDATE_PACKAGE if key else pkg.CREATE_PACKAGE,
                                   expected_store_generation=generation(disk), expected_store_incarnation=42,
                                   expected_config_generation=zlib.crc32(raw),
                                   expected_config_sha256=hashlib.sha256(raw).digest(), target_id=key,
                                   expected_revision=rev, package_body=pack(body))

    def legacy_body(name, wrapper, metadata=None):
        body = pkg.PackageBody(version=2 if metadata else 1, name=name, native_body=wrapper.native_payload)
        body.row.name = name
        body.row.layout_plate = cfg.LAYOUT_PLATE_FGC
        if metadata:
            body.authoring_metadata = metadata
        return body

    names = ("multi", "last", "nr", "sparse", "fixed")
    packet = ROOT/"docs/evidence/routed_stick_abi3/hardware"
    bodies = {key: (packet/(key+".package.pb")).read_bytes() for key in names}
    profiles = {key: cfg.UltimateProfile.FromString((ROOT/"tools/fixtures/ultimate_abi3"/(key+".pb")).read_bytes())
                for key in names}
    pair_context = cfg.GameModeConfig(mode_id=cfg.MODE_ULTIMATE)
    pair_context.socd_pairs.add(button_dir1=cfg.BTN_RF1, button_dir2=cfg.BTN_RF2, socd_type=cfg.SOCD_2IP_NO_REAC)
    legacy1 = program(cfg, pair_context, [])
    legacy2 = cfg.UltimateProfile.FromString((ROOT/"tools/fixtures/routed_stick/rf1-lt3.pb").read_bytes())
    # Rich metadata is opaque legacy user data and must be exported byte for byte.
    metadata = b"\x01\x01\x00\x00\x00\x05Saved"
    legacy = legacy_body("Legacy one", legacy1, metadata)
    legacy.row.socd_pairs.extend(pair_context.socd_pairs)
    nor, disk, _ = old.execute("legacy-rich", nor, plain_request(legacy, 10), cfg.PROFILE_STORE_OK)
    nor, disk, _ = old.execute("legacy-routed", nor, plain_request(legacy_body("Legacy two", legacy2), 11),
                               cfg.PROFILE_STORE_OK)
    nor, disk, _ = old.execute("replaced-edition", nor, plain_request(legacy_body("Target", legacy2), 12),
                               cfg.PROFILE_STORE_OK)
    old_nor = nor
    legacy_disk = dict(disk)

    def read_old(harness, tag):
        harness.read(tag+"-abi1", nor, disk, 1, 1, legacy1)
        harness.read(tag+"-abi2", nor, disk, 2, 1, legacy2)
        req = cfg.ProfileStoreRequest(protocol_version=2, request_token=901, operation=cfg.PROFILE_STORE_READ,
                                      profile_id=1, expected_profile_revision=1, expected_store_generation=generation(disk),
                                      expected_store_incarnation=42, expected_config_generation=zlib.crc32(disk["/config-v2.bin"][8:]),
                                      include_authoring_metadata=True)
        result, _ = harness.transport(tag+"-metadata", nor, req, cfg.ProfileStoreResponse)
        assert result.authoring_metadata == metadata and result.status == cfg.PROFILE_STORE_OK

    old.boot("before-upgrade", nor, False)
    new.boot("mixed-legacy", nor, False)
    read_old(new, "before")
    new.invoke("native-requires-migration", nor, 1, args.out/"unused")
    select_dir = new.work("refuse-legacy-selection")
    new.invoke("select-profile", nor, 1, select_dir, cfg.COMMS_BACKEND_XINPUT, 0)
    assert (select_dir/"after.nor").read_bytes() == nor.read_bytes()
    assert 1 not in [int(s.split()[0]) for s in (select_dir/"targets.txt").read_text().splitlines()]

    sample = pkg.PackageBody.FromString(bodies["multi"])
    for version, key, revision in ((3, 0, 0), (4, 3, 1)):
        prior = status(old, f"status-{version}", version)
        current = status(new, f"status-{version}", version)
        assert prior.capability_bits == 0x7ff and current.capability_bits & 0xfff == 0xfff
        config = disk["/config-v2.bin"][8:]
        def host_request(response, nonce=9, config_bytes=config):
            return guarded_request(pkg, cfg, bodies["multi"], response, nonce, config_bytes, 50,
                                   target_id=key, revision=revision)
        assert_rejected(lambda: host_request(prior))
        assert_rejected(lambda: host_request(current, 99))
        assert_rejected(lambda: host_request(current, config_bytes=config+b"x"))
        for field, value in (("capability_bits", 0), ("status", cfg.PROFILE_STORE_CONFLICT),
                             ("write_fenced", True), ("transaction_operation", pkg.UPDATE_PACKAGE),
                             ("storage_floor", pkg.UNSUPPORTED_FORMAT), ("transaction_token_high_water", 51)):
            bad = pkg.PackageResponse.FromString(pack(current))
            setattr(bad,field,value)
            assert_rejected(lambda: host_request(bad))
        assert pack(host_request(current)) == pack(plain_request(sample, 50, key, revision))
        op = "update" if key else "create"
        denied, _ = old.transport("refuse-abi3-"+op, nor, plain_request(sample, 50, key, revision),
                                  pkg.PackageResponse)
        assert denied.status == cfg.PROFILE_STORE_INVALID and not denied.profile_id
        # The dense body passes the ABI2 outer size check. Its old native parser
        # must independently refuse the actual 3/3 encoding before publication.
        dense = pkg.PackageBody.FromString(bodies["multi"])
        dense.native_body = (ROOT/"tools/fixtures/ultimate_abi3/maximum.gnp5").read_bytes()
        assert len(dense.native_body) == 3336
        old.execute("refuse-dense-"+op, nor, plain_request(dense, 50, key, revision), cfg.PROFILE_STORE_INVALID)
        for label in ("future", "mixed"):
            bad_body = pkg.PackageBody.FromString(bodies["multi"])
            if label == "mixed":
                bad_body.row.socd_pairs.extend(pair_context.socd_pairs)
            else:
                bad_body.native_body = sample.native_body[:4]+struct.pack("<HH", 4, 4)+sample.native_body[8:]
            denied, _ = new.transport(f"refuse-{label}-{op}", nor, plain_request(bad_body, 50, key, revision),
                                      pkg.PackageResponse)
            assert denied.status == cfg.PROFILE_STORE_INVALID and not denied.profile_id

    raw = cfg.ProfileStoreRequest(protocol_version=2, request_token=50, operation=cfg.PROFILE_STORE_CREATE,
                                  expected_store_generation=generation(disk), expected_store_incarnation=42,
                                  profile=profiles["multi"], name="Raw ABI3")
    result, _ = new.transport("raw-create-refused", nor, raw, cfg.ProfileStoreResponse)
    assert result.status == cfg.PROFILE_STORE_INVALID
    # Positive unmanaged control for proving an existing raw ID cannot be upgraded to ABI3.
    raw.profile.CopyFrom(program(cfg, cfg.GameModeConfig(mode_id=cfg.MODE_ULTIMATE), []))
    saved, raw_nor = new.transport("raw-positive-control", nor, raw, cfg.ProfileStoreResponse, readonly=False)
    assert saved.status == cfg.PROFILE_STORE_OK
    raw.profile.CopyFrom(profiles["multi"])
    raw.operation=cfg.PROFILE_STORE_UPDATE
    raw.profile_id=saved.profile_id
    raw.expected_profile_revision=saved.profile_revision
    raw.expected_store_generation=saved.store_generation
    raw.request_token=51
    result, _ = new.transport("raw-update-refused",raw_nor,raw,cfg.ProfileStoreResponse)
    assert result.status == cfg.PROFILE_STORE_INVALID

    upgrade = guarded_request(pkg,cfg,bodies["multi"],status(new,"upgrade-status",4),9,
                              disk["/config-v2.bin"][8:],60,target_id=3,revision=1)
    nor, disk, _ = new.execute("upgrade", nor, upgrade, cfg.PROFILE_STORE_OK)
    complete_disk = dict(disk)
    old.boot("downgrade-after-upgrade", nor, True)
    new.boot("upgrade-reboot", nor, False)
    new.read("upgrade-read", nor, disk, 3, 2, profiles["multi"])
    assert "/ultpkg-00000003-00000001.bin" not in disk
    for i, name in enumerate(names):
        request = guarded_request(pkg,cfg,bodies[name],status(new,name+"-status",3),9,
                                  disk["/config-v2.bin"][8:],70+i)
        nor, disk, created = new.execute("create-"+name,nor,request,cfg.PROFILE_STORE_OK)
        new.read("read-"+name,nor,disk,created.profile_id,1,profiles[name])
        snapshot = args.out/(name+".snapshot")
        new.invoke("native-snapshot",nor,created.profile_id,snapshot)
        assert snapshot.read_bytes().startswith(profiles[name].native_payload)
    # Exercise the rich record version with ABI3 through the same managed writer.
    # This is an independent new ID; metadata belongs to the package envelope.
    rich = pkg.PackageBody.FromString(bodies["last"])
    rich.version = 2
    rich.name = rich.row.name = "ABI3 Rich"
    rich.authoring_metadata = metadata
    request = guarded_request(pkg, cfg, pack(rich), status(new, "rich-status", 3), 9,
                              disk["/config-v2.bin"][8:], 80)
    nor, disk, created = new.execute("rich-abi3-create", nor, request, cfg.PROFILE_STORE_OK)
    rich.native_body = profiles["nr"].native_payload
    request = guarded_request(pkg, cfg, pack(rich), status(new, "rich-update-status", 4), 9,
                              disk["/config-v2.bin"][8:], 81, target_id=created.profile_id, revision=1)
    nor, disk, updated = new.execute("rich-abi3-update", nor, request, cfg.PROFILE_STORE_OK)
    new.read("read-rich-abi3", nor, disk, updated.profile_id, 2, profiles["nr"])
    rich_record = disk[f"/ultpkg-{updated.profile_id:08x}-00000002.bin"]
    assert struct.unpack_from("<H",rich_record,4)[0] == 3
    assert rich_record[128:] == pack(profiles["nr"]) + metadata
    read_old(new,"after")
    for path in ("/keep.bin","/ultpkg-00000001-00000001.bin","/ultpkg-00000002-00000001.bin"):
        assert legacy_disk[path] == disk[path]
    new.boot("all-reboot",nor,False)

    # A structurally intact future record with correct container CRCs must fence the
    # store even while several valid legacy/current records coexist.
    path="/ultpkg-00000003-00000002.bin"
    future=bytearray(disk[path])
    offset=future.index(profiles["multi"].native_payload,128)
    struct.pack_into("<HH",future,offset+4,4,4)
    struct.pack_into("<I",future,28,zlib.crc32(future[128:]))
    struct.pack_into("<I",future,112,0)
    struct.pack_into("<I",future,112,zlib.crc32(future[:128]))
    future_files=args.out/"future.namespace"
    future_nor=args.out/"future.nor"
    dump_namespace({**disk,path:bytes(future)},future_files)
    new.invoke("seed",future_files,future_nor)
    new.boot("future-recovery",future_nor,True)

    # Even a complete ABI3 request cannot reduce an unsupported root/version floor.
    floor_seed = args.out/"floor.namespace"
    floor_nor = args.out/"floor.nor"
    floor_disk = {**disk, "/ultimate-v2-0.bin": b"PDS2\x04\x00"}
    dump_namespace(floor_disk,floor_seed)
    new.invoke("seed",floor_seed,floor_nor)
    _, observed, refusal = new.execute("future-root-refuses-abi3",floor_nor,
                                       plain_request(sample,90),cfg.PROFILE_STORE_UNSUPPORTED)
    assert observed == floor_disk and refusal.storage_floor == pkg.UNSUPPORTED_FORMAT and refusal.write_fenced

    phases={}
    for event in json.loads((new.out/"upgrade/trace.json").read_text()):
        phases.setdefault((event["call_phase"],event["intent_phase"]),[]).append(event["index"])
    cuts=sorted({endpoint for points in phases.values() for endpoint in (points[0],points[-1])})
    counts={"prior":0,"unfinished":0,"current":0}
    for cut in cuts:
        image,cut_disk,_=new.execute("cut-"+str(cut),old_nor,upgrade,cut=cut)
        info=json.loads((image.parent/"summary.json").read_text())
        assert info["fault_hit"] and info["unchanged"]
        for path in ("/keep.bin","/ultpkg-00000001-00000001.bin","/ultpkg-00000002-00000001.bin"):
            assert cut_disk[path] == legacy_disk[path]
        phase="prior" if cut_disk == legacy_disk else "current" if cut_disk == complete_disk else "unfinished"
        counts[phase]+=1
        old.boot("cut-"+str(cut),image,phase!="prior")
        new.boot("reboot-cut-"+str(cut),image,phase=="unfinished")
    result=dict(old_commit=OLD_COMMIT,
                candidate_checkout=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
                test_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                abi2_harness_sha256=hashlib.sha256(args.old_binary.read_bytes()).hexdigest(),
                abi3_harness_sha256=hashlib.sha256(args.binary.read_bytes()).hexdigest(),
                abi2_harness_source_digest=old_build,
                abi3_harness_source_digest=new_build,capabilities=dict(abi2=prior.capability_bits,abi3=current.capability_bits),
                installed_dummy_names=list(names),rich_abi3_create_update_read=True,
                unknown_root_floor_refused=True,update_phase_cuts=cuts,cut_outcomes=counts,
                abi1_rich_metadata_sha256=hashlib.sha256(metadata).hexdigest(),
                status="PASS",hardware_operations=0)
    (args.out/"result.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
