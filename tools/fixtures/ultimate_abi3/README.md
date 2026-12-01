# ABI3 host fixtures and capacity evidence

The five synthetic profiles carry no owner record IDs. Their JSON sources, native bodies, schema-5 standalone wrappers and chronological expected samples share a filename stem. The oracle computes each sample from original held inputs and the preceding four axis histories. `cardinals` describes cleaned directions in LS Left/Right/Down/Up, RS Left/Right/Down/Up order. `digitalCardinals` applies the explicit digital gates. D-pad bits are Left, Right, Down, Up. LS and RS coordinates and the two analog trigger outputs are raw bytes.

| Stem | Principal observation | Body bytes |
| --- | --- | ---: |
| multi | RF1 emits LS Right+Up, RS Left+Down, A+B+R and Dual. Holding the four opponents leaves digital mask 35 and the modifier's non-center neutral LS point (131,127). | 223 |
| last | LT3 selects Right on held RF1 and replaces A. RF2 under LT3 is a second Right contributor. LF3 supplies Left. | 179 |
| nr | The same sources exercise a logical release, handoff and re-entry under no-reactivation. | 179 |
| sparse | RF1 activates the LS-only effect, RF3 the RS-only mixed lookup, RF4 the dual-stick role and RF2 a no-effect role. With LF1, LF5, RT5 and RF3 held the result is LS (228,28), RS (161,165). | 326 |
| fixed | RF4 activates the fixed point (213,71) and B over an independent Last-policy history. | 200 |

Compile or inspect a body from the repository root. The inverse takes the matching preprocessing context as a separate JSON file because only its digest is stored in the body. It recovers executable semantics and canonical bytes with ordinal predicate, modifier and asset names. The original source retains author-chosen labels and numeric override priorities. Wire override order encodes relative priorities. The compiler's JSON report binds preprocessing, program, body and wrapper digests.

```sh
python3 tools/glyph_bundle_native.py compile tools/fixtures/ultimate_abi3/sparse.json
python3 tools/glyph_bundle_native.py decode path/to/body.gnp5 path/to/preprocessing.json
python3 tools/fixtures/ultimate_abi3/fixtures.py --out /tmp/abi3-regenerated
python3 tools/test_glyph_bundle_native.py
```

[Source schema](../../../profiles/schema/glyph-native-ultimate-profile.v3.schema.json) · [Compiler and validator](../../glyph_bundle_native.py) · [Chronological oracle](oracle.py) · [Exact sizes and hashes](sizes.json)

## Capacity reconstruction

The reproducible `capacity()` input is the public recovered Ultimate source, SHA-256 `c3bfeaa42ad6e81ef5f8ff7ff3d4484656404651b3665b8908d8c7c662d10a05`. The construction imports its 28 named coordinate maps, all 71 predicate definitions and the 19 ordered table gates. It models the twelve ordinary outputs, LT3/Y2 and LF4 branch replacements, logical direction inputs and two analog triggers. It adds explicit modifier-mask examples for six stored Y1/Tilt, normal-X and flipper combination maps. It reconstructs the mixed RS map with cleaned LS X and RS Y, coordinates from the recovered map and target-specific axis eligibility.

| Compiled section | Count | Bytes |
| --- | ---: | ---: |
| Header | 1 | 104 |
| Predicate descriptors | 72 | 144 |
| Predicate tokens | 281 | 562 |
| Bundles | 35 | 140 |
| Groups | 31 | 93 |
| Conditional overrides | 8 | 16 |
| Nine-point assets | 30 | 540 |
| Fixed-point assets | 1 | 2 |
| Stick effects | 39 | 468 |
| Analog trigger rules | 2 | 10 |
| **Total** | | **2,079** |

The 3,336-byte body retains 1,257 bytes of headroom. The capacity model deliberately budgets stored combination maps even when the archived table rule list did not select them. It represents the recovered post-SOCD cardinals as routed directions and stateless pre-routing conditions where appropriate. Historical profile behavior equivalence, owner metadata migration and actual receiver behavior require their separate migration and hardware work. A separate sparse unit vector adds one LS map for 18 asset bytes plus 12 effect bytes. An unused RS side adds zero bytes. Adding an RS effect sharing that map costs 12 effect bytes.

[Recovered source](../../../profiles/ultimate/Ultimate.profile.json) · [Construction and fixture poses](fixtures.py) · [Host tests](../../test_glyph_bundle_native.py)

## Extent and admission vectors

The 130-byte minimal body contains one fixed (128,128) asset and independent LS/RS fallback effects. The 3,336-byte stress body has 96 predicates, 58 groups, 128 overrides, 128 stick effects and 32 trigger rules. Separate bodies exercise each individual structural count at its representable maximum. Section maxima cannot all coexist under the aggregate body cap.

The matrix tests both signed axis orders across four independent axes and six policies, all 256 four-sample paths for each policy, layer and alias handoffs, the 18 legal target/X-source/Y-source combinations, all 256 raw cardinal masks, modifier combinations, gate projections and trigger priorities. A separate malformed corpus includes every prefix truncation of a signed nontrivial fixture, trailing bytes, bad identity, and deliberately recomputed program digests on semantic mutations. This exercises the admission rules beyond checksum rejection.

[Matrix and malformed corpus](matrix.py)
