# Pikachu and KazTest5 daily ABI3 profiles

On 2026-12-01 an owner-present Configurator session began on canonical `16015011f9c84a82c8c5346a08380c4117331508`. The Mk6 reported `b8160b9f`, package STATUS `0xfff`, and exactly two rich records. Both original records, wrappers, native bodies, authoring manifests, Config rows and RGB references matched private recovery material. Each wrapper was decoded and recompiled byte-for-byte, and each rich recovery package was reconstructed and reopened. GameCube startup selected Pikachu. The formal result for the earlier firmware packet remains **INCONCLUSIVE**. [Continuation decision](../evidence/routed_stick_abi3/hardware/OWNER_CONTINUATION_DECISION_20261201.md)

## Profiles and capacity

| Compiled candidate | Pikachu | KazTest5 |
| --- | ---: | ---: |
| Body / 3,336 bytes | 1,510 | 1,607 |
| Remaining body bytes | 1,826 | 1,729 |
| Wrapper / 3,341 bytes | 1,515 | 1,612 |
| Predicates / tokens | 39 / 102 | 68 / 179 |
| Physical groups / overrides / pooled bundles | 32 / 14 / 32 | 29 / 18 / 29 |
| Modifier roles | 10 | 7 |
| Nine-point / fixed assets | 24 / 5 | 18 / 8 |
| Independent coordinate effects / analog trigger rules | 35 / 2 | 35 / 2 |
| Bytes removed by pooling byte-identical named coordinates | 0 | 22 |

Both profiles use Last on LS X/Y and Off on RS X/Y. Four-direction aliases and layer-created directions enter cleaning as logical contributions. Each package has an empty Config SOCD pair list. The original Everything plate, three identity remaps, absent RGB, empty activation and menu settings, 28 authoring labels and ordered GameCube, Switch USB and XInput memberships are preserved. DInput is outside the daily rows. Named ABI3 sources, raw READs, full coordinate inventories, recovery bytes and test vectors remain in private custody.

## Pikachu

RF8 contributes one Mode role. X1, X2, Y1, Y2, LayerNormalX, LayerFlipper, Tilt1, Tilt2 and Tilt3 remain independently understandable. LS effect masks encode eligible combinations and exclusions. Mode has its own baseline map. Seven roles select distinct Mode maps, Y2 retains its map and ordinary Tilt1 falls through to the Mode baseline unless the fine-tilt chord wins. Several stored Y1-combination assets had no live selector. The new source preserves their observed fallback. The independent review found a missing Y2 + Tilt2 case and verified its repair in both Mode states.

One Mode role took 1,510 bytes. Moving Mode to a physical predicate took 1,513 bytes and nine total roles. Duplicating the seven affected modifier identities took 1,580 bytes and all 16 roles. The selected design saves 70 bytes and six roles against duplication. A direct R plus coordinate shape is shared by the transferred input and its pre-existing alias. Transferred controls retain the KazTest5 base behaviors for Y, digital R trigger with analog 140, D-pad projection, and A with fixed LS center. The gameplay layout omits the KazTest5 stance conditions for these transfers.

## KazTest5

RF6/RF7/RF8 select stateless stances. Their priority determines whether LS uses the authored raw-direction map, an X-indexed shape, or a fixed point. The seven ordinary shape roles can control LS independently of the stance rules. Three additional stance roles took 1,608 bytes and still needed physical predicates. The selected 1,607-byte gate design keeps each complete stance chord visible. RF12 emits A and centers LS. LT6 has a distinct conditional fixed LS action and a stance-specific RS Down action.

Two legacy cases required owner direction. With LT2 and RF1 or RF2, holding both physical verticals keeps the shield contributions active, including both analog triggers at 140. The raw-direction stance map preserves its authored behavior for an unopposed physical vertical and for a layer-created Up alone. When the layer supplies Up while both physical verticals are held, its effect forces the authored Up row downstream while retaining cleaned LS X. The RF6 + RT1 sequence gives LS (128,205) at horizontal neutral in either vertical press order.

## Shared patterns

- **Mashing row.** The five keys form an ordered row. Single presses alternate between two fixed diagonals. Adjacent pairs alternate between the other two. Any nonadjacent pair, including every hold of three or more, centers LS. The highest-priority LS effect consumes the original physical chord. It leaves digital, D-pad, trigger and RS contributions available. Both profiles cover all 32 masks. Recognizing nonadjacent pairs first saved 68 bytes per profile versus separately encoding the exclusive patterns.
- **Sparse RS.** Ordinary C-stick output, diagonal shaping, a mixed-axis lookup and a conditional null have their own RS rules. The mixed effect reads cleaned LS X and RS Y and fetches the RS map's point. LS down-right and RS up under RF3 produces RS (161,165). LS-only roles consume no RS effects.
- **Layers.** A selected bundle can emit a game button, a cardinal and a role. A true Up created by a layer participates in vertical Last. Fixed centers and mashing points operate after cleaning. Releasing a fixed effect reveals the underlying cleaned result.
- **Intentional differences.** Aggregate alias handoff, same-frame ties, canonical Last and newly participating true directions follow ABI3. There is no NR axis in either daily profile. Pikachu gains the complete mashing module and named auxiliary-row transfers. KazTest5 has the two owner-selected conflict outcomes above. Every expected output was computed independently of the candidate's compiled effect selection.

