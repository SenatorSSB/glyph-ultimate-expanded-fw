# Mk6 guarded Apply acceptance

The owner accepted the guarded Apply scope and authorized integrating candidate
`d3639363e8a3c0dcef2aea58b4a20f887904c29a`. The tested source tree was
`b5834beffe0a8670a91f9bd9d38727b9e7106a5d`. The preserved 1,382,400-byte
`glyph_mk6` UF2 rehashed to
`354598fe11448ac2df9f42d7fdc4d246bd56747bff85deca5a6628281330bbff`.
The owner reported flashing that UF2. Configurator identified the running build
as `d3639363` before and after the reboot.

| Observation | Result |
| --- | --- |
| Saved Switch USB default and complete managed display order | PASS. Config and full directory readback verified both effects, preservation of unrelated defaults, and the original profile IDs, revisions and record hashes. |
| Receipt queries after reconnect and reboot | PASS. The host queried both original tokens and digests. The first receipt preserved its historical result after the second save. The host verified the order through query with its initial acknowledgement withheld from the Apply verifier. The changed-digest query returned CONFLICT. |
| Normal Switch USB boot | The Mac saw the Switch USB controller and the owner observed KazTest5 on the dashboard. |
| Stale, malformed and incompatible requests | PASS. The tested stale generation, duplicate order member and incompatible backend were refused. |
| Approved restoration | PASS in Configurator readback. Pikachu returned as the saved Switch USB default. The original relative order returned with the approved dense ranks 0 and 1. Both record hashes matched. |
| Pikachu through a GameCube adapter | Owner-reported PASS for the smoke test. The owner said all looked good. The adapter model, downstream host or console, and individual inputs remain unrecorded. |

The guarded Apply scope passed. The broader checklist remains partial. Exact
active profile telemetry and sampled inputs on normal Switch USB, a direct
pre-flash snapshot comparison, and a normal Switch USB boot after restoration
remain unobserved. The [sanitized result](result.json) records the observed rows.
