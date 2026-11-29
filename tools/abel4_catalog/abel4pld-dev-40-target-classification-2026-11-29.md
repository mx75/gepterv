# ABEL4 40 non-literal target classification — 2026-11-29

## Baseline and scope

- Repository: `mx75/gepterv`, branch `main`.
- Starting HEAD: `36b0ca210a0dd62b22d2f1737bc78a35cf0a104b`.
- Rechecked the latest ABEL4 export workflow: run #18 (`46280081531`) completed/success; run #17 (`46279381462`) also completed/success. No workflow or runtime execution was needed for this static-source pass.
- Re-read the 264 unique compiler target mnemonics from `DEVICES.TXT` (target slice `[52:64]`), the 328-entry `ABEL4PLD.DEV` directory census, `ARCH.BDS`, and the `*DEVICE` section of `ABELSEL.MNU`.
- Cross-checks were literal and source-driven. No fuzzy family/suffix correction was promoted to an alias. Raw status letters are reproduced only as source metadata; their meaning remains unknown.

## Result

The 40 targets without a literal same-name `.DEV` basename divide into five evidence classes:

| Evidence class | Count | What it establishes |
|---|---:|---|
| Exact selector menu token and exact `ARCH.BDS` `$HARDWIRE` name | 23 | Direct selector vocabulary and architecture hardwire definition |
| Explicit `ARCH.BDS` alias-group candidate | 10 | Target slash notation is covered by members of one declared alias group |
| Slash-group component payloads | 1 | All C/R/S component `.DEV` files exist; no explicit ARCH alias was found |
| Related, non-exact selector/BDS/payload evidence | 4 | A related parent, part family, or sibling exists, but target mapping is not proven |
| No corroborating static evidence found | 2 | No direct menu, hardwire, alias, or related payload/selector mapping found in examined sources |
| **Total** | **40** | |

These are evidence classifications, not compile outcomes. Neither a menu/hardwire record nor an alias declaration alone proves that the complete ABEL4 compiler pipeline emits JEDEC for a given input.

## Class 1 — exact menu token + exact HARDWIRE name (23)

All names below occur literally in the `ABELSEL.MNU` `*DEVICE` section and as `$HARDWIRE` names in `ARCH.BDS`:

`ACT1`, `E1800`, `E5AC312`, `E5AC324`, `F42VA12`, `F42VA12C`, `FMAPL128`, `FMAPL144`, `LCA2000`, `LCA3000`, `P241`, `P2500`, `P448`, `P448C`, `P464`, `P464C`, `P48N22`, `P5000`, `P5100`, `P750`, `P750C`, `PML501`, `XC727284`.

This is stronger than a mere manufacturer-family match: both the selector menu vocabulary and architecture hardwire source use the exact target spelling. These targets still lack a same-name `.DEV` directory basename, so their representation is not necessarily a standalone payload file.

## Class 2 — explicit ARCH.BDS alias-group candidates (10)

The compiler target's slash form is backed by members of a single explicit `$ALIAS` group:

| DEVICES.TXT target | ARCH.BDS canonical group | Explicit alias members relevant to target |
|---|---|---|
| `MACH110/A` | `MACH110_GEN` | `MACH110`, `MACH110A` |
| `MACH120/A` | `MACH120_GEN` | `MACH120`, `MACH120A` |
| `MACH130/A` | `MACH130_GEN` | `MACH130`, `MACH130A` |
| `MACH210/A` | `MACH210_GEN` | `MACH210`, `MACH210A` |
| `MACH220/A` | `MACH220_GEN` | `MACH220`, `MACH220A` |
| `MACH230/A` | `MACH230_GEN` | `MACH230`, `MACH230A` |
| `P5016A/S` | `P5016_GEN` | `P5016A`, `P5016S` |
| `P5024A/S` | `P5024_GEN` | `P5024A`, `P5024S` |
| `P5032A/S` | `P5032_GEN` | `P5032A`, `P5032S` |
| `P5032AC/SC` | `P5032C_GEN` | `P5032AC`, `P5032SC` |

These are explicit alias candidates, not literal target-name entries. The canonical `*_GEN` name and member names must remain distinct in exported evidence; do not rewrite the target mnemonic as if it were a literal BDS record.

## Class 3 — slash-group component payloads (1)

- `P24V10C/R/S`: the directory contains `P24V10C.DEV`, `P24V10R.DEV`, and `P24V10S.DEV`.
- `DEVICES.TXT` associates the slash-form target with AMD/MMI parts `CE24V10` and `CE24V10H-15`.
- AMD.BDS has related `P24V10` internal-name records, but `ARCH.BDS` does not declare a matching explicit `P24V10C/R/S` alias group.
- Classification is therefore component-payload presence, not a confirmed alias expansion or JEDEC result.

## Class 4 — related but non-exact evidence (4)

### F9804CX
- `ARCH.BDS` declares `$ALIAS F9804CX_GEN F9804C1 F9804C2 F9804C4`.
- `DEVSEL.D02` contains `F9804CX_GEN` followed by `dummy parent`; the `.DEV` directory has `F9804C0/C1/C2/C4.DEV`.
- `F9804CX` itself is not a literal alias member, menu token, or `.DEV` basename. The parent/child relationship is suggestive, not proof that the compiler target expands to those children.

