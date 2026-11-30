# Layer-specific stick directions and SOCD

Senscope / Glyph · Owner-confirmed direction semantics · Proposed implementation · 30 November 2026

## Recommendation

Give each stick axis one owner. For an explicitly opted-in Ultimate profile, select one action for each held physical input from the current snapshot, OR the selected directional contributions into eight cardinal bits, and clean the four opposing pairs once. Feed those results to every consumer of that stick. Keep history in the active gameplay evaluation stream. A and Right are mutually exclusive actions for RF1. The decision to send A is independent of who wins the horizontal conflict.

At the accepted firmware revision, Left + LT3 + RF1 can produce analog Left and both digital direction flags under every configured horizontal policy. This was reproduced using the production host evaluator. The historical Y2 forced-Up behavior also runs after generic SOCD. Both observations matter for compatibility.

Owner decision, 30 November 2026. A direction receives one press on its first eligible contributor and stays held through overlap or a same-sample handoff. Two newly active opposing directions in the same 2IP sample yield neutral on that axis. This applies to ordinary buttons, layer-created directions and mixtures of the two. The examples and tests below apply those rules. The implementation architecture remains a proposal.

## Evidence and scope

Firmware evidence uses 7396b7b163579122aa87fa10a3d658393b446bc8. Live GitHub HEAD pointed to configurator at that SHA. The three historical branch tips below were also live-verified. For Senscope, the connected GitHub API resolved the default branch main at 20ac40c6f88faa1ed73254f0a328ad04818a505c after local Git HTTPS reported repository not found. UX evidence is the distinct, clean local ux/first-beta-profile-ide-v3 checkout at 9702f79c0010714c368b732a674e0e4f06e6e39d. The API did not resolve that branch. The analysis does not assume the older Senscope working directory or its tracking ref represents the UX project.

Evidence consists of versioned sources, recorded historical results, and new host-only replay. Timing, RAM deltas, receiver behavior and tournament eligibility of a future design have no new measurement or acceptance here. This is an external design report. It grants no queue, implementation, installation or source-promotion authority.

## Accepted firmware and a reproducible counterexample

ControllerMode::UpdateOutputs keeps the original InputState, copies it, remaps into the copy, copies again, applies HandleSocd to that second copy, then passes references to original/remapped/post to UpdatePreprocessedOutputs. HandleRemap uses the first mapping for each physical bit, ORs many-to-one assignments, and passes unremapped physical bits through. HandleSocd iterates Config pairs in stored order, mutates button bits in place, and indexes persistent state by pair slot. Overlapping imported pairs can observe earlier pair edits. No generic operation knows about Ultimate layer eligibility. [F1] [F2] [F3] [F4]

Ultimate::SetConfig checks the engine marker, owned published native view, generation and preprocessing context. NativeUnavailable yields neutral. NativeAbi1 calls Evaluate with the three snapshots. The legacy dispatcher calls digital/analog processing on post. In native Evaluate, early conditions precede the two base Source calls. The eight cardinal activations feed UpdateDirections, then late conditions, table selection, ORed digital bindings and post-mask, D-pad and digital-stick gates, analog effects and the Nunchuk tail. Lowest numerical qualifying priority wins within its domain. Axes() rereads an effect's source and computes left-before-right/down-before-up. Neither source evaluation calls the pair cleaner. The final generation/validity check can neutralize the frame. [F1] [F5] [F6] [F7]

The witness is a synthetic, valid formatVersion 1 profile based on SyntheticSingle. Empty remaps, static pair (LF3, LF1), no analog effects, D-pad off, LS digital gate on, RS directions false. Three early conditions form the following graph. preSocd denotes the remapped snapshot.

```text
routed = preSocd.LT3 AND preSocd.RF1
right  = postSocd.LF1 OR routed
baseA  = preSocd.RF1 AND NOT preSocd.LT3
LS     = (postSocd.LF3, right, false, false)
digital binding = baseA -> buttonA, any table
```

LF3 is physical Left, LF1 the ordinary Right. Hold LF3 and RF1, then add LT3. Pair input stays (1,0); LF1 is never pressed. The later source returns (1,1). UpdateDirections sets X to 28 because it tests Left first. Both digital flags survive the open gate. Releasing LF3 gives X=228 and Right only. Releasing LT3 while RF1 remains down gives X=128 and A. These raw output bytes apply to this fixture; authored effects/tables, D-pad bypass, or Nunchuk can change the final coordinate. Pairing LF3 with RF1 instead would arbitrate the two bits even in Base and could suppress LF3 while RF1 means A. This witness reads RF1 before cleaning, so A itself would still be active. Changing its binding to postSocd.RF1 would also expose A to that arbitration.

| Config policy on LF3/LF1 | LF3 + LT3 + RF1: X / digital LS / A | Control: LF1 first, then real LF3+LF1: X / digital LS |
| --- | --- | --- |
| Unspecified (off) | 28 / L+R / 0 | 28 / L+R |
| Neutral | 28 / L+R / 0 | 128 / neither |
| Second-input priority (2IP) | 28 / L+R / 0 | 28 / L |
| 2IP, no reactivation | 28 / L+R / 0 | 28 / L |
| Direction 1 priority (LF3) | 28 / L+R / 0 | 28 / L |
| Direction 2 priority (LF1) | 28 / L+R / 0 | 228 / R |

The same accepted C++ runner and profile program handled the control. Each policy received a freshly compiled context-bound profile and a new mode instance. The control distinguishes the two hypotheses “SOCD is disabled” and “the derived Right is invisible to it.” The reproduction appendix includes the complete fixture builder. [F8]

## Historical audit and reusable oracles

| Revision or branch | What its source actually contributes |
| --- | --- |
| codex/update-custom-modifier-tables-y2 · c37ee63211113443f938d48e80e978e087360dc4 | Latest Y2 layout. LT3 enables the RF sublayer only with RF3 or RF4 and without LF4. LT2/Y1 becomes a simple modifier. |
| runtime-config-latest-y2-layout-source-owned-port · 9842724b12b92988acfd7ed870512e055d79e3b5 | Source-owned Y2/Tilt3 port. The active view/table publication mechanism stayed in place. Documents the transferred rows and priorities. [H1] |
| runtime-config-latest-y2-layout-source-owned-port-hardware-result · a96c4826991d629e1570ba8a0017d14323956fe2 | The recorded layout PASS covers LT3/Y2, RF1–4, LT3+RT1 Tilt2, LT3+RT1+RF4 Tilt3, Y1 migration, ordinary directions and forced A+Up/Down. Nunchuk was untested. [H2] |
| 4351b951916abbfbcaffec6f4512571a17d15ca5 | Same Ultimate.cpp, ControllerMode.cpp, InputMode.cpp and socd.cpp Git blobs across all four named refs. Remap and generic SOCD finish before ResolveLayerState / ResolveEffectiveDirections. [H3] |

With LT3 alone there is no digital L/R. Unanchored RF1 retains A and RF2 retains B. With LT3, no LF4 and an RF3/RF4 anchor, RF1 loses its A and requests X when C-stick is idle; RF2 loses its B and supplies forced Up. RF3 changes from its base X role to B and LayerNormalX. RF4 changes from Tilt1 to LayerFlipper when available. Flipper takes precedence over NormalX; C-stick can suppress the flipper, with a separate RT1/RF4 custom route. LT3+RT1 selects Tilt2; adding RF4 selects Tilt3. An independent RF3 can still produce B while RF2 is supplying Up. Thus “RF2 loses B” is an attribution to one contributor. [H3] [H4]

The effective-direction code forms forced Up from RF5, anchored RF2, or LF4+RF3, subjects Down (LF5 or LT6) to !forceUp, and permits ordinary LF2 Up. A held Down loses even if pressed later. No previous-frame value is consulted by that rule. Earlier bb1a588b used LF8/LF7 as layer anchors and extra horizontal contributors, reducing sign(baseRight − baseLeft + layerRight − layerLeft) after generic cleaning. Two aliases could outvote one opposing contributor. Those horizontal layer flags are false at 4351b951. [H3] [H5]

A Senscope prototype OR-composed direction roles and applied a stateless neutral/fixed-priority resolver. Its wired mode used four fixed input bindings. A friend-profile Ultimate override customized an existing 2IP pair by substituting LT5 for LF5 based on the configured pair/policy. It did not switch that substitution with a held layer. These are useful precedents for a mask interface and for locating state respectively. An audit of 2,383 locally reachable commits and 1,190 refs (including core HandleSocd/HandleRemap and socd:: history) found no Ultimate branch that fed layer-selected directions into configurable stateful SOCD. This conclusion is bounded by reachable history. [H6] [H7] [H8]

