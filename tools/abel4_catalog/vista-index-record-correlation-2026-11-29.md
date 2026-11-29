# VISTA index-to-record correlation — 2026-11-29

## Baseline and scope

- Starting `main` HEAD: `c1986c71018dde23f9ad7b2644ebad6d471b193e`.
- Latest ABEL4 workflow run at start: #17, `46279381462`, completed/success.
- Re-read DBD, D02 and K01 from the repository; D01 was taken from the verified run #17 artifact (1,694,720 bytes).
- This is a first structural correlation, not a complete VISTA decoder.

## K01: repeated index-entry structure

- K01 size: 1,040,384 bytes.
- The printable key strings occur at a 56-byte stride. For the inspected entries, the key string begins 24 bytes into the 56-byte entry.
- A 32-bit value at entry offset +40 (16 bytes after the key string start) is a stable identifier candidate.
- Examples:
  - K01 entry with key `P16V8`: identifier bytes `A7 00 00 01` = little-endian `0x010000A7`.
  - K01 entry with key `P20RA10`: `D9 00 00 01` = `0x010000D9`.
  - K01 entry with key `XC723644`: `40 01 00 01` = `0x01000140`.
- K01 contains multiple entries for some identical names (e.g. `P16V8`, `P20RA10`, `XC723644`). Therefore a key string alone is not a unique row identifier; the other fields and identifier must be retained.

## D01: matching identifiers in named records

D01 contains the same 32-bit values immediately 24 bytes before the matching device-name string:

| Name | D01 name offset | 32-bit value at name - 24 | K01 identifier |
|---|---:|---:|---:|
| `P16V8` | 52,794 | `0x010000A7` | `0x010000A7` |
| `P20RA10` | 69,934 | `0x010000D9` | `0x010000D9` |
| `XC723644` | 103,726 | `0x01000140` | `0x01000140` |

This is a direct byte-level correlation across three control names. It supports the interpretation that these K01 entries carry a D01 record key/identifier. The semantic name of this field and its full scope (all K01 entry classes) are not yet established.

D01 name records also carry the visible `no_stock_number` marker 40 bytes after the device name. The three examples above have differing gaps to the next marker (268/488 bytes depending on record), confirming that the enclosing D01 record/table layout is not a simple uniform flat array.

## D02: separate device/architecture records, not yet joined

- D02 contains the control names `P16V8`, `P16V8HD`, `P20RA10`, `P20RA10C`, `P20RA10N`, and `XC723644`.
- In the inspected D02 region, the name positions for the first two P16V8-family entries are 222 bytes apart; P20RA10-family records also appear at 222-byte intervals. This suggests a compact fixed-width device/architecture record region, but it is not yet a full table-boundary proof.
- D02 has other leading numeric fields (for example the visible first 32-bit values near P16V8/P20RA10/XC723644 are 0x99, 0xCB, and 0x12E respectively). These do not equal the D01/K01 identifiers above.
- Some other K01 occurrences of the same names appear to carry small 16-bit values around the D02 range, but no unambiguous D02 foreign-key interpretation is claimed yet. A systematic record-level join is still required.

## DBD dictionary relevance

DBD confirms the logical schema vocabulary includes `ARCH_INFO`, `CHIP_INFO`, `MAN_INFO`, `DEV_NAME`, `PART_NAME`, `PART_ID`, `MAN_ID`, and relation names `ARCH_TO_CHIP`, `ARCH_ALIASES`, `MAN_TO_CHIP`. These names support the existence of separate architecture, chip, manufacturer and relationship data, but the dictionary's binary descriptors have not yet been decoded into a field-offset map.

## Conclusions

1. A reproducible K01-to-D01 identifier correlation has been demonstrated for three known device names.
2. K01 has a 56-byte repeated entry pattern; the key string and candidate identifier occupy stable positions in the inspected entries.
3. D02 contains a separate set of device/architecture records, but its relationship to the D01/K01 identifier is not yet decoded.
4. No inference about compiler acceptance, alias support, or JEDEC generation follows from these database links alone.

## Next bounded step

Decode the K01 entry classes and D02 identifiers systematically. Use the three proven controls to locate matching D01 records, then inspect corresponding K01 entries for both D01 and D02-style identifiers. Decode the DBD field descriptors only as needed to assign semantics to those numeric slots. Do not start bulk order-code research or revisit the already completed BDS unmatched-target review.