## Host and device-copy evidence

The linked legacy evaluator and a decoded ABI1 oracle agreed on every field exercised. A separate intended-output model and the linked ABI3 evaluator agreed on 33,109 Pikachu and 29,013 KazTest5 chronological frames, including ordinary buttons, both sticks, directional flags, D-pad and analog triggers. Pikachu's four Mode cells covered all 81 combinations of ordinary LS and RS positions for each of 12 controls or chords. The suite also exercised modifier subsets, layer transitions, both opposition orders and mixed-axis sources. Separately, independent production runners compared 101,730 Pikachu and 300,000 KazTest5 frames in the unchanged behavior domain. An in-place UPDATE rehearsal on simulated flash retained rich metadata, row and ID across reboot.

| Temporary managed copy | ID / revision | Config row (zero-based) | Native body SHA-256 |
| --- | --- | ---: | --- |
| Pikachu ABI3 Test | 68 / 1 | 2 | `c438263c8b38002ee44433b907d19ca288e5d185885c0d3409f6e0b865cb21d2` |
| KazTest5 A3 Test | 69 / 1 | 3 | `708e005d875117f21de10713c4fda0ef9d05bfec5de08c1d2558a69a5873e415` |
| Switch ABI3 Diag | 70 / 1 | 4 | `a3eee7825218c5dbab5cd230c3f08375bc57817503b089a96dc81a73a0b5bf8a` |

Immediate READs matched the compiled wrappers, CREATE record digests, backed rows and intended authoring bytes. A final same-session read verified both original records and rows. The diagnostic has a separate input for each of 12 ordinary outputs and eight cardinals, plus independent mixed, fixed and layer controls. Its 73 linked host frames passed. These receipts identify the copies installed for owner testing. [Switch diagnostic convention](../testing/SWITCH_DIAGNOSTIC_PROFILE_CONVENTION.md)

## Final migration on 2026-12-03

**Pikachu and KazTest5 are the only two managed profiles in the final device LIST.** The owner tested all three temporary profiles on a GameCube adapter, exercised most of the test card, and accepted the two gameplay profiles based on the observed outputs and in-game reactions. The owner subsequently confirmed the expected output for the six-button KazTest5 vertical-conflict test. Physical coverage is a grouped owner observation. Exact receiver fields, separate physical XInput and native Switch USB smokes, and a DInput diagnostic smoke were unreported.

| Daily profile | Stable ID / revision | Config row / display rank | ABI3 body bytes | Config SOCD pairs |
| --- | --- | --- | ---: | ---: |
| Pikachu | 61 / 2 | 0 / 0 | 1,510 | 0 |
| KazTest5 | 62 / 2 | 1 / 156 | 1,607 | 0 |

Guarded in-place UPDATE preserved both names and identities. For each profile, the immediate and final rich READs matched the tested copy's full wrapper and native body byte-for-byte, including the body SHA-256 in the table above. The returned schema-5 wrappers contain GNP5 encoding 3, engine ABI 3. Both original authoring manifests matched byte-for-byte. The backed rows retained their plate, RGB reference, remaps, activation and menu settings, and ordered backend memberships.

The two updated records were read again after the owner reconnected the controller. GameCube and Switch USB default selections were restored from temporary rows to Pikachu. Every saved backend selection then matched the pre-test Config. The three receipt-matched temporary IDs 70, 69 and 68 were deleted. A fresh LIST, Config read and rich READ of each surviving ID established final store generation 297, Config generation 2382700174 and Config SHA-256 `91f64d452d554ef1a113936bcbb64b60f5296dead75f7a911b36c65b0ef0856f`. The two legacy recovery packages and their checksum manifest remain in private custody.

## Senscope handoff

The next product step is to round-trip a sanitized Mode + sparse RS + fixed-chord fixture through Senscope's ABI3 authoring model and the canonical compiler. Preserve independent role masks, priority, cleaned-axis selectors and full-bundle layer replacements. Compare the body digest and full host output matrix on export and re-import. Distinguish the legacy authoring labels from the new role and asset names. [ABI3 format](../architecture/ULTIMATE_NATIVE_ABI3.md)
