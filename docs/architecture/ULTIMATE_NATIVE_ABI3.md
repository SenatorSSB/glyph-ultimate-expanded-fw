# Ultimate contribution bundles and native ABI 3

This feature branch supersedes ABI2 for new Ultimate authoring. ABI1 and ABI2 retain their published byte meanings. The wrapper is a schema-5 UltimateProfile with one bytes field 8. The managed package owns its existing Config row and ProfileStore record. The row uses engine marker 1, the exact preprocessing fingerprint and an empty SOCD pair list. Installers must obtain the ABI3 STATUS capability (bit 11, `0x800`) before CREATE or UPDATE. Unmanaged native writes retain their prior admission boundary.

## Frame contract

1. Sample physical inputs, apply the existing first-match static remap and evaluate the ordered predicate list. A predicate sees constants, original or remapped bits, and earlier predicates. MB1 and its remapped contribution are unavailable.
2. Each held original input selects its base bundle or its first matching override. An override replaces every field. The same physical input can supply a predicate for another group. Combine all selected digital outputs, modifier activations and stick cardinals using three independent bitwise ORs.
3. Step LS X, LS Y, RS X and RS Y independently using their two aggregate cardinal bits. A logical edge requires a change in aggregate presence. Alias overlap, addition or handoff preserves continuity. Last and Last No Reactivation (NR) yield a sustained neutral tie when both sides first rise in one sample. Either survivor emerges after such a tie. A later single rise wins an overlap. Under NR the loser remains locked until its logical direction disappears for a sampled frame, including through layer reassignment.
4. Emit ordinary buttons independently. Digital stick flags and optional LS-to-D-pad projection consume cleaned cardinals. Each target stick selects its lowest-priority-number eligible effect from its own domain. Modifiers form one ephemeral set. LS and RS may respond independently to any explicit combination. Each nine-point effect selects two cleaned signs and indexes its own asset. A fixed effect supplies an absolute point after cleaning. Trigger rules use upstream stateless gates. The existing Nunchuk output tail follows coordinate selection.

With LS Down-Right and RS Up, an RS effect sourcing X from LS and Y from RS selects slot 9. In the recovered map this gives `(161,165)`. A neutral LS-X conflict selects slot 8 `(128,165)`. A neutral RS-Y conflict with cleaned Right selects slot 6 `(161,128)`. LS uses its own winning effect in each case.

## Native bytes

All u16 fields are little-endian. Counts, ordinals and raw coordinates occupy one byte unless specified. The compiler canonicalizes the bundle pool and each coordinate pool by unsigned lexicographic byte order with duplicates collapsed. Modifier declarations are one-based ordinals. A role without any effect occupies no coordinate or effect bytes.

| Offset | Value |
| --- | --- |
| 0–9 | `GNP5`, u16 encoding 3, u16 ABI 3, u16 body length |
| 10–18 | Predicate, group, override, bundle, modifier, nine-point asset, fixed asset, coordinate effect and trigger rule counts |
| 19 | D-pad bits 0 project clean LS, 1 enable selective LS bypass, 2 suppress LS digital while gated |
| 20–23 | LS-X, LS-Y, RS-X, RS-Y policies, respectively |
| 24–27 | u16 total tokens, u16 zero |
| 28–59 | Existing `Glyph.Native.Preprocess.v1` context SHA-256 |
| 60–91 | SHA-256 of `Glyph.Native.Program.v3` including its terminating NUL, then body bytes `[0,60)` and `[92,end)` |
| 92–97 | Three u16 tokens gating LS digital, RS digital and D-pad |
| 98–103 | Zero |

Sections follow contiguously in the order below. Total body length is `104 + 2P + 2K + 4B + 3G + 2O + 18N + 2F + 12E + 5T`. Admission checks that exact length before reading any section. Body and standalone wrapper ceilings are 3,336 and 3,341 bytes.

