# ABEL4PLD.DEV payload first structural comparison — 2026-11-29

## Baseline

- Repository: mx75/gepterv, branch main.
- Starting HEAD: 8bffc90a66d5c9be2a8120e24b4bf6e2308eee46.
- Latest Actions runs checked: QEMU/FreeDOS run #6 (46291838314) completed/failure; previous QEMU run #5 (46289740669) completed/success. QEMU work is paused per project direction; no runtime inference is made here.
- Source: apps_extracted/DATAIO/LIB4/ABEL4PLD.DEV, 260,862 bytes, blob SHA 4b21d17b52920edb0a9f0c0ca0b6a314f0d5b8e9.
- Extracted payloads using the already validated directory offsets and lengths. No source files or payload bytes were modified.

## Samples

| Entry | Offset | Length | First 16 bytes |
|---|---:|---:|---|
| P22V10.DEV | 190,209 | 823 | 4B 50 27 1F 77 20 24 6E 74 1B 60 5E 02 05 F0 22 |
| P16V8HDC.DEV | 107,265 | 1,532 | 4B 50 27 1F 77 20 24 6E 74 1B 60 5E 42 17 F0 2D |
| P16Z8C.DEV | 122,004 | 477 | 4B 50 27 1F 77 20 24 6E 74 1B 60 5E 42 17 4C 2D |
| P20RA10G.DEV | 154,462 | 1,035 | 4B 50 27 1F 77 20 24 6E 74 1B 60 5E 02 41 11 2A |
| P22V10GC.DEV | 192,715 | 847 | 4B 50 27 1F 77 20 24 6E 74 1B 60 5E 02 05 F0 22 |
| F9804C1.DEV | 81,037 | 1,268 | 4B 50 27 1F 77 20 24 6E 74 1B 60 74 35 34 00 15 |
| ISPGDS14.DEV | 86,103 | 480 | 4B 50 27 1F 77 20 24 6E 74 1B 60 24 65 4A 5E 58 |
| ISPGDS18.DEV | 86,586 | 565 | 4B 50 27 1F 77 20 24 6E 74 1B 60 24 65 4A 5E 58 |
| ISPGDS22.DEV | 87,159 | 652 | 4B 50 27 1F 77 20 24 6E 74 1B 60 24 65 4A 5E 58 |

## Structural observations

1. Every sampled device payload starts with the four-byte signature 4B 50 27 1F, consistent with the earlier scan that 327 of 328 indexed payloads share it (VERSION.DEV is the exception).
2. The sampled device payloads share an 11-byte common prefix: 4B 50 27 1F 77 20 24 6E 74 1B 60. Byte 11 onward varies by payload.
3. P22V10.DEV and P22V10GC.DEV share the first 14 bytes, then diverge. This is a byte-level similarity only; it does not establish that one is a package variant or reveal the meaning of the differing fields.
4. ISPGDS14/18/22.DEV share the same first 16 bytes and differ in payload lengths (480/565/652 bytes). This is a useful controlled family for subsequent structural comparison, but no field boundaries have yet been established.
5. The payloads are not plain-text records. Printable ASCII fragments are interspersed with high-bit and control bytes; no reliable device-name, package, pin-count, or fuse-field text was identified in these samples.
6. No compression/encryption algorithm, record schema, or semantic field assignment is established. Do not treat byte offsets as pins, terms, fuses, package IDs, or target identifiers without further repeatable evidence.

## Conclusion

The directory offsets and lengths lead to coherent binary payloads with a shared format marker and common initial bytes. This confirms that the nine exact target names identified in the directory pass have corresponding non-empty .DEV data blocks. It does not establish that the ABEL4 compiler accepts each target, that the payloads are valid for the current compiler build, or that JEDEC output can be generated.

The next useful static step is a differential analysis of same-family payloads (especially ISPGDS14/18/22 and P22V10/P22V10GC), looking for stable repeated structures and length-correlated regions. Keep semantic interpretations explicitly provisional. Do not resume QEMU/FreeDOS until the user's DOS622 PATH/environment details are available; do not begin order-code research in this step.
