# Ultimate native ABI3 host qualification

The Mk6 firmware candidate is `b8160b9fb7d8b41828dc620c4c5caf09a5619993`, tree `237a287c7c00f9a1824403e922b47f9e2c433b3f`. Its clean canonical build uses `pio run -e glyph_mk6`. Evidence commits descend from that firmware commit. The live-verified starting branches were `configurator` at `b290493d00c708df158915844cc34673681a9bef` and `feature/routed-stick-socd-abi2` at `b188147a37faafc436f78a8760317573416175f4`. ABI3 development branched from the latter. The WUP-028 physical result remains **NOT_TESTED**.

## Profile behavior

A base or layer branch selects a complete four-byte bundle. The multi fixture holds a single input for LS Right+Up, RS Left+Down, A+B+button R and a dual-stick modifier. Independent opposition cleans each axis while preserving all three buttons and the modifier. The sparse fixture combines LS Down-Right and RS Up to look up the right-stick asset's slot 9. On the host, LS remains **(228,28)** and RS emits **(161,165)**. Dropping cleaned LS X selects slot 8 and dropping cleaned RS Y selects slot 6. LS-only, RS-only, dual, no-effect and combination roles, independent priority winners, non-center neutral and fixed points have executable vectors. An additional LS-only unique map costs 18 map bytes and 12 effect bytes. An absent RS effect costs zero bytes. [Architecture and wire tables](../../architecture/ULTIMATE_NATIVE_ABI3.md) · [Representative profile and sparse storage](../../../tools/fixtures/ultimate_abi3/README.md)

Last and NR share the ABI2 aggregate-edge kernel on all four axes. Same-sample ties remain neutral through a continuous overlap. Alias addition and same-frame handoff preserve a winner or lock. A layer transition can supply either logical edge. The fixed fixture retains a Last winner across an intentional downstream coordinate force. On release of RF4 alone, B releases and LS X returns from 213 to 228 while both logical directions remain held. [Semantic oracle](../../../tools/fixtures/ultimate_abi3/oracle.py) · [Expected receiver reports](host-receiver-trace.json)

## Admission, compatibility and storage

| Check | Result |
| --- | --- |
| Source and wire | Independent host compiler/inverse and target parser. Eight retained bodies admitted. An independently assembled 130-byte minimum matches byte for byte. Source recompiles from the inverse. The offline compile report binds original source bytes independently of deduplicated runtime bytes. |
| Evaluator | 50 programs, 14,368 chronological frames against the independent oracle, ten structural maxima, 300 malformed cases, two stale-generation cases and 52 GameCube receiver checkpoints. Both host enum layouts passed 3,639 ASan/UBSan input cases each. |
| Capacity | Minimal body 130 bytes. Multi, Last, NR, sparse and fixed bodies 223, 179, 179, 326 and 200 bytes. Recovered-profile reconstruction 2,079 bytes, leaving 1,257 bytes. Maximum legal body/wrapper 3,336/3,341 bytes. |
| Axis restriction | All game mode IDs exercised with attack/attack and modifier/attack pairs. Ultimate rows with legacy pairs yield neutral and require conversion, including the factory Ultimate row. The mode-specific canonical pair domains appear in the architecture. |
| ABI1 | 6,733,824 pair-free full-output comparisons with zero drift. The 10,368 pair-bearing cases verified explicit neutral refusal. Host tests separately check recovered ID27 byte identity, inventory and export. |
| Package | STATUS advertises 4,095 on supported protocols. ABI3 needs bit 11. Actual ABI2 reader returns 2,047 and rejects small and full-size ABI3 CREATE and UPDATE before simulated NOR program or erase. All five dummy bodies passed managed CREATE, exact READ and activation. |
| Recovery | Both readers exercised 20 interrupted-update cuts. One remained pristine, 18 were unfinished and one was current. Cases covered boot, rich records, previous revisions, unknown future versions, unknown root floor and mutation refusal. Old ABI1 metadata and ABI2 records remained byte-exact. |

The retained capacity model reconstructs the recovered modifier family, mixed-axis selection, sublayers and output vocabulary. It budgets all 28 archived table definitions plus sparse effects. Equivalence of the owner's two actual managed profiles belongs to the later migration. [Corpus and sizes](../../../tools/fixtures/ultimate_abi3/sizes.json) · [Host suite receipt](host-qualification.json) · [Two-reader storage receipt](store-qualification.json) · [Profile migration target](../../migrations/ULTIMATE_ABI3_PROFILE_MIGRATION_TARGET.md)

## Resource and performance results