Today's recovered ID27 Ultimate profile is an exact regression anchor. Its ordered static pairs are LF3/LF1 and LF5/LF2, both ordinary 2IP. Its native conditions/LS source implement the Y2 gating downstream. The source recompiled byte-for-byte to Ultimate.pb. In a 12-frame replay, LT3+RF1 emitted A, LT3+RF2 emitted B, LT3+RF1+RF3 emitted B+X; LT3+RF2+RF4 gave LS=(128,205) with Up and no A/B. Adding LF5 left that Up output intact. Replacing RF4 with RF3 gave B+Up. RF5 alone emitted A+Up; LT6 alone A+Down at (128,51). Retain the complete program, raw pair order, both press orders, gate cases and table-index-specific outputs. Check RT/RF table precedence at a discriminating non-neutral direction; equal neutral points cannot identify the winner. SZ9-B1 explicitly withholds neutral Profile-to-table ownership. A recovered Glyph program proves its own behavior only. [H9] [H10] [S1]

## Proposed input and event semantics

A frame means one authoritative gameplay input snapshot. Eligibility is evaluated on that snapshot even for already-held inputs. An unheld physical source emits nothing. For a held source, exactly one base/override action wins. Select all winners from the same immutable snapshot before updating any axis state. Direction targets OR into eight bits in canonical LS L,R,D,U then RS L,R,D,U order. Multiple physical inputs may also hold the same digital output, which is ORed across selected actions. Each physical input may supply at most one selected action. A layer selector may qualify other held inputs. This does not emit a second action on behalf of the routed input.

For each axis let H be its current two-bit aggregate and P the previous pre-clean aggregate. Rise=H & ~P, fall=P & ~H. Compare before cleaning. Suppression must not register a release. A handoff between aliases, a second alias press or a layer rename/switch that preserves a direction leaves H unchanged. Release of the last eligible contributor is the logical release. The following frame expectations apply to the new direction model.

| Policy | Both held | First single survivor |
| --- | --- | --- |
| Off | Both cardinal bits pass. The base analog sign uses the existing negative-side precedence (Left/Down). An ordinary nine-way lookup uses that reduction. | Emit survivor. |
| Neutral | Clear both. | Emit survivor. |
| Fixed negative / fixed positive | Select explicitly named direction while both are down. “Prefer Left” is a fixed side, independent of press time. | Emit survivor. |
| Last input wins | Exactly one rising side wins; keep that winner during a sustained overlap. Both rising together yield neutral until one falls. | Emit survivor, including a formerly suppressed side. |
| Last input wins, no reactivation (NR, proposed advanced) | Same edge/tie rules. When a later side beats an earlier side, lock the loser while its logical hold persists. No loser on a tie, hence no lock. | Emit survivor only if unlocked. |

Update NR locks by clearing each side's lock when its aggregate is absent, before resolving the current frame. When H=both and exactly one side rises, that side wins and the opposite locks. When neither rises, retain the winner (including a neutral tie). With H empty, clear history. With a single side, new winner is that side if unlocked, otherwise neutral. A winner releasing while the older side stays down leaves neutral under NR and restores the older side under ordinary Last. Both edges after idle always start a fresh tie. State of one axis cannot affect another. The appendix's executable finite oracle disambiguate repeated frames and reversal.

## Transition contract

In the matrix, L/R/U/D are logical cardinal outputs, 0 means no cardinal, LR/DU mean both. These symbols describe the input to nine-way coordinate evaluation. A neutral direction (5) may map to an authored off-center raw point. Fixed −/+ mean the negative/positive side on each axis (L/D versus R/U). Unless specified, no other contributor holds A. For cases 6–8, the second example deliberately adds an opposing hold to detect accidental history changes.

| # and input timeline | Off | Neutral | Fixed − | Fixed + | Last | NR |
| --- | --- | --- | --- | --- | --- | --- |
| 1. L and RF1 as A held; LT3 rises | LR | 0 | L | R | R | R, lock L |
| 2. R only from LT3+RF1; LT3 falls | 0 | 0 | 0 | 0 | 0 | 0 |
| 2b. Same exit after case 1 with L still held | L | L | L | L | L | 0, L still locked |
| 3. Empty → LT3 and RF1 in same sample | R | R | R | R | R | R |
| 4. Empty → L and routed R together, sustained | LR | 0 | L | R | 0 | 0, no locks |
| 5. Earlier L, routed R rises; reverse order in parentheses | LR (LR) | 0 (0) | L (L) | R (R) | R (L) | R (L), lock older |
| 6. RF1 supplies R; add RF2 alias, release RF1 | R,R | R,R | R,R | R,R | R,R | R,R |
| 7. RF1 releases exactly as RF2 begins supplying R | R | R | R | R | R | R |
| 8. Held source changes layer with R → R | R | R | R | R | R | R |
| 6–8 under conflict: R first, L wins temporal priority, then alias change | LR | 0 | L | R | L | L, R stays locked |
| 9. R only, same held input reroutes from R to L | L | L | L | L | L | L |
| 10. L and U held; routed R and D rise together | LR,DU | 0,0 | L,D | R,U | R,D | R,D, lock L and U |
| 11. Two disjoint layer groups introduce LS R and RS L from empty | R / L | R / L | R / L | R / L | R / L | R / L |

In case 1, A turns off on the exact frame R rises, including when SOCD suppresses R. In 2 and 2b, A turns on on the frame LT3 falls while RF1 remains held. Case 3 never pulses A. In case 4, if R falls first, every policy yields L; neither temporal policy had a loser to lock. In cases 6–8, the final contributor releasing clears R. In 9, if another contributor sustains the old side, that side has no release; if the new side already had support, it gets no rise. Apply H/P to each direction independently. In 11 neither group's gate reads another group's action. Permuting the groups must produce identical outputs and histories. If they target the same cardinal, apply OR; if they compete for one physical input, use its single assignment group.

## Owner rulings and their implementation consequences

1. Count presses at the logical direction. The first eligible contributor to Right creates a Right press whether RF1 was just pressed or was already held when a layer made it Right. Suppose base Right rose first and Left rose second. Left wins 2IP. Adding another Right through a sublayer leaves Left winning because aggregate Right stayed active, including while its output was suppressed.

2. A same-sample pair of new opposites is a neutral 2IP tie. This applies on both sticks and to Left+Right and Down+Up, with or without layers. Sustaining both, adding a same-side alias, or handing off between aliases preserves the tie. Releasing the last contributor on one side lets the remaining direction through. Two perpendicular presses are independent and can produce a diagonal.

3. A same-sample alias handoff is a continuous hold. Only a sampled frame with zero eligible Right contributors ends the logical Right hold. If such a frame occurs while RF1 stays physically held with a different layer role, returning RF1 to Right creates a fresh logical press.

No-reactivation consequence. Applying the owner's continuity rule to NR makes its lock follow the losing logical direction. Hold routed Right, press Left (Left wins, Right locks), release Left (neutral), then add or swap Right aliases (still neutral). Remove all eligible Rights for one sample, then re-enter the layer with RF1 still physically held: Right can activate again. A physical-source barrier would additionally require the original buttons to lift; a hybrid could re-arm on a fresh alias while aggregate Right remained active. Both give contributor identity a role in the outcome. NR remains an advanced policy in this design.

Accepted firmware comparison. A fresh two-axis host fixture with ordinary LF3/LF1 and LF5/LF2 pairs confirmed the history dependence of plain legacy 2IP. The identical simultaneous four-button sample gave neutral (128,128) from cold, Right+Up (228,228) after Left+Down then idle, and Left+Down (28,28) after Right+Up then idle. Legacy NR clears its history at idle. These are raw outputs of a synthetic fixture. The new 2IP tie rule gives neutral in all three histories. Existing ABI1 behavior remains available for exact legacy playback; no automatic migration is authorized. [F3]

## Architecture alternatives

