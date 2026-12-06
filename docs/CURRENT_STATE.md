# Glyph Current State

<!-- current-state-v1:start -->
## Current snapshot

Canonical branch: **configurator**. Guarded Apply source integration is **COMPLETE**.
Each physical qualification below belongs to its tested source and retained
artifact. Obtain the current branch tip from live Git.

| Selected first-beta tested identity | Value |
| --- | --- |
| Source commit | `dcf6e29589f558a95c021bef491578f87e41750f` |
| Source tree | `a7731388430ea70dbe666298953795f4018069b0` |
| Retained UF2 SHA-256 | `2c77e2b7e50af2fd3b516d1ee7d0b8a67bcf992d6fcf0e3109a837422740cd42` |
| Retained UF2 size | 1,325,568 bytes |

Build evidence is the separate descendant
`ebde1447f5cf348b3af82240ebd95445b44cb888`. Acceptance and later documentation
commits are not the build source. A rebuild or CI build does not inherit physical
acceptance of the retained UF2.

## Qualification scope

| Route or feature | Selected physical status |
| --- | --- |
| Windows XInput / joy.cpl | PASS, selected owner-reported identity and controls |
| Original Switch USB / Ultimate | PASS, selected packet |
| GameCube through actual adapter / original Switch / Ultimate | PASS, selected packet; exact adapter model UNKNOWN |
| Config and all 27 stored profiles | PASS, API-visible preservation; normal reconnect owner-reported |
| DInput | N/A, no selected beta profile exposes this route |
| Browser Gamepad API / JoyCheck | NOT_QUALIFIED, discrepancy unresolved |
| Keyboard | DEFERRED / NOT_TESTED for this packet |
| Switch 2 | OUT_OF_SCOPE / NOT_TESTED |
| Nunchuk | NOT_TESTED |
| Fresh Install / recovery hardening | DEFERRED / UNQUALIFIED |

The curated [hardware acceptance](history/HARDWARE_ACCEPTANCE.md) owns scope and
limitations; [source lineage](history/SOURCE_LINEAGE.md) records exact source,
build and acceptance correspondence. Preservation compares the 368-byte Config, ordered
27-entry directory and raw wrappers through the API. It does not prove raw-flash
equality or a later raw post-reboot comparison. Unit continuity is owner-reported;
a globally unique unit identity is UNKNOWN. No broader mode, modifier, adapter or
browser qualification follows. Root cause of the browser discrepancy remains
UNPROVEN. Focused host proof and historical aggregate failures remain distinct;
no full aggregate PASS is claimed.

## Guarded Apply on Mk6

Configurator protocol 4 supports saving a default for one connection backend
and saving the complete managed profile order. Each operation has its own
capability bit. A host can run both in one Apply session using separate commits
and a fresh snapshot after the first save. After reconnect, the host can query
the original receipt and read the saved Config and order. [Protocol](runtime_config/guarded_apply/PROTOCOL.md)

Candidate `d3639363e8a3c0dcef2aea58b4a20f887904c29a` passed the guarded save,
reboot readback and receipt-query scope. The owner also reported a successful
Pikachu smoke test through a GameCube adapter and approved integration. The
wider hardware checklist remains partial. [Exact hardware evidence](evidence/guarded_apply/README.md)

## Release and product status