| Section | Bytes per entry | Layout and limits |
| --- | ---: | --- |
| Predicates P | 2 | Up to 96 descriptors. Bits 0–1 count all (0–2), 2–4 any (0–4), 5–8 none (0–9), others zero. Empty all/any/none lists qualify. |
| Tokens K | 2 | At most 768. Descriptor order then all, any, none order. `0` false, `0xffff` true, `id` original, `0x1000+id` remapped, `0x3000+id` one-based earlier predicate. Physical IDs 1–60 excluding 49. Output gates may reference any defined predicate. |
| Bundles B | 4 | Up to 187. Cardinal mask, u16 digital mask, modifier 0 (absent) or 1–M, M ≤16. Cardinal bit order is LS Left, Right, Down, Up, then RS Left, Right, Down, Up. Both sides of any axis in one record are invalid. Digital bits 0–11 are A, B, X, Y, button L, button R, trigger L digital, trigger R digital, Start, Select, Home, Capture. |
| Groups G | 3 | Up to 59. Ascending unique original input, zero-based base bundle, local override count ≤8. |
| Overrides O | 2 | Up to 128. Group-contiguous pairs of zero-based predicate and bundle. Ordered by ascending unique source priority. Predicate ordinals must be unique within a group. |
| Nine-point assets N | 18 | Up to 128. Nine explicit X/Y byte pairs in numpad order 1–9, including neutral at 5. |
| Fixed assets F | 2 | Up to 128. One X/Y byte pair. |
| Effects E | 12 | 2–128. Target (0 LS, 1 RS), priority, u16 gate, u16 required modifiers, u16 forbidden modifiers, asset ordinal, selectors, required non-neutral axis mask, required neutral axis mask. Modifier bit 0 is role 1. Axis bits follow header order. Each pair of requirement masks is disjoint. |
| Trigger rules T | 5 | Up to 32. Target (0 L, 1 R), priority, u16 gate, raw analog byte. First eligible wins, default zero. |

Effect selector bits 0–1 choose X and bits 2–3 choose Y. Codes 0, 1 and 2 mean neutral, LS and RS within that dimension. Bit 4 chooses a fixed point and requires both source codes zero. Bit 5 skips an LS effect during active D-pad bypass. Bits 6–7 are reserved. Each target has exactly one unconditional priority-255 fallback with no eligibility restrictions. Effects and triggers are each strictly sorted by `(target, priority)`. Unsupported selectors, duplicate priorities in a target, out-of-range references and reserved bits are errors.

Policies 0–5 are Off, Neutral, Prefer Negative, Prefer Positive, Last and NR. Negative denotes Left or Down. Off preserves both cardinal flags in a conflict, with negative-first coordinate lookup as in ABI2. Modifier gates and ordinary-button outputs have no history tokens. The only new-format persistent gameplay history is the existing four axis bytes in the attached backend stream.

## Compatibility of installed rows

Every Ultimate row containing a legacy Config SOCD pair requires conversion before gameplay. This includes the factory Ultimate row with four canonical pairs, embedded profiles, source-owned fallback, and managed profiles. The Ultimate dispatcher yields neutral on these rows. A pair-free ABI1 or ABI2 record can still run when its format, context and backend are supported. Inventory and READ retain legacy bytes. A damaged native current revision refuses activation even if an earlier revision remains readable. The ABI3 package installer supplies a dedicated pair-free Ultimate row.

In Melee, Project M, Rivals and Rivals 2, the legacy cleaner accepts the hardwired LS and RS opposing pairs. Smash 64 accepts LS X/Y. FGC accepts the D-pad and RS opposing pairs. In this candidate FGC's secondary LS pairs LF8/LF6 and LF7/LT6, and Smash 64's digital C-button pairs, do not receive generic cleaning. Keyboard, custom and unknown modes have no fixed pair domain. A duplicated axis or an unrecognized entry disables the whole configured list. This affects gameplay only. Config pair bytes remain available to readers and export.

The offline compile report records the SHA-256 of the exact source file alongside program, preprocessing, body and wrapper digests. Source names and authored priority numbers belong to that source file. The inverse reconstructs a source that recompiles to the same body.

## Lifecycle and qualification

Boot, attach, active profile or Config row replacement, same-ID reload, generation change, Ultimate departure/return and backend reattachment cold-start the stream. Layer, modifier and effect changes preserve it. A powered WUP-028 polling gap preserves history within the attached session. Generation or attachment loss invalidates a speculative frame and retires its stream. Program bytes remain immutable throughout evaluation.

The target must fit the existing 2,048-byte Core0 stack, 1,152-byte Core1 modeled envelope, 199,632-byte static RAM ceiling and 1,568,768-byte partition. Host proof requires parser/codec agreement, store recovery, linked resource measurements and receiver traces. Physical acceptance belongs to the exact later hardware packet.
