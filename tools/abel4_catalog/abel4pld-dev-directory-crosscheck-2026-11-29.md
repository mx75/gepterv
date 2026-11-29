# ABEL4PLD.DEV directory-index cross-check — 2026-11-29

## Baseline and method

- Repository: `mx75/gepterv`, branch `main`, HEAD before this analysis: `64c2fb38b41c8911c176b4fa77acc4e3dad9c8f9`.
- Read the original `apps_extracted/DATAIO/LIB4/ABEL4PLD.DEV` from GitHub at that commit (260,862 bytes; blob SHA `4b21d17b52920edb0a9f0c0ca0b6a314f0d5b8e9`).
- The file begins with ASCII `  252388\r\n`, followed by binary data. A large trailing region contains repeated printable records shaped like `NAME.DEV offset length ""`.
- These records appear to be a directory/index of named `.DEV` payloads with offsets and lengths. The offset/length semantics are strongly suggested by the regular record shape, but have not yet been validated by extracting and parsing the referenced payloads.
- Exact case-insensitive byte-string matching was performed for all 15 previously unmatched compiler target mnemonics.

## Exact `.DEV` directory entries for previously unmatched targets

| Compiler target | Directory entry | Payload offset | Length | Finding |
|---|---|---:|---:|---|
| `ISPGDS14` | `ISPGDS14.DEV` | 86,103 | 480 | Exact name |
| `ISPGDS18` | `ISPGDS18.DEV` | 86,586 | 565 | Exact name |
| `ISPGDS22` | `ISPGDS22.DEV` | 87,159 | 652 | Exact name |
| `P16V8HDC` | `P16V8HDC.DEV` | 107,265 | 1,532 | Exact name |
| `P16Z8C` | `P16Z8C.DEV` | 122,004 | 477 | Exact name |
| `P20CG10C` | `P20CG10C.DEV` | 141,461 | 1,024 | Exact name |
| `P20RA10G` | `P20RA10G.DEV` | 154,462 | 1,035 | Exact name |
| `P22V10GC` | `P22V10GC.DEV` | 192,715 | 847 | Exact name |
| `P24V10C/R/S` | `P24V10C.DEV` | 203,327 | 552 | Slash-group component |
| `P24V10C/R/S` | `P24V10R.DEV` | 203,884 | 868 | Slash-group component |
| `P24V10C/R/S` | `P24V10S.DEV` | 204,760 | 559 | Slash-group component |

Thus 9 of the 15 unmatched target strings have exact same-name `.DEV` index entries, counting the three members of the slash-form target as one compiler target. This is direct ABEL4PLD.DEV directory evidence that device-definition payloads exist under those names. It is stronger than BDS-family resemblance, but does not yet prove that ABEL4 accepts each target through the complete compile path or produces JEDEC output.

## Related but non-exact entries

- `F9804Cx`: no literal `F9804Cx.DEV` entry. The directory does contain `F9804C0.DEV`, `F9804C1.DEV`, `F9804C2.DEV`, and `F9804C4.DEV` at offsets 79,757; 81,037; 82,317; and 83,597 respectively, each with length 1,268. This aligns with the explicit ARCH.BDS alias members C1/C2/C4 plus the C0 file, but does not establish that the compiler target spelling `F9804Cx` expands to them.
- `FPGA2020`: no literal directory entry. Earlier BDS evidence links FPGA2020-* part records to internal name `XC727284`, but this is not a literal ABEL4PLD.DEV filename match.
- `XC7723644`: no literal directory entry. The earlier BDS name `XC723644` is a distinct string and is not an entry in this directory listing.

## No literal `.DEV` directory entry found

`E1210`, `H2020A84`, `XC727268`, `FPGA2020`, `F9804Cx`, and `XC7723644` have no exact same-name `.DEV` directory entry. For `F9804Cx`, the related C0/C1/C2/C4 entries are noted above. For `FPGA2020` and the XC targets, do not infer a mapping from related BDS names or sibling pin counts.

## Full 15-target result

- Exact `.DEV` directory name: 9 compiler targets (including the three-member `P24V10C/R/S` group).
- Related but non-exact directory entries: `F9804Cx` (C0/C1/C2/C4 variants).
- No exact or direct related `.DEV` directory entry established: `E1210`, `FPGA2020`, `H2020A84`, `XC727268`, `XC7723644`.
- These are directory-index findings only. Do not equate an index entry with a successful compiler lookup, supported JEDEC target, or manufacturer order code.

## Next bounded task

Decode a small set of referenced `.DEV` payloads using the directory offsets/lengths and compare the payload structure for:
1. exact BDS/target control `P22V10` and exact previously-unmatched targets `P16V8HDC`, `P16Z8C`, `P20RA10G`, `P22V10GC`;
2. one absent target such as `E1210`;
3. the related-but-non-exact cases `F9804C1` and `F9804Cx`.

First validate that directory offsets and lengths point to coherent payloads. Do not infer semantic fields without repeatable structural evidence. Keep QEMU/FreeDOS paused until the DOS622 environment details are available; do not begin order-code web research yet.


## Payload-range validation

A second pass parsed all directory records and checked their ranges against the binary payload region ending at byte 252,388:

- 328 records parsed; all 328 names are unique.
- All 328 offsets are within the payload region, all lengths are nonzero, and every `offset + length` is at or before byte 252,388.
- No two indexed payload ranges overlap.
- Maximum payload end is byte 252,381, leaving 7 bytes before the directory-region boundary.
- 327 of 328 payloads begin with the same four-byte signature `4B 50 27 1F`; the remaining entry is `VERSION.DEV`, beginning `4B 15 38 30`.
- Sample slices for `P22V10.DEV` (190,209; 823 bytes), `P16V8HDC.DEV` (107,265; 1,532 bytes), `F9804C1.DEV` (81,037; 1,268 bytes), `ISPGDS14.DEV` (86,103; 480 bytes), and `P22V10GC.DEV` (192,715; 847 bytes) all land on coherent, in-bounds binary payloads with the common device-payload signature.

This validates the directory offset/length interpretation as a non-overlapping index into the payload area. It does not decode the payload schema: the blocks are binary and their internal fields remain unknown. The common signature is evidence of a shared payload format, not a decoded device identity or proof of compiler/JEDEC behavior.