| Mk6 linked quantity | ABI2 baseline | ABI3 candidate |
| --- | ---: | ---: |
| Routed whole gameplay frame including foreground and IRQ | 984 B | 1,072 B |
| ABI1 whole gameplay frame | 992 B | 1,000 B |
| Maximum modeled Core0 route / reservation | 2,048 / 2,048 B | 2,048 / 2,048 B |
| Core1 envelope / modeled ceiling | 1,068 / 1,152 B | 1,068 / 1,152 B |
| Static RAM / ceiling | 198,912 / 199,632 B | 198,708 / 199,632 B |
| Program / partition | 661,068 / 1,568,768 B | 669,836 / 1,568,768 B |
| Initialized image span | 673,100 B | 681,868 B |
| Combined native active and candidate ownership | 7,800 B | 7,800 B |
| Backend stream including four axis bytes | 16 B | 16 B |

Flash grew by 8,768 bytes for the successor parser, integrity check, sparse evaluator, pair restriction and package admission. Static RAM fell by 204 bytes. The earlier 4 KiB flash-growth and 16-byte hot-stack research targets are exceeded. The existing partition, storage, RAM and physical stack bounds all pass. The first ABI3 build's classifier bound was 2,324 bytes. Returning from structural validation before hashing reduced this route to 1,984. The separate retained Core0 maximum uses its entire 2,048-byte reservation. Evaluation allocates no heap memory and performs no filesystem or flash mutation. Both ARM enum layouts measured the same 560-byte prepared view and 48-byte frame state. [Linked summary](resources/summary.json) · [Paths and frame contributions](resources/composition.json) · [Retained route ledger](resources/core0.json)

| Host fixture | Frame median / p95 batch mean, ns | Admission median / p95 batch mean, ns |
| --- | ---: | ---: |
| ABI1 small | 32.03 / 43.25 | 1,583 / 2,948 |
| ABI2 routed | 40.44 / 45.26 | 1,745 / 1,901 |
| ABI3 minimum | 22.66 / 23.97 | 1,149 / 1,236 |
| ABI3 recovered scale | 714.08 / 761.92 | 9,499 / 10,069 |
| ABI3 maximum | 983.40 / 1,004.62 | 15,059 / 15,578 |

Timing used 51 batches, 32,768 attached backend frames and 64 parser-plus-context admissions per batch. Physical RP2040 timing, poll deadlines and stack high-water measurements await hardware. [Timing setup and observations](host-timing.json)

## Build custody and handoff

| Canonical artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| ELF | 5,834,844 | `61e0ae05ac97668195f137815fdd9a32cebef97d7942a9902166de7d9fe1191b` |
| MAP | 4,117,791 | `9f831f853f4b35902b267052c7dc1da724338f06dd736ffec794423df59c5e8e` |
| BIN | 681,868 | `f49d2d990bf42a77f8e7b5d505651f67db4a38c31e26c13bba513b4bd9a372e0` |
| UF2 | 1,363,968 | `2aa11774399092ee6210e848baf8c3cbb703939d29baf5ec4acc20726a3f4552` |

The owner-held artifacts reside in `local_backups/ultimate-native-abi3/b8160b9f/artifacts/` in the ABI3 worktree. The build identity records the resolved compiler, PlatformIO, platform, libraries, framework submodules and the 336-file protected input manifest. [Build identity](build-identity.json)

Packet **GLYPH-ABI3-WUP028-01** binds the exact UF2 and five dummy source/body/wrapper/package sets to their row contexts, semantic traces and expected receiver bytes. Manifest SHA-256 is `0156cd09b45067462678af1231ef5a299eeba3c9a9d3de0afc5923d43fda7f38`. Begin a separately authorized owner-present WUP-028 session by verifying this manifest and the retained UF2, then use the multi fixture's RF1 sample as the first active checkpoint. All real firmware flashes, serial mutations, Config writes, ProfileStore writes, Switch tests and WUP-028 tests in this goal were zero. [Packet manifest](hardware/manifest.json) · [Hardware acceptance target](HARDWARE_ACCEPTANCE_TARGET.md)

## Independent review and repairs

The independent reviewer inspected target admission, evaluator ownership and legacy SOCD callers, then compared the Python inverse with the repaired C++ parser on 3,600 separately generated, digest-recomputed perturbations. Both implementations accepted 889 and rejected 2,711. The reviewer reran the 14,368-frame oracle matrix, all 11 compiler tests and the 52-report receiver trace. Independent linked resource extraction reproduced the summary and route composition exactly. Disassembly established that the indirect calls in the evaluator and generation query use the intended Ultimate vtable entries. The reviewer verified all 27 referenced packet files, the UF2 structure and the reconstructed 2,664-block image against the canonical BIN.

Three review findings led to changes. The fixed trace now releases its modifier during sustained opposition, the compiler reports the exact original source digest, and the compatibility documentation names the affected factory Ultimate row and legacy direction pairs. The reviewer verified each repair on the retained firmware and found no outstanding implementation issue within the reviewed scope.
