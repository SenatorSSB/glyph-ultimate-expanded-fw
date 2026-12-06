"""Probe guarded saves via command 9 and reboot raw NOR at publication cuts."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import zlib

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tools"))
from glyph_ci_current_package_tests import current_messages, dump_namespace, load_namespace, program


def packed(message):
    return message.SerializeToString(deterministic=True)


def config_file(raw):
    return struct.pack("<II", len(raw), zlib.crc32(raw)) + raw


def decode_frames(wire):
    frames = []
    assert not wire or wire.endswith(b"\0")
    for frame in wire.split(b"\0")[:-1]:
        raw = bytearray()
        at = 0
        while at < len(frame):
            code = frame[at]
            end = at + code
            assert code and end <= len(frame)
            raw += frame[at+1:end]
            at = end
            if code < 255 and at < len(frame):
                raw.append(0)
        assert raw
        frames.append((raw[0], bytes(raw[1:])))
    return frames


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--all-cuts", action="store_true", help="include read and observation boundaries")
    parser.add_argument("--jobs", type=int, default=4)
    options = parser.parse_args()
    out = options.out.resolve()
    out.mkdir(parents=True)
    pb, cfg = current_messages(out)
    incarnation = 42

    def invoke(*args):
        env = {**os.environ, "ASAN_OPTIONS": "detect_leaks=0", "UBSAN_OPTIONS": "halt_on_error=1"}
        result = subprocess.run([str(options.binary.resolve()), *map(str, args)], text=True,
                                capture_output=True, timeout=90, env=env)
        assert result.returncode == 0, (args, result.stderr, result.stdout)

    def decode_response(path):
        return pb.PackageResponse.FromString(path.read_bytes())

    def operate(original, request, folder, cut=-1):
        folder.mkdir(exist_ok=True)
        request_file = folder / "request.pb"
        request_file.write_bytes(packed(request))
        invoke("execute", original, request_file, folder, cut)
        return decode_response(folder / "response.pb"), load_namespace(folder / "namespace.bin")

    def exchange(original, commands, folder, active=None):
        folder.mkdir(exist_ok=True)
        commands = [bytes([command]) + (payload if isinstance(payload, bytes) else packed(payload))
                    for command, payload in commands]
        request = folder / "transport-requests.bin"
        request.write_bytes(struct.pack("<I", len(commands)) +
                            b"".join(struct.pack("<I", len(cmd)) + cmd for cmd in commands))
        args = [] if active is None else [active]
        invoke("management-transport", original, request, folder, *args)
        frames = decode_frames((folder / "responses.cobs").read_bytes())
        assert len(frames) == len(commands), (commands, frames)
        return frames, json.loads((folder / "transport.json").read_text())

    def mutation(files, op, token, **fields):
        raw = files["/config-v2.bin"][8:]
        generation = max(struct.unpack_from("<I", files[f"/ultimate-v2-{i}.bin"], 8)[0] for i in (0, 1))
        return pb.PackageEnvelope(protocol_version=3 if op == pb.CREATE_PACKAGE else 4,
                                  request_token=token, operation=op, expected_store_incarnation=incarnation,
                                  expected_store_generation=generation,
                                  expected_config_generation=zlib.crc32(raw),
                                  expected_config_sha256=hashlib.sha256(raw).digest(), **fields)

    def digest(request):
        unsigned = pb.PackageEnvelope.FromString(packed(request))
        unsigned.ClearField("request_token")
        return hashlib.sha256(b"Glyph.Package.Management.v1\0" + packed(unsigned)).digest()

    def query(request, request_digest=None):
        return pb.PackageEnvelope(protocol_version=4, request_token=request.request_token,
                                  operation=pb.QUERY_PACKAGE, expected_store_incarnation=incarnation,
                                  expected_digest=digest(request) if request_digest is None else request_digest)

    status = pb.PackageEnvelope(protocol_version=4, request_token=1, operation=pb.PACKAGE_STATUS)
    list_request = cfg.ProfileStoreRequest(protocol_version=2, request_token=2,
                                         operation=cfg.PROFILE_STORE_LIST, page_size=8)

    def readback(nor, request, folder, extra_queries=()):
        all_queries = [query(request), *extra_queries]
        chain = [(9, probe) for probe in all_queries] + [(9, status), (3, b""), (9, list_request), (9, status)]
        frames, report = exchange(nor, chain, folder)
        assert [code for code, _ in frames] == [9] * len(all_queries) + [9, 4, 9, 9], frames
        assert report["unchanged"] and report["programs"] == report["erases"] == 0, report
        assert (folder / "after.nor").read_bytes() == nor.read_bytes()
        first, last = (pb.PackageResponse.FromString(frames[index][1]) for index in (-4, -1))
        assert first == last and first.store_incarnation == incarnation, (first, last)
        raw = frames[-3][1]
        assert zlib.crc32(raw) == first.config_generation, (raw.hex(), first)
        listing = cfg.ProfileStoreResponse.FromString(frames[-2][1])
        assert listing.status == cfg.PROFILE_STORE_OK and not listing.next_page_cursor, listing
        entries = [(e.profile_id, e.revision, e.display_rank, e.name, e.payload_version) for e in listing.entries]
        return (raw, entries), [pb.PackageResponse.FromString(raw) for _, raw in frames[:-4]], first

    root_prefix = struct.pack("<4sHHII", b"PDS2", 2, 0, 1, incarnation).ljust(3904, b"\0")
    root = root_prefix + struct.pack("<I", zlib.crc32(root_prefix))
    control_header = struct.pack("<4sII", b"PSC2", 2, len(root))
    control = control_header + struct.pack("<I", zlib.crc32(root) ^ zlib.crc32(control_header)) + root
    config = cfg.Config(ultimate_profile_root_format=2, ultimate_profile_store_format=1,
                        ultimate_profile_store_incarnation=incarnation, default_backend_config=1,
                        default_usb_backend_config=2, profile_reference_digest=bytes(32),
                        ultimate_profile_migration_receipt=bytes(32), rgb_brightness=37)
    config.game_mode_configs.add(name="Stock", mode_id=cfg.MODE_MELEE).menu_button_icon.extend([0] * 7)
    for connection in (cfg.COMMS_BACKEND_GAMECUBE, cfg.COMMS_BACKEND_XINPUT, cfg.COMMS_BACKEND_NINTENDO_SWITCH):
        config.communication_backend_configs.add(backend_id=connection, default_mode_config=1)
    files = {"/config-v2.bin": config_file(packed(config)), "/ultimate-v2-0.bin": root,
             "/ultimate-v2-1.bin": root, "/ultimate-v2.ctrl": control, "/preserved.bin": b"sentinel"}
    dump_namespace(files, out / "seed.fs")
    nor = out / "seed.nor"
    invoke("seed", out / "seed.fs", nor)
    for id_, (name, connections) in enumerate((
        ("Lark", [cfg.COMMS_BACKEND_GAMECUBE, cfg.COMMS_BACKEND_XINPUT]),
        ("Wren", [cfg.COMMS_BACKEND_XINPUT, cfg.COMMS_BACKEND_NINTENDO_SWITCH]),
        ("Swift", [cfg.COMMS_BACKEND_GAMECUBE, cfg.COMMS_BACKEND_XINPUT, cfg.COMMS_BACKEND_NINTENDO_SWITCH]),
    ), 1):
        body = pb.PackageBody(version=1, name=name, display_rank=id_*10)
        body.row.name = name
        body.row.layout_plate = cfg.LAYOUT_PLATE_FGC
        body.row.applicable_backends.extend(connections)
        body.rgb.default_color = 0x112230 + id_
        mode = cfg.GameModeConfig(mode_id=cfg.MODE_ULTIMATE)
        body.native_body = program(cfg, mode, []).native_payload
        folder = out / f"create-{id_}"
        response, files = operate(nor, mutation(files, pb.CREATE_PACKAGE, id_*100, package_body=packed(body)), folder)
        assert response.status == cfg.PROFILE_STORE_OK and response.profile_id == id_, response
        nor = folder / "unwound.nor"

    before = nor
    set_default = mutation(files, pb.SET_PACKAGE_DEFAULT, 400, target_id=2, expected_revision=1,
                           connection_backend=cfg.COMMS_BACKEND_XINPUT)
    starting, _, capabilities = readback(before, set_default, out / "starting-readback")
    assert capabilities.capability_bits & 0x3000 == 0x3000
    default_result, default_files = operate(before, set_default, out / "default")
    assert default_result.status == cfg.PROFILE_STORE_OK and default_result.logical == pb.COMMITTED, default_result
    after_default = out / "default" / "unwound.nor"

    def pairs(ids, revisions=None):
        return b"".join(struct.pack("<II", id_, rev) for id_, rev in zip(ids, revisions or [1]*len(ids), strict=True))

    order = mutation(default_files, pb.SAVE_PACKAGE_ORDER, 401, ordered_profiles=pairs([3, 1, 2]))
    order_result, order_files = operate(after_default, order, out / "order")
    assert order_result.status == cfg.PROFILE_STORE_OK and order_result.logical == pb.COMMITTED, order_result
    after_order = out / "order" / "unwound.nor"

    middle, receipts, _ = readback(after_default, set_default, out / "default-readback")
    assert receipts[0] == default_result
    final, receipts, _ = readback(after_order, order, out / "order-readback", [query(set_default)])
    assert receipts[0] == order_result
    assert receipts[1].result_store_generation == default_result.store_generation
    assert receipts[1].config_sha == default_result.config_sha != order_result.config_sha
    assert receipts[1].store_generation == order_result.store_generation

    expected = cfg.Config.FromString(starting[0])
    expected.managed_sequence += 1
    expected.communication_backend_configs[1].default_mode_config = 3
    assert middle == (packed(expected), starting[1])
    expected.managed_sequence += 1
    new_ranks = {3: 0, 1: 1, 2: 2}
    assert final == (packed(expected), [(id_, rev, new_ranks[id_], name, ver)
                                       for id_, rev, _, name, ver in starting[1]])
    for path in files:
        if path.startswith("/ultpkg-") or path == "/preserved.bin":
            assert files[path] == default_files[path] == order_files[path]
    for request, reply in ((set_default, default_result), (order, order_result)):
        assert reply.semantic_digest == digest(request)
        assert reply.config_sha == hashlib.sha256(middle[0] if request == set_default else final[0]).digest()
        assert reply.result_store_generation == reply.store_generation
        assert not reply.HasField("record_sha") and not reply.record_publication_generation
    assert default_result.profile_id == 2 and default_result.profile_revision == 1 and default_result.row_index == 2
    assert not order_result.profile_id and not order_result.HasField("row_index")

    # The transport path must keep a validated, running native program in place.
    replies, transport = exchange(before, [(9, set_default), (9, order), (3, b""), (9, list_request)],
                                  out / "active-apply", active=2)
    assert transport["active_id"] == 2 and transport["active_unchanged"]
    assert [pb.PackageResponse.FromString(raw) for _, raw in replies[:2]] == [default_result, order_result]
    assert replies[2] == (4, final[0])

    for request, image, committed in ((set_default, after_default, default_result), (order, after_order, order_result)):
        changed = pb.PackageEnvelope.FromString(packed(request))
        if changed.operation == pb.SET_PACKAGE_DEFAULT:
            changed.connection_backend = cfg.COMMS_BACKEND_NINTENDO_SWITCH
        else:
            changed.ordered_profiles = pairs([2, 1, 3])
        requests = [(9, request), (9, changed), (9, query(request, bytes(32)))]
        replies, report = exchange(image, requests, out / f"retry-{request.operation}")
        responses = [pb.PackageResponse.FromString(raw) for _, raw in replies]
        assert responses[0] == committed
        assert [response.status for response in responses[1:]] == [cfg.PROFILE_STORE_CONFLICT] * 2
        assert report["unchanged"] and report["programs"] == report["erases"] == 0

    refusals = [
        (before, set_default, cfg.PROFILE_STORE_CONFLICT, {"expected_store_incarnation": 41}),
        (before, set_default, cfg.PROFILE_STORE_CONFLICT, {"expected_store_generation": 1}),
        (before, set_default, cfg.PROFILE_STORE_CONFLICT, {"expected_config_generation": 1}),
        (before, set_default, cfg.PROFILE_STORE_CONFLICT, {"expected_config_sha256": bytes(32)}),
        (before, set_default, cfg.PROFILE_STORE_CONFLICT, {"expected_revision": 9}),
        (before, set_default, cfg.PROFILE_STORE_CONFLICT, {"target_id": 99}),
        (before, set_default, cfg.PROFILE_STORE_INVALID, {"connection_backend": cfg.COMMS_BACKEND_GAMECUBE}),
        (before, set_default, cfg.PROFILE_STORE_INVALID, {"connection_backend": cfg.COMMS_BACKEND_DINPUT}),
        (after_default, order, cfg.PROFILE_STORE_INVALID, {"ordered_profiles": pairs([3, 1])}),
        (after_default, order, cfg.PROFILE_STORE_INVALID, {"ordered_profiles": b""}),
        (after_default, order, cfg.PROFILE_STORE_INVALID, {"ordered_profiles": pairs([3, 1, 1])}),
        (after_default, order, cfg.PROFILE_STORE_INVALID, {"ordered_profiles": pairs([3, 1, 99])}),
        (after_default, order, cfg.PROFILE_STORE_INVALID, {"ordered_profiles": pairs([3, 1, 0])}),
        (after_default, order, cfg.PROFILE_STORE_INVALID, {"ordered_profiles": pairs([3, 1, 2])[:-1]}),
        (after_default, order, cfg.PROFILE_STORE_INVALID, {"connection_backend": 2}),
        (after_default, order, cfg.PROFILE_STORE_CONFLICT, {"ordered_profiles": pairs([3, 1, 2], [1, 2, 1])}),
        (after_default, order, cfg.PROFILE_STORE_CONFLICT,
         {"expected_store_generation": set_default.expected_store_generation,
          "expected_config_generation": set_default.expected_config_generation,
          "expected_config_sha256": set_default.expected_config_sha256}),
    ]
    for index, (image, request, expected_status, fields) in enumerate(refusals):
        request = pb.PackageEnvelope.FromString(packed(request))
        request.request_token = 500 + index
        for field, value in fields.items():
            setattr(request, field, value)
        replies, report = exchange(image, [(9, request)], out / f"refusal-{index}")
        response = pb.PackageResponse.FromString(replies[0][1])
        assert response.status == expected_status and not response.HasField("semantic_digest"), (index, response)
        assert report["unchanged"] and report["programs"] == report["erases"] == 0
    print(f"PASS two saves, real command-9 transport, active profile, replay and {len(refusals)} refusals", flush=True)

    # Legacy managed operations continue to use their existing wire after either save.
    reorder = mutation(order_files, pb.REORDER_PACKAGE, 601, target_id=1,
                       expected_revision=1, replacement_rank=9)
    single, legacy_files = operate(after_order, reorder, out / "legacy-reorder")
    assert single.status == cfg.PROFILE_STORE_OK and single.profile_revision == 2, single
    legacy_nor = out / "legacy-reorder" / "unwound.nor"
    verified, [historical], _ = readback(legacy_nor, order, out / "after-legacy-reorder")
    assert historical.status == cfg.PROFILE_STORE_OK and historical.result_store_generation == order_result.store_generation
    assert historical.config_sha == order_result.config_sha
    assert next(item[2] for item in verified[1] if item[0] == 1) == 9
    body.name = body.row.name = "Next"
    next_create = mutation(legacy_files, pb.CREATE_PACKAGE, 602, package_body=packed(body))
    created, _ = operate(legacy_nor, next_create, out / "continued-create")
    assert created.status == cfg.PROFILE_STORE_OK and created.profile_id == 4, created

    raw_config = cfg.Config.FromString(final[0])
    raw_config.rgb_brightness ^= 1
    ordinary = {**order_files, "/config-v2.bin": config_file(packed(raw_config)),
                "/config-v2.prev": order_files["/config-v2.bin"]}
    dump_namespace(ordinary, out / "ordinary-next.fs")
    ordinary_nor = out / "ordinary-next.nor"
    invoke("seed", out / "ordinary-next.fs", ordinary_nor)
    verified, [historical], meta = readback(ordinary_nor, order, out / "ordinary-next")
    assert verified == (packed(raw_config), final[1]) and not meta.write_fenced
    assert historical.config_sha == order_result.config_sha and historical.status == cfg.PROFILE_STORE_OK
    # An ordinary store generation can overwrite the management operation's
    # then-inactive root. Its historical receipt must still verify.
    raw = out / "raw-create"
    raw.mkdir()
    invoke("management-raw-create", after_order, out / "create-1" / "request.pb", raw)
    unrestricted_nor = raw / "after.nor"
    verified, [historical], meta = readback(unrestricted_nor, order, out / "after-raw-create")
    assert verified[0] == final[0] and verified[1][:-1] == final[1] and verified[1][-1][:3] == (4, 1, 17)
    assert historical.status == cfg.PROFILE_STORE_OK and historical.config_sha == order_result.config_sha
    assert meta.store_generation == order_result.store_generation + 1 and not meta.write_fenced

    raw_disk = load_namespace(raw / "namespace.bin")
    raw_config = cfg.Config.FromString(raw_disk["/config-v2.bin"][8:])
    binding = cfg.GameModeConfig(name="Raw", mode_id=cfg.MODE_ULTIMATE, ultimate_profile_id=4,
                                 ultimate_profile_engine=1, applicable_backends=[cfg.COMMS_BACKEND_XINPUT])
    raw_config.game_mode_configs.add().CopyFrom(binding)
    raw_disk["/config-v2.prev"] = raw_disk["/config-v2.bin"]
    raw_disk["/config-v2.bin"] = config_file(packed(raw_config))
    dump_namespace(raw_disk, raw / "bound.fs")
    bound = raw / "bound.nor"
    invoke("seed", raw / "bound.fs", bound)

    legacy_default = mutation(raw_disk, pb.SET_PACKAGE_DEFAULT, 625, target_id=4, expected_revision=1,
                              connection_backend=cfg.COMMS_BACKEND_XINPUT)
    result, _ = operate(bound, legacy_default, out / "unmanaged-default")
    assert result.status == cfg.PROFILE_STORE_OK and result.profile_id == 4, result
    verified, [receipt_], _ = readback(out / "unmanaged-default" / "unwound.nor", legacy_default,
                                       out / "unmanaged-default-readback")
    assert receipt_ == result
    assert cfg.Config.FromString(verified[0]).communication_backend_configs[1].default_mode_config == 5

    unmanaged_order = mutation(raw_disk, pb.SAVE_PACKAGE_ORDER, 626, ordered_profiles=pairs([3, 1, 4]))
    denied, report = exchange(bound, [(9, unmanaged_order)], out / "unmanaged-order")
    assert pb.PackageResponse.FromString(denied[0][1]).status == cfg.PROFILE_STORE_INVALID
    assert report["unchanged"] and report["programs"] == report["erases"] == 0

    ambiguous = {**raw_disk}
    raw_config.game_mode_configs.add().CopyFrom(binding)
    ambiguous["/config-v2.bin"] = config_file(packed(raw_config))
    dump_namespace(ambiguous, raw / "ambiguous.fs")
    ambiguous_nor = raw / "ambiguous.nor"
    invoke("seed", raw / "ambiguous.fs", ambiguous_nor)
    denied, report = exchange(ambiguous_nor, [(9, mutation(ambiguous, pb.SET_PACKAGE_DEFAULT, 627,
                              target_id=4, expected_revision=1, connection_backend=cfg.COMMS_BACKEND_XINPUT))],
                              out / "ambiguous-default")
    assert pb.PackageResponse.FromString(denied[0][1]).status == cfg.PROFILE_STORE_INVALID
    assert report["unchanged"] and report["programs"] == report["erases"] == 0
    print("PASS single-rank and CREATE continuity, raw default binding, and rejection of ambiguous or unmanaged order IDs", flush=True)

    def verify_cut(image, request, prior, installed, folder, event):
        with tempfile.TemporaryDirectory(dir=folder) as temp:
            temp = Path(temp)
            _, cut_files = operate(image, request, temp, event["index"])
            run = json.loads((temp / "summary.json").read_text())
            assert run["fault_hit"] and run["unchanged"], (event, run)
            assert decode_response(temp / "sameboot-query.pb").write_fenced, event
            raw_cut = temp / "cut.nor"
            assert raw_cut.read_bytes() == (temp / "unwound.nor").read_bytes(), event
            seen, [result], observation = readback(raw_cut, request, temp / "reboot")
            assert seen in (prior, installed), (event, result, seen)
            committed = seen == installed
            assert (result.logical == pb.COMMITTED) == committed, (event, result)
            assert result.store_generation == observation.store_generation
            if result.HasField("config_sha"):
                assert result.config_sha == hashlib.sha256(seen[0]).digest(), (event, result)
                assert result.result_store_generation == observation.store_generation, (event, result)
            for path, data in files.items():
                if path.startswith("/ultpkg-") or path == "/preserved.bin":
                    assert cut_files[path] == data
            return ("new" if committed else "previous", result.status, result.write_fenced)

    summary = {}
    for name, image, request, prior, installed in (
        ("default", before, set_default, starting, middle), ("order", after_default, order, middle, final),
    ):
        folder = out / name
        trace = json.loads((folder / "trace.json").read_text())
        cuts = [event for event in trace if options.all_cuts or event["operation"] in (2, 4, 6, 9, 10)
                or (event["operation"] == 7 and event["path"].endswith(".stage"))]
        assert len(cuts) >= 30 and sum(e["operation"] == 10 for e in cuts) == 18, (name, len(cuts))
        counts = Counter()
        with ThreadPoolExecutor(max_workers=options.jobs) as pool:
            jobs = [pool.submit(verify_cut, image, request, prior, installed, folder, event) for event in cuts]
            for event, job in zip(cuts, jobs, strict=True):
                try:
                    counts[job.result()] += 1
                except AssertionError as error:
                    raise AssertionError((name, event, error)) from error
        assert {k[0] for k in counts} == {"previous", "new"}
        summary[name] = {"cuts": len(cuts), "all_checked_boundaries": options.all_cuts,
                         "trace_events": len(trace), "outcomes": {str(key): value for key, value in counts.items()}}
        (out / "reboot-results.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(f"PASS {name}: {len(cuts)} interrupted saves, exact previous or new readback", flush=True)


if __name__ == "__main__":
    main()
