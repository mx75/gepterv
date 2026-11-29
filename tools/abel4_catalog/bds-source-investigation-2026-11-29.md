# ABEL4 BDS source investigation — 2026-11-29

## Repository baseline

Work started from `main` at `917b98159f48e7139078761707eaf48b70cc9e29`. Latest five repository Actions runs were completed/successful CUPL4 validations; no ABEL4-specific run was present.

## Key discovery: original selector build inputs

The repository contains `apps_extracted/DATAIO/LIB4/BDS/` with the ABEL4-era device-selector build inputs:

- `ARCH.BDS` — architecture/hardwire definitions and architecture-level alias declarations.
- 22 manufacturer files: `ACT.BDS`, `ALT.BDS`, `AMD.BDS`, `ATM.BDS`, `ATT.BDS`, `CYP.BDS`, `EXL.BDS`, `GLD.BDS`, `HYU.BDS`, `ICT.BDS`, `INT.BDS`, `LAT.BDS`, `NAT.BDS`, `PLU.BDS`, `PLX.BDS`, `RIC.BDS`, `SGS.BDS`, `SIG.BDS`, `TI_.BDS`, `TOS.BDS`, `TRQ.BDS`, `XIL.BDS`.

These are readable text sources, not reverse-engineered binary dumps. Manufacturer records use `$C2` rows with fields documented in the source comments as:

`mfg, part, type, tech, package, devname, pins, spc, erasable, preload, family, pinout, DID, speed, setup, hold, power, price`.

Example from `AMD.BDS`:
`$C2 AMD MACH110-12JC PLD CMOS PLCC MACH110_GEN 44 ...`
This is direct source evidence for the manufacturer part designation, technology, package, internal selector device name, and pin count. It is not by itself proof that the ABEL4 compiler accepts the same literal as a target mnemonic.

## Build provenance

`DEVICES/DEVSEL.D03` contains build log strings explicitly showing:
- `DEVBLD.EXE -i LIB4\BDS\ARCH.BDS -data lib4\devices`
- repeated `DEVMRG.EXE -i LIB4\BDS\<vendor>.BDS -data lib4\devices` commands, including AMD, Actel, TI, Xilinx and the other vendor inputs.

This is strong direct evidence that BDS files are the source inputs used to build the device-selector database under `LIB4\DEVICES`. The same log contains a December 20 (year glyph is damaged/unclear) Released 5.2 build record. Do not silently normalize the damaged year.

## Record observations

A first-pass count of the `$C2` rows in the 22 manufacturer files gives 4,635 records in total. Individual vendor-file counts were checked during retrieval. Some rows explicitly use `NO_ABEL` as the device name. Treat this as a deliberate ABEL-support exclusion marker in the selector source, but confirm exact behavior in the selector/compiler before using it as a definitive compilation result.

`ARCH.BDS` contains:
- `$HARDWIRE` architecture definitions with a large numeric parameter vector.
- `$C2 ARCHITECT` records for generic architecture-level parts.
- 13 explicit `$ALIAS` directives (including MACH, F9804 and P50xx generic families).
- A header comment naming the HARDWIRE parameter abbreviations.

Example alias:
`$ALIAS MACH110_GEN MACH110A MACH110`
Example generic record:
`$C2 ARCHITECT MACH110 ... MACH110_GEN 68 ...`

This makes the BDS schema substantially more useful than just a vendor part list: it links physical manufacturer part records to internal device names and then to architecture definitions/aliases. Exact compiler-target crosswalk is still not complete.

## Important distinction: selector source vs compiler target list

The ABEL4 `DEVICES.TXT` fixed-width source remains a separate data set with 2,521 records and 264 distinct compiler target strings. Its target field (offsets 52:64) does not always literally equal the BDS `devname` field or an `ARCH.BDS` hardwire name. Examples include:
- compiler target `MACH110/A` vs BDS internal name `MACH110_GEN` and architecture alias family `MACH110A/MACH110`;
- compiler target `F9804Cx` vs BDS/architecture name `F9804CX_GEN` and hardwire variants `F9804C1/C2/C4`;
- compiler target `P24V10C/R/S` vs separate architecture names/definitions.

Do not force these into literal equality. Reconcile through explicit aliases, physical part records, package/pin data and compiler output. Some compiler targets are not present as literal `$HARDWIRE` names; others are architecture definitions without corresponding target strings in DEVICES.TXT.

## Binary file size correction

The Git tree is authoritative for binary file sizes. The previous note's byte counts for several binary files were inaccurate because the file-fetch response was newline-wrapped base64 and the large D01 fetch returned empty content despite the non-empty Git blob. Correct sizes from the main-branch tree:
- `DEVICES/DEVSEL.D01`: 1,694,720 bytes (not empty; fetch_file did not return its payload).
- `DEVICES/DEVSEL.D02`: 87,040 bytes.
- `DEVICES/DEVSEL.D03`: 5,120 bytes.
- `DEVICES/DEVSEL.K01`: 1,040,384 bytes.
- `ABEL4PLD.DEV`: 260,862 bytes.

The earlier interpretation of `DEVICES/DEVSEL.D01` as empty is withdrawn. Large-file retrieval behavior, not an empty Git object, caused that observation. The `DBASE/` copies remain small metadata/stub-like files in the tree.

## Current conclusion

We now have the original text inputs that build the selector database. This supports a source-driven investigation and avoids reverse-engineering the proprietary VISTA data format as the first path. However, BDS selector support and ABEL4 compiler JEDEC-generation support remain distinct evidence layers. The 264 compiler mnemonics must still be crosswalked, and actual JEDEC generation remains to be verified.

## Next concrete task

Build a reproducible parser for:
1. manufacturer `$C2` records, preserving raw fields and `NO_ABEL`;
2. `ARCH.BDS` `$HARDWIRE`, `$ALIAS`, and `$C2 ARCHITECT` records, including line continuations;
3. crosswalk candidates against the 2,521-row `DEVICES.TXT` source.

Produce an exception report for non-literal target/device-name matches. Do not start bulk external order-code verification until compiler target mapping is understood.
