# Glyph ABI3 owner-present hardware result

**INCONCLUSIVE** · 2026-12-01

Exact receiver fields were unavailable for the owner’s Switch-only WUP-028 route.

The tested installation used candidate `b8160b9fb7d8b41828dc620c4c5caf09a5619993`, tree `237a287c7c00f9a1824403e922b47f9e2c433b3f`,
and the retained 1,363,968-byte UF2 with SHA-256 `2aa11774399092ee6210e848baf8c3cbb703939d29baf5ec4acc20726a3f4552`.
Packet `GLYPH-ABI3-WUP028-01` uses manifest SHA-256 `0156cd09b45067462678af1231ef5a299eeba3c9a9d3de0afc5923d43fda7f38`.
The host-qualified firmware inputs and frozen packet are unchanged.

## Controller and profile checks

The same Glyph Mk6 returned from RPI-RP2 as build `b8160b9f`.
Package STATUS returned `0xfff`, including ABI3 capability `0x800`.
The saved Config, directory, and exact rich exports matched the pre-flash baseline before test installation.
Both daily profiles also matched their original stored record digests, wrapper, native body, Config row, metadata, and RGB after the five test-profile CREATEs.

| Fixture | Managed ID | Revision | Exact immediate READ |
| --- | ---: | ---: | --- |
| ABI3 Multi | 63 | 1 | PASS |
| ABI3 Last | 64 | 1 | PASS |
| ABI3 Nr | 65 | 1 | PASS |
| ABI3 Sparse | 66 | 1 | PASS |
| ABI3 Fixed | 67 | 1 | PASS |

## Owner-observed Switch output

- ABI3 Multi RF1 produced B in the owner’s test. B blocked the visualizer, so the complete held bundle was unscored.
- Owner reported the named ABI3 Last checks worked, including the visible layer transition and reverse order; no sampled coordinates or A timing were captured.
- Owner reported the grouped ABI3 Last sequence worked, including the named alias handoff under opposition. No per-sample evidence was captured.
- Owner reported the visible ABI3 Nr lock, neutral after releasing LF3, and Right returning after releasing and re-pressing RF2 while LT3 stayed held.
- Owner reported that ABI3 Sparse showed LS down-right and RS up, then RS up-right with RF3 while LS stayed down-right. The visualizer showed one stick per run. Exact coordinates and the two conflict follow-ups were unobserved.
- Owner reported separate Left and Right worked, and RF4 produced B and visibly moved the left stick down-right. B exited the visualizer, so the post-release winner and survivor were unobserved.

The visualizer displayed one stick at a time. The owner reported that B closed the stick visualizer.
The observations establish visible behavior in the cited runs. Exact stick bytes, simultaneous digital fields, sampled transitions, calibration, same-sample ties, polling gaps, and cold-start reset were unscored.
XInput, DInput, and direct Switch USB smokes were not reached. Physical RP2040 stack high-water, target timing, and deadline misses were not measured.

## Final device state

The five temporary profiles were deleted. The final inventory again contained the two original profiles and no fixtures. Both original rich profile records and backed rows matched the private baseline. The original saved GameCube startup selection was restored. The managed sequence advanced by ten across five CREATEs and five DELETEs. ABI3 remains installed at the owner’s direction for a later migration session.

See [the machine-readable result](result.json) for row-by-row disposition, expectations, profile digests, and controller custody. Raw owner profile bytes and the USB serial identifier remain in private local custody.

This result does not satisfy the exact hardware merge gate. Resume on a setup capable of capturing receiver reports on the approved physical route, or obtain a revised owner-approved acceptance target.
