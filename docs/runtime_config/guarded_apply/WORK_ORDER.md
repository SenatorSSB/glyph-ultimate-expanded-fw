# GLYPH-APPLY-001 · Guarded managed Apply

- **Status** REVIEW
- **Branch** `codex/guarded-profile-apply`
- **Classification** H3 active firmware behavior, protocol and persistence

The owner explicitly approved both guarded operations as READY under the
[proposed protocol](PROTOCOL.md) on 2026-12-06. The same instruction requests a
recorded work order, implementation and old-or-new reboot fault injection,
with a stop before flashing or merging. The live base and Senscope ABI3 pin are
`16015011f9c84a82c8c5346a08380c4117331508`.

Implement guarded persisted backend destinations and complete managed ordering
using command 9, independent capability bits, shared token admission and
read-only query. Preserve the active gameplay profile, existing selectors,
IDs, revisions, native records, unrelated Config data and lighting. The order
commit is indivisible. A host Apply can perform two serial commits from fresh
snapshots. The protocol defines admission and the verified baseline or installed
snapshot exposed after interruption.

Scope covers the package protocol, source Config projection, package admission,
staging and classification, recovery readback, tests and integration artifacts.
The prerequisite is the live confirmed ABI3 base and existing checked LittleFS
package machinery. Source authority is the pinned command-9 schema, Config
schema, package writer and namespace classifier linked in the protocol.
Exclude generic Config editing, changes to profile semantics, arbitrary runtime
activation, release, and actual device operations.

Run the affected host package suite, exact transport validation, negative and
token tests, and before/after persistence cuts with byte-exact NOR reboot
comparison. Build the committed candidate with `pio run -e glyph_mk6` and record
the candidate and artifact identities when available. Hardware evidence is
pending under the repository exact candidate and artifact acceptance rules.
The committed source and exhaustive simulated reboot results are recorded in the
[host evidence](host-test-evidence.json). The owner's stop applies before any
device flash or merge.
