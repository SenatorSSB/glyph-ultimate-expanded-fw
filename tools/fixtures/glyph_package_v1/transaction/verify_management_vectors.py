#!/usr/bin/env python3
"""Check the proposed Senscope integration vectors using only the standard library."""
import hashlib
import json
import struct
import zlib
from pathlib import Path


def decode_cobs(frame):
    assert frame[-1] == 0 and 0 not in frame[:-1]
    result = bytearray()
    position = 0
    while position < len(frame) - 1:
        code = frame[position]
        end = position + code
        assert end < len(frame)
        result.extend(frame[position + 1:end])
        position = end
        if code < 255 and position < len(frame) - 1:
            result.append(0)
    return bytes(result)


def varint(raw, position):
    value = 0
    for shift in range(0, 70, 7):
        byte = raw[position]
        position += 1
        value |= (byte & 127) << shift
        if byte < 128:
            assert shift == 0 or byte
            assert value < 2**64
            return value, position
    raise AssertionError("overlong varint")


def fields(raw):
    position = 0
    previous = 0
    while position < len(raw):
        start = position
        key, position = varint(raw, position)
        tag, kind = divmod(key, 8)
        assert tag >= previous and tag > 0
        previous = tag
        value, position = varint(raw, position)
        if kind == 2:
            end = position + value
            assert end <= len(raw)
            value = raw[position:end]
            position = end
        else:
            assert kind == 0
        yield tag, value, raw[start:position]


def raw(packet, expected_command):
    payload = bytes.fromhex(packet["protobuf_hex"])
    assert packet["command"] == expected_command
    assert decode_cobs(bytes.fromhex(packet["cobs_hex"])) == bytes([expected_command]) + payload
    return payload


def message(packet, command=9):
    return {tag: value for tag, value, _ in fields(raw(packet, command))}


def digest(payload):
    without_token = b"".join(wire for tag, _, wire in fields(payload) if tag != 2)
    return hashlib.sha256(b"Glyph.Package.Management.v1\0" + without_token).digest()


def verify_snapshot(snapshot):
    assert raw(snapshot["get_config"]["request"], 3) == b""
    config = raw(snapshot["get_config"]["response"], 4)
    assert hashlib.sha256(config).hexdigest() == snapshot["config_sha256"]
    assert zlib.crc32(config) == snapshot["config_crc32"]
    rows = []
    saved_defaults = {}
    for tag, body, _ in fields(config):
        if tag == 1:
            rows.append(dict((key, value) for key, value, _ in fields(body)))
        elif tag == 2:
            backend = dict((key, value) for key, value, _ in fields(body))
            saved_defaults[backend[1]] = backend[2]
    for backend, row1 in saved_defaults.items():
        expected = snapshot["defaults"][str(backend)]
        assert row1 == expected["row1"] and rows[row1 - 1].get(204) == expected["stored_id"]
    managed = {row[204] for row in rows if row.get(206) == 1}

    request = message(snapshot["list"]["request"])
    assert request[1] == 2 and request[3] == 2
    response = raw(snapshot["list"]["response"], 9)
    entries = [dict((key, value) for key, value, _ in fields(value))
               for tag, value, _ in fields(response) if tag == 8]
    ordered = sorted((entry for entry in entries if entry[1] in managed),
                     key=lambda entry: (entry.get(4, 0), entry[1]))
    assert [{"id": entry[1], "revision": entry[2]} for entry in ordered] == snapshot["managed_order"]
    assert len({entry[1] for entry in ordered}) == len(ordered) == len(managed)
    status = message(snapshot["status"]["response"])
    assert message(snapshot["status"]["request"])[3] == 1
    assert (status[4], status[10], status[38]) == (
        snapshot["store_generation"], snapshot["config_crc32"], snapshot["store_incarnation"])
    return config, entries


