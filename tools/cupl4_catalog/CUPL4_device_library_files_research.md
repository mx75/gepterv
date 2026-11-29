# CUPL 4.0a device-library file cross-check

**Snapshot:** 2026-11-29  
**Scope:** independent cross-check of the 23 physical mnemonics present in CUPL 4.0a and absent from the frozen CUPL 3.2 master.  
**Result:** the extracted CUPL 4.0a device-library files independently contain all 23 CUPL4-only mnemonics. This confirms their membership in the distributed device libraries and provides a useful package/library grouping cross-check. It does not identify exact semiconductor ordering codes or certify a specific third-party programmer.

## Source files and mnemonic membership

The repository contains the following extracted binary device-library files under apps_extracted/CUPL4/:

| Device-library file | CUPL4-only mnemonic(s) found in its embedded device-name strings | Interpretation |
|---|---|---|
| PLD20.DL | g16v8a, g16v8as, p18g8 | 20-pin device library |
| PLD24.DL | g20v8a, g20v8as, p16p4c, p16p8c, pc224, xl78c800 | 24-pin device library |
| PLD28.DL | p1016c4, p1016pe8, p1020rp4 | 28-pin device library |
| PLD28SMT.DL | g16z8lcc, g16z8malcc, g16z8mslcc, g16z8slcc, g20v8alcc, g20v8aslcc, g22v10lcc, p16p4clcc, p16p8clcc, pc224lcc | 28-pin surface-mount/LCC library |
| PLD40.DL | f48n22 | 40-pin device library |

The 23 mnemonic occurrences above account for every CUPL4-only target in the comparison set. This is a useful independent cross-check against the 0DEV.LST inventory and the release-note mapping documented in [CUPL4_only_targets_research.md](CUPL4_only_targets_research.md).

## Additional observation: programmer and JEDEC context

The bundled apps_extracted/CUPL4/INFO.TXT describes the ALLPRO-88 as a universal device programmer that can integrate with CUPL as a PLD development workstation. It states that the programmer was qualified by semiconductor manufacturers and describes its expandable programming-pin-driver configurations.

The same file describes TESTPLA as a utility for 20- and 24-pin PLDs that can analyze existing JEDEC files and generate test vectors.

Together with the CUPL Quick Reference Guide's documented .JED output flow, these files establish that CUPL 4.0a was distributed with a JEDEC-oriented programming workflow and product-level programmer integration. However:

- the ALLPRO-88 statement is general product information, not a per-device support list;
- no exact programmer model/firmware capability matrix for the 23 target mnemonics was found in these files;
- the device-library files contain CUPL mnemonics and architecture metadata, not manufacturer orderable suffixes;
- library membership does not establish that every physical variant or package suffix can be programmed by a particular programmer.

Therefore **no order_codes field is populated** from this evidence.

## Evidence handling

- Treat the .DL embedded mnemonic strings as evidence of CUPL library membership only.
- Treat the library filename grouping as a package/library grouping clue, not as a manufacturer package code.
- Do not infer orderable suffixes from LCC, SMT, or pin count alone.
- Keep all 23 order-code fields unresolved until an exact manufacturer orderable code and relevant JEDEC/programmer evidence are found.

## Repository sources

- [PLD20.DL](../../apps_extracted/CUPL4/PLD20.DL)
- [PLD24.DL](../../apps_extracted/CUPL4/PLD24.DL)
- [PLD28.DL](../../apps_extracted/CUPL4/PLD28.DL)
- [PLD28SMT.DL](../../apps_extracted/CUPL4/PLD28SMT.DL)
- [PLD40.DL](../../apps_extracted/CUPL4/PLD40.DL)
- [INFO.TXT](../../apps_extracted/CUPL4/INFO.TXT)
- [CUPL 4.0a release notes](../../apps_extracted/CUPL4/README)
- [CUPL4-only target research](CUPL4_only_targets_research.md)
