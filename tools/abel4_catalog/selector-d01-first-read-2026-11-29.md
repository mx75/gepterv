# DEVSEL.D01 first binary read — 2026-11-29

## Retrieval method and CI result

The GitHub repository-file connector repeatedly returned an empty payload for the 1,694,720-byte `DEVSEL.D01` object, despite returning its correct blob SHA. To avoid treating that connector limitation as a missing/empty source file, the ABEL4 Actions workflow was adjusted to include the original repository file directly in the existing `abel4-device-export` artifact.

- Workflow change commit: `ba956f087c6a2f4b15d1fc55f29f2283546818a1`.
- Workflow run #17: `46279381462`, `completed/success`.
- Artifact: `abel4-device-export`, artifact ID `15316759160`.
- ZIP entry: `apps_extracted/DATAIO/LIB4/DEVICES/DEVSEL.D01`.
- Extracted byte length: exactly 1,694,720 bytes, matching the Git object size.
- D01 begins with a VISTA 3.10 header.

This is the original source file copied by checkout into the Actions artifact; it was not re-encoded or transformed.

## First structural observations

A printable-string scan found 17,398 strings of at least three printable ASCII bytes and 4,937 occurrences of the repeated `no_stock_number` field marker.

For each of those 4,937 markers, the immediately preceding NUL-terminated printable string begins exactly 40 bytes earlier. The marker positions have four recurring distances:

| Distance between marker positions | Count |
|---:|---:|
| 268 bytes | 3,273 |
| 488 bytes | 1,641 |
| 536 bytes | 10 |
| 756 bytes | 12 |

This demonstrates a structured record collection with at least two common record extents/variants; it is not a flat string table. It is not yet safe to call 268 or 488 the complete record size because record boundaries and variable fields have not been decoded.

The first 336 name/marker pairs form a device-name-like sequence, beginning with `ACT1`, `E0310`, `E0320`, and continuing through architecture/device mnemonics including `F9804`, `P16V8HD`, `P16Z8`, `P20CG10`, `P20RA10`, `P22V10`, `P24V10`, `XC723644`, and `XC727284`. The next sequence begins with manufacturer part-designation-like strings such as `A1010-JQ44B`, `A1010-JQ44C`, and `A1010-JQ44M`. Treat this as a provisional table boundary inferred from the name sequence, not a fully decoded schema fact.

The D01 header and record prefixes contain little-endian numeric fields and repeated metadata strings such as `no_stock_number`, `--`, and `blank_user_field`. Their exact meanings and relationships to DBD fields remain unresolved.

## Unmatched-target cross-check

The 15 unmatched DEVICES.TXT target strings were searched case-insensitively as exact substrings in D01. None appears as an exact full target string:

- `E1210`
- `F9804Cx`
- `FPGA2020`
- `H2020A84`
- `ISPGDS14`
- `ISPGDS18`
- `ISPGDS22`
- `P16V8HDC`
- `P16Z8C`
- `P20CG10C`
- `P20RA10G`
- `P22V10GC`
- `P24V10C/R/S`
- `XC727268`
- `XC7723644`

Important substring distinction: `FPGA2020` occurs 15 times only as the prefix of complete part-designation strings such as `FPGA2020-40C-84PP`; it was not found as a standalone device-name entry. Similarly, D01 contains the related but different device names `F9804`, `P16V8HD`, `P16Z8`, `P20CG10`, `P20RA10`, `P22V10`, `P24V10`, `XC723644`, and `XC727284`, not the unmatched target spellings.

This corroborates the earlier D02/K01/menu string scan. It still does not prove that the ABEL4 compiler cannot accept a target through a different alias, parent mapping, or hard-coded lookup.

## Current conclusion

D01 is now successfully retrieved and proven to be a populated VISTA 3.10 binary database. Its printable content exposes a substantial device-name-like region followed by part-designation-like records. The record structure is not decoded yet, so no field-level relation or target alias should be asserted from this scan alone.

## Next bounded step

Compare D01 record prefixes and offsets with the DBD dictionary and the 56-byte-stride K01 index. Establish how a D01 record is referenced from K01 and which DBD fields map to the visible string slots. Begin with a few known control names (`P16V8HD`, `P20RA10`, `XC723644`) and their part rows, then test one unmatched candidate only if the decoded relationships provide a direct route. Do not restart BDS crosswalk work or infer JEDEC support from database presence.