| Option | Correctness, determinism and state | Wire, compatibility and authoring | Work, resources, safety and tests |
| --- | --- | --- | --- |
| A. Native axis cleaner directly in Evaluate | OR once and keep four axis histories outside FrameState. Correct if every effect/source uses the cleaned cardinals and legacy cleaning cannot erase an owned input first. | New native contract and explicit axis controls. ABI1/pair engine can continue unmodified. | Small bounded masks and four steps; couples transition tests to evaluator unless factored out. General Value tokens could export winner history to ordinary buttons. |
| B. Virtual logical bits before InputMode::HandleSocd | Many aliases work if reduced to a single dedicated bit per cardinal. Requires eight collision-free virtual endpoints, distinct per-axis histories, and correct warm-tie/NR semantics. Existing generic algorithm has different tie behavior. | Using real LF/RF bits shadows Config remap/legacy consumers. A separate virtual namespace or synthetic InputState plus dedicated pair list/state is effectively a new representation. No silent conversion. | Bit synthesis is cheap; extra copy, namespace, state and filtering cost RAM/flash. Test alias handoffs, simultaneous changes, backend observers, pair order and visibility in every token family. Exposed virtual bits can turn directional history into A/B logic. UX still needs axes. |
| C. Dynamically rewrite physical pairs | Two aliases against two opposites require multiple pairs. Sequential in-place clearing is order-dependent. Reusing a state slot transfers a winner/lock to a different pair; rebuilding drops history during layer/alias changes. | Conflicts with digest-bound ordered Config semantics and digest. Would need runtime-only copies, identity rules, state migration and a separate authoring abstraction. | Candidate pair growth is multiplicative, with only 10 existing slots. More RAM/cycles/tests for equivalent behavior, and easy to admit arbitrary button arbitration. Reject. |
| D. Native routing front end with pure axis transition kernel (recommended refinement of A) | Decode immutable descriptors at preparation, resolve stateless assignment choices, run one pure two-bit transition per axis with explicit history, publish cleaned state to typed consumers. An independent reference oracle can exhaust the state space. | Optional native ABI, four named-axis policies, mutually exclusive assignment groups. ABI1 remains exact. No invented physical bits or dynamic Config writes. | One bounded scan, four small state updates. Program bytes dominate growth. Parser/qualifier, source consumers, lifecycle and packaging are the main engineering cost. Closed consumer graph keeps temporal results out of arbitrary buttons. |

Use the native engine for the opted-in profile. Keep the existing ControllerMode entry point. It still provides original and static remapped snapshots. For the first routed ABI, require an empty Config SOCD pair list and an explicit four-policy vector. Generic HandleSocd therefore has zero pairs on this path. List all controlled direction contributors explicitly, including ordinary LF3 Left; preserve accepted legacy pipelines for programs with pairs. Reject a routed program attached to a nonempty pair list before publication. This conservative first version avoids double-cleaning, accidental mixed arbitrary pairs, and ambiguous postSocd input provenance. It leaves importing and using exact old custom profiles available.

The pure axis step may live in the native module or a shared internal library. Its signature is (axis policy, old axis state, two held bits) → (two output bits, next axis state). Restrict callers to the routed stick domain. Do not change generic socd.cpp to adopt these semantics. Avoid a second global preprocessing callback and avoid using another mode's legacy state.

## Stage boundaries and dataflow validation

| Stage | Inputs | Writes / allowed consumers |
| --- | --- | --- |
| 0. Snapshot + static remap | Physical button snapshot, ordered static remaps | Immutable original and preSocd bitsets. The remapped bit for many aliases already loses physical identity. |
| 1. Eligibility | Constants, original/preSocd bits, earlier strictly acyclic eligibility predicates only | Bounded booleans. Identify a contributor's physical source independently of its gate. Reuse all/any/none boolean semantics. |
| 2. Assignment | Physical held bit, base target, ordered conditional overrides referencing stage 1 | Exactly one target per physical group. OR into uncleaned cardinal mask or stateless digital action mask. Idle sources emit nothing. |
| 3. Axis | Four independent two-bit slices, four policies, previous history from this stream | Cleaned LS/RS cardinal mask and next state. Edge, lock, tie and winner are private runtime fields. |
| 4. Native outputs | Approved stateless inputs, selected stateless digital actions, typed cleaned cardinals | Evaluate remaining eligible table/effect logic. Directional lookup and digital stick flags agree on their input. Output ordering retains its documented precedence. |

ABI1 “early” is too broad. Its validator admits original/remapped/post tokens and earlier roles in early conditions. Base sources can read these early roles. Late conditions can also read direction activations. Digital bindings can depend on roles/directions/table winners; effect gates can read generated digital results. A rule “layer active when cleaned Right” combined with “layer supplies Right” is circular. A gate on A produced by the conditional assignment can create another cycle. Marking a downstream predicate “early” by name does not remove its transitive dependencies. [F6] [F7]

Four alternatives: evaluating all existing early conditions before cleaning would change the meaning of postSocd. Reusing the condition record shape with a separately counted, validated routing prefix preserves the compact vocabulary. A wholly separate condition language also works but duplicates the boolean evaluator and compiler. Compiling a restricted source subset into the typed prefix is the recommended combination. Firmware independently validates every token kind and topological reference, rejects forward/self edges, invalid IDs, cardinal/finalDigital references, table winner or any pointer into later stages. Canonicalize independent predicates by stable IDs, preserving dependencies. Do not run a fixed-point solver.

For an owned axis, existing Source()/Axes() paths need explicit handling. Replace base cardinal reads with the cleaned bits. Resolve every source used for selected-table, fixed/table/inline coordinate lookup or gated digital stick output through the appropriate typed clean stick, or prove the effect is stateless and independent of routed cardinals. A raw LF3/derived RF1 auxiliary source used for LS lookup must be rejected. Otherwise analog may still go Left while the digital flag says Right. Downstream fixed-coordinate overrides can be intentional; keep explicit priority, preserve all nine coordinates, and identify the winning effect in explanations. Keep the Nunchuk analog override last and test it separately. A defined directional mirror such as the built-in D-pad or RS/Nunchuk D-pad path can copy corresponding cleaned cardinal bits only as an explicit directional projection. If that projection lacks source/product authorization for a new profile, keep it disabled there. Preserve legacy projections exactly. [F6]

## Guided safety and conditional input authoring

The first authoring form is a per-physical-input assignment with one base action and a finite list of override entries. Each override has a stateless predicate, a unique local priority, and one action. Lower numerical priority wins among matches. Reject duplicate priorities and duplicate source groups; serialize in physical-ID/priority order. Disjoint groups have no inter-group priority. The physical ID is from original; an authored logical selector may intentionally use preSocd. Never reconstruct physical contributors from an ORed remap. If a routed physical input also feeds an existing legacy binding through a remap, require that edit to take explicit ownership or reject it. Do not clear a shared remapped bit, which would also clear untouched aliases.

```text
RF1    Base: Digital A     While LT3 is held: LS Right
LF3    Base: LS Left
RF2    Base: None          While LT3 is held: LS Right    (optional alias)
LS X   Last input wins     Other axes: explicit policies
```

Initially allow None, one ordinary digital output, or one of eight stick cardinals as assignment targets. Existing stateless modifiers and coordinate tables remain downstream features. A future routable modifier target needs its own bounded consumer rules. An unconditional group with a cardinal base covers fixed directions. Button-layout names and stick modifier table winners in today's app are distinct. Compile eligible hold predicates from original/remapped sources; never infer routing qualification from the winning table, display text, or an authoring note. Give each layer a preview of the selected action and its contributing source. The "RF1 → A unless LT3" branch and "LT3+RF1 → Right" branch are one assignment; clearing RF1's A contribution must preserve A from a different source. [S2] [S3] [S4]

Show four axis controls. For LS horizontal use No cleaning, Neutral, Last input wins, Prefer Left and Prefer Right. Use Down/Up for vertical, independently for RS. Today the guided editor accepts directly qualified opposing members and preserves advanced/custom pairs, including no-reactivation. Require at least one qualified contributor for each of the two opposing roles before enabling stateful cleaning. Preserve the MB1 menu-input exclusion through physical provenance and remap aliases; reject empty/one-sided stateful axes and test menu ownership explicitly. Empty or one-sided axes may use Off. Keep NR advanced under the existing guided authoring boundary. Imported firstPriority/secondPriority use the pair's actual member order; “first” is a static preference and may mean Right. Explain both the legacy pair and its ordered policy. Keep an exact raw representation for inspection/export. Expose no stateful A-versus-RF1 control. [S2]

Enforce the guided boundary in the compiler and new native admission path, including after edits/import. Compute transitive input provenance and direction-history dependencies over roles, sources, table winners/filters, binding masks, digital post-mask, D-pad, analog target/gate and generated digital paths. Allow an owned history only to select the correct stick's directional flags/coordinates or an explicitly sanctioned one-to-one directional projection. Reject history → role → ordinary digital binding, history → table winner → conditional A, history → trigger or other stick, and any feedback into eligibility. Validate this on the compiled graph and bound prepare-time scratch (fixed bitsets, iterative topological pass, no recursion). A stateless gate can select a coordinate table whose point is indexed by the cleaned stick. A shared table winner derived from history must not gate a button. OR the selected stateless digital-action mask with permitted independent digital bindings at digital emission. For a guided action, reject post-mask or competing writers that could forge or erase that action outside its declared assignment; preserve legitimate aliases through OR. Check implicit reads (effect.source, chosen table, built-in gates/tails) as well as named tokens. Reject multiple active action paths for a claimed physical source, including residual unconditional A bindings, masks or remapped aliases; permit its use as a stateless layer selector. For first-release admission, reject graphs whose exclusive ownership the checker cannot prove. Carry legacy unrestricted data only in its original format.

