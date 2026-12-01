# Routed stick ABI2 candidate qualification

The owner profile selects A while RF1 is held in the base layer. With LF3 already held, pressing LT3 changes that same held RF1 to LS Right. The first sampled LT3 frame changes final LS X from 28 to 228 and releases A. Releasing LT3 restores X 28 and A on that frame. The GameCube report fixture checks both A and X at the receiver boundary.

| Held sample, in sequence | LS Left flag | LS Right flag | LS X | A |
| --- | ---: | ---: | ---: | ---: |
| LF3 | 1 | 0 | 28 | 0 |
| LF3 + RF1 | 1 | 0 | 28 | 1 |
| LF3 + RF1 + LT3 | 0 | 1 | 228 | 0 |
| LF3 + RF1 | 1 | 0 | 28 | 1 |

A fresh same-sample Left and Right produces X 128 with both flags clear. In the reverse sequence, Right first and LF3 second, Left wins. The Last and NR package fixtures use a second Right contributor on RF2 under LT3. With NR, the losing logical direction stays locked across a same-sample RF1/RF2 handoff until a sample has no eligible Right contributor.

## Source correspondence

| Identity | Exact value |
| --- | --- |
| Canonical starting commit, verified live | `b290493d00c708df158915844cc34673681a9bef` |
| Accepted prior implementation | `7396b7b163579122aa87fa10a3d658393b446bc8` |
| Design commit merged by PR 2 | `219fe6d7a436ff0bedc778f09dc7bf6095c4c67a` |
| Candidate branch | `feature/routed-stick-socd-abi2` |
| Firmware build commit | `7e65d6c1a0a38a3009a0e57e23dd0b2ab46f2af3` |
| Firmware build tree | `74a3824194e4c37a92624898f230812e18038f6f` |

The repository records reviewed evidence in descendants of the firmware build commit. The protected-input manifest binds 334 paths and their modes and SHA-256 digests. The build used the clean committed source and the canonical `pio run -e glyph_mk6`. The retained ELF contains the firmware source SHA. The local UF2 is the PlatformIO output before any hosted CI postprocessor. [Protected inputs](../../runtime_config/fixtures/public_package_baseline.v1.json) · [Artifact and toolchain identities](build-identity.json)

## Host gates

| Gate | Coverage |
| --- | --- |
| Independent wire and evaluation checks | 18 tests comparing the Python compiler, independent C++ golden encoder, target admission and actual evaluator. All 120 reachable policy-state / next-mask transitions, all six policies, simultaneous ties, alias addition and handoff, layer R→R/R→L, NR lock/release/re-entry, all four axes, independent digital aliases, group permutations and stale-generation refusal. |
| Parser and ownership | Maximum 3,336-byte body and 3,341-byte wrapper accepted. Over-limit bodies, counts and ranges, unknown encoding/ABI, mixed SOCD, invalid stage tokens, forward/self/transitive dependency cycles, menu ownership, conflicting raw emitters, post-mask/trigger/ordinary button sinks, raw direction slots and cross-stick indexing rejected. The compiler rejects duplicate authored priorities and the parser validates each ordered entry’s predicate and action. |
| Downstream evaluation | Selected-table, explicit-table, fixed and inline effects, gated digital cardinals and D-pad projection. Nunchuk C directional projection and the connected analog tail were exercised separately. |
| Stream boundaries | Actual Mk6 GameCube report code with finite host I/O, two independent stream histories, USB remount between polls, invalidation inside a frame, same-ID reload, row rebind, generation replacement, departure/return, invalid poll end and unattested backend refusal. The WUP-028 preserves history during powered polling gaps. Reboot or explicit reattachment clears history. |
| Frozen ABI1 | 1,124,032 full-output comparisons for each of legacy schemas 1–3 under each enum layout. **6,744,192 comparisons and zero mismatches.** Digital buttons/cardinals, D-pad, both sticks and triggers are compared. A separate 1,222,420-vector Stage C replay and 72 independent frozen cases passed per layout. |
| Historical Ultimate ID27 | 30 full-output Y2/forced-direction/table and ordered-pair frames, plus two seven-frame overlapping imported pair orders, per enum layout. The ABI1 wrapper is still SHA-256 `30d43278fee3a835ca006f4b5df67963c8e9b11ef059ab3b49329b65c7934c6b`. |
| Managed package and downgrade | STATUS returned 2,047 on v3 and v4. Accepted firmware returned 1,023 and refused ABI2 CREATE and UPDATE before simulated NOR program/erase. Candidate CREATE, UPDATE, exact READ, activation and reboot passed. Unknown future headers and mixed-pair writes were refused. A resealed future installed header entered visible read-only recovery. ABI1 and unrelated data were preserved. |
| Publication interruption | Both endpoints of each observed update phase were tested at 20 distinct NOR cut indices. Accepted firmware saw one pristine baseline and 19 visible recovery states. The candidate selected the target on a complete publication and fenced partial updates. 46 combined boot checks include the ordinary and future-header controls. |
| Storage and USB regressions | 144 metadata admission comparisons, 132 observation-fault cases, 50 short-read cases and three synthetic publication cuts. The public C023 check exercised 4,096 USB index cases under both enum layouts and 39 mismatch controls. Final USB enumeration exercised 25 cases and two mutants, plus three Switch enumeration cases. |

