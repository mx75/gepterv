# VISTA K01-to-D02 index correlation — 2026-11-29

## Baseline and artifact

- Starting `main` HEAD: `d5f49dda10d2ef8e99ec2201fe61d5a6f468cb49`.
- Latest prior ABEL4 run #17 (`46279381462`) was completed/success.
- Extended `.github/workflows/abel4-device-export.yml` to include D02, DBD and K01 in the artifact, alongside D01.
- Run #18: `46280081531`, completed/success; artifact ID `15317204369`.
- Artifact contains the exact repository copies: D01 1,694,720 bytes; D02 87,040; DBD 3,215; K01 1,040,384.

## D02 record identifier

For the three control records, a 32-bit little-endian value immediately 32 bytes before the device-name string is:

| D02 name offset | Name | D02 identifier |
|---:|---|---:|
| 43,498 | `P16V8` | `0x0099` |
| 43,720 | `P16V8HD` | `0x009A` |
| 56,366 | `P20RA10` | `0x00CB` |
| 56,588 | `P20RA10C` | `0x00CC` |
| 82,632 | `XC723644` | `0x012E` |

These values are distinct from the 32-bit D01 record keys (e.g. `P16V8` D01 key `0x010000A7`). D01 and D02 therefore use separate identifier spaces in the observed records.

## K01-to-D02 matching field

For the corresponding K01 name entries, the 16-bit little-endian value at name-string offset +46 equals the D02 identifier:

| Name | K01 name offset | K01 value at +46 | D02 value |
|---|---:|---:|---:|
| `P16V8` | 71,228 | `0x0099` | `0x0099` |
| `P16V8HD` | 71,284 | `0x009A` | `0x009A` |
| `P20RA10` | 81,468 | `0x00CB` | `0x00CB` |
| `P20RA10C` | 81,524 | `0x00CC` | `0x00CC` |
| `XC723644` | 908,972 | `0x012E` | `0x012E` |

This is a direct byte-level join between K01 name entries and D02 records. It is not merely a name match.

## Broader scan

A scan of printable K01 name strings and their candidate +46 16-bit values against D02 name/identifier pairs found:
- 585 matching K01 name occurrences;
- 290 distinct (name, D02 identifier) pairs represented among those occurrences.

K01 repeats some name/identifier pairs in separate regions; therefore 585 is an occurrence count, not a count of unique D02 records. The repeated occurrences are consistent with multiple index/group contexts, but their exact semantics are not yet decoded. The scan is a candidate join based on byte-level name and identifier agreement; it does not assign a formal DBD field name.

## Combined model so far

- K01 has a D01-oriented entry class: a 32-bit value at name offset +16 matches the 32-bit D01 key stored 24 bytes before the corresponding D01 name. Verified controls: `P16V8` = `0x010000A7`, `P20RA10` = `0x010000D9`, `XC723644` = `0x01000140`.
- K01 also has a D02-oriented entry class: a 16-bit value at name offset +46 matches the 32-bit D02 identifier stored 32 bytes before the D02 name. Verified controls include `P16V8`, `P16V8HD`, `P20RA10`, `P20RA10C`, and `XC723644`.
- The two key spaces are distinct. Do not treat D01 and D02 identifiers as interchangeable.
- DBD provides logical schema labels such as `ARCH_INFO`, `CHIP_INFO`, `MAN_INFO`, `ARCH_TO_CHIP`, `ARCH_ALIASES`, and `MAN_TO_CHIP`, but numeric offsets have not yet been formally mapped to those labels.

## Limits and next step

The join is strong for the controls and broad scan, but exact K01 table boundaries, row classes, and the formal semantic names of the identifier fields remain open. Next, classify K01 regions by repeated 56-byte layouts and the two identifier patterns, then compare their names/IDs against D01 and D02 systematically. Decode DBD descriptors only to validate field semantics. Do not resume ordering-code research or repeat the BDS unmatched-target review.