### FPGA2020
- `DEVICES.TXT` associates Plus Logic and Ricoh part `2020` with target `FPGA2020`.
- BDS/K01 contain `FPGA2020-...` vendor part designations mapped to internal device name `XC727284`; there is no standalone `FPGA2020` device-name token in the examined menu/selector strings.
- Similar part text and pin count do not prove `FPGA2020 = XC727284`.

### XC727268
- `DEVICES.TXT` associates Xilinx `XC7272-25/30` with 68-pin target `XC727268` and 84-pin target `XC727284`.
- The 84-pin sibling `XC727284` is an exact menu/HARDWIRE name and has BDS part records. No equivalent 68-pin BDS internal-name record or exact `XC727268` selector name was found.
- Do not transfer the 84-pin sibling's evidence to the 68-pin target.

### XC7723644
- `DEVICES.TXT` maps Plus Logic part `2010` and Xilinx part `XC7236` to target `XC7723644` (44 pins).
- PLU.BDS and selector data contain the distinct internal name `XC723644`, including 44-pin Plus Logic records. PLU.BDS also has separate `XC7236-...` records marked `NO_ABEL`.
- `XC7723644` and `XC723644` are different strings. The `NO_ABEL` rows do not prove that the target itself is excluded. Treat this as an unresolved spelling/identity discrepancy.

## Class 5 — no corroborating static evidence found (2)

### E1210
- `DEVICES.TXT` associates Altera parts `1200`/`1210` and Intel part `5C121` with `E1210`.
- No exact `E1210` menu token, HARDWIRE definition, BDS part/device-name record, or same-name `.DEV` payload was found in the examined sources.

### H2020A84
- `DEVICES.TXT` associates Plus Logic part `2020A` with `H2020A84` (68/84-pin PLCC records).
- No exact menu/HARDWIRE/alias name, BDS part/device-name record, or same-name `.DEV` payload was found. The nearby `FPGA2020`/ `XC727284` evidence is not a defensible mapping.

Absence from these static sources is not proof that ABEL4 cannot recognize the target; a hard-coded compiler mapping or other data path remains possible.

## Source-data coverage

The 40 targets' `DEVICES.TXT` rows include the following vendor/part groups (the status letters below are raw source values only):

- Actel/TI `1010/A`, `1020/A/B` → `ACT1` (R).
- Altera `1200`, `1210`, Intel `5C121` → `E1210` (O); Altera/Hyundai/Intel/TI 1800/1810/1830/5C180 → `E1800` (O).
- Altera/Intel `512`/`5AC312` and `5AC324` → `E5AC312`/`E5AC324` (N).
- Atmel `42VA12` and Signetics/Philips `PLC42VA12` → `F42VA12`/`F42VA12C` (N).
- National `MAPL128`/`MAPL144` → `FMAPL128`/`FMAPL144` (R).
- Xilinx `2018`/`2064` → `LCA2000`; AT&T/Xilinx 3020/3030/3042/3064/3090 → `LCA3000` (R).
- AMD/MMI MACH 110/120/130/210/220/230 → corresponding `MACH.../A` targets (O/R source values).
- Ricoh `241` → `P241` (N); Atmel/Signetics `2500` → `P2500` (O); PLX `448`/`464` → `P448/P448C/P464/P464C` (O).
- Signetics/Philips `PHD48N22` → `P48N22` (O); Atmel/Signetics `5000` and Atmel `5100` → `P5000/P5100` (O/R).
- Atmel/Signetics `750` → `P750/P750C` (O); Signetics/Philips `PLHS501` → `PML501` (N).
- Altera/TI 5016/5024/6032 and Cypress 7C344 → the `P5016A/S`, `P5024A/S`, `P5032A/S`, and `P5032AC/SC` slash groups (O/R).
- AMD/MMI `CE24V10`/ `CE24V10H-15` → `P24V10C/R/S` (O).
- Plus Logic/Ricoh `2020`, Plus Logic `2020A`, Xilinx `XC7236`, and Xilinx `XC7272-25/30` → `FPGA2020`, `H2020A84`, `XC7723644`, `XC727268`, and `XC727284` (O/R).

The source status codes `O`, `N`, and `R` remain uninterpreted.

## Conclusions and next step

- The 40-name gap is not a single class of missing devices. 23 targets have exact menu + HARDWIRE records; 10 have explicit ARCH alias-group support; one slash target has all three component payloads; four have related but non-equivalent static evidence; two have no corroborating static evidence in the examined sources.
- The 23 menu/HARDWIRE matches and 10 explicit alias candidates are materially stronger static selector evidence than the earlier raw filename census, but still are not compiler/JEDEC validation.
- The earlier 15 BDS-unmatched targets are not all truly unsupported: several have direct `.DEV` payload entries (nine target groups) and several now have selector/alias context. Keep the 15-target BDS-unmatched label distinct from the 40-target no-literal-`.DEV` label.
- Do not infer the meaning of raw status letters or promote related candidates to aliases.
- Next useful step: compare the 40 classifications against the actual ABEL4 compiler/device lookup once the user supplies the DOS622 setup details (PATH, environment variables, ABEL4 directory layout). Until then, keep QEMU/FreeDOS and DOSBox runtime work paused. Do not start external order-code research.

## Related reports

- `tools/abel4_catalog/abel4pld-dev-full-target-census-2026-11-29.md`
- `tools/abel4_catalog/abel4pld-dev-directory-crosscheck-2026-11-29.md`
- `tools/abel4_catalog/bds-parser-crosswalk-2026-11-29.md`
- `tools/abel4_catalog/selector-binary-crosscheck-2026-11-29.md`