There is no timer, queue of inputs, pulse, stored output action, or programmably readable win/lock register. The immediate A on layer exit requires the physical RF1 to remain down. State answers only which opposing stick direction is admitted. This scope is an authoring/runtime capability claim; evaluating a specific tournament's rules would require that rule source.

## Runtime identity, publication and reset

FrameState is automatic inside Evaluate. PreparedView references immutable owned bytes and includes a generation. The present InputMode holds ten pair-indexed SocdStates; SetConfig assigns the pointer and does not clear them. Avoid introducing a global clear as part of this feature. Current Ultimate::SetConfig discards native selection and latches the admitted view/generation. ProfileStore::Activate invalidates prior leases/views and advances a nonzero RAM generation even for a reload and failed attempts. The mode-selection code reuses a global Ultimate instance. CommunicationBackend::SetGameMode currently assigns a pointer; menu entry/exit can bypass a fresh Ultimate construction. These are actual boundaries requiring explicit wiring. [F2] [F5] [F9] [F10] [F11] [F21] [F22]

Proposed ownership: one fixed RoutedAxisState block per independent gameplay evaluation stream, managed by the attachment of the Ultimate mode to its backend session. Evaluate receives it explicitly. A single active gameplay stream needs one block. A display that mirrors the same output reads the completed snapshot; an independently polling gameplay backend needs its own block. Do not key state only by backend enum, raw pointer, table winner, or InputState.counter (it increments per scanned source). No history inside a shared mode singleton across independent streams. Commit new axis history/output only after confirming the same valid published view/generation at the end of evaluation. On invalid/stale evaluation, neutralize and invalidate the stream. Retain no borrowed pointer in the history block.

| Event | Required result on next accepted frame |
| --- | --- |
| First attach, boot or reboot | Cold state. Compare physical holds to all-zero aggregate; one held direction rises; both held produce the specified tie. |
| Active profile/Config row changes, row rebound in place, profile reloaded including same ID/bytes | Clear all four histories and action/output caches on this activation. Match new row and preprocessing digest before evaluation. |
| Native candidate prepared but not active | Active stream continues. On successful generation replacement invalidate old attachment and cold-start the new generation. Failed activation that invalidates current generation cannot reuse its state. |
| Ultimate ↔ other mode, menu/detach/reattach | Retire departing attachment. Returning starts cold even if the singleton, same generation and Config address are reused. |
| Backend change/reconnect | Retire old session and initialize new one. Alternating calls for two concurrently attached independent streams do not reset one another. Mirror reads do not advance history. |
| Ordinary layer/table/alias change within an attachment | Preserve history; apply only aggregate transitions. A route table selection is not a profile switch. |

An activation serial plus verified native generation handles identity while attached. Explicitly invalidate on teardown and generation wrap before any reuse. Bound the number of live state blocks by the supported gameplay backend instances; inventory the concrete allocation sites before claiming an aggregate RAM figure.

## Formats, ABI and migration

Prefer a separately recognized native body encoding/engine ABI under the existing standalone UltimateProfile envelope (schema 5, bytes tag 8). Keep GNP5 encoding 1 / ABI 1 frozen. Allocate an explicit successor body encoding and ABI (proposed encoding 2 / ABI 2), and require a positively advertised install/read capability for it. Preserve the outer engine=1 native-family fail-closed marker so an old reader rejects an unfamiliar inner body. A bare engine=2 row is unsafe: the old dispatcher can select Legacy for an unknown marker and missing native profile. Confirm admission and downgrade on real firmware code paths before fixing numeric IDs. If the schema-5 owner contract disallows this dispatch, allocate a new standalone wrapper schema with the same native-family guard and upgrade the whole path together. No reinterpretation of reserved bytes in encoding 1. [F5] [F7] [F12]

| Surface | Proposed change and compatibility test |
| --- | --- |
| config.proto, SocdPair, static remaps | Keep existing fields and order. Do not overload button_dir1/button_dir2 or allocate virtual physical buttons. New behavior is contained by the native capability, with an empty legacy pair list on ABI2. Bind the exact row preprocessing digest. |
| PackageBody and managed row | Existing row field 4, native_body field 5, optional metadata field 7 suffice. Keep plain/rich package envelopes when independently validated. Teach assembly, parsing, CREATE/UPDATE, read/export, store recovery, selector/activation, root/version floors and capability/correspondence checks to recognize the new inner ABI. An old target must refuse before a persistent write or stay safely unavailable on unsupported stored data. Exercise the existing previous-revision fallback explicitly: refuse incompatible routed records or present recovery, with no automatic switch to a semantically different older revision. [F13] [F14] [F15] [F23] [F24] [S5] |
| Native program | Versioned header identifies routing predicate prefix, groups/alternatives and four ordered policies; closed, canonical, length-checked body. Reject mixed legacy/routed sources and arbitrary token kinds. Keep body ≤3336 and run old decoding on old bytes. Bind semantic data to the native digest and the ordered preprocessing context. |
| Human-readable source | Add an opt-in source revision with typed assignment groups, local override priority, four axis policies and stage-checked predicates. Preserve source v0/v1 and their canonical codecs. Domain-separate the new source digest. Keep table raw coordinates and all nine slots. [F16] |
| Portable Senscope project | New native/project discriminator or project v2; existing v1 uses closed keys and pins native_format_version=1. Preserve exact v1 import/export and its compiler identity. Show unsupported future projects as retained artifacts and offer original-byte export. Record source IDs, authored labels/explicit priorities and declarations in the editable project; only behavioral IDs/priority order need travel to the controller. [S6] |
| Authoring manifest | Existing rich metadata is inert identity for declared table slots/names. Routing behavior must survive its absence. No manifest change required if device inverse supplies stable generated predicate/group names and shows recovered naming. Author-only labels stay in the project. [S7] |
| Compiler, device inverse, explanation | Implement matching firmware/Python and TS validators/encoders, explicit capability target, canonical sorting, exact context binding and recovered routed semantics. Explain physical hold → selected action → aggregate → axis policy → allowed consumer; keep raw legacy pairs inspectable. Exercise byte preservation for retained packages and native semantic correspondence for rebuilt imports. Current inverse may regenerate the authoring digest; permit only that documented difference in semantic comparisons. [S8] [S9] [S10] |

Keep ABI1 as the default for existing projects, imports and ordinary saves. Never drop an arbitrary pair or reorder/deduplicate it on import. Do not migrate even an apparently standard pair on sight: aliases, overlaps, prior-pair mutations, old idle ties, NR behavior, shared consumers and source rereads can distinguish them. An optional “Create routed copy” can start from an eligible, fully characterized project. Show each member's direction and raw consumers, identify behavioral differences (including the warm tie), require explicit choices and create a separate artifact with its own version/target. Reject ambiguous/non-direction pairs and preserve their original. A new routed project can alternatively be authored from scratch. Retain exact original bytes for return to the original path. The accepted install target and the portable compiler source pin are separate identities. [S6] [S11]

## Resource envelope and performance gate

Accepted GNP5 validates exact length 608 + 3C + 2T + 9S + 4R + 6B + 32E, where C≤96 conditions, T≤768 tokens, 1≤S≤8 sources, R≤32 rules, B≤32 digital bindings, E≤16 effects. Body ≤3336 bytes; standalone native wrapper ≤3341, ordinary historical record ≤3373. Package boundaries differ: plain package ≤4491, rich ≤4865, inert metadata ≤371, maximum rich managed record 3840. Proposal-era ARM measurements give 132-byte FrameState (compile-time cap 144), 556-byte PreparedView, and 7792 bytes for active+candidate under a 7800-byte design gate. These are baselines, not measured headroom on the new target. [F6] [F7] [F13] [F14] [F17]

A concrete first-release budget for evaluation and admission follows. Counts are proposed engineering caps; exceeding one is an explicit compile/admission error. Prove these bounds with maximum accepted fixtures and one-over-limit failures. Do not enlarge the shared store to fit a design by assumption.

