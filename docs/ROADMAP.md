# Glyph Roadmap

<!-- current-roadmap-v1:start -->
## Near-term preparation

These are forward priorities, not implementation or device-operation authority.
[Current state](CURRENT_STATE.md) owns completed source integration and exact
physical qualification. Beta freeze remains **PREPARED_NOT_ACTIVATED**; public
release remains **NOT_RELEASED**.

| Priority | Intended outcome / dependency |
| --- | --- |
| Documentation consolidation | Useful player/user entry points now; controlled extraction of durable history and decisions later, after consumer migration. |
| Clean release-repository staging | Review export scope, attribution, privacy and recoverable preservation before staging a clean release repository. |
| Beta/release preparation | Finish product/install documentation and qualification review before an explicit owner freeze/publication decision. |
| Senscope complete-path acceptance | Verify the complete authoring/package/install/readback/execution path against eventual frozen firmware; firmware acceptance alone does not complete it. |
| Physical DInput coverage | Select an appropriate supported profile and separately qualify the route; the selected first-beta packet recorded N/A. |

Complete-package firmware includes guarded saved defaults and managed ordering.
Ordinary managed selection and Senscope Builder/install productization remain
outstanding. Preserve the logical
profile's dedicated Config row and ProfileStore record, selected plate and exact
readback through that work. See [capabilities](CAPABILITIES.md) and
[usage](USAGE.md) for the current workflow limits.

## Later / conditional

These are deferred possibilities, not committed delivery promises:

- Keyboard profile-kind product support and its separate physical qualification.
- MODE_CUSTOM product evaluation beyond its implemented engine.
- Fresh Install / recovery hardening and qualification.
- Boot-time optimization if valuable; observed console recognition time is not
  an internal firmware timing measurement.
- Browser Gamepad compatibility only if intentionally supported; current
  JoyCheck/browser status is NOT_QUALIFIED.
- Switch 2 only if intentionally added and tested.
- Other transport/profile families following separate source and product decisions.

Historical plans below retain earlier ordering, decisions and evidence. They do
not renew old campaign authority or authorize forbidden boundaries. Developers
and agents start with [AGENTS.md](../AGENTS.md).
<!-- current-roadmap-v1:end -->

## Legacy roadmap journal — historical, pending consolidation

The complete previous document body follows unchanged. Its dated intent and
pending states remain historical evidence for later controlled consolidation.

<!-- legacy-roadmap-journal:start -->

# Glyph Roadmap

## Exact candidate physical qualification accepted — 2026-11-17

Required first-beta physical scope **PASS** for source
`dcf6e29589f558a95c021bef491578f87e41750f`, tree
`a7731388430ea70dbe666298953795f4018069b0`, retained UF2 SHA-256
`2c77e2b7e50af2fd3b516d1ee7d0b8a67bcf992d6fcf0e3109a837422740cd42`
(1,325,568 bytes). Windows0738:4726/joy.cpl, original Switch USB/Ultimate,
GameCube-adapter/original Switch/Ultimate, final API-visible preservation of368-byte
Config/all27profiles and normal reconnect PASS. Host/source repair proof retains its
focused PASS and recorded framework failures; no full aggregate PASS is claimed.
DInput physical N/A for actual selected profile; future Senscope complete-path DInput
acceptance is required before public complete-profile/device release. JoyCheck/browser
Gamepad API remains NOT_QUALIFIED, discrepancy unresolved. Unique unit ID and exact
adapter model UNKNOWN; independent review accepts same-session owner continuity and
approved bounded route without broader claims. SOURCE_FIX_REQUIRED: none identified
for selected first-beta required scope. Keyboard deferred; Switch2 out of scope;
Nunchuk NOT_TESTED. Canonical integration pending owner authorization; beta freeze
prepared/not activated; no public release. [Accepted evidence and exact next step](planning/final-usb-gamepad/acceptance/README.md).
Earlier entries below retain chronological knowledge, not current pending-test status.

## Later XInput physical finding / USB repair candidate — 2026-11-17

Owner first-beta Windows direct-USB XInput smoke showed only Other devices/Pico,
no expected XInput identity and no usable browser gamepad; Mac browser attempts
also yielded none. Earlier beta audit's SOURCE_FIX_REQUIRED:none is superseded.
XInput SOURCE_FIX_REQUIRED/HARDWARE_RETEST_REQUIRED; DInput source audit confirms
shared late-interface publication. The bounded owner-authorized repair finalizes
only final XInput/DInput/Switch, after validated startup/detection; Configurator
and GameCube/N64/NES/SNES remain excluded. Prior Switch exact-image PASS is retained
with new-candidate regression required. [Current chapter](planning/final-usb-gamepad/README.md)
and [later owner packet](planning/final-usb-gamepad/HARDWARE_PACKET.md) supersede the
prior beta packet. Source integration is held for exact candidate hardware PASS.
No device action, destructive operation, freeze, beta tag or release is authorized
or performed by this candidate preparation. Historical entries below retain chronology.


## Current first-beta qualification scope — 2026-11-17

Live configurator remains 59870835e7cd8e7c52bd3742e4910a7083cd21f5; production/build
inputs equal tested 5dfc4cc26ca27d1de15c80e2a59f9637052f1b5c. Retain exact tested
UF2 de793f3469e8d88de31fb6f85d50bacd203b13928f1333ae5b291557c84b1518.
The [current beta matrix](planning/beta-readiness/MATRIX.md),
[owner session](planning/beta-readiness/OPERATOR.md) and
[install contract](planning/beta-readiness/QUALIFICATION.md) supersede broader
historical qualification recommendations below. GOPT and USB are canonically
integrated with their exact existing scoped evidence; older preparation/pending
statements below retain chronology. Required: original Switch/Ultimate and GC
adapter/Ultimate, minimal Windows XInput and HID/DInput smoke, exact preservation.
Reuse Switch input PASS; explicit release/neutral supplement and final-image GC
still pending. No concrete firmware fix identified, no new build/freeze/release.
Boot optimization deferred; ~4.5 s is owner-observed USB connection→Switch recognition
on one current setup, including console registration, not internal timing. Switch 2
excluded; Nunchuk NOT_TESTED. Narrow functioning-valid-store Mk6 manual update only;
Fresh Install unvalidated/post-beta support hardening and separately authorized.
Aggregate FAIL/CHECKER_TIMEOUT retained; no full aggregate PASS. No queue amendment.


## GOPT physical closeout and noncanonical integration preparation — 2026-11-16

GOPT PHYSICAL ACCEPTANCE PARTIAL: the exact retained55739675 candidate and
UF263cb30b4… passed bounded preservation, startup, final XInput identity and
owner-reported GameCube/Ultimate observations; no new material defect was found.
The owner accepts this result for integration preparation. The campaign is closed.
Distinct-profile output and physical ellipsis remain undemonstrated; profile27's
inherited context hold remains. Canonical promotion and release require separate
owner decisions. [Sanitized closeout](planning/gopt-qualification/PHYSICAL_CLOSEOUT.md)
records exact identities, timings, preservation scope and remaining beta gaps.
This branch prepares ancestry-preserving integration with exact tested production
inputs; it does not update canonical configurator or transfer acceptance to rebuilds.


## Accepted package firmware and dashboard integration — 2026-11-13

This owner-authorized integration joins the package-aware source lineage
286fd3b792bddb71559538b10fe57fae860d643b and scoped hardware result
f24b7abe2af6f9bb5994f2baa51e1fd6c7ae6df5. Every tracked input outside docs/
matches exact tested source9e69188d857138a3884bcbe243f22188815e9355, including
build configuration, schemas, host tools and fixtures. The preserved UF2 is
1296896bytes, SHA-256
da97bcaec0d4ebedc5aa3fee0efa76a614fc6e5bf971bc9cb82b81ca97ccf1fc.
No rebuild, substitute artifact or new controller action is part of integration.

Two hardware episodes have distinct scope. Parent c439's accepted episode proves
one managed54 CREATE, exact native readback/receipt and preservation of the26
prior entries, old Config rows/unrelated fields, RGB/defaults/backend destinations;
it does not prove activation or gameplay. This9e build separately passes actual
**KazTest5 / Unknown Plate / XInput** dashboard observation, strict executing
native53/revision1/schema5 identity before and after, and API-level preservation
of saved Config, all27 directory entries and all27 raw wrappers. The latter uses
34 inherited before exchanges plus36 newly observed read-only exchanges.

Exact installation correspondence is accepted owner-reported single-UF2 custody,
not machine build attestation. Input Viewer naming is **NOT_VISIBLE / NOT_VERIFIED**;
only its navigation/return is owner-confirmed. Managed activation/display and
known-plate physical cases remain **NOT_TESTED**. No new gameplay, Nunchuk,
raw-NOR/filesystem preservation or zero-write claim follows.

Ordinary managed-profile selection remains protected and outstanding. Builder
must still preserve the selected plate as part of each complete target package
through local/portable persistence, preview, installation and exact readback;
this integration neither completes that Builder work nor changes neutral Profile
schema. Senscope source authority is unchanged. CI maintenance stays deferred;
known validation CI is red, not a claimed green gate.

See [integration correspondence, review and publication scope](runtime_config/package_active_profile_display/integration_20261113/README.md).
The preparation snapshots below retain their historical timing; their pending
hardware/integration statements do not override this accepted integration record.

## Package-aware display and plate direction — 2026-11-12

