# ABEL4 binary selector cross-check — 2026-11-29

## Baseline

- `main` HEAD before investigation: `fedc4e27e36ad051ebb42727f7903291fbaa4ef6`.
- Latest ABEL4 workflow: run #16, completed/success, ID `46278556323`. No new ABEL4 run was created for this source-only investigation.
- Inspected binary resources under `apps_extracted/DATAIO/LIB4/DEVICES` using byte-level printable-string extraction. This is reconnaissance, not a complete VISTA database decoder.

## What the binary resources reveal

### ABELSEL.MNU — explicit selector menu vocabulary

- Size: 4,457 bytes.
- Contains distinct sections `*MANUFACTURER`, `*DEVICE`, `*TECHNOLOGY`, `*PACKAGE`, `*SPC`, `*JAMLOAD`, `*ERASEABLE`, and `*SORT`.
- `*MANUFACTURER` lists the manufacturer keys and includes `ARCHITECT` ("Architectures only").
- `*DEVICE` contains exactly 316 device-name entries, including `NO_ABEL`.
- This proves the menu resource carries an explicit device-name vocabulary; it is not just a list of manufacturers or an opaque binary menu.
- It does not by itself prove that every listed item compiles or that the menu vocabulary is identical to the 264 compiler mnemonics from DEVICES.TXT.

### DEVSEL.D02 — structured VISTA data with device-name records

- Size: 87,040 bytes; begins with `db_VISTA Version 3.10`.
- Printable-string scan found 680 strings. Among them are device names such as `P16V8HD`, `P16Z8`, `P20CG10`, `P20RA10`, `P22V10G`, `P24V10`, `XC723644`, `XC727284`, architecture names `F9804C1/C2/C4`, `F9804CX_GEN`, and the special `NO_ABEL` entry.
- At offset 83,212 the record contains `F9804CX_GEN` followed by `dummy parent`. This is direct selector-database evidence for an architecture-parent record, not a literal `F9804Cx` device name.
- D02 contains no exact standalone string matching any of the 15 unmatched DEVICES.TXT target mnemonics. The earlier substring hit for `F9804Cx` is actually the longer `F9804CX_GEN` string.
- The D02 schema/record layout has not yet been decoded; do not infer record semantics from printable strings alone.

### DEVSEL.K01 — large index-like table

- Size: 1,040,384 bytes; begins with `db_VISTA Version 3.10`.
- Printable strings occur in a repeated 56-byte stride pattern, consistent with a fixed-width index structure, but field semantics have not yet been decoded.
- Contains internal device names and many vendor part designations. Examples include `F9804C1/C2/C4`, `F9804CX_GEN`, `P16V8HD`, `P16Z8`, `P20CG10`, `P20RA10/C/N`, `P22V10/G/C`, `P24V10`, `XC723644`, `XC727284`, and many `XC7236-...` / `FPGA2020-...` part strings.
- The `FPGA2020` hits are prefixes of complete part designations such as `FPGA2020-40C-84PG`; there is no standalone `FPGA2020` device-name token.
- No exact standalone token for any of the 15 unmatched target mnemonics was found in the extracted K01 strings.
- This is evidence of an index-like database component, not yet a decoded key-to-record index.

### DEVSEL.DBD and DEVSEL.D01

- DBD is a 3,215-byte VISTA dictionary/schema file. Its visible field names include `ARCH_INFO`, `CHIP_INFO`, `MAN_INFO`, `DEV_NAME`, `PART_NAME`, `MAN`, `DATAIO`, `NUM_PINS`, `PACKAGE`, `TECHNOLOGY`, `PART_ID`, `MAN_ID`, `ARCH_TO_CHIP`, `ARCH_ALIASES`, and `MAN_TO_CHIP`.
- These field names establish that the database schema models architecture, chip, manufacturer, device-name, part-name and relation data. They do not yet establish which physical file contains each table or the precise record encoding.
- Git metadata identifies DEVSEL.D01 as a large 1,694,720-byte file, but the GitHub file-fetch endpoint returned an empty payload for it again. It was not scanned. Do not treat this as an empty file.
- DEVSEL.D03 remains a build log proving that DEVBLD.EXE built from ARCH.BDS and DEVMRG.EXE merged the 22 manufacturer BDS files into LIB4\DEVICES.

## Cross-check of all 15 previously unmatched compiler target names

Exact standalone device-name membership was checked against the `*DEVICE` menu section and printable strings in D02/K01. Substring hits were manually distinguished from full token matches.

| DEVICES.TXT target | Exact `*DEVICE` menu token | D02/K01 observation |
|---|---:|---|
| `E1210` | No | No exact token found |
| `F9804Cx` | No | `F9804C1/C2/C4` and `F9804CX_GEN` exist; not the same literal token |
| `FPGA2020` | No | K01 has `FPGA2020-...` part designations; no standalone device token |
| `H2020A84` | No | No exact token found |
| `ISPGDS14` | No | No exact token found |
| `ISPGDS18` | No | No exact token found |
| `ISPGDS22` | No | No exact token found |
| `P16V8HDC` | No | `P16V8HD` exists, not HDC |
| `P16Z8C` | No | `P16Z8` exists, not P16Z8C |
| `P20CG10C` | No | `P20CG10` exists, not P20CG10C |
| `P20RA10G` | No | `P20RA10/C/N` exist, not P20RA10G |
| `P22V10GC` | No | `P22V10/G/C/I/IC` exist, not P22V10GC |
| `P24V10C/R/S` | No | `P24V10` exists, not the slash-form target |
| `XC727268` | No | `XC727284` exists, not XC727268 |
| `XC7723644` | No | `XC723644` exists; different spelling |

## Conclusions and limits

1. The binary selector resources are not devoid of useful text: the menu resource exposes a 316-name device vocabulary, D02 contains device/architecture names including `NO_ABEL`, and K01 contains internal names plus vendor part strings.
2. None of the 15 unmatched target strings is an exact device-name entry in the menu vocabulary or an exact standalone name in the extracted D02/K01 strings.
3. The BDS-based candidates from the two previous reports are supported in the selector data as *different* names (e.g. `P16V8HD`, `P20CG10`, `P22V10G/C`, `P24V10`), but the selector data does not declare the unmatched suffixed target strings as aliases.
4. `F9804Cx` is now better understood: the selector has the concrete architecture names `F9804C1`, `F9804C2`, `F9804C4` and a parent `F9804CX_GEN` marked `dummy parent`. This is a plausible hierarchy, not proof that the compiler accepts `F9804Cx` as a user-selectable target.
5. The 22 `FPGA2020-...` K01 strings are vendor part names, not an `FPGA2020` device-name entry. The 84-pin `XC727284` association remains only a BDS/part-family candidate.
6. Absence from these extracted strings does not prove that the compiler cannot accept a target through another table, hard-coded mapping, or an inaccessible D01 record.

## Next investigation

- Obtain a reliable byte-level read of DEVSEL.D01 (the current GitHub fetch path returns an empty payload) and identify the VISTA table/index layout using DBD metadata.
- Decode enough of D02/K01 records to link device names, vendor parts, and architecture/parent relations rather than relying only on printable-string presence.
- If the database alone cannot settle compiler-name resolution, inspect ABEL4.EXE strings/imports or run ABEL4 in a suitable DOS environment with controlled target/device inputs.
- Do not begin order-code research and do not claim JEDEC support from menu/database presence alone.