| Item | Proposed bound / how to check |
| --- | --- |
| Routed groups and alternatives | ≤32 physical groups, ≤64 total overrides, ≤8 overrides/group. One group can supply one active contributor; ≤32 active contributors across eight directions. Up to 16 stateless routing predicates using ≤64 tokens, drawn from the existing total condition/token budget. One scan per snapshot; fixed arrays/bitsets, no allocation. |
| Incremental program bytes | Illustrative 8-byte routing header (four policies, prefix/group/override counts, reserved); group 3 bytes (physical ID, base action, override count); override 2 bytes (predicate ID, action). Priority is the per-group canonical ordinal, with unique order preserved by inverse; arbitrary author priority numbers may stay project-only. Section costs 8+3G+2O, maximum 232 bytes. New eligibility predicates add 3Croute+2Troute, ≤176 bytes within the main pool, giving ≤408 gross before removing displaced bindings/conditions. For LF3 and RF1, one LT3 condition, one override: 21 bytes gross. Enforce the combined 3336 ceiling, including existing sections. A full-size v1 profile can require a deliberate redesign to fit. |
| Persistent state | Encode two prev bits, two winner bits and two lock bits in one byte per axis; four bytes/stream. With a 32-bit generation, 32-bit activation serial and flags/padding, target ≤16 bytes/stream. Reuse immutable prepared ownership already verified by dispatcher. The logical continuity model needs no persistent per-source lock masks. |
| Frame and prepared state | Hold raw aggregate and clean aggregate in byte masks, reuse existing eight cardinal booleans and role bank; four proposed next-state bytes plus a stateless digital mask. Target ≤12 additional frame bytes, keep actual sizeof(FrameState) ≤144. Target ≤4 added bytes per PreparedView by deriving route offsets and reusing header data; ≤8 across active+candidate. Check both enum layouts, alignment and all actual allocations. Do not materialize a second contributor table in RAM. |
| Poll cost | ≤64 additional predicate token reads, ≤32 physical-group tests, ≤64 override tests, four axis transitions, and a bounded mask publication. Cost independent of installed profile count. Instrument the full ControllerMode update on release-equivalent hardware for maximum/tail latency and deadline misses at the supported poll cadence, under largest program and simultaneous conflicts; compare the same backend/fixture against ABI1. Host timings give no Mk6 microsecond guarantee. |
| Stack, flash and static RAM | Proposed incremental hot-path automatic storage ≤16 bytes beyond measured baseline; inlining, spills and nested calls can exceed this even when FrameState fits. Measure compiler stack usage, complete linked call graph including IRQ and target high-water marks. Stay within all existing target/partition/stack gates; earlier modeled builds have exhausted a stack budget. Track .text/.rodata, .bss/.data, both enum modes and linked image/map deltas. Initial flash engineering target ≤4 KiB additional linked code/const data, subject to the smaller actual partition margin. No flash writes per frame. Admission's graph checks need their own bounded scratch and stack audit. [F17] [F18] |

Source JSON growth depends on IDs/names/formatting; a portable project also stores provenance and labels. Report canonical UTF-8 JSON, native, wrapper, package and record byte deltas separately for the example, ID27, and maximally dense fixtures. Never trade a previous ABI1 capacity or trust a design-era linker margin for a new encoding. Re-run target qualification before a hardware packet.

## Host, evaluator and admission test plan

| Test family | Inputs and required oracle |
| --- | --- |
| Basic, directions and buttons | Empty, LF3 only, RF1 alone, LT3 alone, LT3+RF1 only, all three, exit with RF1 held. Check A/R exclusivity, post-remap bits, selected contributor and each clean flag, final digital flags and all six analog bytes. Other A contributor must survive RF1 changing role. For every facing/axis test both raw extremes and an asymmetric non-center neutral table. |
| Per-policy histories | Use every row of the transition contract on LS X/Y and RS X/Y with signs mirrored. Exercise L→LR→L→idle, R→LR→R→idle, simultaneous→held→single, prior single→idle→both, layering creates first then opposite versus opposite then layer creates second, layer exit/re-entry and repeated held frames. Compare cold, warm, locked and tied states to the independent finite oracle. |
| Aliases and remaps | Distinct physical sources to same role, static many-to-one selector, last eligible release, same-sample handoff, same-role layer switch, and direction swap with the old side sustained by another alias. Reorder aliases, compare outputs/history every frame. Include a conditional physical input whose remapped bit is shared with a different A source. Reject unsafe residual bindings. |
| NR | R→LR→R gives R,L,neutral; keep RF1 physically down, remove/reapply eligibility. Expected R under logical unlock after full aggregate absence. If a second alias maintains R, it stays locked until that alias releases too. Test true physical release/repress, a surviving locked side, an opposite returning, both up reset, simultaneous tie and survivor. Assert that a same-sample alias handoff preserves a lock even when every physical contributor has changed identity. |
| Independent state and order | Simultaneous opposite edges on two axes, different policies, one locked and one tied. Compare to four separately stepped oracles. Permute disjoint layer groups and their physical IDs, include competing overrides with declared priority and conflicting/duplicate priority rejections. |
| Output forks and safety | Probe base and effect lookup, inline/selected tables, fixed effects, winner filters, direction-only digital gates, D-pad bypass, Nunchuk C/connected tail and output sentinels. Exercise a raw auxiliary-source attempt and every indirect history-to-button/trigger route. Reject post/late references in routing prefix, role cycles, invalid source IDs, indices and counts, duplicate source ownership and mixed Config pairs. |
| Reset/failure/stream isolation | Begin from stored winner and NR lock. Test all lifecycle rows including same-ID reload, in-place Config rebind, generation replacement/invalidation during frame, unplug/replug, menu round trip, two distinct polling streams and a mirrored receiver. An invalid dispatch emits neutral with no latent commit for the next session. |
| Legacy and portability | Run accepted short/default-enum frozen-output matrix and independent corpus, current native compiler/inverse tests, ID27 exact wire and historical Y2 vectors, package plain/rich correspondence, arbitrary ordered imported overlapping pairs, unsupported capability/old reader, store CREATE/UPDATE/lifecycle/restore and byte-preserving round trips. Compare every ordinary output bit and all analog axes; zero drift for non-opt-in programs. [F8] [H9] [S12] |
| Cross-implementation | Generate source→native→package→decode→source fixtures with independent vendor/Python and Senscope TS outputs; native Admit and actual C++ Evaluate must agree with reference for every reachable axis transition. Include every single-byte structural boundary, max/count+1, mask/reserved fields, integrity/digest/ordered-row mismatches, downgrade and power-loss fixtures. Side-by-side old/new explanation and preview use the same golden traces. |

Existing corpus verification performed here: the accepted native runner passed 1,124,032 full-output comparisons per legacy schema 1, 2 and 3 (3,372,096 total) against its frozen legacy implementation. These include all six SOCD policies, remap aliases and Nunchuk. This is a reproduction of the accepted baseline, not a compatibility result for future code. The research-only state oracle also checked every reachable (state, next mask) pair for the proposed logical-release model: 16 per stateless policy, 24 Last, 32 NR. Stable repeated frames, subset-of-held, lock exclusion and one-winner invariants held. The implementation milestone must still exercise the entire existing corpus and both target layouts.

## Small later hardware packet

Bind one separately approved candidate firmware SHA/build, exact installed profile + Config row/digests, backend, receiver version and controller hardware identity. Use the explicit owner fixture: RF1 base A, LT3+RF1 LS Right, physical LF3 LS Left, optional LT3+RF2 second Right alias, no effects/masks that override the test signal. Use a deliberately simple, known raw left/neutral/right fixture, record receiver representations before scoring. In this packet N means the neutral test coordinate. Last input wins is the main policy. Start independent sequences with all released. Record raw report or decoded A and LS X for each stable observation, together with input instructions, expected/observed and artifact hashes.

| Step | Held sequence | Expected receiver result |
| --- | --- | --- |
| 1 | RF1 | N, A on |
| 2 | LT3 then RF1 | R, A off |
| 3 | LF3 | L, A off |
| 4 | Hold LF3, hold LT3, add RF1 | L → R, A off throughout |
| 5 | Hold LT3+RF1, add LF3 | R → L, A off |
| 6 | LF3+RF1, add LT3 without releasing either | L with A → R without A |
| 7 | Continue 6, release LT3 only | L with A on the first sampled eligible frame. Separately with no LF3 the stick returns to N. |
| 8 | LT3+RF1, add RF2, release RF1, release RF2 | R, R, R, N; A off throughout |
| 9 if the candidate exposes NR | With NR fixture: routed R → add L → release L → leave layer holding RF1 → re-enter → physically release/repress RF1 | R → L → N → N with A → R → N/R under logical unlock. Use the host alias vector for lock persistence across an uninterrupted handoff. |

