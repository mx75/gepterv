# ISPGDS14/18/22 .DEV differential analysis — 2026-11-29

## Baseline and inputs

- Repository: mx75/gepterv, branch main.
- Starting HEAD: d89b1818bb76ff21210a9deb548d680045c0cc2e.
- Latest Actions state checked: newest visible run remains QEMU/FreeDOS run #6 (46291838314), completed/failure. Runtime work remains paused; no DOS execution was attempted.
- Source: apps_extracted/DATAIO/LIB4/ABEL4PLD.DEV, 260,862 bytes, blob SHA 4b21d17b52920edb0a9f0c0ca0b6a314f0d5b8e9.
- Payload ranges (from the validated directory):
  - ISPGDS14: offset 86,103, length 480
  - ISPGDS18: offset 86,586, length 565
  - ISPGDS22: offset 87,159, length 652

## Exact same-offset comparison

Compared raw bytes at identical offsets, only over the common 480-byte span. Five maximal runs of 3+ consecutive bytes are identical across all three payloads:

| Offset | Length | Interpretation |
|---:|---:|---|
| 0 | 17 | Common header/prefix region |
| 19 | 17 | Identical run |
| 49 | 18 | Identical run |
| 69 | 92 | Long shared region |
| 162 | 69 | Long shared region |

These runs account for 213 of the 480 byte positions in the common span. The other positions differ between at least one pair. This is a byte-for-byte observation only; the runs are not assigned to header fields, device logic, pin data, or other semantics.

The three payloads have lengths 480, 565 and 652 bytes. Their length increments are +85 and +87 bytes. This near-equal growth is interesting but does not yet demonstrate a fixed per-pin/per-I/O record size; no independent pin-count mapping has been established from the payload.

## Byte-distribution observations

| Payload | Distinct byte values | Zero bytes |
|---|---:|---:|
| ISPGDS14 | 123 | 4 |
| ISPGDS18 | 125 | 4 |
| ISPGDS22 | 128 | 5 |

All three are dense binary data, not text records or simple zero-padded tables. Printable fragments appear in all three but do not provide reliable field labels.

## What this establishes

- These three exact target names point to non-empty payloads using the same general binary format.
- There are substantial identical same-offset regions, including a 92-byte run and a 69-byte run.
- Their total payload lengths increase by nearly equal increments.

## What it does not establish

- No field boundaries or meanings are identified.
- No proof that payload length is directly proportional to pin count, number of terms, number of product terms, or fuse count.
- No proof that the compiler successfully loads or accepts the definitions.
- No inference about manufacturer order codes or JEDEC generation.

## Next bounded step

Compare the three payloads using shifted sequence alignment and inspect the differing intervals after the long shared regions. Test whether any stable internal block repeats at a constant stride, without assigning semantics. If no repeatable structural signal emerges, stop reverse-engineering this payload family and return to other static ABEL4 evidence. Keep QEMU/FreeDOS paused until the DOS622 environment details arrive.