def verify_operation(name, operation, snapshots):
    request = message(operation["request"])
    request_digest = digest(raw(operation["request"], 9))
    assert request_digest.hex() == operation["semantic_digest_sha256"]
    baseline = snapshots[operation["baseline_snapshot"]]
    result = snapshots[operation["result_snapshot"]]
    assert request[1] == 4 and request[2] > 1000
    assert (request[4], request[13], request[21], request[26].hex()) == (
        baseline["store_generation"], baseline["config_crc32"],
        baseline["store_incarnation"], baseline["config_sha256"])
    query = message(operation["reconnect_query"])
    assert query == {1: 4, 2: request[2], 3: 16, 21: request[21], 25: request_digest}

    confirmed = message(operation["receipt"])
    assert confirmed == message(operation["reconnect_query_response"])
    assert confirmed == message(operation["matching_replay_response"])
    assert confirmed[3] == 1 and confirmed[219] == 3 and not confirmed.get(220)
    assert (confirmed[2], confirmed[24], confirmed[234], confirmed[249], confirmed[235].hex()) == (
        request[2], request[3], request_digest, result["store_generation"], result["config_sha256"])
    assert 236 not in confirmed and 240 not in confirmed
    if name == "default":
        assert request[3] == 21 and request[31] == 2 and 32 not in request
        assert (confirmed[5], confirmed[6], confirmed[232]) == (request[27], request[28], 2)
        assert result["defaults"]["2"]["stored_id"] == request[27]
        later = message(operation["historical_query_after_order_response"])
        assert later[4] > later[249] == confirmed[249] and later[235] == confirmed[235]
    else:
        assert request[3] == 22 and 31 not in request and 27 not in request and 28 not in request
        order = [{"id": id_, "revision": revision} for id_, revision in struct.iter_unpack("<II", request[32])]
        assert order == result["managed_order"]
        assert not {5, 6, 232} & confirmed.keys()
    wrong_digest = message(operation["conflicting_query_digest"])
    assert wrong_digest[25] != request_digest and message(operation["conflicting_query_response"])[3] == 6

    assert [cut["snapshot"] for cut in operation["cuts"]] == (
        [operation["baseline_snapshot"]] * 3 + [operation["result_snapshot"]] * 2)
    for cut, (status, logical, fenced) in zip(operation["cuts"], (
            (4, 0, False), (11, 1, True), (9, 2, True), (9, 3, True), (1, 3, False)), strict=True):
        reply = message(cut["query_response"])
        snapshot = snapshots[cut["snapshot"]]
        assert (reply[3], reply.get(219, 0), bool(reply.get(220))) == (status, logical, fenced)
        assert (reply[4], reply[10]) == (snapshot["store_generation"], snapshot["config_crc32"])
        if logical:
            assert (reply[249], reply[235].hex(), reply[234]) == (
                snapshot["store_generation"], snapshot["config_sha256"], request_digest)


def main():
    path = (Path(__file__).resolve().parents[4] / "docs/runtime_config/guarded_apply/fixtures.json")
    fixture = json.loads(path.read_text())
    snapshots = fixture["snapshots"]
    before, saved, ordered = (verify_snapshot(snapshots[key]) for key in ("before", "after_default", "after_order"))

    # Compare complete Config field encodings, excluding the operation's permitted fields.
    preserve = lambda raw_config, exclude: [wire for tag, _, wire in fields(raw_config) if tag not in exclude]
    assert preserve(before[0], {2, 212}) == preserve(saved[0], {2, 212})
    assert preserve(saved[0], {212}) == preserve(ordered[0], {212})
    before_defaults, saved_defaults = (snapshots[key]["defaults"] for key in ("before", "after_default"))
    assert [key for key in before_defaults if before_defaults[key] != saved_defaults[key]] == ["2"]
    assert before[1] == saved[1]
    assert [{key: value for key, value in entry.items() if key != 4} for entry in saved[1]] == [
        {key: value for key, value in entry.items() if key != 4} for entry in ordered[1]]
    assert saved[1][-1] == ordered[1][-1]

    for gate, expected in zip(fixture["capability_cases"],
                              [(False, False), (True, False), (False, True), (True, True)], strict=True):
        bits = message(gate["response"])[238]
        assert (bool(bits & 4096), bool(bits & 8192)) == expected == (gate["enable_default"], gate["enable_order"])
    for name, operation in fixture["operations"].items():
        verify_operation(name, operation, snapshots)

    conflicts = {"stale-store-incarnation", "stale-store-generation", "stale-config-crc",
                 "matching-config-crc-with-different-sha", "stale-default-revision", "missing-default-id",
                 "order-uses-pre-default-snapshot", "stale-order-revision"}
    for refusal in fixture["refusals"]:
        request = message(refusal["request"])
        reply = message(refusal["response"])
        snapshot = snapshots[refusal["unchanged_snapshot"]]
        assert reply[2] == request[2]
        assert reply[3] == (6 if refusal["name"] in conflicts else 2)
        assert (reply[4], reply[10]) == (snapshot["store_generation"], snapshot["config_crc32"])
        assert 234 not in reply and 249 not in reply
        assert refusal["expected_programs"] == refusal["expected_erases"] == 0
    print(f"PASS: 3 synthetic readbacks, 4 capability cases, 2 mutations, 10 cut expectations, "
          f"{len(fixture['refusals'])} refusals")


if __name__ == "__main__":
    main()