The B0XX input viewer transmits selected physical input bits and omits LT3. The miniscreen can corroborate profile/backend and physical dots. Neither is an oracle for final A or stick X. Use an admitted receiver/report decoder on this backend that actually exposes both outputs; record its calibration and capture cadence. If its sampling cannot distinguish adjacent polls, it can certify steady transitions only. The exact-frame/tie/handoff oracle belongs to synchronized host vectors unless a synchronized hardware input/output capture is separately available. An unavailable receiver leaves the hardware result pending. Historical layout PASS and an in-game animation cannot substitute for it. No new controller operation or gameplay evidence was part of this research. [F19] [F20]

## Milestones for a later Goal

1. Carry the owner-confirmed aggregate press, tie and handoff rules into the implementation contract and golden vectors. Apply logical release to any supported NR path. Freeze allowed consumers and exclusive assignment rules. Curator authors bounded contracts. Existing UX/project and hardware evidence remain separately owned.

2. Establish immutable baseline corpora plus independent frame-vector oracle for the successor. Pin production call sites, supported streams, capabilities, reset/failure lifetimes, exact resource limits and package/downgrade behavior. Fail the milestone on ambiguous stream identity or unsafe old-reader fallback.

3. Specify versioned, canonical bytes and two independent encoders/validators. Add admission/recovery and malformed-device-input tests; verify no existing source/project/package bytes move. Confirm illustrated record sizes, whole-frame stack and partition feasibility before locking a wire contract.

4. Implement only the opt-in firmware evaluator and stream lifecycle from those contracts. Prove four axis transitions, typed consumers, immutable input aggregation and no state carryover. Require full existing differential gates and target resource evidence.

5. Implement versioned portable authoring, inverse, qualified axis controls, per-input override editor, preview and explanation. Verify imported pair preservation, old projects, unavailable targets, parity with the firmware oracle and source/package correspondence.

6. Prepare the small hardware packet at the exact validated candidate. Hardware execution/acceptance and any later promotion need separate approval. Stop on mismatch and retain the input sequence and raw observations.

## Reproduce the host evidence

Use an isolated checkout or archive of the firmware pin with its existing host Nanopb/toolchain dependencies available. The commands operate only on a temporary working copy. The runner covers the actual remap, static SOCD, native preparation/publication and evaluator. It prints output buttons, both sticks and both triggers. The expected values extracted below are LS X, A and the two horizontal digital LS flags.

```text
mkdir -p out
python3 -c 'import sys,pathlib; sys.path.insert(0,"tools"); import check_glyph_profile_native_ultimate as n; n.compile_runner(pathlib.Path("out").resolve())'
# Run the Python witness below from the same checkout with the out directory.
```

### Full six-policy host witness

```python
from pathlib import Path
import subprocess,sys
sys.path.insert(0,'tools')
import glyph_native_profile_json as codec
p=codec.load_json('profiles/examples/SyntheticSingle.v1.profile.json')
def early(name,all_=(),any_=(),none=()):
    return dict(name=name,stage='early',all=list(all_),any=list(any_),none=list(none))
p['conditions']=[early('routed',('preSocd:LT3','preSocd:RF1')),early('right',any_=('postSocd:LF1','condition:routed')),early('baseA',('preSocd:RF1',),none=('preSocd:LT3',))]
p['directionSources']=[dict(name='ls',left='postSocd:LF3',right='condition:right',down='false',up='false'),dict(name='rs',left='false',right='false',down='false',up='false')]
p['leftStickSource']='ls'
p['rightStickSource']='rs'
p['digitalBindings']=[dict(when='condition:baseA',outputs=['buttonA'],winnerTable='any')]
frames=[0,1<<16,1<<2,(1<<2)|(1<<16),(1<<2)|(1<<16)|(1<<34),(1<<16)|(1<<34),1<<16,0,1,(1<<2)|1]
Path('out/frames').write_text(''.join(f'{x:x}\n' for x in frames))
for pol,name in enumerate(codec.POLICIES):
    p['preprocessing']['socd']=[dict(first='LF3',second='LF1',policy=name)]
    Path('out/probe.pb').write_bytes(codec.compile_profile(p))
    # GameModeConfig(mode_id=3, socd_pairs=[{LF3,LF1,policy}])
    Path('out/context.pb').write_bytes(bytes([8,3,26,6,8,3,16,1,24,pol]))
    out=subprocess.check_output(['out/native-runner','out/probe.pb','sequence','out/context.pb','out/frames'],text=True).splitlines()
    obs=[(int(s.split()[1]),int(s.split()[0],16)&1,(int(s.split()[0],16)>>18)&3) for s in out]
    assert obs[:8]==[(128,0,0),(128,1,0),(28,0,1),(28,1,1),(28,0,3),(228,0,2),(128,1,0),(128,0,0)],obs
    print(name,obs[4],obs[-1])
```

### Ordinary 2IP simultaneous opposites on both axes

```python
from pathlib import Path
import subprocess, sys
sys.path.insert(0, 'tools')
import glyph_native_profile_json as codec
p = codec.load_json('profiles/examples/SyntheticSingle.v1.profile.json')
p['directionSources'] = [
    dict(name='ls', left='postSocd:LF3', right='postSocd:LF1',
         down='postSocd:LF5', up='postSocd:LF2'),
    dict(name='rs', left='false', right='false', down='false', up='false')]
p['leftStickSource'], p['rightStickSource'] = 'ls', 'rs'
p['preprocessing']['socd'] = [
    dict(first=a, second=b, policy='secondInputPriority')
    for a,b in [('LF3','LF1'), ('LF5','LF2')]]
Path('out/ties.pb').write_bytes(codec.compile_profile(p))
Path('out/ties.ctx').write_bytes(bytes([8,3,26,6,8,3,16,1,24,2,26,6,8,5,16,2,24,2]))
# Both axes start from idle each time. Only the preceding history differs.
both = 0b10111
for label, prior, expected in [('cold',0,128), ('Left+Down then idle',0b10100,228),
                               ('Right+Up then idle',0b00011,28)]:
    Path('out/ties.frames').write_text(f'{prior:x}\n0\n{both:x}\n{both:x}\n')
    rows = subprocess.check_output(['out/native-runner','out/ties.pb','sequence',
        'out/ties.ctx','out/ties.frames'], text=True).splitlines()
    xy = [tuple(map(int,r.split()[1:3])) for r in rows[-2:]]
    assert xy == [(expected,expected)]*2, (label,xy)
    print(label,xy[0])
```

### ID27 recovery and host replay

```python
from pathlib import Path
import sys,subprocess
sys.path.insert(0,'tools')
import glyph_native_profile_json as g
import glyph_serial_config_tool as w
pb,jf,_=w.load_runtime_proto_modules(Path.cwd())
p=g.load_json('profiles/ultimate/Ultimate.profile.json')
gold=Path('tools/fixtures/native_profile_json/Ultimate.pb')
assert g.compile_profile(p)==gold.read_bytes()
c=pb.GameModeConfig(mode_id=pb.MODE_ULTIMATE)
for r in p['preprocessing']['remaps']:
    c.button_remapping.add(physical_button=g.INPUTS.index(r['physical'])+1,activates=g.INPUTS.index(r['activates'])+1)
for r in p['preprocessing']['socd']:
    c.socd_pairs.add(button_dir1=g.INPUTS.index(r['first'])+1,button_dir2=g.INPUTS.index(r['second'])+1,socd_type=g.POLICIES.index(r['policy']))
Path('out/id27.ctx').write_bytes(c.SerializeToString())
samples=['','LT3 RF1','LT3 RF2','LT3 RF1 RF3','LT3 RF2 RF3','LT3 RF2 RF4','LT3 RF2 RF4 LF5','LT3 RT1','LT3 RT1 RF4','LT2 RF2','RF5','LT6']
Path('out/id27.frames').write_text(''.join(f'{sum(1<<g.INPUTS.index(b) for b in s.split()):x}\n' for s in samples))
out=subprocess.check_output(['out/native-runner',str(gold),'sequence','out/id27.ctx','out/id27.frames'],text=True)
for s,line in zip(samples,out.splitlines()):print(s or 'none',line)
```

### Three accepted frozen-legacy differential matrices