The opt-in wire contract leaves the schema-5 wrapper, Config marker and managed-record layout in place. GNP5 encoding 2 and engine ABI 2 carry a restricted acyclic predicate prefix, exclusive action groups and four independent policy bytes. A package installer requires STATUS capability bit 10 (`0x400`). Unmanaged record writes remain ABI1-only. The target uses four one-byte axis histories owned by the active gameplay stream. The clean stick bits can reach their own coordinates/cardinal flags and sanctioned directional projections. The format exposes no authorable winner or lock token. [Byte layout, predicate grammar, action codes and consumer audit](../../architecture/ROUTED_STICK_ABI2.md)

## Resource and build evidence

The final linked resource gate passed both the hard limits and the proposed engineering targets. The whole-frame figures include the foreground path and the applicable interrupt allowance.

| Measure | Candidate | Limit or comparison |
| --- | ---: | --- |
| ABI2 whole gameplay frame | 984 bytes | Accepted ABI1 baseline 984 |
| ABI1 whole gameplay frame | 992 bytes | +8, within the +16 target |
| Core 0 maximum over 50 retained routes | 2,048 bytes | 2,048 reserved |
| Core 1 modeled envelope | 1,068 bytes | 1,152 ceiling, 2,048 reserved |
| Maximum of 14 additional admission/observer routes | 1,972 bytes | 2,048 reserved |
| Static RAM | 198,912 bytes | 199,632 ceiling, +24 vs accepted |
| Heap capacity | 63,036 bytes | Linker-reported capacity |
| Program flash | 661,068 bytes | +4,064 vs accepted, 4,096 growth target |
| Initialized image span | 673,100 bytes | 1,568,768-byte partition |
| Filesystem | 524,288 bytes | Existing partition |

[Linked resource results](resources/summary.json) · [Per-receiver and admission call chains](resources/composition.json) · [Resource gate reproduction](resources/README.md)

| Canonical artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| firmware.elf | 5,768,176 | `45ffd0eb3f5a5de5cd01fa40e0fe12d4e860953db4d6e381192d3558ff6ad3c3` |
| firmware.map | 4,782,990 | `73621ad319a40c861690136c64c1fae223f8ac94ff28fe3e800406379f3340d5` |
| firmware.bin | 673,100 | `a8bd437f45fa442f450f53b495a2d87d6c0be976c41d7b301b98aa3c7460b5ff` |
| firmware.uf2 | 1,346,560 | `57d949ef2c1f619dfb6edd4d2f1427ba7f3f412e7b1f8294602cf29884d72005` |