Ultimate ABI3 entered `configurator` at `16015011f9c84a82c8c5346a08380c4117331508`
under the owner-approved ABI3 integration exception. The original ABI3
WUP-028 hardware result remains INCONCLUSIVE. [ABI3 exception](DEVELOPMENT.md#owner-approved-ultimate-abi3-integration-exception)

Beta freeze: **PREPARED_NOT_ACTIVATED**. Public release: **NOT_RELEASED**.
This repository is being prepared for public beta/release; no public beta or
release is claimed. Source integration is complete, while the immutable acceptance
packet's earlier pending-integration statements remain historical.

[Senscope complete-path acceptance](ARCHITECTURE.md#senscope-boundary)
remains separate, against the eventual frozen firmware. Physical DInput needs an
appropriate supported profile. Keyboard is deferred, and Fresh Install/recovery
is unqualified. Ordinary managed-package selection and Builder/install
productization remain outstanding.

Use [usage](USAGE.md), [capabilities](CAPABILITIES.md),
[native authoring v1](../profiles/README.md) and [roadmap](ROADMAP.md).
Developers should start with [development](DEVELOPMENT.md); coding agents should
follow [AGENTS.md](../AGENTS.md). Runtime-sensitive work must also respect the
[implementation boundary](runtime_config/IMPLEMENTATION_BOUNDARY.md): the accepted
native Ultimate/ProfileStore lane does not authorize arbitrary generic runtime
configuration or new device operations.
<!-- current-state-v1:end -->

## Legacy chronological journal — historical, pending consolidation

The complete previous document body follows unchanged. Its dated claims describe
those checkpoints, including pending work later completed. It is evidence about
its own time, not an override of the current snapshot above.

<!-- legacy-current-state-journal:start -->

# Glyph Current State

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


## Current full-package product priority — 2026-11-05

The owner adopts one logical installed Glyph user profile = one dedicated
MODE_ULTIMATE GameModeConfig backing row + one dedicated ProfileStore runtime
backing record. Neither is shared; users manage only the whole logical profile.
The 30-row Config limit is accepted, including non-Ultimate consumption.
[Roadmap ownership, terminology and milestones A–F](ROADMAP.md) supersede older
forward ordering: full-package architecture/bounded CREATE lifecycle and full-profile
Builder/Visualizer first, then end-to-end installation and ordinary backend-filtered
miniscreen selection without reference rewrites, then later full lifecycle/debugging.
Existing menu acceptance does not prove that target package-selection model.
No READY work, implementation, source repin or hardware authority is created.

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


## Accepted Kazuya v5 canonical baseline — 2026-11-03

Canonical `profiles/kazuya/Kazuya.profile.json` is byte-identical to reviewed v5
source `profiles/kazuya/v5/KazuyaV5.profile.json` (Git blob
`64c2825605082701b9252832149535c82ebb7fc5`). Its native wrapper is
`72c1d401f65c1884ca5bd37f6114727a196fddd8082298c9c95dd39d4ecfae87`; native
host validation is required for this source-only promotion. The owner reports
that installed ProfileStore ID53/KazTest5 is readback verified and gameplay
accepted. The private device receipts are unavailable in this checkout, so those
device and gameplay facts remain explicitly owner-reported here. KazTest4/ID51
remains a gameplay-accepted historical rollback reference. No controller action,
firmware source change, build, flash, runtime evaluator change, or payload write
is part of this promotion. V1-v4 and archival Ultimate remain preserved.

## Historical v4 acceptance record — 2026-10-25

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


## ProfileStore production acceptance — current disposition

`MULTI_PROFILE_STORE_PRODUCTION_HARDWARE_ACCEPTANCE_PASS` is recorded for exact
firmware `af69dd91e629db852f1d2371e8d8c2d6b624fc54` and its preserved UF2.
`MULTI_PROFILE_STORE_PRODUCTION_INTEGRATION_READY` now supersedes the prior
hardware-wait wording. This is not strict chapter DONE; deferred/nonblocking
evidence remains explicit in the [acceptance result](runtime_config/profile_store_production_hardware_acceptance_result.md).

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


C020–C024 is complete; GLYPH-UD-029 is historical only. Future chapters require fresh owner scope, current queue/contracts and the mandatory first-turn [bootstrap](agent_framework/FUTURE_DAEMON_BOOTSTRAP.md). The multi-profile ProfileStore and native runtime are now implemented; later accepted records above supersede that former future status. This documentation update authorizes no new implementation.

## Runtime-Loaded Ultimate Profiles completion

The owner-authorized Runtime-Loaded Ultimate Profiles chapter is DONE. Source-free
HEP evidence `af2bbefdf9cfc447918a74a4ff07541d24da320c` accepts exact tested
source `e086b72a4eaa2e8585a81375a0866ac05fe78d66` (tree
`13aed0c66de6175047ba352e4eeffde7da506080`) and its 832,000-byte UF2
`b277a121cb8ac4f1c2b15113fafd2b4077318905a997dd94d3e9190df94d4932`.
The final Config fixture is `e349702562427a492fa4de78ad47108af5cbf71a9ea322b31ae9fe61f5de63cb`;
its 6,248-byte payload is `0cbc9691c6adecd54e446a03c4d5526bc337d54d448e4d76112c6437db84fff7`.
The chapter accepts the bounded runtime-profile behavior, Configurator recovery,
and GameCube startup/default selection. LS-to-D-pad remains HOST_ONLY / PHYSICAL_NOT_DISTINGUISHABLE_WITH_AVAILABLE_OBSERVER,
not a physical PASS; Nunchuk remains NOT_TESTED. Public release is a separate owner decision.

### Current native persistence and binding representation

The former two-profile embedded Config representation is historical and has been
superseded by separate native ProfileStore records and Config row references.
Native profile-defined controller bindings are implemented; the finite native
vocabulary remains firmware-owned, with game semantics owned by Senscope.
See [current roadmap](ROADMAP.md) and unchanged frozen design/evidence records.
The new installed logical-profile ownership target is one dedicated row and one
dedicated runtime record per user profile, not context sharing. Complete package
CREATE and ordinary paired selection remain future product work.

## Current C024 completion

GP-CONFIG-024 is DONE after exact source integration I `5c5ba4e166c9b67654c0d1b9baa2b0c35677f3d4` and a separate strict completion publication. The accepted candidate is F `8ab1173b0690f5ed3e994f95af797c9e9a265525`, direct child of B `b404453ef22cc994eec54338b8a23c3ba61df808`, tree `15ed2d35d561d6b1709499fe42083ca4d789e920`; the accepted catalog row binds review R `36f91089ab60fb68248a2819aee5dd5082fd922c` and source-free HEP evidence E `25f39876c21fa429a47c93dc446205c37d72b8d3`. Its preserved tested UF2 is SHA-256 `95de108f23b0d7219caa38a1f85c4dec1691f087061b29787d07b83dab0ba0e6` (803840 bytes), with no rebuild or device action after that exact artifact was accepted.

The owner HEP PASS covers the recorded first-beta physical scope and has no required evidence gaps. The initial freeze remains an unresolved nonblocking anomaly after restart recovery and one controlled repeat; root cause remains UNPROVEN, and no fix or general-stability claim is made. Keyboard remains NOT_TESTED / DEFERRED_POST_FIRST_PUBLIC_BETA, and Nunchuk remains NOT_TESTED. Public release remains human-owned.
## Active C023 / GP-VAL-042 checkpoint

GP-CONFIG-023 is DONE after exact source integration and strict completion; its source-free HEP PASS remains tied to for exact F `36bf0f314afe19fc8fcbf4caf97b5bf5f83dac39`, tree `45fa24dc7f95a5cd0e796c2c7c3b46f91688b329`, UF2 `7e8833e5a83d1656e51f9ca258de78e7808eda2a6f3da918759a1553575f1224` /803840bytes. All ten owner rows accepted for first-beta scope: GC, XInput, DInput gamepad and Switch USB, ordinary selection/reconnect/reboot, explicit-zero rejection preserving valid state, persisted-index9 refusal/reboot/retention, manual recovery and exact original restoration. Omitted/zero raw identity and index9 error independently source-bound; separate omitted physical SET not claimed. Final controller remains accepted C017 About5994f165 with original4201/f589317b59b3ab7543cad563e2e0877dc5f491227e6e35777bc732d402bb1480 exact immediate/postreboot and usable. Final exact-tip R0f1648fb build/handoff review PASS resolves prior pending prose; original transcript witness remains invalidated, original prebuild hashes unavailable, later31pin/10link reproduction byte-identical. Physical display failure remains PHYSICAL_NOT_SAFELY_TESTABLE; exact-source whole-startup40cases/bothABIs and index4096cases/120accepted plus actualraw10checks PASS. Configured custom modifier profile absent; no claim all builtin modifiers absent. LF1 safe-stop observation was inapplicable UltimateRGB3 versus correctedRGB11; C023 block11 physical LF1 NOT_TESTED. C017 automatic Configurator recovery observed; deterministic source cause UNPROVEN. Keyboard physical route = NOT_TESTED / DEFERRED_POST_FIRST_PUBLIC_BETA under directly verified later owner scope supersession; original C023 protocol remains immutable, GP-KBD-001 host evidence and PRESERVE_ORIGINAL_RAW_KEYBOARD_OUTPUT unchanged. One deferred nonexecuting item POST_BETA_KEYBOARD_PHYSICAL_VALIDATION; no Keyboard change/test now. Nunchuk NOT_TESTED; root cause UNPROVEN. Canonical source includes exact C023 integration I `e44ec59c57c0db194381f8d2dddce08aab81b5f6` and strict DONE publication `0b7b264cedce9be5d5a014e9e9e13c3817115f47`; C023 tested F and artifact remain exactly hardware-accepted, all98 other orders/receipts/evidence unchanged. Named control-plane acceptance now preserves R->E->I without early source/DONE. Actual exact-E/focused/native/negative review precedes publication; aggregate/synthetic/time-limit debt retained, no full aggregate PASS. Persistent H3 campaign update (2026-10-09): exact C024 candidate `8ab1173b0690f5ed3e994f95af797c9e9a265525` is published on `codex/gp-config-024-usb-profile-identity`, direct child of fresh B `b404453ef22cc994eec54338b8a23c3ba61df808`, tree `15ed2d35d561d6b1709499fe42083ca4d789e920`; focused proof and fresh source, integration, and build-role reviews pass. GP-VAL-045 is strict DONE after reviewed source-free integration `10ec63367c704eee4742cc5e4a8d07bcfbe52116`; the exact preserved C024 candidate `8ab1173b0690f5ed3e994f95af797c9e9a265525` was mechanically activated from base `b404453ef22cc994eec54338b8a23c3ba61df808` and has a reviewed Mk6 build and content-addressed UF2 custody. It is now at the hardware-evidence wait. Physical rows remain NOT_TESTED, with no device or Config action and no hardware acceptance claimed. No device action or hardware acceptance is claimed; no new Planner, Curator, or full chat is needed for these authorized mechanical transitions. Public release human-owned. Initial2026-10-02 adoption recorded RUNWAY_OK; current machine marker remains PLANNING_REQUIRED.

GP-VAL-042 review found the aggregate adversarial suite still fails in its older GP-VAL-037 campaign-catalog expectation: it expects 20 roots while the current authenticated C022 predecessor closure returns 77, with no expected root missing. Independent review classified the 57-root difference as valid immutable C022 predecessor/acceptance closure and the synthetic expectation as stale; preserve this as FRAMEWORK_VALIDATION_DEBT and do not claim aggregate PASS. That diagnosis also exposed a separate source-free replay gap: the C023 candidate commit was absent from the runner's explicitly authenticated root set. The exact C023 replay now uses its source-free authenticator and includes candidate C; a focused dispatch test passes and confirms C022-only selection still excludes C.

Independent packet0028 curation is complete. Same-base immutable receipt `3020f8bcf7d8e2bcf165b3d6dfefb569bc12397b` and its descendant adoption authorize GP-CONFIG-024/GP-VAL-045 as PREAUTHORIZED/WAITING behind existing023 exact DONE/PASS; no immediate implementation. The [binding source-free adjudication](agent_framework/PORTFOLIO_20261005_0028_CURATOR.md) preserves all97priororders, completed040/KBD/041/019 and frozen014F/artifact/protocol. Direct owner conditional and independently fetched original Glyph/main HayBox bytes select PRESERVE_ORIGINAL_RAW_KEYBOARD_OUTPUT; no transformed-output repair or executable GP-KBD-002 is authorized. Original-input remap/SOCD discrepancies stay truthful; required physical/RC Keyboard rows remain pending. Allthree proposals are consumed, no globalwait accepted, and current marker defines liveness. Existing014->017->021->022->023 chain remains intact; owner hardware worktree is exclusive and was never entered/inspected/polled. Nunchuk NOT_TESTED; root cause UNPROVEN. Earlier characterization summaries retain their completion-time evidence; this current disposition supersedes their unresolved-policy instructions.
GP-CONFIG-019 characterization is DONE after reviewed exact original-C ancestry integration `732ac4c9be1b683bae49ac8f67ace8ffc2777a6b` and separate strict DIRECT_ANCESTRY completion under GP-VAL-041 DONE. Original C `fe84db39f2fcdd369d0ae26c1cbb80fd5a15d15d`, its four immutable fixture/report/harness/stub files and historical32/12/18 pins are preserved; the current checker is the independently pinned041 overlay. Fresh production host proof passes historical18observations/160negatives and current18original+8valid duplicate/empty-name+12realdecoded-invalid controls with34acceptedF020 inputs and sanitizers. Source-backed ordinary USB name selection can choose the earlier matching profile when valid names duplicate, including controller/Keyboard cases. Physical continuation and controller output remain UNKNOWN. A minimum repair or nonblocking disposition requires separate authority; no naming restriction, firmware repair or release resolution is selected. Prior aggregateFAIL/incomplete and originalfingerprintMISMATCH/UNKNOWN remain historical; the first16-check integration run recorded nativeMISMATCH with causeunproven; only the unchanged-candidate repeat establishes current relevant nativeMATCH.040/KBD/041DONE and frozen014F/artifact/protocol/hardwarepending remain exact. Nunchuk NOT_TESTED; root cause UNPROVEN.
GP-VAL-041 is DONE after reviewed source-free integration `2279ee1923004cca4b05c9f6ccc3272e810080cb` and separate strict DIRECT_ANCESTRY completion. Its exact21-path finite scope preserves immutable original019 identity/evidence, adds only the two calibration literals to three actual scope calls, and authenticates the separate current proof and exact acceptedF020 source compatibility. Focused correspondence, actual affected consumers, historical/current host proofs and required negatives pass with native fingerprint MATCH; completed bounded source-safety cases retain the earlier combined120-second timeout and diagnostic assertion failure as historical incomplete/failed observations. Global aggregate FAIL/incomplete remains honest Revision3 framework debt; no full aggregate PASS is claimed. Preserved original019 C `fe84db39f2fcdd369d0ae26c1cbb80fd5a15d15d` now has its separately reviewed canonical integration and strict characterization completion recorded below.040/KBDDONE, current236critical and frozen014F/artifact/protocol/pendingstate remain exact. No firmware, naming/Keyboard policy, device or hardware acceptance change. Nunchuk NOT_TESTED; root cause UNPROVEN.
GP-KBD-001 characterization is DONE through reviewed exact-C source-free integration `38705460afc7061fbebb71d186ed7b9da7051276` and separate strict completion correspondence after GP-VAL-040 DONE. Original C `4fb7c1e9507547774ff9f55cd7788355648d5d1e`, its five host blobs and 28 dependency pins are preserved; current 236 critical entries remain exact accepted C020. Host 103 observations, 118 identity negatives, five mutants, sanitizer checks and all five protected full consumers pass. Full aggregate FAIL/incomplete and synthetic topology debt remain honest; no full aggregate PASS or hardware acceptance is claimed. The supported ordinary Keyboard path transforms a copy but maps original inputs; that finding still requires a separate bounded repair/disposition packet before release. No SOCD policy, firmware repair or Keyboard exclusion is selected. Same H1 executor continues preserved019/041 as existing authority permits; exact C014 hardware tuple remains frozen.
Status label: CURRENT. <!-- current-runway:start -->
{"ready_ids":[],"immediate_ready":0,"recorded_preauthorized":0,"mechanically_activatable_preauthorized":0,"invalidated_preauthorized":0,"hardware_pending":1,"effective_authorized_runway":0,"target_effective_authorized_runway":4,"primary_liveness":"PLANNING_REQUIRED","global_evidence_wait_supported":false}
<!-- current-runway:end -->
Read `docs/AGENT_CONTEXT.md` first, then `docs/runtime_config/IMPLEMENTATION_BOUNDARY.md` before runtime-config work. Historical evidence is indexed from `docs/archive/README.md` and `docs/calibration/INDEX.md`; the marker defines current authorization. The bounded post-C020 GLYPH-UD-027/028 pass installs the current three-tier policy and transport-only contract; see the current post-C020 section in AGENT_CONTEXT and VALIDATION_AND_GATES.md. All 97 orders/runway and exact C020 acceptance stay unchanged; older stage instructions below do not request repeated work. The current C014 handoff below records the completed mechanical activation and exact candidate; GP-CONFIG-014 now waits at the exact built/custodied hardware handoff below.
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
**Current Agentic Operating State:** GP-CONFIG-022 is DONE after fresh independent review and strict completion of exact tested-source integration I `292f27cf88a9e814b1086bd544378b7e733e25e3`, with genuine parents E `0955f1f1082aadb86f16cf97612294f083321b45` and F `bfec69fd5e176ed9a720780a76ff269c7cc29926`. I changes exactly the seven reviewed production paths, each matching F; separate accepted catalog `ec95a1437c428cefd86c2fc8c6220c50319522b9` preserves C/F/M/tree, earliest reviewed R and exact E/I. The exact UF2 SHA-256 `4f7cf192867f05face39b36e9e295d27bdbd19eac25a1effc38833837ae9a539` / 802816 bytes has owner HEP PASS with no gaps. Nine human rows PASS; static_dynamic remains PARTIAL, STATIC subcase PASS, SHIFT/XWAVE physical N/A under owner direction, and no dynamic physical PASS is claimed. Current ACCEPTED_TRANSITION admission and directly affected both-ABI host checks/231 negatives PASS; known checker-mode and synthetic lifecycle framework failures remain debt, with no full aggregate PASS. MB1 cyan/menu/no keyboard output is expected local UI. Nunchuk NOT_TESTED; root cause UNPROVEN.
CUSTOM_RUNNER_NOT_REQUIRED; retired official-configurator historical evidence remains at `tools/check_glyph_official_configurator_validation.py`; the older import/export compatibility chain is historical-only; external-remapper evidence remains quarantined.
## Current Known-Good State

Use the current-runway summary above for current authorization and liveness;
historical completion prose below does not authorize implementation.

- The project owner reported all expected sole/non-mode X1 offset-41 outputs and no disconnects for the exact pair above, then confirmed the restored prior firmware worked; `docs/calibration/fixtures/x1_offset41_hardware_evidence_2026-09-02.json` records the accepted exact-snapshot evidence.
- `configurator` contains the latest Y2 layout source-owned port after the recorded source-owned Y2 layout HARDWARE_PASS.
- Evidence is preserved in `docs/calibration/latest_y2_layout_source_owned_port_hardware_result_2026-06-29.md` and its fixture.
- Pre-Revision-2 reports remain historical acceptance only for already-merged source; missing candidate/artifact identity is `UNKNOWN` and cannot satisfy a new/rebuilt candidate's exact-snapshot gate.
- The implementation lineage is
  `runtime-config-latest-y2-layout-source-owned-port`, with the recorded result
  branch `runtime-config-latest-y2-layout-source-owned-port-hardware-result`;
  the port is merge-approved after hardware PASS.
- The accepted user report is "everything works, all usual tests pass,
  including Up+A and Down+A".
- Active RuntimeConfigView selection remains unchanged: source-owned
  table/routing source remains the approved active Glyph realization path,
  `GetActiveRuntimeConfigState()` publishes the source-owned current baseline
  view, and `ResolveActiveRuntimeConfig()` remains the active lookup path.
- RuntimeConfigView replacement is not used, generated active wrapper is not
  used, `candidate.view` is not active, and RAM-backed active table publication
  is not used.
- Source-owned table/routing source path passed hardware for this layout.
- Alternative B generated-table aliasing is now hardware-passed for candidate
  commit `ee5fd35c4ce00e31d9a00905c771699ad17517b9` when preserving the
  existing active `RuntimeConfigView` publication path through
  `&kSourceOwnedCurrentBaselineRuntimeConfig`,
  `GetActiveRuntimeConfigState()`, and `ResolveActiveRuntimeConfig()`;
  evidence is recorded in
  `docs/calibration/alt_b_generated_table_alias_candidate_hardware_result_2026-07-09.md`; its missing artifact SHA-256 prevents reuse as Revision-2 acceptance.
- Prior active-publication HARDWARE_FAIL evidence remains archived evidence,
  not current work.
- Nunchuk remains NOT_TESTED; the low-level root cause remains unproven; the coordinate-native runtime profile contract now has a standalone repo-enforced profile validator, deterministic selection semantics, an offline dry-run evaluator, invalid/positive fixture corpora with expected results and failure reasons, and fixture-backed offline dry-run coverage for neutral, cardinal, diagonal, and Tilt3-aligned coordinate paths tied to current source-backed Y2/Tilt3 evidence.
- The current docs/checker queue also includes `docs/runtime_config/runtime_config_activation_alternatives_a_f.md` and `tools/check_glyph_runtime_config_activation_alternatives.py`, which classify A as currently hardware-passed, B as hardware-passed only for the source-owned generated-table alias candidate that preserves the active publication path, C-E as explicitly forbidden under current evidence, and F as future architecture only.
- The source-owned table symbol-map note and checker now document the current Alternative B alias/replacement boundary without changing the active publication path.
- Overlay/preserve generation is checker-enforced; unowned tables preserve the current source-owned baseline and production example provenance is rejected. The accepted production-authorized X1 overlay owns exactly `kX1Table` at the hardware-validated offset-41 values and preserves all other 27 active table contents.
- Generator modes remain complete offline tooling with explicit modes, 28-row manifests, deterministic digests, stable exits, gates, and fixtures. The accepted X1 intake is now a `NO_OP` against current source after tested-candidate integration; future X1 values remain separately gated. The 27-table literal-body contract is SUPERSEDED.

## Current Implementation Boundary

- Safe current path: source-owned realization generator work that produces source-owned tables/routing source for review, build, and hardware-gated firmware behavior changes.
- Safe offline source-owned layout-spec path: the source-owned layout-spec bridge at `tools/convert_coordinate_native_profile_to_source_owned_spec.py` validates generic coordinate-native profiles but fails closed until explicit profile-to-table source authority exists; the direct `tools/generate_source_owned_runtime_config.py --emit-from-layout-spec` path validates the inert layout-spec packet. Neither path loads into firmware.
- Safe offline coordinate-native pipeline packaging path: `tools/check_glyph_coordinate_native_runtime_profile_contract.py` now exposes `--check-offline-pipeline`, `--check-offline-artifact-bundle-manifest`, and `--check-offline-export-package` for the y2 fixture, offline bundle manifest, and offline export package. The fixtures stay provenance-only and do not imply runtime-loaded config, WebSerial/device write, persistent storage, or flashing automation.
- Current v0 production work remains source-owned firmware generation as v0: neutral/profile intent becomes generated source-owned tables/routing source, then a firmware build uses the existing active `RuntimeConfigView` path.
- Generated-source-owned packets and fixtures currently in scope include `generated_source_owned_realization_design.md`, `fixtures/generated_source_owned_realization_design.json`, `generated_source_owned_schema_scaffold.md`, `fixtures/generated_source_owned_schema_scaffold.json`, `generated_source_owned_generator_contract.md`, `fixtures/generated_source_owned_generator_contract.json`, `generated_source_owned_layout_spec.md`, `generated_source_owned_artifact_install.md`, `fixtures/generated_source_owned_artifact_install.json`, `generated_source_owned_baseline_artifact.md`, `fixtures/generated_source_owned_baseline_artifact.json`, and `GeneratedRuntimeConfigBaseline.current.hpp`.
- `generated_source_owned_generator_input.example.json`, `fixtures/generated_source_owned_layout_spec.example.json`, `generated_source_owned_layout_spec.json`, `--emit-current-source-owned-baseline`, the explicit `--emit-from-layout-spec` packet-input mode, `generated_outputs/generated_source_owned_runtime_config.example.hpp`, and `tools/generate_source_owned_runtime_config.py` remain the generator lane references.
- `tools/install_generated_source_owned_runtime_config.py` can preview or write only the inert `GeneratedRuntimeConfigArtifact.example.hpp` path through `--from-layout-spec` or `--from-generated-output`; it rejects `GeneratedRuntimeConfigBaseline.current.hpp`, which remains active compile-time table-content source through `UltimateIdentityRuntimeTables.hpp`. `GP-SRC-001` completed that fail-closed classification and write guardrail; `--dry-run` remains non-mutating.
- `tools/prepare_source_owned_candidate_branch.py` is non-mutating by default, and explicit `--write-source` is restricted to the inert example artifact path; it rejects the active table-content header and creates no current production authority.
- The candidate-generation diff diagnosis for `docs/runtime_config/fixtures/generated_source_owned_layout_spec.json` is currently classified `TABLE_CONTENT_DIFFERENT`: the candidate is not byte-for-byte equivalent to the source-owned baseline, `profile_name` drifts to `example_source_owned_runtime_config`, 26 tables collapse to the same canonical grid pattern, and `kY2Table` plus `kTilt3Table` remain source-aligned.
- The generated canonical-grid candidate at
  `e643017c1577c9ca2b94581fa6f18c0dfb1bac9b` is now recorded as
  HARDWARE_FAIL in
  `docs/calibration/generated_canonical_grid_candidate_hardware_result_2026-07-19.md`.
  The candidate branch must not merge. The failure concerns generated table
  content, not the already-proven Alternative B alias mechanism when
  source-aligned table content preserves the existing active publication path.
  The immediate mechanism supported by source/checker evidence is 26
  non-Y2/Tilt3 tables being canonical `0/128/255` grids instead of current
  source-owned contents; root cause remains unproven.
- Generated `RuntimeConfigView` wrappers, `candidate.view`, and RAM-backed active storage remain not wired active; `GeneratedRuntimeConfigBaseline.current.hpp` already supplies the 28 active compile-time table bodies through the source-owned include chain. Changing those bytes is H2 active firmware behavior work requiring source authority, build proof, an exact candidate/artifact pair, and hardware PASS before merge. Source-owned active-state preselection `HARDWARE_PASS` evidence, source-owned active-state `HARDWARE_PASS` evidence, and active-storage `HARDWARE_FAIL` evidence remain distinct. The phrase "generated tables not wired active" remains only as a checker navigation marker for inert/example lanes; future hardware gate required before generated source-owned tables are selected active for a behavior-changing candidate. `GP-SRC-001` completed the quarantine, and this does not describe the included current table-content header.
- Nunchuk `NOT_TESTED`.
- Forbidden current active-publication paths are documented in
  `docs/runtime_config/IMPLEMENTATION_BOUNDARY.md`.
- The legacy generic coordinate-native runtime-config lane is not implemented;
  the accepted bounded Ultimate-profile runtime/persistence capability above is
  distinct. The accepted multi-profile store, migration and Configurator protocol
  are implemented in their bounded native lane. For the legacy generic lane, Runtime-loaded
  config is not implemented. WebSerial/device write is not implemented.
  Protobuf binary write is not implemented. Firmware flashing automation is not
  implemented. External adapter output is not implemented.

## Forward Direction

- Primary product direction: full-package CREATE and full-profile Builder/Visualizer;
  legacy source-owned tooling remains maintenance.
- Current docs/checker queue includes activation-alternatives and
  source-owned table symbol-map claim-invariant hardening.
- Next safe queue: keep coordinate-native offline pipeline, bundle manifest,
  and export-package checks aligned with their fixtures.
- Future X1 values or other table ownership require separate explicit authority; a behavior-changing candidate must also pass the exact-candidate hardware lifecycle.
- Legacy-lane maintenance design: coordinate-native runtime profile contract scaffolding, with separate design and hardware proof before any runtime-active implementation.
- Current contract scaffold packet: `docs/runtime_config/coordinate_native_runtime_profile_contract.md` with `docs/runtime_config/fixtures/coordinate_native_runtime_profile_contract.json`.
- Offline dry-run evaluator: `tools/dry_run_coordinate_native_runtime_profile.py` with fixture-backed positive and negative cases under `docs/runtime_config/fixtures/`.
- Browser/protobuf/persistence as future infrastructure is likely solvable, but it follows the runtime model and does not define the canonical profile.
- The neutral app-owned profile remains canonical; firmware remains a
  deterministic coordinate-output backend and must not own game semantics.

## Readiness

- Ready for docs/tools, coordinate-native validator/corpus work, and source-owned generator/evaluator design when source-backed and outside active firmware behavior.
- Candidate-generation diff diagnosis is executable and remains `TABLE_CONTENT_DIFFERENT`; it is hardware-candidate material, not a canonicalization-only branch.
- Active behavior remains gated on an implemented activation strategy and exact hardware review. This docs/checker cleanup needs no hardware test; future behavior-changing firmware deltas need exact hardware PASS before merge.
- Product approval is required before a new generic runtime-loaded config path,
  expansion beyond accepted native store/bindings/device-write contracts,
  flashing automation, external
  adapter output, or neutral profile schema changes.
## Non-Claims
- Bounded native CREATE and saved-reference writes are proven above; no generic
  unrestricted push-to-device capability is claimed.
- No universal official configurator compatibility claim is made.
- No nunchuk validation is claimed.
- No root-cause claim is made.
- Older failed diagnostics are archived evidence, not current work.