```python
import sys,subprocess
from pathlib import Path
sys.path.insert(0,'tools')
import glyph_serial_config_tool as w
from check_glyph_profile_native_ultimate import convert,make_v3_artifact
pb,jf,_=w.load_runtime_proto_modules(Path.cwd())
cfg,_=w.encode_artifact_payload(make_v3_artifact(),pb,jf)
for v in (1,2,3):
    c=pb.Config()
    c.CopyFrom(cfg)
    p=c.ultimate_profiles[0]
    p.schema_version=v
    if v<3:p.ClearField('output_program')
    if v==1:
        for fld in ('roles','routing_slots','table_rules','default_table_id'):p.ClearField(fld)
    n,_=convert(p,pb.GameModeConfig(mode_id=pb.MODE_ULTIMATE),pb,'historical_compatibility')
    Path('out/matrix.pb').write_bytes(n.SerializeToString())
    Path('out/legacy.pb').write_bytes(c.SerializeToString())
    print(v,subprocess.check_output(['out/native-runner','out/matrix.pb','matrix','out/legacy.pb'],text=True))
```

### Proposed axis oracle and reachable-state checks

```python
# Proposed logical-release model. Integers are two-bit direction masks.
from collections import deque
N,L,R,BOTH=0,1,2,3
def axis(policy, prior, held):
    prev,winner,locked=prior
    locked &= held
    rise=held & ~prev
    if policy in ('off','neutral','left','right'):
        out=held if held!=BOTH else {'off':BOTH,'neutral':N,'left':L,'right':R}[policy]
        return (held,N,N),out
    if held!=BOTH:
        winner=held & ~locked
    elif rise==BOTH:
        winner=N
    elif rise:
        winner=rise
        if policy=='nr':
            locked |= BOTH ^ winner
    return (held,winner,locked),winner

def seq(policy,frames):
    state=(N,N,N)
    out=[]
    for frame in frames:
        state,result=axis(policy,state,frame)
        out.append(result)
    return tuple(out)

for p in ('off','neutral','left','right','last','nr'):
    pending=deque([(N,N,N)])
    visited=set()
    while pending:
        old=pending.popleft()
        if old in visited:continue
        visited.add(old)
        for h in range(4):
            state,out=axis(p,old,h)
            assert not out & ~h and not out & state[2]
            assert p=='off' or out!=BOTH
            assert axis(p,state,h)==(state,out)
            pending.append(state)
    print(p,len(visited)*4,'reachable transitions')
for p in ('last','nr'):
    assert seq(p,[L,N,BOTH,BOTH,L])==(L,N,N,N,L)
    assert seq(p,[R,BOTH,BOTH,R])==(R,L,L,R if p=='last' else N)
    assert seq(p,[R,BOTH,L,BOTH,R])==(R,L,L,R,R)
    assert seq(p,[L,BOTH,L,BOTH])==(L,R,L if p=='last' else N,R)

# Each sample lists held base Left, base Right and eligible layer Right.
def sampled(samples):
    return [(L if left else N) | (R if base_r or layer_r else N)
            for left, base_r, layer_r in samples]

for policy in ('last','nr'):
    # Right first, then Left. Adding a second Right and handing off to it
    # must preserve Left as winner, even though Right was suppressed.
    assert seq(policy, sampled([(0,1,0),(1,1,0),(1,1,1),(1,0,1)])) == (R,L,L,L)
    # Simultaneous base or layer-created opposites, even after prior history.
    for earlier in (N,L,R):
        assert seq(policy, [earlier,N,BOTH,BOTH,R])[-3:] == (N,N,R)
    # A tie stays neutral when an alias joins or replaces the original Right.
    assert seq(policy, sampled([(1,1,0),(1,1,1),(1,0,1),(0,0,1)])) == (N,N,N,R)
    # One sample with zero eligible Rights releases the role. Re-entry rises.
    assert seq(policy, sampled([(0,0,1),(1,0,1),(0,0,1),(0,0,0),(0,0,1)]))[-2:] == (N,R)
```

## Source register

The links identify audited Git objects. The Senscope UX revision was verified in a local checkout. Access to those source links depends on repository and commit availability. Each commit and path can also be inspected with `git show`.

