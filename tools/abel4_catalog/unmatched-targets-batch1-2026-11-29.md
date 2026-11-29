# ABEL4 unmatched-target investigation — batch 1 — 2026-11-29

## Baseline checked

- `main` HEAD at start: `11ed0486a124473f5bea893e7ed98ac466fe479a`.
- Latest ABEL4 workflow run at start: run 15, [completed/success](https://github.com/mx75/gepterv/actions/runs/46277601644), commit `d983322d6a9d06bef75fcba03fc1129f7e8d9e2b`.
- Inspected the run-15 `abel4-device-export` artifact, including `abel4_vendor_parts.csv`, BDS manufacturer records, architecture records and aliases.
- This batch covers seven of the 15 unmatched compiler mnemonics. The findings below are selector-source crosswalk evidence only, not JEDEC-generation tests.

## Findings

### F9804Cx — explicit architecture source found; target naming remains a non-literal mapping

- `DEVICES.TXT` maps Toshiba parts `9804P` and `9805P` (DIP-24) to compiler target `F9804Cx`; both rows have raw status `N`.
- `TOS.BDS` contains `TC9804P` and `TC9805P`, both with internal device name `F9804Cx_GEN`, type `FPLA`, DIP-24.
- `ARCH.BDS` has an architecture `$C2` record at source line 780: part `F9804`, device name `F9804CX_GEN`, FPLA, DIP-24.
- `ARCH.BDS` line 657 declares `$ALIAS F9804CX_GEN F9804C1 F9804C2 F9804C4`.
- This is strong explicit source evidence connecting the Toshiba selector parts to the F9804 architecture family. However, the compiler mnemonic `F9804Cx` is not a literal alias member, and the declared alias members do not include it. Do not silently promote it to an exact alias; retain as an explicit architecture/device-name candidate pending compiler/selector behavior evidence.

### E1210 — no matching BDS source record found in this batch

- `DEVICES.TXT` associates target `E1210` with Altera parts `1200` and `1210`, and Intel part `5C121`; DIP-40 and 44-pin PLCC/JLCC variants are listed.
- Searching all parsed manufacturer BDS part and device-name fields found no `1200`, `1210`, `5C121`, or `E1210` record, and no architecture record named `E1210`.
- The Altera and Intel BDS files contain other EPLD records, but family similarity is not a valid mapping. No corresponding BDS source entry is established; binary/compiler evidence may still explain the target.

### FPGA2020 — selector-family resemblance only; no defensible direct join

- `DEVICES.TXT` associates `FPGA2020` with Plus Logic part `2020` (84-pin JLCC/PLCC/QFP) and Ricoh part `2020` (84-pin JLCC/PLCC).
- `PLU.BDS` has FPGA parts whose order strings begin `FPGA2020-` and whose internal device name is `XC727284` (84 pins). The part strings encode speed/package variants; they are not the literal `2020` designation in `DEVICES.TXT`.
- No architecture record named `FPGA2020` was found. The common text and pin count are not enough to assert that `FPGA2020` equals `XC727284`; leave unresolved pending stronger evidence.

### H2020A84 — no BDS join established

- `DEVICES.TXT` associates `H2020A84` with Plus Logic part `2020A`, FPGA, PLCC-68/84, raw status `R`.
- No `2020A` part, `H2020A84` device name, or architecture record was found in the parsed BDS data.
- The nearby `FPGA2020` / `XC727284` records are not sufficient to map this target. Leave unresolved.

### ISPGDS14 / ISPGDS18 / ISPGDS22 — no corresponding BDS rows found

- `DEVICES.TXT` lists Lattice parts with the same literal names as the compiler targets: `ISPGDS14` DIP-20, `ISPGDS18` DIP-24 and `ISPGDS22` DIP-28. All three raw status values are `N`.
- No matching part or device-name rows were found in `LAT.BDS` or the complete parsed manufacturer BDS set; no architecture records with these names were found.
- Lattice BDS does contain other GAL/ispGAL/ispLSI entries, but these are not evidence of an alias to the GDS targets.
- No `NO_ABEL` row matching these three parts was found. This is absence from the readable BDS source, not proof that the compiler cannot recognize them; selector binary/compiler evidence remains open.

## Batch classification

| Target | Current classification |
|---|---|
| `F9804Cx` | Explicit architecture/device-name candidate via Toshiba BDS; alias membership not literal |
| `E1210` | No matching readable BDS entry found |
| `FPGA2020` | Similar BDS part family only; no proven mapping |
| `H2020A84` | No matching readable BDS entry found |
| `ISPGDS14` | No matching readable BDS entry found |
| `ISPGDS18` | No matching readable BDS entry found |
| `ISPGDS22` | No matching readable BDS entry found |

No target in this batch was positively identified as a matching `NO_ABEL` selector entry. This does not alter the global count of 318 BDS vendor rows marked `NO_ABEL`.

## Next

Continue with the remaining eight unmatched targets: `P16V8HDC`, `P16Z8C`, `P20CG10C`, `P20RA10G`, `P22V10GC`, `P24V10C/R/S`, `XC727268`, `XC7723644`. For each, compare the exact `DEVICES.TXT` vendor/part rows to BDS part and internal device-name fields, and retain explicit aliases separately from family/suffix resemblance.
