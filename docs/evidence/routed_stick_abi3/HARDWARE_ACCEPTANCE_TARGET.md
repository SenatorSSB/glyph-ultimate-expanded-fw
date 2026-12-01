# ABI3 owner-present hardware acceptance target

Physical result **NOT_TESTED**. Use the official Nintendo WUP-028 GameCube receiver route as the primary route. Before a separately authorized session, identify the exact candidate commit and retained UF2 SHA-256, verify every dummy package digest and hardware trace, capture the owner's private recovery material, and confirm the controller and receiver identities. Stop on any identity or capability mismatch. Record observed receiver button fields and raw stick bytes frame by frame.

| Dummy | Required observations |
| --- | --- |
| Multi | One held input emits LS Right+Up, RS Left+Down, A+B+button R and the dual modifier. Press opposing contributors independently and together. Score each cleaned axis while A, B and R persist. |
| Last | Base RF1 emits A. Hold RF1, switch LT3 and score the same held input becoming Right. Run both press orders, same-sample tie, survivor, alias addition and RF1/RF2 handoff. |
| NR | Lock the earlier direction, release the winner and hand off the locked direction between aliases. Record neutral until one sampled frame of aggregate absence. Re-enter through a layer while held. Preserve during a powered poll gap and cold-start on a new session. |
| Sparse | Exercise LS-only, RS-only, dual and overlapping modifier effects. With LS Down-Right, RS Up and mixed-source modifier, score LS Down-Right and the RS asset's Up-Right slot. Neutralize LS X and RS Y separately and score slots 8 and 6. |
| Fixed | Establish a Last conflict with Right winning. Engage the fixed effect, then release only RF4 while both directions remain held. Verify LS X returns from 213 to 228 and B releases. Releasing Right next exposes Left at X 28. Score digital outputs throughout. |

Repeat attachment and identity smokes on XInput, DInput and Switch USB. Record target frame timing and stack high-water measurements on approved instrumented targets and identify the tested binary separately. Score only observable receiver states. Preserve traces for cold start, reboot, same-ID reload and profile departure/return. Record each unobserved route as NOT_TESTED. The owner performs hardware operations only under the later exact packet.
