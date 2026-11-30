# Linked routed-stick resource proof

Run this checker from an exact, completed canonical Mk6 build. It reads the ELF, MAP, generated Nanopb headers, and project sources. It extracts ARM disassembly and compiles two independent layout probes. The checker runs entirely on the host.

```sh
python3 docs/evidence/routed_stick_abi2/resources/measure_native.py \
  --repo "$candidate_checkout" \
  --source "$candidate_git_sha" \
  --elf "$candidate_checkout/.pio/build/glyph_mk6/firmware.elf" \
  --map "$candidate_checkout/.pio/build/glyph_mk6/firmware.map" \
  --toolchain "$arm_gnu_bin_directory" \
  --out "$evidence_directory" \
  --require-engineering-targets
```

The optional `--baseline-elf` regenerates both accepted inventories. The checked-in compressed inventories are a portable alternative. The baseline is the previously accepted firmware source `7396b7b1`. Its ELF SHA-256 is `97f271469e7085a1eaabc04cbfdc6c2e1b9a98d7cb2f37cf44c56d6859037657`. The checker verifies the hashes of both decompressed inventories. It verifies the embedded candidate Git SHA, matches ELF sections to the MAP and reports the hashes of each supplied artifact.

| Output | Evidence |
| --- | --- |
| `summary.json` | Exact flash, RAM, heap capacity, per-core reservations and modeled stack bounds. The two ARM enum modes have separate owner, history, stream, frame, body and view sizes. |
| `composition.json` | Each sum on the native ABI1 and routed ABI2 output paths, and changed package, identity and receive paths. Figures include the applicable foreground and IRQ upper bounds. |
| `core0.json` | Source-predicate replay of the retained package, storage and physical-selection paths. The qualified 680-byte classifier owner already includes its IRQ. |
| `resource/core1-bound-graph.json` | Actual core1 startup and loop graph and bound. The combined envelope adds the core1 outer frame and SIO IRQ. |
| `changed-shapes.json` | Per-function changes against the accepted inventory, including maximum local frame, direct edges, tails and indirect sites. |
| `resource` | Extracted linked functions, vtables, sections, symbols and complete demangled disassembly. |
| `abi-layout.cpp`, `*-layout.nm` | Inspectable ARM object layout probes. |

The checker resolves runtime virtual calls against the concrete gameplay receiver and Ultimate mode. The receiver’s ABI2 branch and its ABI1 fallback are mutually exclusive. It retains the full local frame at ordinary calls and treats reused Thumb branches conservatively. It validates that the lifecycle callback is a zero-stack leaf and that the retained TinyUSB IRQ enclosure has the same linked shape. The four GameCube, Switch, DInput and XInput reports use the physical IRQ envelope of 408 bytes. Configurator, boot and core1 retain their separately qualified envelopes.

For package admission, structural preparation and full routed consumer checks occur on alternative paths through the shared validator. Context digest computation is an alternative to the routed admission child. For runtime identity the full Config protobuf envelope conservatively covers a standalone legacy UltimateProfile, which is itself one nested field of Config. The native schema-5 wrapper emits its bounded bytes through a top-level callback. The SHA sink’s ROM copy is charged in both cases. ReadPacket consumes from the COBS and coordinated CDC owners before request decoding or filesystem work.

The unchanged physical hard gates are two 2048-byte stacks, 199632 bytes of linked static RAM, the modeled core1 envelope of 1152, the existing flash partition and 524288-byte filesystem, native active plus candidate ownership of at most 7800, PreparedView of at most 560, FrameState of at most 144 and body capacity of 3336 bytes. Each routed backend holds four history bytes within a 16-byte stream member. The extra engineering checks cover 16 additional bytes on either native hot path and 4096 additional flash bytes versus the accepted build. Flash program bytes are the sum of boot2, text, rodata and data. The initialized flash span additionally includes the OTA and partition regions.

These are static, linked bounds. Measured execution time, deadline misses and hardware stack high-water marks require an exact-artifact device run.