The owner-authorized display repair targets package-aware candidate c439b7c6,
not canonical integration. Dashboard and Input Viewer must name the executing
logical profile with execution proof; dashboard retains its row's plate.
Every newly created complete Glyph package carries its selected plate. Future
Builder local/portable persistence, preview, installation and exact readback must
preserve it; neutral Profile JSON is unchanged. Ordinary managed selection stays
protected. See [owner direction](agent_framework/USER_DIRECTION.md#package-aware-active-profile-display-repair--2026-11-12)
and [candidate preparation](runtime_config/package_active_profile_display/README.md).
No display-build hardware acceptance, source integration or source-authority repin is claimed.
Parent c439 has bounded canonical CREATE/readback/preservation PASS; see the
[candidate scope correction](runtime_config/package_active_profile_display/README.md#parent-acceptance-scope-correction--2026-11-13).


## Complete logical user profile direction — 2026-11-05

Owner source: `owner-chat/2026-11-05/full-package-one-to-one-profile-architecture`.

One installed user profile owns exactly one dedicated MODE_ULTIMATE GameModeConfig
row and exactly one dedicated ProfileStore runtime record. Backing objects are not
shared between user profiles. The user sees and manages only the complete logical
profile.

This is an ownership invariant, not a new schema. The exact field split remains
source/schema-defined. Each Glyph user profile independently owns SOCD, physical
button mappings/remaps, modifier coordinate/value tables, conditions/roles,
sublayers/conditional layers, direction sources, routing, rules, precedence/
priorities, digital bindings, analogue effects, gates, supported trigger/C-stick
behavior, backend applicability/visibility, identity/name and other functionality
owned by the target Glyph profile. Internal firmware layers are hidden from
ordinary users; advanced diagnostics may expose them.

| Concept | Meaning |
| --- | --- |
| Neutral Profile / modifier asset | Controller-independent Senscope modifier intent |
| Glyph user profile / installed Glyph profile | Complete target-specific logical package |
| Config backing row / execution context | Hidden dedicated `MODE_ULTIMATE` `GameModeConfig` |
| Runtime backing record | Hidden dedicated ProfileStore record |
| Active runtime profile | Single record/context currently loaded into Ultimate runtime |

The Config backing row owns context fields such as SOCD/remaps and
`applicable_backends`, and `ultimate_profile_id` references the package's runtime
backing record. That record owns native runtime-program state such as tables,
conditions, sublayers, routing, bindings, effects and gates as defined by source.
Identical preprocessing does not justify shared, interned or copy-on-write rows.
Editing one package must never mutate another. The owner accepts the 30-row Config
capacity: roughly 30 full user profiles, fewer when non-Ultimate rows consume
slots, is sufficient. Capacity remains visible validation feedback, not a current
product blocker; 64-profile capacity, row compression and deduplication are not
priorities.

Installation/update establishes the one-to-one reference. Target ordinary
miniscreen selection shows only the final logical profile list (for example
Pikachu, Kazuya, Fox, Luigi), filtered by backend availability. Selecting Kazuya
selects its dedicated row for the current backend and reboots/activates through
the normal mode-selection path. It should not rewrite `ultimate_profile_id`
between profiles. G6 `SET_MODE_REFERENCE` remains a valid hardware-proven
lower-level management primitive; its evidence is unchanged. Backend applicability
may be GameCube, XInput, Nintendo Switch USB or combinations, represented internally
by `GameModeConfig.applicable_backends`; no second user-facing backend object is
required. This is target behavior, not a claim that the existing menu already
implements dedicated package selection.

## Immediate product sequence — owner priority 1A / 1B

Full-package lifecycle, starting with CREATE, and the full-profile Builder /
Visualizer are the absolute top product priorities. Required maintenance/safety
work may continue without displacing this sequence. These milestones are planning,
not READY work or implementation/hardware authorization:

1. **A — Full-package architecture.** Define identity, independently owned backing
   pair, 30-row capacity, backend applicability, selection and lifecycle invariants,
   and create/update/delete failure states. Determine the safest bounded operation
   model; do not assume unrestricted `SET_CONFIG` is appropriate.
2. **B — Glyph package lifecycle capability.** Plan missing bounded firmware/protocol
   support for dedicated Config-row management and safe paired creation, reusing
   proven G4/G5/G6 primitives. Require exact package identity, atomic or transactionally
   safe creation, deterministic failure/uncertainty, no silently valid orphaned
   half-profile, backend preservation and exact readback. These are requirements,
   not a choice of transaction design.
3. **C — Senscope full-profile Builder/Visualizer.** One target-specific workspace
   edits and inspects the complete package, compiled result, validation/capacity and
   eventual installed-device state. Consume/reference Designer assets without
   collapsing the game-centric Designer and controller-specific Builder models.
4. **D — End-to-end full-package CREATE.** Validated Builder project → compile →
   preview → create dedicated runtime backing record → create/configure dedicated
   Config backing row → link → verify → expose the logical profile to miniscreen
   selection. This conceptual flow does not decide transaction order/protocol;
   hardware acceptance remains separately gated.
5. **E — Ordinary switching.** Validate final backend-filtered logical profile list
   and activation of each paired row/record without reference rewrites.
6. **F — Coherent full-package management.** After CREATE is stable, update, rename,
   reorder, delete, richer device-state reconciliation and advanced visual debugging.

Useful visual editing ships progressively: physical button layout and input →
assigned-function tracing; modifier/table ownership; conditions/sublayers;
rule/priority resolution; digital and analogue effects; SOCD/remaps; final
left/right-stick/controller outputs; before/after changes; backend availability;
capacity/validation. Simple whole-profile comprehension/editing comes first;
advanced execution graphs/tracing/debugging need not block it.

Deferred behind these priorities: production multi-slot/global optimization,
cloud accounts/sharing and community infrastructure, Pro Controller and additional
controller ecosystems, generic device CRUD for its own sake, 64-profile capacity,
Config-row deduplication/interning/copy-on-write/compression, broad governance
redesign, and semantic expansion unnecessary for this workflow.

Non-decisions: operation numbers, one firmware transaction versus a coordinated
finite sequence, row allocation algorithm, update/delete transaction protocol,
neutral Profile schema migration, source pins, ProfileStore schema, gameplay and
USB/backend semantics. These require later architecture/implementation authority.

## Hardware-proven integration baseline — 2026-11-05

G4 read-only Glyph integration and G5/G5.1 stored native ProfileStore CREATE
under accepted one-shot custody are HARDWARE_VALIDATED. G6/HW5 saved Ultimate
Config-row reference mutation is also DONE / HARDWARE_VALIDATED; it is a
management primitive, not ordinary user-profile switching.

Canonical Senscope acceptance: `G6-HW5-REFERENCE-ACCEPTANCE`, authority
`G6-HW5-V6-EXTERNAL-AUTHORITY-20261104`, SHA-256
`ee4a8f45919f798e3f9841869b65c6dd237e6f093ed5625577d08b46f3542d65`.
One `SET_MODE_REFERENCE`, one selected READ and 16 successful exchanges verified
exact expected-after Config, preserved unrelated Config fields and all 26
directory IDs/metadata, store incarnation 1 / generation 228, and clean
custody/disconnect settlement. Saved Ultimate row 0 now references Pikachu /
ProfileStore ID27, native engine 1 / legacy selector 0. These are exact episode
facts, not product constants or a fresh device observation.

This does not claim active runtime switching during G6, immediate reload,
gameplay validation, or installed-build attestation. Frozen proposals and prior
inconclusive episodes remain historical; no new device authority follows.


## Accepted v4 baseline; controller cleanup awaits approval — 2026-10-25

Canonical `profiles/kazuya/Kazuya.profile.json` is the exact accepted v4 source
from5e30341e, wrapperSHA25646084bbcf55646819ab0ce824b9de9ac778d3bc4d9344a8c8bcbfe5d15f6142c.
ID51/revision1/KazTest4 is host verified, installed/readback verified and
GAMEPLAY_ACCEPTED by owner report. V1-v4 history and archival Ultimate remain
exact. [Chapter evidence and publication](runtime_config/accepted_character_profiles/README.md)
record source→binary→ID51→gameplay correspondence and validation/review.
This profile-only adoption changes no firmware and performs no device mutation.
Future packetACP-20261025-01 targets ID27 Pikachu andID51 Kazuya with unchanged
payloads/ranks/revisions via owner-approved existing RENAME7, then deletes only
verified unreferenced experiments48/49/50 after separate approval. Current names/
records remain unchanged; ID51 remains referenced. Crouch Jab and unapproved
optimizations remain deferred; Nunchuk NOT_TESTED. Earlier checkpoints below
retain their original chronology and do not override this accepted baseline.

## Exact tested character-profile menu source integration

Genuine integration `b8f9d14079e0930e2e4616c2df7923be564255f6` joins source-free
accepted E`2b0da786dc4832c9575c1a8448f25279b0d2799e` and exact tested
F`1de243c7bada73ba85843018058b4f66a06acdda`. All1099 tracked non-doc inputs
match F; only active firmware change is bounded compact Ultimate-row menu hiding.
XInput, owner-observed GameCube and USB Nintendo Switch menu/Ultimate-only
selection hardware acceptance and final preservation PASS. Kazuya stored ID48
remains unselected, gameplay NOT_TESTED.
[Catalog, validation, independent review and publication](runtime_config/character_profile_menu/integration_20261023/README.md)
preserve the exact installed UF2 and all prior evidence. No rebuild, new flash,
cleanup or gameplay phase. Historical queue adjudications remain unchanged.


## Character-profile menu hardware validated

Exact menu candidate `1de243c7bada73ba85843018058b4f66a06acdda`, UF2 SHA256
`a8a012e3d264d622a08ddfbe1f2e547c441c5406645203069e90314b4996e04b` /1046016bytes
is HARDWARE_VALIDATED for XInput, owner-observed normal GameCube/GC-adapter and
USB Nintendo Switch menu/Ultimate-only selection/reboot. Final Config/all24
records and store fences are exact. Menu is Ultimate then Kazuya; ID27 unchanged,
canonical Kazuya stored as ID48 but unselected, gameplay NOT_TESTED.
[Source-free hardware evidence](runtime_config/character_profile_menu/hardware_20261023/README.md)
preserves route reports, R2/E1 and independent review. Tested source integration
is still PENDING in this snapshot; no rebuild, new flash or cleanup.
This owner-directed chapter changes no historical GP-NATIVE queue adjudication.
Earlier43-record/SEL checkpoints below describe their original times.


## Character-independent native authoring v1 — 2026-10-23

The owner-authorized [offline v1 authoring format](../profiles/README.md) adds
profile-owned sparse table names with unique explicit wire slots, deterministic
neutral fill, strict name references, authored-source provenance and compile
reports. Schema5/encoding1/ABI1 and all production firmware inputs remain
unchanged. The v0 Ultimate source/schema and exact ID27 wrapper/body remain
frozen. Examples are synthetic; no Kazuya semantics, controller operation,
upload UX or hardware acceptance is introduced. This tooling chapter does not
reopen GP-NATIVE-002 or alter the executable queue. Validation and independent
review are recorded in `profiles/authoring-v1/VALIDATION.json`.

## Human-editable native Ultimate source — 2026-10-23

The separate owner-authorized [profile authoring chapter](../profiles/ultimate/README.md)
recovers the exact retained ID27/revision1/Ultimate/schema5 wrapper into finite
hand-editable JSON v0. Offline decode/validate/compile reproduces the original
1985-byte wrapper and1980-byte native body exactly; production ordered
preprocessing digest matches. Schema/codec tests and both-ABI legacy-converter
regressions pass. No firmware source or physical-controller command changed;
no upload, Config write, profile change or hardware acceptance is claimed.
GP-NATIVE-002 remains DONE and its immutable evidence stays unchanged.
See the chapter ledger and exact public fixtures for review/validation provenance.

## GP-NATIVE-002 DONE after exact tested-source integration — 2026-10-23

[Strict completion](runtime_config/controller_profile_selector/integration_20261023/STRICT_COMPLETION.json)
follows independently reviewed live integrationI785057b470321a9e36b427144775fad261465e05
and catalogJb998cb73430c915d7d1ad66910c97939279f694a. All303critical inputs and
220required source/test inputs match exact hardware-testedF8b2c75e3; retained
1046016byte UF2 SHA256ca0bb9e800f196ea2a233c42cb921cfd2fecc80b8a9c285340684f1db38fc760
is unchanged. Immutable source-freeE7ee104 supplies applicable hardwarePASS.
The native product, selector and GameCube liveness source lineage is integrated;
GP-NATIVE-001 independent work-order status/evidence remains unchanged.

Historical48989519 FAIL remains preserved. Normal GameCube is OWNER_REPORTED_PASS
on Switch/adapter only; no hidden raw GameCube identity or Mac telemetry is
inferred. Conditional physical no-poll remains NOT_TESTED; historical root cause
UNPROVEN; Nunchuk NOT_TESTED; target electrical timing/highwater NOT_MEASURED.
All43 original/owned profiles remain retained, including20fixtures28..47; no
cleanup, new device action or rebuild occurred. Focused checks/source/custody
correspondence and fresh independent integration review PASS; exact-F fixture
and historical framework debt remain honest, with no fullaggregatePASS. Earlier
queue/status checkpoints below retain their completion-time chronology.


## Exact tested selector source integration — strict completion pending — 2026-10-23

This snapshot contains genuine integrationI785057b470321a9e36b427144775fad261465e05,
parents canonical source-free acceptance02c5d8a2 and exact testedF8b2c75e3.
All303critical source/build mode/blob/SHA inputs and220required F source/test/
fixture paths match F. The full native implementation, controller selector and
GameCube liveness repair are included; no firmware cleanup, rebuild or device
operation occurred. [Exact catalog and validation](runtime_config/controller_profile_selector/integration_20261023/README.md)
record the path set and preserved fixture/framework debt. Fresh independent
integration review and live publication must complete before separate strictDONE.
GP-NATIVE-002 remains HARDWARE_VALIDATED, notDONE, in this snapshot.
GP-NATIVE-001's independent order status is unchanged; its native product source
lineage is integrated through the accepted GP-NATIVE-002 F, not separately closed.
Historical48989519 FAIL remains immutable. Physical no-poll NOT_TESTED;
GameCube OWNER_REPORTED_PASS on normal Switch/adapter without raw identity;
root cause UNPROVEN; Nunchuk NOT_TESTED; electrical timing/highwater NOT_MEASURED.


## Exact repaired selector acceptance adopted — 2026-10-23

GP-NATIVE-002 is HARDWARE_VALIDATED for exact
F8b2c75e35bb990aee06de3165e5780082c4f08ad and1046016byte UF2
SHA256ca0bb9e800f196ea2a233c42cb921cfd2fecc80b8a9c285340684f1db38fc760.
[Normal acceptance adoption](runtime_config/controller_profile_selector/integration_20261023/ACCEPTANCE_ADOPTION.json)
references immutable reviewed source-freeE7ee104 and post-failure receipt85d80072.
XInput28→47→28 identities/outputs/reboot/responsiveness and checked API preservation
PASS; GameCube normal Switch/adapter workflow is OWNER_REPORTED_PASS with no Mac
telemetry/raw GameCube identity. Physical no-poll remains NOT_TESTED because the
original conditional safe setup is unavailable. Root cause UNPROVEN; Nunchuk
NOT_TESTED. Failed48989519 evidence remains exact history. Prior GP-BIND001/002
resolved dispositions and GP-NATIVE-001 status/evidence remain unchanged.

This source-free successor resolves pending curation without new implementation
or device action. Exact tested-source integration/catalog, fresh independent
integration review, live publication and separate strictDONE remain. The
zero-runway PLANNING_REQUIRED marker grants no new chapter; the latest direct
owner continuation authorizes this named mechanical integration chain.


## Owner-directed GameCube liveness repair proposal — 2026-10-23

Exact repair candidate8b2c75e35bb990aee06de3165e5780082c4f08ad is published
on an isolated branch with host/source-review/build/resource/custody PASS.
Stage A and post-test readbacks PASS within API scope: all43 profile wrappers/
metadata unchanged; Config byte-exact, retaining SEL01/GameCube. Owner-approved
single exact installation completed. XInput identities28→47→28 match; normal
Switch/GC-adapter A→B→A is owner-reported PASS with no Mac telemetry during GC.
[Bounded hardware evidence](runtime_config/controller_profile_selector/liveness_candidate_8b2c75e3/hardware_20261023/SUMMARY.md)
retains limits. Final XInput output/reboot/responsiveness now owner-confirmed. Original
conditional powered/no-poll setup unavailable; row NOT_TESTED. Normal repair
hardware/preservation PASS with explicit applicability reconciliation; source-free
HEP prepared, canonical adoption/integration remain separate.
Raw filesystem integrity and GameCube active identity remain UNKNOWN. No canonical
HEP adoption, source integration, DONE or queue promotion. Root cause UNPROVEN; Nunchuk NOT_TESTED.

## Selector exact GameCube hardware FAIL — 2026-10-22

GP-NATIVE-002 is HARDWARE_FAILED with REPAIR_REQUIRED and a pending bounded
curation obligation. [Exact failure evidence](runtime_config/controller_profile_selector/hardware_failure_20261022/evidence.json)
binds candidate4898951994bcabcaef2846145de2922a674656f8 and
UF2 SHA2567ab99a2f4461c5002c9f71b29f3b7bfe9c87f404970ecd3048e73f8ed885a81e.
GameCube SEL01→SEL20→SEL01 reported correct values, then final B→A froze
at the intermediate menu before boot. Owner reconnect recovered operation;
current identity, postfailure original preservation and restoration are unknown.
Twenty owned fixtures IDs28..47 remain. No retry, cleanup, restore or flash is
authorized. Root cause UNPROVEN; source review identifies a concrete missing
consumer progress guarantee, not proven causation. XInput28→47→28 exact runtime
hash matches, offsets53→72→53 and power persistence remain separate observations.
No hardware PASS, repair READY, source integration or DONE. Prior GP-BIND-001/002
resolved dispositions remain unchanged; their pending-subject coverage reopens
no work. Nunchuk NOT_TESTED. Earlier checkpoints below remain historical.


## Controller selector exact candidate — approval required — 2026-10-22

GP-NATIVE-002 is HARDWARE_TEST_REQUIRED at exact
`4898951994bcabcaef2846145de2922a674656f8`, tree
`7b73fe086fcc6a0c4f5f8010751a64ec2dd07150`, from retained334f.
The existing Profile graphics/navigation now enumerate separately named native
store records through shared backend eligibility; selection resolves a matching
native context and performs one checked core0 reference/default save before
committed reboot. A single-word intercore request fences competing menu resets.
Fresh repaired-source review, both-ABI selector/Persistence/native/NOR tests,
exact Mk6 build/custody/correspondence and linked resource proof PASS. Static
197936, old140routes/31classes plus39new, core0max2048/new2012,
core1retained1152, layout506/510; no limits changed. UF2
`7ab99a2f4461c5002c9f71b29f3b7bfe9c87f404970ecd3048e73f8ed885a81e` /1045504bytes.
The candidate-specific approval packet and sealed evidence are in
`docs/runtime_config/controller_profile_selector/candidate_48989519/`.
No device action/physical PASS/HEP/source integration/DONE is claimed.
Historical C024 menu authentication FAIL and identical base/current scanner
snapshot FAIL remain explicit; no full aggregate PASS. GP-NATIVE-001 and all
prior orders/evidence stay unchanged and source unmerged. Current zero-runway
markers do not require Planner/Curator restatement of this hardware handoff.
Nunchuk NOT_TESTED; timing/highwater NOT_MEASURED; root cause UNPROVEN.


## Controller ProfileStore selector chapter — READY — 2026-10-22

GP-NATIVE-002 is independently curated READY under the latest direct owner
[selector directive](runtime_config/controller_profile_selector/owner_directive_20261022.md)
and [complete work order](runtime_config/controller_profile_selector/work_order_20261022.json).
Implement in isolation from exact334f/tree0483dbb, retain the existing .Profile
visuals and scrolling, expose eligible stored names, validate bounded existing
contexts, and commit one coherent profile/backend destination before reboot.
One source writer and one source-free canonical publisher remain required.
Fresh tests/resource proof/review/exact build/custody precede a small separate
owner-approved physical packet; no device mutation or source integration now.

The latest owner reports nativeID27/revision1/schema5/nameUltimate and ordinary
GameCube operation plus Configurator-driven native selection observed on334f.
These are attributed owner observations; they do not constitute exact selector
HEP or close GP-NATIVE-001. Earlier physical checkpoints below retain their
historical scope. Nunchuk NOT_TESTED; root cause UNPROVEN.


## Reviewed grouped hardware packet — revised approval required — 2026-10-22

The owner-directed [grouped acceptance packet](runtime_config/profile_native_ultimate/grouped_hardware_preparation_20261022/OWNER_PACKET.md)
has passed one focused independent preparation review: twenty further USB
captures/eighty reads, 209 visible-state positions in twenty owner groups,
thirty-seven restarts and thirty-five bounded persistent requests. All six SOCD
histories and representative eighteen-family coverage remain. Printed nine-way
grids and a genuine owner-terminal guide replace per-pose chat. The sampling
amendment and family-9 observation clarification are explicit approval inputs;
visible-field reports never establish hidden fields or unexecuted cases.

Revised exact device approval remains pending. Do not execute the old next B002
pose or the new sequence yet. C00 preservation and B000/B001 remain immutable;
only two legacy captures/eight reads exist. Original legacy4 remains active,
F334f remains unchanged/installed once/unmerged, and no native activation,
Config/profile mutation, target metric or second flash has occurred. Other-route
gaps, exact human HEP, tested-source integration and strict DONE remain open.
This current checkpoint supersedes older pending/next-pose instructions below.

## Owner-approved native XInput campaign: C00 preservation PASS — 2026-10-22

The owner approved [the exact bounded XInput campaign](runtime_config/profile_native_ultimate/native_xinput_campaign_20261022/README.md).
C00 matched the original unit/location and current Configurator identity; Config252
API bytes remain exactly original54fda, and all22 full profile wrappers/revisions
and directory entries match. STATUS26/LIST3/READ22, fresh inc1/store172/Config1156314366;
224 private files sealed. No native activation, Config/profile mutation or
target metric has occurred. The fixed XInput filter copy error is
preserved and independently reconciled by the existing phase-specific procedures
within the already approved24 Configurator/26 XInput events; no extra lookup,
fallback or rights. Original frozen packet/source/review/custody remain exact.

The owner confirmed B00 ordinary reconnect and neutral READY; fresh original4
XInput identity/registry inspect and the first neutral/LF1 baselines each matched
all21 fields in three measurements, with two separately preserved drains/eight
reads total, abort0/settled cleanup. Next B00_B002 needs its actual human pose. Native/other-route/HEP/integration/DONE gaps remain;
F334f remains unchanged and unmerged. This checkpoint supersedes older pending
approval descriptions below without changing their historical evidence.


## Exact native candidate awaiting hardware — 2026-10-21

The [exact334f status](runtime_config/profile_native_ultimate/exact_candidate_334f_status_20261021.md)
supersedes older native OPEN checkpoints below. Clean frozen candidate
`334fbd06e4541c120b0db423e5be7e112eb1f6f6` has passed fresh independent source
review, directly affected both-ABI validation, exact Mk6 build/custody and complete
linked resource proof. All140 routes/all31 classes fit2048 per core; core1 is1152,
static RAM197872/delta10528, layout499/512. Broader filesystem support and every
original cap remain unchanged. Historical failed/incomplete evidence stays exact.

The [exact installation/access result](runtime_config/profile_native_ultimate/installation_results_20261022/README.md)
records one successful owner-delegated F/UF2 copy, owner “Works” and matching
original-profile4 XInput identity. Raw selection and the later approved metadata
attempt retain their exact stops/zero reports, with root cause UNPROVEN.
The [approved postinstallation preservation](runtime_config/profile_native_ultimate/postinstallation_preservation_20261022/README.md)
now passes: one known-menu Configurator entry, same-unit lookup and normal
identity; Config252 API bytes exactly equal original54fda; all22 directory entries,
revisions and complete decoded profile wrappers match. LIST3/READ22/STATUS26,
fresh inc1/store172/Config1156314366 fences, no retry or Config/profile mutation.
A proven host-only empty-stderr assertion was corrected after independent offline
wire/source review, preserving the valid STATUS/error/snapshot and unused child
finding, without requery or new device authority. All227 session files are pinned
privately. This is API preservation, not raw filesystem export or native acceptance.
The [approved no-reconnect continuation](runtime_config/profile_native_ultimate/hostinterface_rebind_results_20261022/README.md)
now passes Mac host-route qualification: same private unit/location0-1, unchanged
legacy4 runtime identity, fresh vendor-interface inspect and three full20-byte/
21-field reports, abort0/settled cleanup/rc0. Device access ended STOP; no native
profile, Config/store or target-metric operation occurred. All29 private files
are sealed. Previous location/raw/metadata stops remain exact. These preflight
reports qualify only current legacy access; native acceptance requires its own
strict context/acquisition tools and exact owner-approved mutation/test packet.
USB-Switch wire and hidden GC console fields remain unqualified gaps.
F/source/build/resource/limits/identity/oracles remain unchanged and source unmerged.
GP-NATIVE-001 stays HARDWARE_TEST_REQUIRED, hardware_result null; all18/H1–H12,
missing fields, exact human HEP PASS, tested-source integration and strict DONE
remain. Nunchuk NOT_TESTED, target timing/highwater NOT_MEASURED, RT2 deferred.

The [reviewed native XInput packet](runtime_config/profile_native_ultimate/native_hardware_preparation_20261022/OWNER_PACKET.md)
is prepared for exact owner approval and remains unexecuted. It binds the corrected
native-only four-read host child, genuine owner poses, two disposable profiles,
guarded Config/reference changes, measurements and logical restoration. Maxima
are494 captures/1976 reports/50 firmware restarts, with explicit21-edge settled
endpoint qualification; no frame-exact/transient or other-route waiver follows.
The older-schema oracle discrepancy and actual JSONL host defect are preserved
with source-grounded baseline qualification and independently reviewed child
closure. F/UF2, original Config/all22, caps and all prior evidence stay unchanged.

Guarded runway signals below are mechanically derived portfolio state. Their
PLANNING_REQUIRED/PLANNER_REFRESH_REQUIRED labels do not authorize filler work,
another native scope/successor or a global evidence wait; this same product
continues only its authorized packet preparation and exact hardware gate.
Earlier native checkpoint paragraphs describe their original times and do not
reopen the now-closed exact-F structural gate. Canonical firmware remains unchanged.


## Bounded storage adapter phases — 2026-10-21

The [independent clarification](runtime_config/profile_native_ultimate/mounted_write_phase_scope_amendment_20261021.json)
authorizes only returned phases of the existing MountedStorage checked write,
with the same file/result owners and at most 20 bytes of borrowed metadata plus
measured alignment inside the unchanged layout budget of 512 bytes. The [finite
resource packets](runtime_config/profile_native_ultimate/finite_resource_review_evidence_20261021/README.md)
preserve generic storage, root-file, boot IRQ and startup proofs with their
conditions. Conditional 2,048-byte arithmetic is not final resource acceptance. All 31
final source/ELF proof, affected tests, fresh review/build/custody and hardware
gates remain OPEN. No new order, limit increase or device authority is created.

## Read-sum arithmetic correction — 2026-10-21

The [independent correction](runtime_config/profile_native_ultimate/consolidated_lifetime_review_evidence_20261021/glyph-native-read-sum-arithmetic-erratum-20261021.md)
and [component-sum replay](runtime_config/profile_native_ultimate/consolidated_lifetime_review_evidence_20261021/glyph-native-read-sum-root-replay-20261021.json)
correct a100-byte addition error in earlier read-path totals. Identity witness
totals are2068/2100 and remain above2048; copy2308 and other listed component
compositions are unchanged. Historical evidence, bounded authority and limits
remain intact. Final whole-stack proof remains OPEN; no device acceptance is claimed.

## Consolidated lifetime repair authority — 2026-10-21

The [independent bounded amendment](runtime_config/profile_native_ultimate/consolidated_lifetime_scope_amendment_20261021.json)
adds only Identity validation retirement, original copy-input reuse of the existing
single File slot, reconciliation decisions, Update/Create/Duplicate phases and
legacy SET preparation. Exact operation, ownership and result semantics remain
required. Hash-body changes are excluded; total layout512 and every original cap
stay unchanged. The [latest lifecycle correction](runtime_config/profile_native_ultimate/consolidated_lifetime_review_evidence_20261021/glyph-native-35e8-joint-state-erratum-20261021.md)
qualifies earlier service-reconciliation witness claims; generated repair histories
remain unresolved. Eight source/linked accounting witnesses motivate these
repairs. Complete all31 proof, affected tests, fresh review/build/custody and
hardware gates remain OPEN. No new order or device authority is created.

## Boot Persistence lifetime extension adopted — 2026-10-21

The [independent bounded extension](runtime_config/profile_native_ultimate/boot_persistence_layout_scope_amendment_20261021.json)
adds only returned preparation phases for LoadConfigChecked and CaptureLegacySource
inside the existing closed Persistence paths. The same automatic File/Error objects,
two simultaneous copy Files, recovery and transaction semantics remain required.
Migration File-slot conversion is not authorized. The existing total layout512 and
all original limits remain unchanged; the independent2088/2160 foreground findings
motivate the repair. Complete final source/ELF/IRQ/ROM proof, affected tests, review,
build/custody and hardware gates remain mandatory; P1 is OPEN. No device authority
or new work order is created.

## Bounded stack-lifetime repair adopted — 2026-10-21

The [independent Curator amendment](runtime_config/profile_native_ultimate/layout_scope_amendment_20261021.json) narrows the remaining engineering
work to synchronous boot, Config-save and dispatch/publication lifetime phases.
It adds only a measured-need conditional validation-helper header permission;
config.cpp scope remains unchanged. All new layout workspace together is bounded
to512 bytes within existing limits. The broader filesystem domain, original
semantics and final structural/source/build/hardware gates remain intact; P1 is OPEN.
This amends the same GP-NATIVE-001 and creates no new order or device authority.

## Broader filesystem support retained — 2026-10-21 owner resume

The [direct owner decision](runtime_config/profile_native_ultimate/owner_filesystem_support_decision_20261021.md) resolves the prior domain question: preserve
currently admitted filesystem states, including unrelated directories and applicable
orphan/PENDING_MOVE recovery. No pristine-history restriction or compatibility
reduction is permitted. Exact linked co-liveness analysis and bounded engineering
resume within GP-NATIVE-001; the structural resource gate remains OPEN under all
unchanged limits and closed paths. Earlier failed/incomplete evidence and exact
artifact custody remain preserved. No device action or hardware acceptance is granted.

## Native implementation resource gate — 2026-10-21

The isolated native implementation builds within static RAM/flash limits, but
whole-stack safety remains incomplete. Execution is at an owner filesystem-domain
decision; see the [exact checkpoint and remaining gate](runtime_config/profile_native_ultimate/resource_safety_gate_20261021.md).
No hardware handoff, firmware integration or completion is claimed. This factual
source-free status leaves the existing READY order, authority and limits unchanged;
its substantive-stop conditions apply.

## Owner-authorized native diagnostic exception — 2026-10-20

The later direct owner reply authorizes retained bounded native timing and
post-startup stack-write observations with exactly one read-only XInput snapshot
within existing GP-NATIVE-001. The [bounded amendment](runtime_config/profile_native_ultimate/diagnostic_scope_amendment_20261020.json)
and [exact diagnostic design](runtime_config/profile_native_ultimate/diagnostic_design_freeze_20261020.json)
qualify only the earlier timing/new-command exclusions and named call-site scope.
Original P/M1/architecture/oracle evidence remains immutable. Existing identity
16/72-byte framing/status/behavior and all RAM/stack/storage/partition limits stay
fixed; diagnostic static512 is inside existing totals. The same exact instrumented
candidate requires source/resource proof, independent review, build and custody.
NATIVE-REVIEW-P1-STACK remains OPEN for ordinary CREATE and boot filesystem paths;
target values remain NOT_MEASURED until observed. No device, Config/ProfileStore,
flashing or physical approval is granted; the concrete owner-approved candidate
packet and exact HEP/integration/DONE gates remain mandatory. This is source-free
authority work and creates no new implementation order or successor.

## Profile-native Ultimate chapter authorization — 2026-10-20

The sole native product order GP-NATIVE-001 covers the complete reviewed M2–M7
chain. Its executable disposition and runway appear only in the authoritative
queue and guarded mirrors below; this checkpoint is source-free control-plane
work. See the [independent adjudication](runtime_config/profile_native_ultimate/curation_adjudication.md),
[immutable design freeze](runtime_config/profile_native_ultimate/m1_freeze.json),
and [exact implementation contract](runtime_config/profile_native_ultimate/implementation_contract.json).
Implementation starts only after verified live canonical adoption. Native source,
converter semantics, build/resource proof and physical acceptance are not yet complete.

The original owner directive explicitly covers the named native schema/evaluator/
converter/boot activation integration, with the closed paths and numerical limits
in the adopted order. It grants no broader RuntimeConfigView publication or
transport redesign. Device writes/flashing still require approval of the concrete
candidate-specific packet; exact native HEP PASS precedes tested-source integration
and separate strict DONE. No firmware source or controller was changed by curation.

GP-BIND-003 has exact bounded hardware PASS and source integrated at
`b6f19836b9d38c3654803699f278d117a6eeb61f`; it remains HARDWARE_VALIDATED,
with strict DONE outstanding. Its accepted integrated source can be used without
transferring acceptance to native code. The older pending checkpoint below is
historical. GP-BIND-001/002 FAIL, RT2 DEFERRED/underlying UNRESOLVED, Nunchuk
NOT_TESTED and historical root cause UNPROVEN remain unchanged.


## Historical runtime-attestation checkpoint — 2026-10-19 (superseded by the 2026-10-20 checkpoint)

The queue's GP-BIND-003 authorization covers the H3 current-primary Ultimate/ProfileStore
identity observer and a finite identity-only adapter on existing XInput CDC,
preserving viewer traffic. The exact source-reviewed candidate
`307d72347653c079ec8ec6e9b6ecae3c30ae536c` has a PASS build and preserved
UF2; it is unmerged and awaits hardware acceptance. No device is presently
available, and physical action requires a separate concrete preparation packet
and safe manual recovery route. Target query timing and peak stack remain
NOT_MEASURED.
Configurator cannot attest a prior gameplay session. GP-BIND-001/002 FAIL and
the completed activation diagnostic remain historical; root cause UNPROVEN,
Nunchuk NOT_TESTED. No X1 repair, failed-source import, profile-schema/store
redesign, generic debug/write/reboot channel or wider transport is authorized.
Exact candidate review/build/custody, minimum human hardware PASS/HEP and
source-free R -> E -> I precede tested-source merge and separate strict DONE.
See [Curator decision](agent_framework/PORTFOLIO_20261019_0200_CURATOR.md) and the executable queue; these current
requirements supersede older chapter-state prose only within this named scope.


## ProfileStore production reconciliation — integration-ready

The exact `af69dd91e629db852f1d2371e8d8c2d6b624fc54` production candidate has
passed its bounded normal hardware gate. Ordinary implementation may resume and
the candidate is integration-ready; RT2 remains deferred/unresolved, and this
does not declare strict chapter completion or public-release readiness. See the
[acceptance result](runtime_config/profile_store_production_hardware_acceptance_result.md).

## Current owner-directed ProfileStore production reconciliation — 2026-10-18

Direct owner `e1c7a932-d829-4a8a-ab7d-c42e6144cd0e` closes manual RT2 investigation as
**DEFERRED BY OWNER**, never PASS. `UNDERLYING_RT2_USB_CAUSE = UNRESOLVED`.
`GLYPH_MK6_ROM_BOOTSEL_RECOVERY_PHYSICALLY_VERIFIED` records the owner's recessed
BOOTSEL/RPI-RP2 observation; a verified destructive factory artifact remains a
separate nonexecuting follow-up. Ordinary UF2 does not establish filesystem erasure.
See [closure](runtime_config/profile_store_rt2_deferred_closure.md),
[B1–B10](runtime_config/profile_store_production_reconciliation_blockers.md),
and [factory follow-up](runtime_config/profile_store_factory_recovery_followup.md).

This bounded pass reconstructs production on `codex/profile-store-production-reconciliation`
directly from canonical `6b73a7c507f35c111745c6bdd341618b490cbdcd`, retaining semantically
audited general hardening and USB fixes, excluding RT2 experiments and active
acceptance-only hooks. Exact candidate/tests/build/resource/review results are bound
by its final handoff; no inherited exact-artifact hardware PASS. Chapter NOT DONE.
B7A automatic/normal recovery safety remains required; B7B manual RT2 is deferred.
No controller action or canonical merge is authorized during this reconciliation.

The next bounded production task, after source gates pass, is exact clean-candidate
normal Configurator/persistence/affected-transport hardware acceptance, with preserved
useful authority; any remaining concrete source defect takes priority as a bounded
implementation issue. Supervisor routes that ordinary review/candidate/hardware/integration
flow; no bespoke RT2 continuation. Reopen RT2 only by explicit owner direction or a
genuinely new modality such as an external USB analyzer. Mere another software
workaround is not a reopening condition. `FACTORY_RECOVERY_ARTIFACT_REQUIRED` does
not authorize implementation and is a separate safety deliverable before public
shipping, not a default blocker on ordinary implementation resume.

Historical portfolio queue JSON, completed orders and earlier evidence below remain
unchanged. They do not override this newer named direct owner scope or authorize
reopening RT2. No new ordinary READY order, automatic schedule or old campaign
resume is invented by this status overlay. Canonical integration remains separately
authorized after review and required hardware acceptance.


## Post-C024 orchestration boundary

The C020–C024 campaign is complete. GLYPH-UD-029 is historical authority only;
older campaign-stage instructions below do not resume it or authorize new work.
Future chapters need fresh owner-approved scope and chapter-specific authority,
the current queue/contracts and the mandatory first-turn
[future daemon bootstrap](agent_framework/FUTURE_DAEMON_BOOTSTRAP.md).
Use a fresh Terra-preferred chapter daemon with event-driven roles as needed,
no standing Implementation/Planner/Curator timers and manual/event-driven HEP.
This process cleanup does not itself start a product, multi-profile, or public-
release implementation chapter. The future chapter below records owner-directed
product direction only; it is not an executable work order.

## Runtime-Loaded Ultimate Profiles chapter

This owner-authorized chapter is complete through source-free evidence,
tested-source integration, focused validation, independent review, and exact
hardware smoke. It does not authorize a public release, Senscope expansion, or
a successor firmware chapter. LS-to-D-pad remains a bounded host-only physical
observation limitation; Nunchuk remains NOT_TESTED.

## Completed native store and binding baseline

Multi-profile ProfileStore persistence, migration and Configurator protocol,
runtime-loaded native Ultimate programs and profile-defined controller bindings
are implemented. Current source/tested integration records above govern their
bounded accepted behavior. The former future-design sections are superseded as
forward planning; their frozen records remain unchanged in
[runtime store design](runtime_config/multi_profile_persistent_ultimate_profile_store_design.md).
The native character-profile menu is hardware validated with exact tested source
integrated; [menu architecture/evidence](runtime_config/character_profile_menu/README.md)
retains its template/context matching and persistence details.

These completed mechanisms do not prove full-package lifecycle or the new ordinary
paired-row selection target. The owner direction at the top of this roadmap now
sets the forward sequence, including accepted 30-row capacity and no sharing.

## Current C024 completion

GP-CONFIG-024 is DONE after exact source integration I `5c5ba4e166c9b67654c0d1b9baa2b0c35677f3d4` and a separate strict completion publication. The accepted candidate is F `8ab1173b0690f5ed3e994f95af797c9e9a265525`, direct child of B `b404453ef22cc994eec54338b8a23c3ba61df808`, tree `15ed2d35d561d6b1709499fe42083ca4d789e920`; the accepted catalog row binds review R `36f91089ab60fb68248a2819aee5dd5082fd922c` and source-free HEP evidence E `25f39876c21fa429a47c93dc446205c37d72b8d3`. Its preserved tested UF2 is SHA-256 `95de108f23b0d7219caa38a1f85c4dec1691f087061b29787d07b83dab0ba0e6` (803840 bytes), with no rebuild or device action after that exact artifact was accepted.

The owner HEP PASS covers the recorded first-beta physical scope and has no required evidence gaps. The initial freeze remains an unresolved nonblocking anomaly after restart recovery and one controlled repeat; root cause remains UNPROVEN, and no fix or general-stability claim is made. Keyboard remains NOT_TESTED / DEFERRED_POST_FIRST_PUBLIC_BETA, and Nunchuk remains NOT_TESTED. Public release remains human-owned.
## Active C023 / GP-VAL-042 checkpoint

GP-CONFIG-023 is DONE after exact source integration and strict completion; its source-free HEP PASS remains tied to for exact F `36bf0f314afe19fc8fcbf4caf97b5bf5f83dac39`, tree `45fa24dc7f95a5cd0e796c2c7c3b46f91688b329`, UF2 `7e8833e5a83d1656e51f9ca258de78e7808eda2a6f3da918759a1553575f1224` /803840bytes. All ten owner rows accepted for first-beta scope: GC, XInput, DInput gamepad and Switch USB, ordinary selection/reconnect/reboot, explicit-zero rejection preserving valid state, persisted-index9 refusal/reboot/retention, manual recovery and exact original restoration. Omitted/zero raw identity and index9 error independently source-bound; separate omitted physical SET not claimed. Final controller remains accepted C017 About5994f165 with original4201/f589317b59b3ab7543cad563e2e0877dc5f491227e6e35777bc732d402bb1480 exact immediate/postreboot and usable. Final exact-tip R0f1648fb build/handoff review PASS resolves prior pending prose; original transcript witness remains invalidated, original prebuild hashes unavailable, later31pin/10link reproduction byte-identical. Physical display failure remains PHYSICAL_NOT_SAFELY_TESTABLE; exact-source whole-startup40cases/bothABIs and index4096cases/120accepted plus actualraw10checks PASS. Configured custom modifier profile absent; no claim all builtin modifiers absent. LF1 safe-stop observation was inapplicable UltimateRGB3 versus correctedRGB11; C023 block11 physical LF1 NOT_TESTED. C017 automatic Configurator recovery observed; deterministic source cause UNPROVEN. Keyboard physical route = NOT_TESTED / DEFERRED_POST_FIRST_PUBLIC_BETA under directly verified later owner scope supersession; original C023 protocol remains immutable, GP-KBD-001 host evidence and PRESERVE_ORIGINAL_RAW_KEYBOARD_OUTPUT unchanged. One deferred nonexecuting item POST_BETA_KEYBOARD_PHYSICAL_VALIDATION; no Keyboard change/test now. Nunchuk NOT_TESTED; root cause UNPROVEN. Canonical source includes exact C023 integration I `e44ec59c57c0db194381f8d2dddce08aab81b5f6` and strict DONE publication `0b7b264cedce9be5d5a014e9e9e13c3817115f47`; C023 tested F and artifact remain exactly hardware-accepted, all98 other orders/receipts/evidence unchanged. Named control-plane acceptance now preserves R->E->I without early source/DONE. Actual exact-E/focused/native/negative review precedes publication; aggregate/synthetic/time-limit debt retained, no full aggregate PASS. Persistent H3 campaign update (2026-10-09): exact C024 candidate `8ab1173b0690f5ed3e994f95af797c9e9a265525` is published on `codex/gp-config-024-usb-profile-identity`, direct child of fresh B `b404453ef22cc994eec54338b8a23c3ba61df808`, tree `15ed2d35d561d6b1709499fe42083ca4d789e920`; focused proof and fresh source, integration, and build-role reviews pass. GP-VAL-045 is strict DONE after reviewed source-free integration `10ec63367c704eee4742cc5e4a8d07bcfbe52116`; the exact preserved C024 candidate `8ab1173b0690f5ed3e994f95af797c9e9a265525` was mechanically activated from base `b404453ef22cc994eec54338b8a23c3ba61df808` and has a reviewed Mk6 build and content-addressed UF2 custody. It is now at the hardware-evidence wait. Physical rows remain NOT_TESTED, with no device or Config action and no hardware acceptance claimed. No device action or hardware acceptance is claimed; no new Planner, Curator, or full chat is needed for these authorized mechanical transitions. Public release human-owned. Initial2026-10-02 adoption recorded RUNWAY_OK; current machine marker remains PLANNING_REQUIRED.

GP-VAL-042 review found the aggregate adversarial suite still fails in its older GP-VAL-037 campaign-catalog expectation: it expects 20 roots while the current authenticated C022 predecessor closure returns 77, with no expected root missing. Independent review classified the 57-root difference as valid immutable C022 predecessor/acceptance closure and the synthetic expectation as stale; preserve this as FRAMEWORK_VALIDATION_DEBT and do not claim aggregate PASS. That diagnosis also exposed a separate source-free replay gap: the C023 candidate commit was absent from the runner's explicitly authenticated root set. The exact C023 replay now uses its source-free authenticator and includes candidate C; a focused dispatch test passes and confirms C022-only selection still excludes C.

## Current GP-CONFIG-022 exact hardware evidence

GP-CONFIG-022 is DONE after fresh independent review and strict completion of exact tested-source integration I `292f27cf88a9e814b1086bd544378b7e733e25e3`, with genuine parents E `0955f1f1082aadb86f16cf97612294f083321b45` and F `bfec69fd5e176ed9a720780a76ff269c7cc29926`. I changes exactly the seven reviewed production paths, each matching F; separate accepted catalog `ec95a1437c428cefd86c2fc8c6220c50319522b9` preserves C/F/M/tree, earliest reviewed R and exact E/I. The exact UF2 SHA-256 `4f7cf192867f05face39b36e9e295d27bdbd19eac25a1effc38833837ae9a539` / 802816 bytes has owner HEP PASS with no gaps. Nine human rows PASS; static_dynamic remains PARTIAL, STATIC subcase PASS, SHIFT/XWAVE physical N/A under owner direction, and no dynamic physical PASS is claimed. Current ACCEPTED_TRANSITION admission and directly affected both-ABI host checks/231 negatives PASS; known checker-mode and synthetic lifecycle framework failures remain debt, with no full aggregate PASS. MB1 cyan/menu/no keyboard output is expected local UI. Nunchuk NOT_TESTED; root cause UNPROVEN.

## Current GP-CONFIG-021 exact hardware evidence

GP-CONFIG-021 is DONE after independently reviewed and live-published exact tested-source integration `8e5049e5520ab469b435d7368312d644a6f32a51` and separate strict DIRECT_ANCESTRY completion. Genuine source merge `55e2da3d264dcdb89c6d80fae8bab5629a5a662b` preserves source-free HEP E and tested F ancestry; native038 catalog, all238 critical inputs, immutable protocol/result/evidence and UF21d39c0e2c2d675b31ae80962203d8cf2b89286b6370bc54241475861a1c64970/802304bytes correspond exactly. Six physical rowsPASS; display_failure_refusal remains HOST_ONLY / PHYSICAL_NOT_SAFELY_TESTABLE under verified owner directive, with no physical display PASS. 20 corrected actual checksPASS plus retained exactI passes; combinedmodifier011TIMEOUT100 twice remains actualFAIL, its frozen011eightPASS and separate actual014dual30PASS supply concrete component proof. Overall focusedFAIL retained. Seven raw legacy source diagnostics and repaired navigationFAIL retained; native ACCEPTED_TRANSITION and canonical fingerprint MATCH; fresh independent integration review APPROVED. Historical aggregate FAIL/TIMEOUT and HEP synthetic/context failures remain explicit framework debt; no full aggregate PASS, C021 rebuild/retest/device action. All98 other orders and earlier acceptance remain unchanged. Original Config4201/f589317b59b3ab7543cad563e2e0877dc5f491227e6e35777bc732d402bb1480 restored exact immediate/postreboot; physical controller remains accepted017. Same persistent H3 executor evaluated existing022 source conditions and found a genuine CURATION_REQUIRED stop: RGB block11 declares20 populated entries but initializes11, leaving nine counted zero targets also present in owner Config. Required022 zero rejection would refuse source defaults before stored load; defaults are required unchanged. No022 activation or implementation. A default/count and stored-Config compatibility decision is required. Removing zeros makes LF1 cyan; an explicit LF1color0 alternative preserves source-inferred black. Both proposals remain unapplied. No new Planner/Curator/order/fullchat created. Owner test environment remains frozen. The initial2026-10-02 adoption recorded RUNWAY_OK; current machine-derived marker records PLANNING_REQUIRED. NunchukNOT_TESTED; rootcauseUNPROVEN.

GP-CONFIG-017 is DONE after reviewed exact tested-source integration `a9232dd71dbaac888d343227bbdc8f2d66bcb20a` and separate strict DIRECT_ANCESTRY completion. Genuine source merge `3fb0af34ba945641ba8c8be432ea4533f3abee2a` follows source-free HEP E `f886864c44fd1047e670ae3ff35ebc8b1775b43b`; the native035 catalog preserves original C, exact F/M/tree, earliest reviewed R and accepted E. All236 critical source/build inputs equal tested F `5994f1657e45e0883c6c75468a19be7e3b49a72c`. The accepted UF2 remains e68105ff1fa033308ec9761d87260908a1cd145068e73eb2df516e34ee2e0fe5,796672bytes, freshly rehashed. Seven owner-reported GP_CONFIG_017_HW_V1 rows PASS with empty gaps; Mac/XInput satisfies SHIFT/XWAVE actual-host coverage, GC/Switch/WUP-028 and Mac/XInput Ultimate/X1 pass, and original Config4201/f589317b59b3ab7543cad563e2e0877dc5f491227e6e35777bc732d402bb1480 was restored byte-exactly before and after reboot. Initial focused19PASS/navigationFAIL and repaired7metadataPASS both preserve nativeMATCH; the actual failure remains recorded. Fresh independent integration review approves exact source/catalog/correspondence. Historical aggregate FAIL/TIMEOUT and framework debt remain honest; no full aggregate PASS, rebuild or retest. Direct native Switch dynamic RGB and forced null/invalid RGB remain NOT_TESTED; physical null reachability UNKNOWN, root cause UNPROVEN, Nunchuk NOT_TESTED. All98 other orders and accepted014/020 evidence remain unchanged. The same H3 executor next evaluates existing021/038 authority, source conformance and a safely executable rejected-storage test/recovery route. No C021 candidate, device operation or new work order is claimed. The owner test environment stays frozen and untouched. The initial2026-10-02 adoption recorded RUNWAY_OK; the marker at the C017 completion snapshot recorded PLANNING_REQUIRED; the current marker above supersedes it.

GP-CONFIG-017 is HARDWARE_TEST_REQUIRED at exact committed-before-build F `5994f1657e45e0883c6c75468a19be7e3b49a72c`, sole composition parent `a7b8758a4d9d353fcfeb0592cc155b4f50f4f358`, tree `0404687bb795e78f0f607fbad865369578615cff`. Mk6 build, resolved21-role decoder closure and owner-held UF2 custody PASS. Preserved UF2 SHA-256 `e68105ff1fa033308ec9761d87260908a1cd145068e73eb2df516e34ee2e0fe5`, 796672 bytes, locator `local_backups/hardware-artifacts/5994f1657e45e0883c6c75468a19be7e3b49a72c/e68105ff1fa033308ec9761d87260908a1cd145068e73eb2df516e34ee2e0fe5/firmware.uf2`. All15 actual focused checks PASS/nativeMATCH; independent source witnesses verify all1430tracked modes/index/live,236critical==C017 and99queue==strict035DONE. Exact runtime/cache source pins,19prebuild decoder roles and native tracked source/index proof remain unchanged through build/custody. Fresh independent review approves exact source/build/custody/correspondence and conditional staged GP_CONFIG_017_HW_V1. Actual native full aggregate FAIL/AGGREGATE_TIMEOUT/nativeUNAVAILABLE retained with13 outcomes; outer fullnativeMATCH,300/120 unchanged. Unchanged034 synthetic applicability FAIL remains separate honestTier3 debt; additional root prebuild cache-classification FAIL stopped before compilation and remains retained, with exact copied-cache pins/native build integrity and actual decoder proof supplying the final build basis. No fullaggregatePASS or post-cache fullcampaignauthenticatePASS. This canonical handoff has five source-free docs/control-plane paths; candidateHAL remains unmerged. GP-VAL-035 strictDONE `ace41056887ec08616a5c67f026880e1b0d8e81a`; originalC017 `478f438804275f3e0c23e6f36bfd26e34aa343bf` preserved. First owner action: one connection on accepted firmware in normal gameplay mode, model/backend/host/profile/startup/RGB baseline and anomalies. No firmware or Config change yet. Fresh Config/raw backup, safe byte-exact restoration and actual static/SHIFT/XWAVE profiles/expectations precede any mutation; ordinary menu selection persists Config after intentional disconnect/reboot. Required seven physical rows pending; no inherited014 acceptance. All98otherorders and exact014/020PASS unchanged. Persistent H3 reaches hardwarewait and releases solecanonical authority only after reviewed pending publication/liveverification. Existing ownerchain resumes only after actual exact humanHEP PASS. NunchukNOT_TESTED; rootcauseUNPROVEN; physicalnullreachabilityUNKNOWN.

Independent packet0028 curation is complete. Same-base immutable receipt `3020f8bcf7d8e2bcf165b3d6dfefb569bc12397b` and its descendant adoption authorize GP-CONFIG-024/GP-VAL-045 as PREAUTHORIZED/WAITING behind existing023 exact DONE/PASS; no immediate implementation. The [binding source-free adjudication](agent_framework/PORTFOLIO_20261005_0028_CURATOR.md) preserves all97priororders, completed040/KBD/041/019 and frozen014F/artifact/protocol. Direct owner conditional and independently fetched original Glyph/main HayBox bytes select PRESERVE_ORIGINAL_RAW_KEYBOARD_OUTPUT; no transformed-output repair or executable GP-KBD-002 is authorized. Original-input remap/SOCD discrepancies stay truthful; required physical/RC Keyboard rows remain pending. Allthree proposals are consumed, no globalwait accepted, and current marker defines liveness. Existing014->017->021->022->023 chain remains intact; owner hardware worktree is exclusive and was never entered/inspected/polled. Nunchuk NOT_TESTED; root cause UNPROVEN. Earlier characterization summaries retain their completion-time evidence; this current disposition supersedes their unresolved-policy instructions.

GP-VAL-040 is DONE through independently reviewed live source-free integration `7eed931aa04d1dbdddb8ef13431fbe150f5382a7` and separate strict completion correspondence. The finite three-checker/two-host amendment, 64 correspondence tests, 57 actual scope observations and all five current/composed full protected consumers pass; exact Keyboard C/B/tree/raw inventory, five host pins and 28 dependencies are preserved. Native and composed full aggregates remain actual FAIL/incomplete with UNAVAILABLE final canonical proof; missing historical objects and synthetic READY reconstruction without Keyboard ancestry remain Tier-3 framework debt after independent review, with no concrete Tier-1/Tier-2 contradiction or full aggregate PASS claim. Separate preserved Keyboard integration follows this DONE. Current source remains accepted C020; exact C014 F/artifact/protocol stay frozen at hardware wait. No Keyboard policy, device action or physical acceptance is claimed.

GP-KBD-001 characterization is DONE through reviewed exact-C source-free integration `38705460afc7061fbebb71d186ed7b9da7051276` and separate strict completion correspondence after GP-VAL-040 DONE. Original C `4fb7c1e9507547774ff9f55cd7788355648d5d1e`, its five host blobs and 28 dependency pins are preserved; current 236 critical entries remain exact accepted C020. Host 103 observations, 118 identity negatives, five mutants, sanitizer checks and all five protected full consumers pass. Full aggregate FAIL/incomplete and synthetic topology debt remain honest; no full aggregate PASS or hardware acceptance is claimed. The supported ordinary Keyboard path transforms a copy but maps original inputs; that finding still requires a separate bounded repair/disposition packet before release. No SOCD policy, firmware repair or Keyboard exclusion is selected. Same H1 executor continues preserved019/041 as existing authority permits; exact C014 hardware tuple remains frozen.

GP-VAL-041 is DONE after reviewed source-free integration `2279ee1923004cca4b05c9f6ccc3272e810080cb` and separate strict DIRECT_ANCESTRY completion. Its exact21-path finite scope preserves immutable original019 identity/evidence, adds only the two calibration literals to three actual scope calls, and authenticates the separate current proof and exact acceptedF020 source compatibility. Focused correspondence, actual affected consumers, historical/current host proofs and required negatives pass with native fingerprint MATCH; completed bounded source-safety cases retain the earlier combined120-second timeout and diagnostic assertion failure as historical incomplete/failed observations. Global aggregate FAIL/incomplete remains honest Revision3 framework debt; no full aggregate PASS is claimed. Preserved original019 C `fe84db39f2fcdd369d0ae26c1cbb80fd5a15d15d` now has its separately reviewed canonical integration and strict characterization completion recorded below.040/KBDDONE, current236critical and frozen014F/artifact/protocol/pendingstate remain exact. No firmware, naming/Keyboard policy, device or hardware acceptance change. Nunchuk NOT_TESTED; root cause UNPROVEN.

GP-CONFIG-019 characterization is DONE after reviewed exact original-C ancestry integration `732ac4c9be1b683bae49ac8f67ace8ffc2777a6b` and separate strict DIRECT_ANCESTRY completion under GP-VAL-041 DONE. Original C `fe84db39f2fcdd369d0ae26c1cbb80fd5a15d15d`, its four immutable fixture/report/harness/stub files and historical32/12/18 pins are preserved; the current checker is the independently pinned041 overlay. Fresh production host proof passes historical18observations/160negatives and current18original+8valid duplicate/empty-name+12realdecoded-invalid controls with34acceptedF020 inputs and sanitizers. Source-backed ordinary USB name selection can choose the earlier matching profile when valid names duplicate, including controller/Keyboard cases. Physical continuation and controller output remain UNKNOWN. A minimum repair or nonblocking disposition requires separate authority; no naming restriction, firmware repair or release resolution is selected. Prior aggregateFAIL/incomplete and originalfingerprintMISMATCH/UNKNOWN remain historical; the first16-check integration run recorded nativeMISMATCH with causeunproven; only the unchanged-candidate repeat establishes current relevant nativeMATCH.040/KBD/041DONE and frozen014F/artifact/protocol/hardwarepending remain exact. Nunchuk NOT_TESTED; root cause UNPROVEN.

## Current Persistent Campaign

GP-CONFIG-021 is DONE after independently reviewed and live-published exact tested-source integration `8e5049e5520ab469b435d7368312d644a6f32a51` and separate strict DIRECT_ANCESTRY completion. Genuine source merge `55e2da3d264dcdb89c6d80fae8bab5629a5a662b` preserves source-free HEP E and tested F ancestry; native038 catalog, all238 critical inputs, immutable protocol/result/evidence and UF21d39c0e2c2d675b31ae80962203d8cf2b89286b6370bc54241475861a1c64970/802304bytes correspond exactly. Six physical rowsPASS; display_failure_refusal remains HOST_ONLY / PHYSICAL_NOT_SAFELY_TESTABLE under verified owner directive, with no physical display PASS. 20 corrected actual checksPASS plus retained exactI passes; combinedmodifier011TIMEOUT100 twice remains actualFAIL, its frozen011eightPASS and separate actual014dual30PASS supply concrete component proof. Overall focusedFAIL retained. Seven raw legacy source diagnostics and repaired navigationFAIL retained; native ACCEPTED_TRANSITION and canonical fingerprint MATCH; fresh independent integration review APPROVED. Historical aggregate FAIL/TIMEOUT and HEP synthetic/context failures remain explicit framework debt; no full aggregate PASS, C021 rebuild/retest/device action. All98 other orders and earlier acceptance remain unchanged. Original Config4201/f589317b59b3ab7543cad563e2e0877dc5f491227e6e35777bc732d402bb1480 restored exact immediate/postreboot; physical controller remains accepted017. Same persistent H3 executor evaluated existing022 source conditions and found a genuine CURATION_REQUIRED stop: RGB block11 declares20 populated entries but initializes11, leaving nine counted zero targets also present in owner Config. Required022 zero rejection would refuse source defaults before stored load; defaults are required unchanged. No022 activation or implementation. A default/count and stored-Config compatibility decision is required. Removing zeros makes LF1 cyan; an explicit LF1color0 alternative preserves source-inferred black. Both proposals remain unapplied. No new Planner/Curator/order/fullchat created. Owner test environment remains frozen. The initial2026-10-02 adoption recorded RUNWAY_OK; current machine-derived marker records PLANNING_REQUIRED. NunchukNOT_TESTED; rootcauseUNPROVEN.

## Historical GP-CONFIG-014 Candidate Handoff at5205ba5

Exact candidate `a3664be5354ec4253122eb2e738e70e5dfdb9ccc`, tree `287732689ce5ef069db72148a78926f4f5376ea0`, is published and independently approved on `codex/gp-config-014-current-capacity`, with sole direct live-verified base `8b8e45b17a5670bbf983360faf87bdf9d6b50ce2`. Its ten-path inventory contains only the two exact adopted production repairs and eight proof/metadata paths. Both enum layouts pass all 30 sanitizer cases and negative controls; ten actual focused/affected checks pass. At that historical handoff fifteen actual safety checks remained unpassed at the named GP-VAL-034 contract; full aggregate PASS is not claimed and no gate is waived. At5205ba5 the queue recorded C014 REVIEW and GP-VAL-034 PREAUTHORIZED/ACTIVATABLE; the later7911692 source-free batch adoption mechanically promoted034 to READY. The canonical handoff is source-free; candidate firmware is unmerged. Those historical pre034 instructions are superseded by the current strictDONE paragraph above. C014 hardware acceptance is PENDING, build NOT_RUN, artifact NONE. Existing C020/037 exact DONE/PASS and all other 95 orders remain unchanged. The owner has resumed isolated H1 branch work; Nunchuk NOT_TESTED and root cause UNPROVEN.

## Current Post-C020 Revision-3 Policy

The bounded owner-directed control-plane pass implements GLYPH-UD-027 and
transport-only GLYPH-UD-028 in the active authorization, supervisor,
Planner/Curator, scheduled-role and hardware contracts. Tier 1 always blocks;
Tier 2 blocks when directly affected; Tier 3 FAIL/incomplete remains honest
FRAMEWORK_VALIDATION_DEBT unless it reveals a concrete safety contradiction.
Required exact source/build/artifact/custody/review/Config/human hardware gates
are unchanged. Source-free R -> E -> I retains immutable E and genuine I catalog.
Future GP-VAL needs UNPROVEN_SAFETY_FACT and the bounded successor contract;
this pass creates no new order and rewrites no historical queue or DONE record.
Production runner, 300/120 deadlines, cancellation, resources and isolation
are unchanged; GP-VAL-011 stays OWNER_DEFERRED / NONEXECUTABLE.

At the completed owner-directed pass all 97 structured orders were preserved.
The separate GP-CONFIG-014 cycle has now verified its source/default/schema/decoder
annex, generated extent 20, finite intervening deltas and absence of pending failure.
The machine queue/marker records its mechanical activation; fresh C014 remains
the output, not a prerequisite;
then its named GP-VAL-034 successor and all build/custody/review/human PASS gates
remain. The completed owner-directed policy pass did not activate H3 work; the separate014 cycle records its own activation. The unchanged runway
marker defines executable supply. The owner has resumed isolated H1 branch work; Nunchuk is NOT_TESTED and root cause
UNPROVEN. The daemon resumes only the next already-authorized release step
after this bounded pass is reviewed, published and live-verified.

The C020/044 summaries below record the preceding lifecycle, not a request to
repeat completed work, rebuild or physically retest.


GP-CONFIG-020 is DONE after reviewed live integration `a59c62793c52130612f39558b7c7e5a70a8c8cf4` and separate strict DIRECT_ANCESTRY completion correspondence under GLYPH-UD-027 Revision 3. Tested source merge `bce59d34bcb6b4158a5f755293f20102c7a0abb9` follows source-free HEP evidence E `6b36d99b0624047558ed8f9ede83dcaee78e72a9`; the GP-VAL-043 catalog preserves reviewed R, earliest E and that merge. Exact tested F remains `7db4f447d5e796367071b7143fa6c9274c70ae5e`, tree `4b5b63ce56219a508e2b71745438a609dd5661c3`, UF2 SHA-256 `7743fcbe3d71ec4159e6da5026a1b4560cbbef4d1654cb80b8907fcce344b500`, 796160 bytes. All 24 focused/affected checks and required negative controls pass; fresh independent Sol review approves the exact integration. Source, build inputs, protocol and hardware evidence stay byte-exact. The queue preserves PASS with empty gaps and every other order. HEP PASS is owner-reported GC and Mac XInput evidence; pre/post persisted Config remains exactly 4201 bytes, SHA-256 `f589317b59b3ab7543cad563e2e0877dc5f491227e6e35777bc732d402bb1480`. Invalid-binding physical submission remains HOST_ONLY/NOT_TESTED. Existing aggregate FAIL/incomplete and ignored Finder/TinyUSB metadata failures remain framework debt; no full aggregate PASS is claimed. The owner has resumed isolated H1 branch work, Nunchuk remains NOT_TESTED and root cause remains unproven. The post-C020 Revision 3 control-plane pass is complete; the current C014 handoff above defines the next daemon action.

Status label: CURRENT.

Read this as the current forward plan, not as a full history. Historical
diagnostics and failed branches are preserved through `docs/archive/README.md`
and `docs/calibration/INDEX.md`.

## Current Baseline

<!-- current-runway:start -->
{"ready_ids":[],"immediate_ready":0,"recorded_preauthorized":0,"mechanically_activatable_preauthorized":0,"invalidated_preauthorized":0,"hardware_pending":1,"effective_authorized_runway":0,"target_effective_authorized_runway":4,"primary_liveness":"PLANNING_REQUIRED","global_evidence_wait_supported":false}
<!-- current-runway:end -->

<!-- current-runway-summary:start -->
Ready IDs: (none)
Immediate Ready: 0
Recorded Preauthorized: 0
Mechanically activatable Preauthorized: 0
Invalidated Preauthorized: 0
Hardware-pending: 1
Effective authorized runway: 0
Target effective authorized runway: 4
Primary liveness: PLANNING_REQUIRED
<!-- current-runway-summary:end -->

GP-VAL-040 scope event is resolved by the 2026-10-03 post-opening Curator receipt and finite three-checker/two-host-literal amendment. Separate GP-VAL-040 implementation, composed scope/mode/identity regression proof, full affected aggregate, independent review and strict DONE remain required before preserved KBD resumption. No implementation, Keyboard repair or hardware acceptance is claimed. Exact candidate `4fb7c1e9507547774ff9f55cd7788355648d5d1e` remains unmerged; prior recovery MATCH and original fingerprint-failure UNKNOWN records are preserved. At that GP-VAL-040 adoption, C020/037, USB023/042 and GLYPH-UD-026 were unchanged. GP-VAL-037 is DONE through reviewed source-free integration `caf0718472c7752c78838be6f1d48b56932d90b9` and later strict completion correspondence. Exact campaign argument validation, candidate and accepted-source proofs, immutable review/artifact/processor chronology, accepted-history preservation and finite accepted metadata scope all passed current/historical and full isolated phase validation. Accepted-transition test records existed only in disposable test repositories and establish no controller acceptance. Original C020 `256bf44cea71f6d5c87aa1675c8dac9f6b79259f` (parent `3dac79dac4eefcf832510817e8cb5ecd6a27f219`, tree `45831eeb88ece9c8b293e2e819ee5ecb362b64ec`) remains preserved and unmerged. Actual Mk6 F `0a5dd751c391198140ed146853a69fc825d902c7` failed compile at false Button width4 assertions; no UF2 or hardware result. Curator1256 receipt `5a82aa06e116cb8c8580cee87a55f1ea98f406cb` resolves that external build stop with a bounded new ABI repair attempt and separate GP-VAL-043 mechanical governance successor, while preserving037 strict DONE. The adoption defines authorization; its receipt did not claim implementation or build acceptance. New clean C_R `3138ade526cabde23a0abedcb94acae8512579d1` (direct adopted B_R `0f7fe50b3b5f385397a9737bc4c0a50ddda683c8`, tree `67a4edd29bcd4c0adfd3ea52790d9a31293f6036`) is independently reviewed and published with exact eleven-path inventory, dual ABI host PASS and postcommit actual Mk6 object-only PASS. GP-VAL-043 is DONE through reviewed source-free integration `774f2fa2ba397fe3f9cdaf8c92c36ec4f11f9718` and later strict completion correspondence. The separate finite contract authenticates exact repaired C020, preserves original037 authority and history, and passes four isolated validation phases with canonical proof MATCH. Synthetic acceptance establishes no controller result. At the historical F_R handoff, C020 was HARDWARE_TEST_REQUIRED at exact built F_R `7db4f447d5e796367071b7143fa6c9274c70ae5e` (sole parent `de36d24422a67e8be7992217856c76e8420a71f6`, tree `4b5b63ce56219a508e2b71745438a609dd5661c3`) with 796160-byte UF2 SHA-256 `7743fcbe3d71ec4159e6da5026a1b4560cbbef4d1654cb80b8907fcce344b500` preserved under `local_backups/hardware-artifacts/7db4f447d5e796367071b7143fa6c9274c70ae5e/7743fcbe3d71ec4159e6da5026a1b4560cbbef4d1654cb80b8907fcce344b500/firmware.uf2`. The Mk6 build passed (RAM 78880/262144, flash 385984/1568768), resolved 21-role decoder closure matched, and the exact source/build/custody/protocol received fresh independent review. First 46-check isolated aggregate failed its canonical-fingerprint gate for an unknown reason; bounded repeat passed 46/46 with MATCH and zero before/after snapshot changes. Canonical firmware source is unchanged. Complete exact human GP_CONFIG_020_HW_V1 evidence and independent processor/reviewer PASS are preserved in unapproved source-free draft `84e999693c5ef058c3a116c1632baa818add6ddb`; the original draft publication failed because its guard demanded I at required preintegration E. The earlier synthetic phase test omitted standalone E; GP-VAL-044 directly tests that checkpoint. GP-VAL-044 is DONE through reviewed source-free integration `6823da0c8219dc93a404906fe1be3aaeeb3736d5` and later strict completion correspondence under direct owner GLYPH-UD-027. Exact original implementation `d6fbbbf083c385d7cdfa82627ea2184bb9ded19e` and supplemental reviewed implementation `9550cb0dd27c943ebb5f7b5ccdc812a50efb7de1` authenticate SOURCE_FREE_PROCESSOR E separately from accepted source I. Standalone E, E descendant, synthetic I and accepted descendant each passed all fifteen actual consumers; focused negatives, relevant history/correspondence and frozen snapshots passed. New exact committed owner-record allowance passed baseline/E/I direct regressions. Current integration consumers passed in an exact independent committed checkout with full native fingerprint MATCH; original tracked/index/ref/byte snapshot MATCH, but original full native fingerprint is UNAVAILABLE due to a pre-existing ignored TinyUSB dependency directory (untouched). Full phase aggregates are not claimed complete: original nested-preflight FAIL, bounded 300-second timeout/incomplete and later 307.80-second 45/46 diagnostic FAIL remain nonblocking FRAMEWORK_VALIDATION_DEBT under Revision-3, with unknown cause, not PASS. Recursive validation cost, duplicated topology, validator coupling, repeated Git-object proof and ignored-directory enumeration remain debt; production 300/120 limits and otherwise deferred GP-VAL-011 are unchanged. Synthetic fixtures confer no human acceptance. Separate HEP must now resume preserved complete physical observations with no physical retest or rebuild, independently classify exact C020 F/artifact/protocol/rows/gaps and publish source-free E; only then separate tested C020 source integration and strict DONE may follow. At044 completion, canonical C020 remained HARDWARE_TEST_REQUIRED with unchanged identity/result/gaps; no hardware PASS, source integration or C020 DONE was published by044. Old failed evidence draft and reports remain immutable;037/043 DONE and all96 other orders are preserved. The owner has resumed isolated H1 branch work; Nunchuk remains NOT_TESTED and root cause remains unproven. Broad Revision-3 control-plane simplification is deferred until C020 DONE. The queue/markers define executability. After reviewed source-free044 integration and strict DONE, separate HEP resumes the preserved exact evidence on fresh canonical and publishes validated source-free E; only then separate C020 source integration may publish I/catalog and strict DONE. No physical retest or rebuilt artifact is requested. At044 completion, canonical020 hardware-pending identity/result fields stayed exact;037/043 DONE, all96 prior orders, owner directions and paused040/KBD remain preserved. Original037 and separate043 DONE histories remain preserved; wrong-context synthetic failure stays historical. All94 unrelated orders, KBD/040/019 supply and owner directions are unchanged. Preserved KBD `4fb7c1e9507547774ff9f55cd7788355648d5d1e` and GP-VAL-040 ACTIVATABLE authority remain unchanged. Nunchuk remains NOT_TESTED and root cause remains unproven.

GP-VAL-036 is `DONE` through exact source-free correspondence. GP-CONFIG-013 is now `DONE` through integration `161dfcf1003f822f5f83014e8b10f426265acb6c` and strict completion correspondence. Its characterization establishes that a missing or invalid USB default can leave the production local destination unwritten before downstream `backend_id` use in source-supported USB paths. This is a source-level safety finding; runtime outcome and physical behavior remain UNKNOWN. GLYPH-UD-026 now settles required one-based index rejection without fallback/type policy. Curator 1701 appends gated GP-CONFIG-023/GP-VAL-042 after 022/039 exact DONE/PASS; no new source or physical acceptance is claimed. The earlier rejected C020/VAL037 handoff remains historical; the new source-free handoff supersedes its pending status.



GP-CONFIG-012 and GP-VAL-033 retain exact completed H1 evidence. The 2026-10-02 Curator adoption supersedes the prior correspondence/protected-path REVIEW stops for candidate creation and establishes the serialized safety campaign plus independent Keyboard and USB-menu characterization. The machine-derived marker defines executability. Governance successors authenticate future candidate identities finitely; historical evidence and every build/hardware gate remain intact. GP-CONFIG-021 is narrowed to operation refusal on stored rejection or ambiguous storage failure, preserving the file and bypassing normal reports and save-capable construction. The OLED warning is supplementary and never treated as physical acknowledgment. GP-REL-001 retains substantive dependencies, GP-VAL-011 remains owner-deferred, Nunchuk remains NOT_TESTED and root cause remains unproven.

GP-VAL-032 is DONE after a clean 41-of-41 aggregate with canonical proof
MATCH, current and historical GP-CONFIG-010 semantic proofs, bounded local
historical-object adversarial tests, and independent review. GP-PROV-014
retains its preserved candidate and required full aggregate. All other
GP-VAL-011 work remains deferred under GLYPH-UD-013.

GP-PROV-014 is DONE after independent review and a clean 42-of-42 full
aggregate with canonical proof MATCH on the preserved, reconciled candidate.
Its decoder closure is one observed Nanopb 0.4.92 snapshot. Independent replay
in a reduced-object clone found that GP-CONFIG-010's historical `git diff`
index abbreviation changes its textual proof hash despite an identical patch
body; the recorded 42-of-42 result is checkout-specific. GP-CONFIG-012/013
were evidence gated at that publication, and other GP-VAL-011 work remains deferred.

GP-VAL-029 is DONE: the current semantic checker now proves accepted mode-selection and 28-table bytes on reviewed descendants; its historical candidate proof remains separate. At GP-VAL-029 publication, the full aggregate still had independent capacity, config-menu source drift, prebuild identity, and semantics bridge failures.

GP-VAL-030 is DONE: the prebuild self-test now sets Git identity only in its temporary repositories and passes with system and global Git config disabled. The aggregate still fails capacity, config-menu source drift, and semantics bridge checks; production builder behavior is unchanged.

GP-VAL-031 is DONE: the current semantics bridge fixtures bind the exact current extractor digest after bounded old/current equivalence proof.

GP-VAL-028 is DONE: an authenticated tracked Nanopb 0.4.9.2 generated header makes the GP-CONFIG-010 capacity checker run from a clean checkout. GP-CONFIG-016 subsequently completed a clean 41-of-41 aggregate with canonical proof MATCH and independent review; its NeoPixel null result is bounded host evidence with physical reachability UNKNOWN. The historical tested-artifact package identity remains UNKNOWN.

GP-CONFIG-010 is `DONE`. Exact tested integration candidate `1c0ff22646729d26d45eacb4b8322c5baea7de48`, based on `22c639c31ea7006c18a29ec2693c8b18ff688ed4`, entered canonical through merge `50a6357eddf0d9c83d31233666c451806fb1f424`; narrow completion-control commit `7ca129e218b292c0aa64b38577848dd8b63a4c66` added only the three exact source-free protocol/result/evidence paths to the finite correspondence inventory. The physically passed artifact remains the preserved 791552-byte UF2 `4312f6a64fd1009e231aab2015e3ce67f862abd88a8ea31cd545db0e91e27476`. Required 13-profile capacity/reconnect checks, exact owner Config restoration, all nine GP-X1-002 rows, ordinary sanity, and final reconnect passed with empty evidence gaps. Original candidate `f4771e17430fd1ea3f1e3e5339a83dfe648290a3`, UF2 `9be230cdce6b6ce0b97941da920ec8f043ff98c174ffb126cfcc654ad599209a`, and immutable PASS remain distinct historical evidence. GP-VAL-015/027 retain critical precedence and unknown-path fail-closed behavior. The prior frozen-logo event remains unexplained and did not recur. The 2026-09-29 Curator receipt independently replaced the obsolete GP-CONFIG-012/013 evidence gates with exact 0.4.9.2-bound H1 orders, authorized the narrow GP-CONFIG-014 capacity repair and GP-CONFIG-017 RGB ordering repair, and kept valid same-session custom-mode replacement semantics separately USER_DECISION_GATED as GP-CONFIG-018. GP-CONFIG-015 remains RESEARCH_GATED. GP-VAL-011 remains deferred and GP-HW-002 remains research gated. Nunchuk remains NOT_TESTED and root cause remains unproven.
`GP-VAL-008` is complete as an offline current-X1 correspondence lane at
`63616108477bff72e1cda49572a56601782bac3b`; no firmware, build, artifact,
device, or hardware action occurred. Pushed recovery tip
`2b734b26439e9028717becf0010e345cb5efce6c` failed independent review and is
not mergeable; `GP-SRC-003` now requires prepared schema v2 with carried
normalized input and deterministic artifact/manifest regeneration.
`GP-PROV-005` is DONE after bounded `glyph_nuker` source-lineage research;
source lineage, purpose, byte transformation, build recipe, reproducibility,
safety, artifact acceptance, and hardware remain UNKNOWN. None may
change pins, build inputs, workflows, artifacts, or runtime behavior.
`GP-AUTH-001` remains historical authority provenance; the accepted current
`kX1Table` record is the exact hardware-validated offset-41 overlay.
`GP-CONFIG-002` is invalidated and no
official-configurator evidence is awaited.

`GP-CONFIG-005` is complete after the reviewed GP-VAL-015 general H1
correspondence repair and exact-candidate integration
`4e50be81716117022318d8dcdc7aa60c4390b605`. The original candidate/artifact
hardware PASS remains pinned; the earlier `INCONCLUSIVE_PERSISTENCE_EVENT`
remains historical and separate. Focused gates, build and independent review
passed, with strict DONE correspondence published after live integration.
No atomic persistence, power-loss, rollback, recovery, GET_CONFIG live-RAM,
Nunchuk, unrelated-path or root-cause claim is created. The integration build
is build proof only. At that historical completion publication no executable
item remained; the later 2050 packet supersedes that supply state. Deferred
GP-VAL-011 is not executable.

`GP-X1-001` is `DONE`. Exact candidate
`74ae24364b84520d4e0e39240beb9867653cc7b9` and UF2 SHA-256
`5fadd3d7e82e629fbccd41fac868312b07b01e39d2ef0a0a98a06d649ae28254`
received Revision-2 hardware PASS for the bounded sole/non-mode X1 offset-41
scope and entered `configurator` through exact-candidate integration commit
`1597c01b416b6aa697d73efc7d2c2b3695dc3e5c`. Strict completion
correspondence is published. Nunchuk remains NOT_TESTED and root cause remains
unproven.

Runtime-config validation stabilization uses a deterministic repository-wide
checker census together with a curated runtime-config validation manifest. The
census detects checker-set drift mechanically; the curated manifest retains
the detailed current validation dependency graph and explicit evidence/unsafe
exclusions. This creates no production authority or hardware claim.

The official-configurator direction is retired historical evidence at
`tools/check_glyph_official_configurator_validation.py`. The official app is
not a product/development dependency, no operator capture is required, the
older compatibility chain is historical-only, and external-remapper evidence
remains quarantined.

The current known-good firmware state is the latest Y2 layout source-owned port
merged into `configurator` after HARDWARE_PASS. The implementation lineage is
`runtime-config-latest-y2-layout-source-owned-port`, and the preserved hardware
result branch is
`runtime-config-latest-y2-layout-source-owned-port-hardware-result`.

The result is merge-approved after hardware PASS. The accepted user report is
"everything works, all usual tests pass, including Up+A and Down+A". Active
RuntimeConfigView selection remains unchanged, RuntimeConfigView replacement is
not used, generated active wrapper is not used, `candidate.view` is not active,
RAM-backed active table publication is not used, root cause remains unproven,
and Nunchuk remains NOT_TESTED.

These pre-Revision-2 hardware reports are preserved operational evidence for
the already-merged baseline. Any unrecorded candidate Git SHA or artifact
SHA-256 is `UNKNOWN`; legacy acceptance cannot satisfy, transfer to, or be
reused for a new/rebuilt candidate under the exact-snapshot gate.

Alternative B generated-table aliasing is now hardware-passed for candidate
commit `ee5fd35c4ce00e31d9a00905c771699ad17517b9` when it preserves the
existing active `RuntimeConfigView` publication path through
`&kSourceOwnedCurrentBaselineRuntimeConfig`, `GetActiveRuntimeConfigState()`,
and `ResolveActiveRuntimeConfig()`. This does not validate runtime-loaded
profiles, device-write flows, C/D/E active-publication paths, Nunchuk, or root
cause.

## Phase 0 - Preserve Current Source-Owned Firmware Baseline

Status: `CURRENT_BASELINE`.

Goal: preserve the known-good source-owned table/routing path and keep current
checkers aligned with the latest Y2 layout HARDWARE_PASS.

Next concrete action: keep `docs/AGENT_CONTEXT.md`,
`docs/runtime_config/IMPLEMENTATION_BOUNDARY.md`, and the latest Y2 layout
checker current when evidence changes.

Stop conditions: unclear hardware scope, any new nunchuk claim, any root-cause
claim, or any behavior-changing firmware edit without hardware gate.

## Phase 1 - Source-Owned Realization Generator

Status: `READY_FOR_ENGINEERING_DESIGN`.

Goal: turn neutral/profile intent into generated source-owned tables/routing
source that can be reviewed, built, and hardware-tested through the existing
source-owned active path.

Next concrete action: harden the source-owned realization generator and its
fixtures/checkers while keeping output as reviewable source artifacts.
Current safe queue after the generator/checker hardening:
- keep the offline `--emit-from-layout-spec` smoke command documented;
- preserve branch-independent checker coverage for the generated-source-owned
  lane;
- keep the offline coordinate-native-to-source-owned layout-spec bridge
  converter checked and explicitly offline-only;
- keep the offline coordinate-native pipeline packaging commands
  (`--check-offline-pipeline`, `--check-offline-artifact-bundle-manifest`, and
  `--check-offline-export-package`) aligned with their fixtures;
- add an inert generated-source-owned artifact index only if future generator
  outputs need a stable catalog.
- keep the candidate-prep wrapper and checker aligned with non-mutating dry-run
  plans and fail-closed refusal of unauthorized writes to the active
  Alternative B table-content header.
The candidate-generation diff diagnosis for the inert layout-spec fixture is
`TABLE_CONTENT_DIFFERENT`, with the candidate profile name and 26 table
records drifting from the current source-owned baseline while `kY2Table` and
`kTilt3Table` remain source-aligned.
The generated canonical-grid candidate at
`e643017c1577c9ca2b94581fa6f18c0dfb1bac9b` is now HARDWARE_FAIL and must not
merge. The failure concerns generated table content, not the already
hardware-passed Alternative B alias mechanism when source-aligned table
content preserves the existing active publication path.

Current generated-source-owned packets in scope:
`generated_source_owned_realization_design.md`,
`fixtures/generated_source_owned_realization_design.json`,
`generated_source_owned_schema_scaffold.md`,
`generated_source_owned_generator_contract.md`,
`generated_source_owned_layout_spec.md`,
`generated_source_owned_artifact_install.md`, and
`generated_source_owned_baseline_artifact.md`.
Current docs/checker addendum:
`docs/runtime_config/runtime_config_activation_alternatives_a_f.md` and
`tools/check_glyph_runtime_config_activation_alternatives.py` harden claim
language across A-F activation comparisons without approving any runtime path.
The same addendum keeps the current lane blocked before active behavior until a
selected activation strategy is implemented and hardware-gated.
- Next docs/tools detail: `docs/runtime_config/source_owned_table_symbol_map.md`
  plus `tools/check_glyph_source_owned_table_symbol_map.py` for the Alternative
  B alias/replacement boundary.
- The source-authority intake workflow may record explicit human ownership and
  approval before generator v2 emission, but remains offline-only and cannot
  create a production candidate or hardware claim.
Generator lane references in scope:
`generated_source_owned_generator_input.example.json`,
`fixtures/generated_source_owned_layout_spec.example.json`,
`fixtures/generated_source_owned_layout_spec.json`,
`--emit-current-source-owned-baseline`,
the explicit `--emit-from-layout-spec` packet-input mode,
`generated_outputs/generated_source_owned_runtime_config.example.hpp`, and
`tools/generate_source_owned_runtime_config.py`.
The install wrapper `tools/install_generated_source_owned_runtime_config.py`
uses `--from-layout-spec`, `--from-generated-output`, and `--dry-run` to preview
or write only the inert `GeneratedRuntimeConfigArtifact.example.hpp` path. It
rejects `GeneratedRuntimeConfigBaseline.current.hpp`, which remains active
compile-time table-content source through `UltimateIdentityRuntimeTables.hpp`.
`GP-SRC-001` completed that fail-closed classification and write guardrail.
The candidate-prep wrapper `tools/prepare_source_owned_candidate_branch.py`
adds a dry-run plan for
`runtime-config-install-workflow-candidate-generation`. Its default plan is
non-mutating, while explicit `--write-source` is restricted to the inert
example artifact path and rejects the active table-content header; that route
creates no current production authority.
Next safe implementation branch should focus on overlay/preserve
candidate-generation semantics and checker enforcement: full replacement must
specify every active table, overlay/preserve must copy unspecified tables from
the current source-owned baseline, and partial input without that policy must
be rejected.
That contract is now implemented by the standalone overlay generator,
semantic comparator, and negative-corpus checker. The current example/layout-
spec input still has no explicit ownership declaration and is therefore a
`SOURCE_AUTHORITY_BLOCKER`, not a hardware candidate.

The complete generator-mode cycle is now complete as offline tooling in
`tools/source_owned_generator_modes.py` and its CLI/checker. The three modes,
explicit provenance, source-derived baseline identity, deterministic artifact
and manifest digests, preparation/install gates, stable exit codes, migration
refusal for ambiguous legacy input, and fixture-backed regression matrix are
implemented. This does not authorize a production profile, create a hardware
candidate, or change active source. The next blocker is an explicit
source-authorized owned-table set and replacement content. The former 27-table
literal-body replacement contract is SUPERSEDED historical evidence; current
28-table baseline extraction, generator modes, and source-authority intake are
authoritative. The subsequent X1 pilot approves production ownership of only
`kX1Table` with its exact matching baseline values; it creates no active byte
delta or hardware candidate and approves no other table.
The inert proof report is
`docs/runtime_config/generated_source_owned_overlay_preserve_proof_2026-07-19.md`.
The normal generator input now requires `layout_spec`, so spec-less JSON is
rejected.
Related fixtures in scope:
`fixtures/generated_source_owned_schema_scaffold.json`,
`fixtures/generated_source_owned_generator_contract.json`,
`fixtures/generated_source_owned_layout_spec.json`,
`fixtures/generated_source_owned_artifact_install.json`, and
`fixtures/generated_source_owned_baseline_artifact.json`.

Boundary: this phase may generate source text or docs fixtures, but it must not
replace the active RuntimeConfigView, publish `candidate.view`, publish
RAM-backed active table storage, introduce runtime-loaded config, or add
storage/write/flashing paths. The declarative layout spec mirror stays inert
and only validates the current source-owned baseline shape. Future
implementation must be hardware-gated if active source selection behavior
changes.

Generated `RuntimeConfigView` wrappers, `candidate.view`, and RAM-backed active
storage remain not wired active. The generated baseline header is different:
it already supplies the active compile-time table bodies through the
source-owned include chain while preserving the existing source-owned active
publication path. The source-aligned Alternative B alias shape has historical
hardware PASS, but any new table-byte content needs its own source authority,
canonical build, exact candidate/artifact identity, and hardware PASS. The
source-owned active-state preselection `HARDWARE_PASS` evidence, source-owned
active-state `HARDWARE_PASS` evidence, and active-storage `HARDWARE_FAIL`
evidence remain distinct. The phrases "generated tables not wired active",
	"future hardware gate required before generated source-owned tables are
	selected active for a behavior-changing candidate" remains the current
	behavior-change gate; `GP-SRC-001` completed the inert/example quarantine,
	and it is not a claim that the included current table-content header is
	inert.
Nunchuk `NOT_TESTED`.
The candidate-generation diff diagnosis remains hardware-candidate material
because table contents differ rather than formatting alone.

## Phase 2 - Coordinate-Native Runtime Profile Contract Scaffolding

This section describes the legacy generic scaffold only; implemented native
Ultimate/ProfileStore capabilities are described above. It is not the current
full-package product priority.

Status: `READY_FOR_ENGINEERING_DESIGN`, implementation deferred.

Goal: design coordinate-native runtime profile contract scaffolding around the
primitive `active role/modifier state + resolved direction key 1..9 -> exact
raw coordinate`, including neutral 5, full 9-way asymmetry, explicit
routing/sublayers/priorities, and deterministic selection semantics.

Current v0 production remains source-owned firmware generation as v0 until a
coordinate-native runtime profile has separate design, source authority, build
proof, and hardware proof.

Current contract scaffold packet:
`docs/runtime_config/coordinate_native_runtime_profile_contract.md` with
`docs/runtime_config/fixtures/coordinate_native_runtime_profile_contract.json`.
The packet now includes machine-readable input-state, tie, missing-table, side-
effect merge, and trace/explanation rules plus annotated future dry-run
examples.

Current repo-enforced tooling for this lane includes:

- `python3 tools/check_glyph_coordinate_native_runtime_profile_contract.py`
- `python3 tools/check_glyph_coordinate_native_runtime_profile_contract.py --validate-profile <path>`
- `python3 tools/check_glyph_coordinate_native_runtime_profile_contract.py --check-negative-fixtures`

The source-owned Y2 layout HARDWARE_PASS and prior active-publication
HARDWARE_FAIL evidence are the evidence base for this plan. The future target
is a coordinate-native runtime profile. Browser/protobuf/persistence as future
infrastructure is likely solvable, but the neutral app-owned profile remains
canonical and firmware-independent. Firmware should not own game semantics.
The Y2-inspired sketch now has fixture-backed offline dry-run coverage for the
neutral, cardinal, diagonal, and Tilt3-aligned coordinate paths, tied to the
current source-backed Y2/Tilt3 evidence and still kept offline-only.

The offline dry-run evaluator for this lane is now implemented as tooling only:
`tools/dry_run_coordinate_native_runtime_profile.py` with fixture-backed
positive and negative cases under `docs/runtime_config/fixtures/`. The
generated result is not loaded by firmware, runtime-loaded config remains not
implemented, and there is no WebSerial/device write, no persistence/storage,
no flashing automation, and no active RuntimeConfigView publication.

Stop conditions: runtime-loaded profile claims, active publication changes,
neutral profile schema changes, or game-semantic claims without explicit
approval and source authority.

Next safe queue: keep the invalid corpus and standalone validator aligned with
the contract text; keep the deterministic selection semantics and
`future_dry_run_examples` annotations aligned; keep the offline dry-run
evaluator and checker-driven fixture corpus aligned. The offline resolver
runtime path remains a future implementation task, but its selection contract
is now documented and checker-enforced.

## Phase 3 - Future Browser/Protobuf/Persistence Backend

Status: `FUTURE_PHASE` for the legacy generic coordinate-native lane. Its
Ultimate-profile persistence direction is superseded by the completed native store
baseline above; the current full-package product sequence is milestones A–F.

Goal: after the runtime model exists, design browser/protobuf/persistence
backend infrastructure for moving a bounded runtime profile safely.

Next concrete action: none until the coordinate-native runtime profile design is
reviewed and a hardware-proof strategy exists.

Boundary: this legacy generic lane adds no WebSerial/device write, protobuf
binary write, persistent storage or flashing. Accepted native ProfileStore and
Senscope G4/G5/G6 capabilities above are distinct. This roadmap approves no new operations.

## Archived Diagnostics

Archived failed implementation diagnostics remain important evidence, but they
are not current work. Start from `docs/archive/README.md` for the concise map,
then open the original packets only when needed.
