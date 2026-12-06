# GLYPH-APPLY-001 · Guarded managed Apply

- **Status** INTEGRATED
- **Branch** `codex/guarded-profile-apply`
- **Classification** H3 active firmware behavior, protocol and persistence

The owner explicitly approved both guarded operations as READY under the
[guarded Apply protocol](PROTOCOL.md) on 2026-12-06. The same instruction requests a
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
The [host evidence](host-test-evidence.json) records the exhaustive simulated
reboot results. The owner later approved integration after the physical guarded
Apply passed and reported a successful Pikachu GameCube adapter smoke test.
The broader hardware checklist remains partial. The [hardware result](../../evidence/guarded_apply/README.md)
binds the scoped acceptance to the exact candidate and UF2.

The source-free result is `88cb4a65cf454bc1e82bfa80efbbf8d40141ba78`.
After independent source and evidence review, integration
`93ee3a550898f76f02ee64669448ad7b07fc5312` preserved tested source
`d3639363e8a3c0dcef2aea58b4a20f887904c29a` as its other parent and matches it
on all non-documentation paths.
