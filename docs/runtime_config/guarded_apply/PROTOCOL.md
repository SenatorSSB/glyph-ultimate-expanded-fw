# Glyph guarded Apply protocol

Guarded Apply is integrated on `configurator` and the [guarded-save scope passed on Mk6](../../evidence/guarded_apply/README.md). The starting Senscope ABI3 acceptance pin was `16015011f9c84a82c8c5346a08380c4117331508`. At that pin, `REORDER_PACKAGE` accepts one target ID, revision and replacement rank. Legacy `SET_MODE_REFERENCE` refuses both a managed Config row and a managed target ID. [Verified baseline ref](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/commit/16015011f9c84a82c8c5346a08380c4117331508) · [Package schema](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/16015011f9c84a82c8c5346a08380c4117331508/schema/haybox/package.proto) · [Legacy refusal](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/16015011f9c84a82c8c5346a08380c4117331508/HAL/pico/src/comms/ConfiguratorBackend.cpp#L822)

## Wire contract

Use the existing COBS-delimited command 9 and canonical `PackageEnvelope` protocol version 4. Gate the operations independently using `PACKAGE_STATUS.capability_bits`. Bits alone advertise parser and implementation support. Apply requires a healthy supported-format managed store and a clear write fence. A managed store can contain zero managed profiles after deletion.

| Capability bit | Operation | Operation-specific fields |
| --- | --- | --- |
| 12, `0x1000` | `SET_PACKAGE_DEFAULT` = 21 | `target_id` (27), `expected_revision` (28), `connection_backend` (31, uint32 with `CommunicationBackendId` values) |
| 13, `0x2000` | `SAVE_PACKAGE_ORDER` = 22 | `ordered_profiles` (32, bytes). Concatenate little-endian uint32 stable ID and uint32 revision pairs in intended display order. Up to 30 pairs. Omit field 32 for an empty list. |

Each mutation requires a nonzero uint64 `request_token` (2) above the shared token high-water mark, nonzero uint32 store incarnation (21) and generation (4), and the persisted Config identity as its CRC-32 (13) and exact 32-byte SHA-256 (26). Protobuf omits CRC zero. Hash the raw protobuf returned by `GET_CONFIG`, excluding framing. Reject all unrelated fields, duplicate tags and noncanonical encodings. Cap management requests at 320 raw bytes and 324 framed bytes. Retain the existing protocol 4 response caps of 262 raw and 266 framed bytes.

### Set a saved default

Resolve the selected stable ID and expected revision against the current store. Require one eligible, already-bound persisted Config row for that ID and one configured backend row for the requested backend ID. For a managed profile, verify its dedicated row and owned native record. Reject absent, unconfigured, reserved or ambiguous backends and incompatible profiles. An unmanaged stored ID without a unique eligible existing binding is refused. Reuse the firmware’s backend eligibility and source-validation rules.

Update the requested backend row’s one-based `default_mode_config`. Preserve the other per-backend destinations, device-global wired and USB backend selectors, all profile contents, and the running profile. A successful response leaves live selection alone. Normal activation on a later boot uses the saved destination. [Current Config schema](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/16015011f9c84a82c8c5346a08380c4117331508/schema/haybox/config.proto)

### Save the complete order

Require exactly one pair for every managed entry in the guarded snapshot, including entries for other backends and the currently running entry when it is managed. Reject missing, duplicate, zero or unknown IDs, unmanaged IDs, zero or stale revisions, and invalid lengths before creating a durable reservation. Assign dense ranks from 0 in request order. Keep directory membership, native records, profile IDs and revisions, unmanaged entry ranks, Config row bindings, lighting, and every saved default intact. A fresh request for the already-persisted value can still issue a receipt and advance transaction identity once. Exact matching retries never advance it.

### Apply sequencing

One Senscope Apply session can contain two independently committed operations. If both are dirty, run them serially. After the first operation, verify its persisted result and use a fresh store and Config snapshot when encoding the second operation. Stop and surface partial success if the second operation is refused or remains uncertain. An Apply session can be interrupted between the two commits.

## Receipts and reconnect

Before sending a mutation, retain its token, incarnation, canonical bytes and digest. The digest is SHA-256 over the ASCII string `Glyph.Package.Management.v1`, one NUL byte, and the exact canonical mutation envelope with field 2 omitted. Use a fresh token for a new user-confirmed request. Token reuse with a different digest conflicts. Matching retained receipts take precedence over stale guards.

On a lost response, disconnect or interrupted save, issue `QUERY_PACKAGE` (16) with fields 1, 2, 3, 21 and 25 only. Field 2 is the original token and field 25 is the exact digest. Query reads persisted evidence and performs zero writes. A matching committed management receipt returns operation (24), digest (234), store incarnation (38), result-store generation (new field 249), and the exact historical resulting Config SHA-256 (235). It carries no record SHA or record publication generation. For the default operation it also carries the target ID, unchanged revision and zero-based Config row index. The order receipt describes the whole change and omits those per-profile fields. Observed `store_generation` (4) and `config_generation` (10) can advance beyond the receipt. For a proven interrupted pre-commit operation, fields 249 and 235 identify the readable baseline snapshot.

| Query result | Host handling |
| --- | --- |
| `OK / COMMITTED` | Read back and verify the persisted effect. |
| `COMMIT_UNKNOWN / COMMITTED` with a write fence | The classifier proved the complete new snapshot. Verify the effect by readback and keep Apply disabled while the fence remains. |
| `TRANSACTION_ABORTED / PROVEN_ABORTED` or `COMMIT_UNKNOWN / INCOMPLETE` | If the receipt identifies a coherent baseline, verify that baseline. Keep the edit staged locally and honor the write fence. |
| `NOT_FOUND`, `TRANSACTION_EXPIRED`, `CONFLICT` or `UNRESOLVED` | Refresh read-only state. Treat the original write outcome as unconfirmed if evidence is missing. Require a new user Apply from a fresh snapshot before sending any new mutation. |

For verification, fetch raw `GET_CONFIG` (command 3, response command 4) and all protocol-2 `LIST` pages (command 9, operation 2). Derive managed membership from Config’s managed row markers and IDs, then join entries by stable ID and revision. For a saved default, resolve the backend row’s one-based destination to its stable ID. For a saved order, sort the managed entries by display rank and compare the complete ID and revision list. Bracket readback with package status and repeat the raw Config hash at the end. Discard readback if incarnation, store generation, Config CRC or Config SHA drifts. For a later snapshot, a historical receipt proves the operation committed at its stated generation. The persisted effect must be checked separately against the newer readback.

## Persistence and acceptance

Reuse scoped package admission, segmented checkpoints, baseline rereads, Config staging, and durable receipt classification. Keep exact baseline and candidate root/Config identities in the intent. Use Config installation as the publish point for the matching directory and Config pair. Before that point, expose the proved baseline pair even if the candidate root is already present or only the prior Config exists. After it, expose the proved complete new pair even if the terminal acknowledgement was lost. Keep uncertain storage write-fenced and expose its coherent readback through the recovery service where appropriate. Verified coherent snapshots must be distinguishable from arbitrary incomplete or corrupt storage. Existing protocol 3 CREATE, legacy reference refusal, and one-rank REORDER remain supported with their current wire and behavior.

These operations add a version 3 persisted transaction intent. The ABI3 baseline
at `16015011` rejects that intent. After a guarded save, a firmware-only downgrade
to the baseline can leave the managed store unavailable or fenced. No supported
downgrade procedure has been established for that stored state.

The [work order](WORK_ORDER.md) records the exact accepted candidate and
integration. The following validation defines the scope and its limits.

| Check | Acceptance evidence |
| --- | --- |
| Wire and feature gating | Actual command-9 parser accepts both new canonical forms and rejects mixed, malformed and stale forms. Each capability can independently enable its host action. Test against the ABI3 pin with both bits clear. |
| Successful mutations | Validate the exact destination and dense order after save and reboot. Compare persisted profile record bytes, revision and ID inventory, rows, RGB and unaffected defaults. Observe that saving leaves the current selection unchanged. |
| Refusals | Verify zero storage writes for stale incarnation, generation, same-CRC/different-SHA Config, stale revisions, incompatible or ambiguous backend, and incomplete, duplicate, unexpected, unmanaged or malformed order members. |
| Lost acknowledgements and retries | Prove token and digest collision refusal, read-only query and exact replay, retained receipt lookup after later Apply, and safe expiry. Confirm that Senscope can recover using only read operations. |
| Persistence cuts | Inject failure before and acknowledgement loss after each checked storage effect in reservation, staging, root publication, Config rotation/installation and terminal receipt. Reopen captured LittleFS NOR in a new process. Verify unchanged raw NOR during inspection, zero query writes, and one exact previous or new Config/directory pair at every cut for both operations. Compare the full managed order and all saved defaults, including cuts during the second operation. |
| Build and hardware | Independently review and build the exact candidate with `pio run -e glyph_mk6`. Record candidate SHA and artifact SHA-256. Require exact hardware PASS before merge. Physical device operations need separate authorization. |

The [synthetic integration fixtures](fixtures.json) contain raw protobuf and COBS frames, expected receipts, and Config and LIST readback examples. Run their standard-library verifier with `python3 tools/fixtures/glyph_package_v1/transaction/verify_management_vectors.py`. The real firmware regression uses the compiled Configurator transport and LittleFS harness. Its full matrix uses `management_regressions.py --binary <package-fault-harness> --out <new-directory> --all-cuts`.
