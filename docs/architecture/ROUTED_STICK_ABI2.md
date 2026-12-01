# Routed stick native body

This feature branch implements an opt-in native format for the Glyph Mk6 managed Ultimate package. An installer must read package STATUS and require capability bit 10 (`0x400`) before CREATE or UPDATE. Existing ABI1 packages, standalone records and ordered Config SOCD pairs retain their original encoding. The routed Config row must have zero SOCD pairs.

## Wire contract

The standalone protobuf wrapper has schema version 5 (field 1) and one native payload (bytes field 8). The Config row retains native-family engine marker 1. Both plain and rich package envelopes retain their existing formats, size limits and receipt rules. The managed record and Config row bind the same ordered static preprocessing digest.

All native multibyte integers are little-endian. Byte offsets in the following table are relative to the first G in GNP5.

| Offset | Contents |
| --- | --- |
| 0–9 | Four-byte GNP5 magic, u16 encoding 2, u16 engine ABI 2, u16 total body length |
| 10–15 | One-byte counts for conditions, early conditions, sources, rules, bindings and effects |
| 16–19 | Default coordinate-table slot, LS source 1, RS source 2, D-pad flags |
| 20–27 | Four u16 gate tokens for mode, LS digital, RS digital and D-pad |
| 28–59 | SHA-256 of the existing preprocessing domain, including ordered remaps and empty pair list |
| 60–91 | SHA-256 of `Glyph.Native.Authoring.v2\0` followed by canonical UTF-8 semantic source JSON |
| 92–95 | u16 token count and two reserved zero bytes |
| 96–599 | 28 tables, each containing nine unsigned X/Y byte pairs |
| 600 onward | Condition descriptors (3 bytes each), tokens (2), typed source records (9), table rules (4), digital bindings (6), analog effects (32), and an 8-byte digital post-mask, in that order |
| Immediately after post-mask | Four policy bytes in LS horizontal, LS vertical, RS horizontal, RS vertical order. Then one byte each for routing-prefix length P, group count G, override count O, and zero |
| Next 3G bytes | Triples of physical input ID, base action and local override count, sorted by increasing physical ID |
| Final 2O bytes | Per-group contiguous pairs of zero-based routing-predicate ordinal and action. The first matching pair wins |

The exact body length is `616 + 3C + 2T + 9S + 4R + 6B + 32E + 3G + 2O`. S is exactly 2. The body and wrapper limits remain 3,336 and 3,341 bytes. Each group owns one original input ID in 1–60, excluding MB1. Limits are 32 groups, 64 overrides in total, and 8 per group. Source priorities are unique uint16 values within each group. Compilation sorts them in ascending order and encodes their ordinal positions. The canonical authoring digest omits top-level name, provenance and metadata. The offline compiler defines normalization of named dependencies and independent source collections.

| Action byte | Meaning |
| --- | --- |
| 0 | None |
| 1–12 | A, B, X, Y, button L, button R, digital trigger L, digital trigger R, Start, Select, Home, Capture |
| 13–16 | LS Left, Right, Down, Up |
| 17–20 | RS Left, Right, Down, Up |

Policy bytes 0 through 5 mean Off, Neutral, Prefer Negative, Prefer Positive, Last Input Wins and Last Input Wins No Reactivation, respectively. Negative is Left or Down. Each stateful axis requires authorship of both opposing directions.

## Evaluation and admission

The first P conditions form the routing stage, with P at most 16 and at most 64 tokens across that prefix. Conditions use the common bounded all/any/none descriptors. Token values are false (0), true (0xffff), original input (1–60), statically remapped input (0x1000 + ID), or an earlier one-based condition (0x3000 + ID). Wire order is topological. MB1 and its remapped contribution are excluded from this stage. A group selects one action while its original input is held. Independent digital actions combine by OR. Each axis sees only its two aggregate cardinal bits.

The immutable prepared program owns no axis history. The transition kernel keeps a previous aggregate, a winner and logical locks. On Last and NR, simultaneous rises produce a sustained neutral tie. Logical release ends a lock, including release through a layer change. Alias overlap and a same-frame alias handoff preserve history.

A downstream program can use stateless predicates to choose a table or gate. Its two typed source records have zero cardinal-token slots. Base coordinates, table lookups (selected, explicit or inline) and gated digital stick outputs consume the same cleaned stick. Fixed coordinates retain authored priority. A both-sticks effect must use fixed coordinates. The LS-to-D-pad gate projects cleaned LS cardinals. Nunchuk C projects cleaned RS cardinals and neutralizes analog RS, then the connected Nunchuk analog override has final LS precedence.

Native admission tracks claimed contributors through original inputs, first-match remaps and earlier roles. It rejects residual claimed-input paths to rules, bindings, gates and effects. The digital post-mask cannot write any assigned digital action. Effect predicates cannot read an assigned digital output. No token can expose a routed winner, lock or cleaned cardinal as an ordinary predicate. Each stick-indexed effect may read only its target stick.

## Recovery and stream boundaries

Standalone unmanaged CREATE and UPDATE retain ABI1-only native admission. Managed ABI2 installation validates both body and Config context before publication. Accepted ABI1 firmware rejects the successor header on CREATE/UPDATE. When it encounters an installed ABI2 revision, the managed namespace enters recovery, which prevents an older ABI1 revision from becoming gameplay.

For the official Nintendo WUP-028, a gap in polling on a continuously powered GameCube backend preserves routed history. Reboot or explicit backend reattachment cold-starts the axes. A layer transition is evaluated in the current session even when its physical contributors are already held. The same-sample tie and no-reactivation rules apply to the resulting logical edges.

The original Limit Labs backend waits for a poll on its existing GameCube object, then writes the final A and stick X into the reply. Its poll loop supplies no distinct reconnect event. The session boundary above is the owner's rule for the candidate. [Original Glyph GameCube backend](https://github.com/LimitLabs/FW-Glyph/blob/9a78c7eeec87527b68644573e4c29fbdfb543239/HAL/pico/src/comms/GamecubeBackend.cpp)

[Design and transition examples](ROUTED_STICK_SOCD_DESIGN.md) · [Reference source fixture](../../tools/fixtures/routed_stick/rf1-lt3.profile.json) · [Offline compiler](../../tools/glyph_routed_native.py) · [Native admission](../../src/modes/UltimateRoutedAdmission.inc)
