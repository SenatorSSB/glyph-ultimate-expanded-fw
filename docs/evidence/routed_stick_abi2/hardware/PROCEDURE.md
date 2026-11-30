# Routed stick hardware acceptance

**GLYPH-ROUTED-SOCD-WUP028-01** · Owner-present test · Result **NOT_TESTED**

Use the candidate commit, tree, UF2 byte count and SHA-256 in `manifest.json`. This packet covers the two managed GameCube profiles supplied alongside it. Each maps LF3 to LS Left, RF1 to A, and held RF1 or RF2 to LS Right while LT3 is held. RF2 has no base action. The profiles differ in their horizontal policy. Each has an empty Config remap list, an empty Config SOCD pair list, and a nine-point LS grid with X values 28, 128 and 228.

## Before scoring

Begin at a separately authorized owner-present installation with the retained UF2 and a recoverable baseline. Record the controller identifier available to the owner, the exact artifact hash, the official Nintendo WUP-028 adapter, its port, the receiver and its version, and the connection path. Record the normal gameplay route separately if the receiver is on a different host.

Confirm package STATUS advertises routed support (bit 10, mask `0x400`). Use the exact managed PackageBody for each test profile. The companion standalone profile is the READ comparison artifact. After creating a new dedicated test profile, record the assigned record ID, revision, row index, Config generation, row digest and record digest. Verify both the READ wrapper against the manifest and the selected profile on the GameCube backend. Keep the existing Ultimate profile available and select each test profile by its new ID.

Record final A **and** LS X together on every scored state. A raw WUP-028 USB input report has 37 bytes and starts with `0x21`. For the selected port from 1 to 4, the port block starts at byte `1 + 9 × (port − 1)` using zero-based offsets. A wired port has high nibble `0x10` in block byte 0. Read A from bit 0 of block byte 1 and LS X from block byte 3. Preserve the raw bytes, port and sample timestamps. A receiver that exposes the same final fields may be used if its mapping and normalization are recorded. The physical button viewer and miniscreen may corroborate inputs.

With all controls released, establish neutral. Then establish Left and Right individually. Record the three receiver values and sample cadence before scoring. The expected raw Glyph X values are **L = 28, N = 128, R = 228**. An unexplained receiver transformation or a missing output field leaves the affected observation unresolved. In the table, `R/0` means LS Right with A off. Hold each state until the receiver records it. Begin each numbered row from all released unless it expressly continues the preceding row.

## Last Input Wins

Select **Routed Last** and verify its installed wrapper hash.

| Row | Physical sequence | Expected LS X / A |
| --- | --- | --- |
| 1 | Hold RF1 | N/1 |
| 2 | Hold LT3, add RF1 | N/0 → R/0 |
| 3 | Hold LF3 | L/0 |
| 4 | Hold LF3, add LT3, add RF1 | L/0 → L/0 → R/0 |
| 5 | Hold LT3 and RF1, then add LF3 | R/0 → L/0 |
| 6 | Hold LF3, add RF1, then press LT3 while keeping both held | L/0 → L/1 → R/0 |
| 7 | Continue row 6 and release LT3 only | L/1 on layer exit |
| 7a | Hold LT3 and RF1, release LT3 only with LF3 up | R/0 → N/1 |
| 8 | Hold LT3 and RF1, add RF2, release RF1, release RF2 | R/0 → R/0 → R/0 → N/0 |
| 8a | Hold LT3 and RF1, add LF3, add RF2, release RF1, release RF2, press RF2 again | R/0 → L/0 → L/0 → L/0 → L/0 → R/0 |

In row 8a, adding the alias leaves Left winning. The final RF2 press after the last Right alias was released wins Right.

## Last Input Wins No Reactivation

Select **Routed NR** and verify its installed wrapper hash. Begin each row from all released.

| Row | Physical sequence | Expected LS X / A |
| --- | --- | --- |
| 9 | Hold LT3 and RF1, add LF3, release LF3, release LT3 with RF1 still held, press LT3 again, release RF1, press RF1 | R/0 → L/0 → N/0 → N/1 → R/0 → N/0 → R/0 |
| 9a | Hold LT3 and RF1, add LF3, release LF3, add RF2, release RF1, release RF2 for at least one sampled frame, press RF2 again | R/0 → L/0 → N/0 → N/0 → N/0 → N/0 → R/0 |

## Session behavior and result

A gap in WUP-028 polling on a continuously powered backend preserves the current winner or NR lock. A reboot or explicit backend reattachment cold-starts all four axes. To distinguish these on a setup that can observe the boundaries, establish Right as the winner with LF3 and routed Right both held. Keep both held across a verified polling gap and expect R/0 on resumption. A verified fresh attachment with the same two logical holds first sampled together expects N/0. Record how power and attachment were observed. Report an unobserved boundary as NOT_TESTED. The host fixtures cover simultaneous edges, aliases changing within one sample, and the first frame after a reset.

For each physical row, retain the observed final A and LS X sequence, fixture ID/revision, receiver evidence reference, and PASS, FAIL or NOT_TESTED. Record the original selected profile and the restoration outcome. A hardware PASS for the required rows belongs to the exact candidate SHA, UF2 SHA-256, fixture hashes and observed route. An input or capture cadence that cannot resolve individual gameplay frames supports steady states only. Nunchuk stays NOT_TESTED.

The decoder field mapping is in `docs/runtime_config/profile_native_ultimate/native_hardware_preparation_20261022/reviewed_child/observer_parser.hpp.txt`, function `wup028`. The accepted source of the test semantics is `docs/architecture/ROUTED_STICK_SOCD_DESIGN.md`.