- **F1** · [src/core/ControllerMode.cpp · lines 9–111](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/core/ControllerMode.cpp#L9-L111) (7396b7b16357)
- **F2** · [src/core/InputMode.cpp · lines 13–86](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/core/InputMode.cpp#L13-L86) (7396b7b16357)
- **F3** · [src/core/socd.cpp · lines 5–95](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/core/socd.cpp#L5-L95) (7396b7b16357)
- **F4** · [schema/haybox/config.proto · lines 348–352](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/schema/haybox/config.proto#L348-L352) (7396b7b16357)
- **F5** · [src/modes/Ultimate.cpp · lines 779–827](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/modes/Ultimate.cpp#L779-L827) (7396b7b16357)
- **F6** · [src/modes/UltimateNativeEvaluator.cpp · lines 5–105](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/modes/UltimateNativeEvaluator.cpp#L5-L105) (7396b7b16357)
- **F7** · [src/modes/UltimateNativeProfile.cpp · lines 87–214](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/modes/UltimateNativeProfile.cpp#L87-L214) (7396b7b16357)
- **F8** · [tools/fixtures/profile_native_ultimate/native_runner.cpp · lines 33–106](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/tools/fixtures/profile_native_ultimate/native_runner.cpp#L33-L106) (7396b7b16357)
- **F9** · [HAL/pico/src/core/ProfileStore.cpp · lines 1381–1424](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/HAL/pico/src/core/ProfileStore.cpp#L1381-L1424) (7396b7b16357)
- **F10** · [src/core/mode_selection.cpp · lines 127–176](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/core/mode_selection.cpp#L127-L176) (7396b7b16357)
- **F11** · [src/core/CommunicationBackend.cpp · lines 28–65](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/core/CommunicationBackend.cpp#L28-L65) (7396b7b16357)
- **F12** · [include/modes/UltimateNativeProfile.hpp · lines 7–35](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/include/modes/UltimateNativeProfile.hpp#L7-L35) (7396b7b16357)
- **F13** · [include/core/PackageRequestWire.hpp · lines 269–361](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/include/core/PackageRequestWire.hpp#L269-L361) (7396b7b16357)
- **F14** · [HAL/pico/src/core/ProfileStorePackage.inc · lines 511–527](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/HAL/pico/src/core/ProfileStorePackage.inc#L511-L527) (7396b7b16357)
- **F15** · [schema/haybox/package.proto · lines 3–20](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/schema/haybox/package.proto#L3-L20) (7396b7b16357)
- **F16** · [tools/glyph_native_profile_json.py · lines 180–238](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/tools/glyph_native_profile_json.py#L180-L238) (7396b7b16357)
- **F17** · [docs/runtime_config/profile_native_ultimate/architecture_proposal.md · lines 49–59](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/docs/runtime_config/profile_native_ultimate/architecture_proposal.md#L49-L59) (7396b7b16357)
- **F18** · [docs/planning/gopt-qualification/resource/CANDIDATE_RESOURCE_SUMMARY.json · lines 1–24](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/docs/planning/gopt-qualification/resource/CANDIDATE_RESOURCE_SUMMARY.json#L1-L24) (7396b7b16357)
- **F19** · [src/comms/B0XXInputViewer.cpp · lines 21–60](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/comms/B0XXInputViewer.cpp#L21-L60) (7396b7b16357)
- **F20** · [HAL/pico/src/display/InputDisplay.cpp · lines 31–58](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/HAL/pico/src/display/InputDisplay.cpp#L31-L58) (7396b7b16357)
- **F21** · [include/modes/UltimateNativeEvaluator.hpp · lines 5–21](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/include/modes/UltimateNativeEvaluator.hpp#L5-L21) (7396b7b16357)
- **F22** · [include/core/InputMode.hpp · lines 17–25](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/include/core/InputMode.hpp#L17-L25) (7396b7b16357)
- **F23** · [HAL/pico/src/core/ProfileStoreLifecycle.inc · lines 145–154](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/HAL/pico/src/core/ProfileStoreLifecycle.inc#L145-L154) (7396b7b16357)
- **F24** · [HAL/pico/src/core/GlyphPackageSourceReader.cpp · lines 355–365](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/HAL/pico/src/core/GlyphPackageSourceReader.cpp#L355-L365) (7396b7b16357)
- **H1** · [docs/runtime_config/latest_y2_layout_source_owned_port.md · lines 52–105](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/9842724b12b92988acfd7ed870512e055d79e3b5/docs/runtime_config/latest_y2_layout_source_owned_port.md#L52-L105) (9842724b12b9)
- **H2** · [docs/calibration/latest_y2_layout_source_owned_port_hardware_result_2026-06-29.md · lines 43–72](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/a96c4826991d629e1570ba8a0017d14323956fe2/docs/calibration/latest_y2_layout_source_owned_port_hardware_result_2026-06-29.md#L43-L72) (a96c4826991d)
- **H3** · [src/modes/Ultimate.cpp · lines 305–392](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/4351b951916abbfbcaffec6f4512571a17d15ca5/src/modes/Ultimate.cpp#L305-L392) (4351b951916a)
- **H4** · [src/modes/Ultimate.cpp · lines 670–727](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/4351b951916abbfbcaffec6f4512571a17d15ca5/src/modes/Ultimate.cpp#L670-L727) (4351b951916a)
- **H5** · [src/modes/Ultimate.cpp · lines 298–307](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/bb1a588bce27dc129e1d3aaa879c783deba6444d/src/modes/Ultimate.cpp#L298-L307) (bb1a588bce27)
- **H6** · [src/prototypes/senscope/SenscopePrototypeDirection.cpp · lines 109–131](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/d6ef2e0566843a2c974ab0f6f19c48baedefa538/src/prototypes/senscope/SenscopePrototypeDirection.cpp#L109-L131) (d6ef2e056684)
- **H7** · [src/modes/SenscopePrototype.cpp · lines 17–50](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/6f3daf11e0434a79d1572becc89013d321bbea67/src/modes/SenscopePrototype.cpp#L17-L50) (6f3daf11e043)
- **H8** · [src/modes/Ultimate.cpp · lines 750–783](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/5cdffaf2a60a3626d919cd6c4d5e2306fdff6359/src/modes/Ultimate.cpp#L750-L783) (5cdffaf2a60a)
- **H9** · [profiles/ultimate/README.md · lines 13–45](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/profiles/ultimate/README.md#L13-L45) (7396b7b16357)
- **H10** · [profiles/ultimate/Ultimate.profile.json · lines 460–585](https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/profiles/ultimate/Ultimate.profile.json#L460-L585) (7396b7b16357)
- **S1** · [docs/project/research/SZ9_B1_REAL_PROFILE_CORRESPONDENCE.md · lines 43–55](https://github.com/SenatorSSB/senscope/blob/e2eb07d9a82d492e1b7e6e5298e42df24e31ad33/docs/project/research/SZ9_B1_REAL_PROFILE_CORRESPONDENCE.md#L43-L55) (e2eb07d9a82d)
- **S2** · [apps/web/src/builder/SocdEditor.tsx · lines 15–159](https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/apps/web/src/builder/SocdEditor.tsx#L15-L159) (9702f79c0010)
- **S3** · [apps/web/src/builder/ControllerStickDirections.tsx · lines 17–96](https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/apps/web/src/builder/ControllerStickDirections.tsx#L17-L96) (9702f79c0010)
- **S4** · [packages/glyph-project/src/controllerButtonHold.ts · lines 11–54](https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-project/src/controllerButtonHold.ts#L11-L54) (9702f79c0010)
- **S5** · [packages/glyph-protocol/src/package-body.ts · lines 34–55](https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-protocol/src/package-body.ts#L34-L55) (9702f79c0010)
- **S6** · [packages/glyph-project/src/index.ts · lines 12–80](https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-project/src/index.ts#L12-L80) (9702f79c0010)
- **S7** · [packages/glyph-protocol/src/authoring-manifest.ts · lines 49–86](https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-protocol/src/authoring-manifest.ts#L49-L86) (9702f79c0010)
- **S8** · [packages/glyph-native/src/inverse.ts · lines 33–123](https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-native/src/inverse.ts#L33-L123) (9702f79c0010)
- **S9** · [packages/glyph-project/src/completeProfile.ts · lines 178–201](https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-project/src/completeProfile.ts#L178-L201) (9702f79c0010)
- **S10** · [packages/glyph-project/src/profileExplanation.ts · lines 138–238](https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-project/src/profileExplanation.ts#L138-L238) (9702f79c0010)
- **S11** · [packages/glyph-project/src/inspection.ts · lines 25–35](https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-project/src/inspection.ts#L25-L35) (9702f79c0010)
- **S12** · [apps/web/src/builder/ProfileControllerWorkspace.test.tsx · lines 142–239](https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/apps/web/src/builder/ProfileControllerWorkspace.test.tsx#L142-L239) (9702f79c0010)

[F1]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/core/ControllerMode.cpp#L9-L111
[F2]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/core/InputMode.cpp#L13-L86
[F3]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/core/socd.cpp#L5-L95
[F4]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/schema/haybox/config.proto#L348-L352
[F5]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/modes/Ultimate.cpp#L779-L827
[F6]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/modes/UltimateNativeEvaluator.cpp#L5-L105
[F7]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/modes/UltimateNativeProfile.cpp#L87-L214
[F8]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/tools/fixtures/profile_native_ultimate/native_runner.cpp#L33-L106
[F9]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/HAL/pico/src/core/ProfileStore.cpp#L1381-L1424
[F10]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/core/mode_selection.cpp#L127-L176
[F11]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/core/CommunicationBackend.cpp#L28-L65
[F12]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/include/modes/UltimateNativeProfile.hpp#L7-L35
[F13]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/include/core/PackageRequestWire.hpp#L269-L361
[F14]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/HAL/pico/src/core/ProfileStorePackage.inc#L511-L527
[F15]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/schema/haybox/package.proto#L3-L20
[F16]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/tools/glyph_native_profile_json.py#L180-L238
[F17]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/docs/runtime_config/profile_native_ultimate/architecture_proposal.md#L49-L59
[F18]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/docs/planning/gopt-qualification/resource/CANDIDATE_RESOURCE_SUMMARY.json#L1-L24
[F19]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/src/comms/B0XXInputViewer.cpp#L21-L60
[F20]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/HAL/pico/src/display/InputDisplay.cpp#L31-L58
[F21]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/include/modes/UltimateNativeEvaluator.hpp#L5-L21
[F22]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/include/core/InputMode.hpp#L17-L25
[F23]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/HAL/pico/src/core/ProfileStoreLifecycle.inc#L145-L154
[F24]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/HAL/pico/src/core/GlyphPackageSourceReader.cpp#L355-L365
[H1]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/9842724b12b92988acfd7ed870512e055d79e3b5/docs/runtime_config/latest_y2_layout_source_owned_port.md#L52-L105
[H2]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/a96c4826991d629e1570ba8a0017d14323956fe2/docs/calibration/latest_y2_layout_source_owned_port_hardware_result_2026-06-29.md#L43-L72
[H3]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/4351b951916abbfbcaffec6f4512571a17d15ca5/src/modes/Ultimate.cpp#L305-L392
[H4]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/4351b951916abbfbcaffec6f4512571a17d15ca5/src/modes/Ultimate.cpp#L670-L727
[H5]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/bb1a588bce27dc129e1d3aaa879c783deba6444d/src/modes/Ultimate.cpp#L298-L307
[H6]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/d6ef2e0566843a2c974ab0f6f19c48baedefa538/src/prototypes/senscope/SenscopePrototypeDirection.cpp#L109-L131
[H7]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/6f3daf11e0434a79d1572becc89013d321bbea67/src/modes/SenscopePrototype.cpp#L17-L50
[H8]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/5cdffaf2a60a3626d919cd6c4d5e2306fdff6359/src/modes/Ultimate.cpp#L750-L783
[H9]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/profiles/ultimate/README.md#L13-L45
[H10]: https://github.com/SenatorSSB/glyph-ultimate-expanded-fw/blob/7396b7b163579122aa87fa10a3d658393b446bc8/profiles/ultimate/Ultimate.profile.json#L460-L585
[S1]: https://github.com/SenatorSSB/senscope/blob/e2eb07d9a82d492e1b7e6e5298e42df24e31ad33/docs/project/research/SZ9_B1_REAL_PROFILE_CORRESPONDENCE.md#L43-L55
[S2]: https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/apps/web/src/builder/SocdEditor.tsx#L15-L159
[S3]: https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/apps/web/src/builder/ControllerStickDirections.tsx#L17-L96
[S4]: https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-project/src/controllerButtonHold.ts#L11-L54
[S5]: https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-protocol/src/package-body.ts#L34-L55
[S6]: https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-project/src/index.ts#L12-L80
[S7]: https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-protocol/src/authoring-manifest.ts#L49-L86
[S8]: https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-native/src/inverse.ts#L33-L123
[S9]: https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-project/src/completeProfile.ts#L178-L201
[S10]: https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-project/src/profileExplanation.ts#L138-L238
[S11]: https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/packages/glyph-project/src/inspection.ts#L25-L35
[S12]: https://github.com/SenatorSSB/senscope/blob/9702f79c0010714c368b732a674e0e4f06e6e39d/apps/web/src/builder/ProfileControllerWorkspace.test.tsx#L142-L239