The public release-composition frame timer covers each admitted backend update through the final session validation. Host timing used Apple clang 21, arm64, `-O3 -DNDEBUG` and short enums. Each fixture ran 51 batches of 32,768 timed frames with a monotonic clock. The table gives median and 95th-percentile **batch mean** in nanoseconds per frame. Target microseconds, interrupt high-water marks and physical poll deadline misses require an instrumented hardware session.

| Fixture | Median ns/frame | P95 batch mean ns/frame |
| --- | ---: | ---: |
| Routed RF1/LT3 | 57.09 | 60.82 |
| Maximum routed body | 984.47 | 1,026.35 |
| Small ABI1 | 53.68 | 54.56 |
| Recovered ID27 ABI1 | 649.79 | 691.61 |

[Recorded host batches and refusal controls](host-frame-cost.json)

The restricted stage executes at most 16 predicates and 64 tokens, 32 group tests, 64 override tests and four axis steps. Its predicate tokens count toward the existing 768-token pool. No per-frame allocation or persistent writes occur. The packed role bank uses 12 bytes for 96 predicates. Both ARM enum layouts measured a 48-byte frame state, 560-byte prepared view and 7,800 bytes of combined active and candidate program storage. Each backend object contains 16 bytes of stream state, including four axis bytes. Normal GameCube/Switch configurations instantiate 48 bytes of members across three backends, and XInput/DInput instantiate 64 across four.

## Independent review and repairs

The first integrated build passed the hard limits and exceeded the proposed hot-stack and flash growth targets. The final implementation packs role values into a bitset and compiles the new Mk6 admission and action selection for size. Review also identified a missing positive backend admission, two USB test doubles that shadowed the production mount callback, and a timing counter that accepted a frame later neutralized by a receiver change. The repaired host suite invokes the real callback, rejects an unaudited backend even if its enum matches GameCube, and checks eight timing and refusal cases. The complete differential ran on the final packed evaluator under both layouts. The last firmware change isolated the routed receiver call frame to reduce the ABI1 stack bound. Both receiver layouts and the invalid-frame timing regressions were rerun on that exact source.

## Reproduction and owner handoff

The commands below use the dependencies in the development guide and resolved Nanopb in `.pio/libdeps/glyph_mk6/Nanopb`. The current-firmware command also runs the routed codec, stream regressions and ID27 fixtures.

```sh
python3 tools/glyph_ci_current_firmware.py
python3 tools/check_glyph_profile_native_ultimate.py --differential-only
python3 tools/check_glyph_profile_native_ultimate.py --differential-only --default-enum
python3 tools/glyph_ci_current_package_tests.py
python3 tools/run_glyph_runtime_config_validation.py --json
```

For the cross-version store gate, build a host harness from the candidate and a second from the accepted source using `tools/fixtures/glyph_package_v1/transaction/build.py --boot-probe` in each tree. Pass the respective executable paths to `tools/fixtures/routed_stick/package_regressions.py --binary <candidate> --old-binary <accepted> --out <new-directory>`.

The current aggregate passed all 23 checks on the receipt commit. The independently replayed linked gate produced a byte-identical resource summary. [Current validation results](current-validation.json)

Packet **GLYPH-ROUTED-SOCD-WUP028-01** is bound to the firmware tree, exact UF2 and four profile/package artifacts. Its manifest SHA-256 is `16aba4cd51944edec146d24d74423705c482a5f5e8fd997e1ddae4556d86344b`. The two managed packages passed CREATE, boot, exact READ and activation on simulated storage. All 39 receiver checkpoints matched the production evaluator. [Manifest](hardware/manifest.json) · [Host fixture proof](fixture-proof.json) · [Expected receiver trace](host-acceptance-trace.json)

For the next owner test, begin a separately authorized owner-present WUP-028 session with the retained UF2 and these dedicated profiles. Score final A and raw LS X together and retain the receiver evidence. The physical result remains **NOT_TESTED**. Firmware flashes, real Glyph serial writes, real Config writes, real ProfileStore writes and Switch tests were all zero. Nunchuk hardware remains NOT_TESTED. [Owner procedure](hardware/PROCEDURE.md)
