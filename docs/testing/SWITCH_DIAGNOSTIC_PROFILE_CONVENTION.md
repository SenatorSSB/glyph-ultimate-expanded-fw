# Temporary Switch diagnostic profiles

Any future temporary Switch diagnostic profile must provide distinct physical controls for every supported game-button output and every LS/RS cardinal direction individually. This convention covers temporary transport and output fixtures. The owner chooses the controls for gameplay profiles.

| Runtime outputs | Required independent physical inputs |
| --- | --- |
| Face buttons | One each for A, B, X and Y |
| Shoulder buttons | One each for button L and button R |
| Digital triggers | One each for digital trigger L and digital trigger R |
| System buttons | One each for Start, Select, Home and Capture |
| Left stick | One each for LS Left, Right, Down and Up |
| Right stick | One each for RS Left, Right, Down and Up |

For the current Ultimate ABI3 digital and cardinal masks this requires 20 distinct inputs. Supply a physical control map for the actual plate. Test each input from neutral by pressing it alone and releasing it. Record the expected runtime field, the observed transport or visual response, and any unobservable field. Backend button serialization and Switch system actions can limit what the owner sees. [ABI3 bundle fields](../architecture/ULTIMATE_NATIVE_ABI3.md)

Compound controls may supplement the individual controls. Keep every stick test operable without B. Put modifier activators and layer selectors on additional controls where practical, and keep critical movement and modifier tests observable throughout a press, hold and release. On the prior Switch route B closed the stick visualizer and each view showed only one stick. Use separate runs for those views and identify observations that need synchronized receiver data. [Prior Switch session](../evidence/routed_stick_abi3/hardware/results/20261201-switch-owner-session/README.md)
