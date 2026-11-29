# ABEL4 unmatched-target investigation — batch 2 — 2026-11-29

## Baseline

- `main` HEAD checked before work: `883bee48f9c47dffe5633265dbf24809071358e5`.
- Latest ABEL4 Actions run: #16, completed/success, run ID `46278556323`, head `11ed0486a124473f5bea893e7ed98ac466fe479a`.
- Inspected artifact `abel4-device-export` from run 16, including DEVICES.TXT export, manufacturer BDS rows, architecture rows and aliases.
- This report is source cross-reference evidence, not JEDEC-generation validation.

## Findings

### P16V8HDC — close BDS name match, but target suffix is not declared as alias

- DEVICES.TXT maps AMD/MMI part `CE16V8HD` to target variants `P16V8HD` and `P16V8HDC` (DIP-24 and PLCC-28); raw status `N`.
- AMD.BDS contains `PALCE16V8HD-15PC` (DIP-24) and `PALCE16V8HD-15JC` (PLCC-28), both with internal device name `P16V8HD`.
- Thus the vendor part and package variants are represented in BDS, but only under `P16V8HD`; no explicit alias `P16V8HDC` was found. Strong device-family candidate, not an exact mnemonic match.

### P16Z8C — matching Lattice family/parts, internal name lacks C suffix

- DEVICES.TXT maps SGS-Thomson part `16Z8` to `P16Z8` and `P16Z8C`, DIP-24 and PLCC-28; raw status `O`.
- LAT.BDS has ispGAL16Z8-20/25 LP (DIP-24) and LJ (PLCC-28) parts, all under internal name `P16Z8`.
- No explicit alias for `P16Z8C` was found. The PLCC-28 package correspondence is strong evidence of a package-specific naming difference, but not an explicit compiler alias.

### P20CG10C — matching PEEL parts, internal name lacks C suffix

- DEVICES.TXT lists Gould and Intn'l CMOS part `20CG10`, target variants `P20CG10` and `P20CG10C`, DIP-24 and PLCC-28; raw status `O`.
- GLD.BDS and ICT.BDS contain PEEL20CG10 variants with internal name `P20CG10`, across DIP-24 and PLCC-28.
- No explicit `P20CG10C` alias was found. The target's C variant is represented by package variants under the unsuffixed BDS internal name, but target equivalence remains a candidate.

### P20RA10G — related architecture family exists, but not a direct vendor-part join

- DEVICES.TXT maps Lattice and National `20RA10UES` to `P20RA10G` (plus Lattice `P20RA10C`); raw status `O`.
- AMD.BDS and CYP.BDS contain multiple PAL/PLD parts whose internal names are `P20RA10` or `P20RA10C`, including DIP-24 and PLCC/LCC-28 variants.
- No BDS row for the literal vendor part `20RA10UES`, no internal name `P20RA10G`, and no explicit alias to `P20RA10G` were found.
- The shared RA10 architecture designation alone does not establish that the Lattice/National GAL target maps to the AMD/Cypress PAL records. Keep unresolved.

### P22V10GC — strong GAL22V10 package-family candidate, no exact alias

- DEVICES.TXT maps Lattice parts `22V10B-QPUES`, `22V10BU-QPUES`, `22V10BUES`, `22V10UES`, and National `22V10UES` to target variants `P22V10G` and/or `P22V10GC`; DIP/LCC/PLCC package variants are present; raw status `O`.
- LAT.BDS and NAT.BDS contain the corresponding GAL22V10 families. Their internal names include `P22V10G` for DIP-24 and `P22V10C` for PLCC-28.
- Across other manufacturers, BDS also uses `P22V10` and `P22V10C` for 24- and 28-pin package variants.
- The exact combined target string `P22V10GC` is not present as a BDS internal name or explicit alias. Its likely decomposition into GAL-family `G` and 28-pin `C` is suggested by the source rows, but must not be promoted to a confirmed alias without compiler evidence.

### P24V10C/R/S — matching AMD parts and architecture family, suffix group not explicitly declared

- DEVICES.TXT maps AMD/MMI `CE24V10` (DIP-28) and `CE24V10H-15` (PLCC-28) to target `P24V10C/R/S`; raw status `O`.
- AMD.BDS contains PALCE24V10H-15/25 DIP-24 and PLCC-28 parts under internal device name `P24V10`.
- The part family and package variants correspond, but no explicit alias for the slash-group target `P24V10C/R/S` was found. Retain as a strong source-family candidate, not an established alias expansion.

### XC727268 — Xilinx part family found, but BDS records cover 84 pins, not 68

- DEVICES.TXT maps Xilinx part `XC7272-25/30` to targets `XC727268` and `XC727284`; package/pin variants include 68 and 84.
- PLU.BDS has `XC7272-33C/40C-...` and `FPGA2020-...` parts under internal name `XC727284`, all 84-pin variants.
- No 68-pin BDS part or internal name `XC727268` was found. The 84-pin sibling is explicitly represented; the 68-pin target remains unresolved and must not be inferred from its sibling.

### XC7723644 — possible spelling discrepancy and NO_ABEL records, but mapping is not proven

- DEVICES.TXT maps Plus Logic part `2010` and Xilinx part `XC7236` to target `XC7723644`; all listed packages are 44-pin, raw status `R`.
- PLU.BDS contains H2010-... and FPGA2010-... 44-pin parts under internal name `XC723644`.
- PLU.BDS also contains separate `XC7236-...` part records marked `NO_ABEL`. These are real NO_ABEL selector-source rows, but they do not prove that the compiler target `XC7723644` is itself a NO_ABEL target.
- The string `XC723644` differs from the DEVICES.TXT target `XC7723644`; do not silently correct the target spelling. This is a strong candidate for a source naming discrepancy requiring selector/compiler evidence.

## Batch classification

| Target | Current result |
|---|---|
| `P16V8HDC` | AMD parts found under `P16V8HD`; C-suffix target is not explicit alias |
| `P16Z8C` | SGS-Thomson family found under `P16Z8`; PLCC variant, no explicit C alias |
| `P20CG10C` | Gould/ICT PEEL parts found under `P20CG10`; no explicit C alias |
| `P20RA10G` | Related `P20RA10/C` architecture records, but no direct Lattice/National part join or G alias |
| `P22V10GC` | GAL22V10 records found; G and C suffix roles suggested by source variants, no exact combined alias |
| `P24V10C/R/S` | AMD PALCE24V10 parts found under `P24V10`; no explicit slash alias |
| `XC727268` | Only 84-pin `XC727284` BDS records found; 68-pin unresolved |
| `XC7723644` | 44-pin Plus Logic records under `XC723644`; separate XC7236 parts are `NO_ABEL`; discrepancy unresolved |

## Overall conclusion after both batches

All 15 original unmatched target strings have now been checked against the exported DEVICES.TXT part associations and the readable BDS manufacturer/architecture/alias records. Several have strong corresponding family/part evidence under a different internal name, but none of these candidates should be silently converted into exact aliases. `XC7723644` has the only notable nearby `NO_ABEL` evidence in this batch, but it is attached to distinct BDS part records, not an exact compiler-target declaration.

No bulk ordering-code research was performed. The next decisive step is to inspect the selector/compiler-side evidence for the remaining unmatched cases (including decoding the selector data or tracing the ABEL4 compiler/device lookup behavior), then perform representative JEDEC-generation tests.
