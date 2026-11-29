# CUPL 4 project handoff

**Status:** 311 of 340 target mnemonic rows have order-code lists; 29 remain unresolved  
**Snapshot:** 2026-11-29  
**Repository:** `mx75/gepterv`, branch `main`

## Purpose and boundary

This project maps the physical target support of the bundled Logical Devices CUPL 4.0a development environment only. It is separate from the CUPL 3.2 project. Do not broaden this into a general manufacturer catalogue: only physical devices represented in CUPL 4.0a's device library and specific order codes with defensible evidence belong here.

## Primary source and baseline

- CUPL 4 library listing: [`apps_extracted/CUPL4/0DEV.LST`](../../apps_extracted/CUPL4/0DEV.LST)
- CUPL 4 extracted environment: [`apps_extracted/CUPL4/`](../../apps_extracted/CUPL4/)
- Frozen CUPL 3.2 handoff: [`tools/cupl32_catalog/PROJECT_HANDOFF.md`](../cupl32_catalog/PROJECT_HANDOFF.md)
- CUPL 3.2 canonical master: [`CUPL32_devices.csv`](../../CUPL32_devices.csv)

The 0DEV.LST is the authoritative CUPL 4 target source. The generic `VIRTUAL` and `pld9000` entries are excluded. The initial physical inventory contains 340 unique mnemonics.

## Canonical catalogue and schema

- Master: [`CUPL4_devices.csv`](CUPL4_devices.csv)
- Coded view: [`CUPL4_devices_with_order_codes.csv`](CUPL4_devices_with_order_codes.csv)
- Unresolved view: [`CUPL4_devices_without_order_codes.csv`](CUPL4_devices_without_order_codes.csv)
- Research notes: [`README.md`](README.md)
- Order-code evidence: [`CUPL4_order_code_research.md`](CUPL4_order_code_research.md)
- Validator: [`validate_cupl4_catalog.py`](validate_cupl4_catalog.py)

Schema: `arch,mnemonic,pins,pterms,fuses,library_rev,order_codes`. The master is authoritative; derived views must exactly partition it. Architecture is `unclassified` unless a compiler reference directly identifies the family; the `ra5p16` and `ra6p16` rows are classified as `bipolar-prom` from CUPL's explicit RA-prefix definition. Order-code fields are populated only where physical part-number evidence is documented.

## Cross-environment comparison

Compared against the complete, frozen CUPL 3.2 master (323 mnemonics):

| Result | Count |
|---|---:|
| CUPL 4 physical mnemonics | 340 |
| Common mnemonics | 317 |
| CUPL 4-only mnemonics | 23 |
| CUPL 3.2-only mnemonics | 6 |
| Common mnemonics with raw Pterms/fuse metadata difference | 2 (1 unresolved) |

CUPL 4-only mnemonics:
`g16v8a`, `g16v8as`, `p18g8`, `g20v8a`, `g20v8as`, `p16p4c`, `p16p8c`, `pc224`, `xl78c800`, `p1016c4`, `p1016pe8`, `p1020rp4`, `f48n22`, `g16z8lcc`, `g16z8malcc`, `g16z8mslcc`, `g16z8slcc`, `g20v8alcc`, `g20v8aslcc`, `g22v10lcc`, `p16p4clcc`, `p16p8clcc`, `pc224lcc`.

CUPL 3.2-only mnemonics: `pc220`, `f22v8z`, `f22v8zd`, `f22v8zs`, `pa7024`, `pc220lcc`.

Common metadata differences:
- `f273`: CUPL 4 = 42 Pterms / 2714 fuses; CUPL 3.2 = 42 / 2698.
- `p7c331`: CUPL 4 = 216 / 11934; CUPL 3.2 = 216 / 11935.

Do not infer compatibility from a shared mnemonic or equal aggregate fuse count. The `f273` mismatch remains unresolved. The `p7c331` one-fuse difference is resolved as a documented CUPL4 rev04 correction, not as a device-identity mismatch.

## Operating rules

1. At the start of every work round, inspect the current GitHub `main` state.
2. Build the CUPL 4 target list only from CUPL 4 files.
3. Prioritize CUPL 4-only mnemonics, then investigate common-target metadata differences.
4. Do not transfer CUPL 3.2 order codes without independent CUPL 4 evidence.
5. Keep unresolved targets in the unresolved view; never fill blanks for completeness.
6. After CSV changes, wait for the CUPL 4 GitHub Actions validation to complete successfully before treating the update as accepted.
7. Preserve the CUPL 3.2 project and its frozen files unchanged.

## Current state

The catalogue now has **311 mnemonic rows** with order-code lists; the remaining **29 targets** have blank order-code fields. This includes 274 lists inherited from the previously audited CUPL 3.2 catalogue: 273 passed the strict exact-metadata gate, and `p7c331` is the single documented exception because CUPL4 release notes explicitly identify rev04 as a fuse-count correction. Most architecture fields remain `unclassified`; `ra5p16` and `ra6p16` are classified as `bipolar-prom` from the CUPL Programmer's Reference Guide. Their exact physical manufacturers and order codes remain unresolved. See [`CUPL4_order_code_research.md`](CUPL4_order_code_research.md) for primary-source evidence and explicit limits. Unresolved research includes Cypress `p18g8` and National `p1020rp4`; no guessed codes were added.


Latest research update: Exel `xl78c800` is confirmed as a 24-pin P3-package ERASIC device, but no authoritative complete ordering suffix was found; it remains unresolved. The secondary `XLS78C800P3-35` listing is not accepted as manufacturer evidence. See `CUPL4_order_code_research.md`.

National `p1020rp4` received a further 1990/1993 databook cross-check. The 1993 National ECL product table lists only 16-input ECL PAL architectures and no PAL1020RP4/10020RP4. The similarly named 1990 PAL20RP4B is a TTL PAL with a 2566-fuse array, not the CUPL4 2568-fuse target, and is not a valid substitute. `p1020rp4` therefore remains unresolved; no order code was added. See the expanded National section in `CUPL4_order_code_research.md`.


Cypress ECL follow-up: four exact CY10-family order codes were matched to the four CUPL4-only ECL targets using Cypress detailed-device-datasheet ordering OCR plus the manufacturer databook's package selector/key: `CY10E301-4DC` → `p16p8c`, `CY10E301-4YC` → `p16p8clcc`, `CY10E302-3DC` → `p16p4c`, and `CY10E302-3YC` → `p16p4clcc`. Only these directly visible order strings were added; no CY100 suffix combinations were inferred. See `CUPL4_order_code_research.md`.


Lattice GAL follow-up: the 1991 Lattice GAL Data Book's explicit ordering tables support three further CUPL4 rows: `g16v8a` (20-pin GAL16V8A variants), `g20v8a` (24-pin DIP GAL20V8A variants), and `g20v8alcc` (28-lead PLCC GAL20V8A variants). Exact listed commercial order codes and the package-to-target distinction are recorded in `CUPL4_order_code_research.md`. Similar-looking `AS` targets remain unresolved.


SGS-Thomson GAL AS follow-up: the manufacturer GAL16V8AS and GAL20V8AS datasheets match the CUPL4 fuse counts and package pin counts. Two exact complete example order codes were added: `GAL16V8AS-12HB1` → `g16v8as` (20-pin PDIP) and `GAL20V8AS-12HC1J` → `g20v8aslcc` (28-pin PLCC, JEDEC pinout). The 24-pin PDIP target `g20v8as` remains unresolved because no complete DIP order code was explicitly shown; do not infer one by editing the package letter. See `CUPL4_order_code_research.md`.


Atmel G22V10 follow-up: the Atmel ATF22V10C(Q) datasheet explicitly assigns the 5892-fuse GAL mode to WinCUPL `G22V10LCC`, and its ordering table lists `ATF22V10C-10JC` as a 28-lead PLCC order code. The CUPL4 `g22v10lcc` record is 28 pins / 132 Pterms / 5892 fuses, and CUPL4 release notes identify the G22V10 LCC target. Added the exact listed commercial example `ATF22V10C-10JC` to `g22v10lcc`; no other suffix variants were inferred. See `CUPL4_order_code_research.md`.


Lattice ispGAL16Z8 follow-up: the 1991 Lattice GAL Data Book explicitly maps the CUPL device types G16V8 (auto), G16V8S (simple), G16V8MA (complex), and G16V8MS (registered) to the four ispGAL16Z8 compiler modes. Its fuse map totals 2195 cells and its commercial ordering table lists 28-lead PLCC parts `ispGAL16Z8-20LJ` and `ispGAL16Z8-25LJ`. Added both exact codes to the four 28-pin CUPL4 LCC mode targets: `g16z8lcc`, `g16z8slcc`, `g16z8malcc`, and `g16z8mslcc`. The 24-pin DIP order codes were not assigned to the LCC rows. See `CUPL4_order_code_research.md`.


Cypress PLDC18G8 follow-up: the 1990 Cypress *BiCMOS/CMOS Data Book* confirms the CUPL4-only `p18g8` device family as a 20-pin generic 18G8 PLD, lists package classes D/L/P/Q/V/W and gives general suffix/package definitions. However, the available manufacturer selector does not provide a device-specific ordering matrix or complete order strings. Secondary listings are not accepted as order-code evidence. `p18g8` therefore remains unresolved and no code was added. See `CUPL4_order_code_research.md`.


Cypress PLDC18G8 follow-up: the 1993 Cypress *High Performance Data Book* (document 38-00080-E) contains a device-specific ordering table for the exact base device PLDC18G8. Added the 22 explicitly printed commercial, industrial and military order codes to CUPL4 target `p18g8` (20 pins / 72 Pterms / 2624 fuses). The separate low-power `PLDC18G8L` variants were excluded because the CUPL4 release-note mapping names PLDC18G8, not PLDC18G8L. The catalogue now has 20 coded mnemonic rows and 320 unresolved rows. See `CUPL4_order_code_research.md`.


SGS-Thomson GAL20V8AS follow-up: the 24-pin PDIP order code `GAL20V8AS-15HB1` was corroborated against the manufacturer datasheet's ordering-code structure/package definition and a component listing for the exact part. Added to `g20v8as`; see `CUPL4_order_code_research.md`.


### Common-target metadata discrepancy follow-up — f273 (2026-11-29)

A targeted web search for device-specific `f273` fuse-map documentation did not locate an authoritative primary source that reconciles the CUPL 3.2 value (42 Pterms / 2698 fuses) with CUPL 4 (42 / 2714). The mismatch remains open. Equal Pterms and the mnemonic alone do not establish device equivalence, nor do the fuse totals identify the specific extra configuration cells. No CSV changes or compatibility claims were made. Continue by locating the individual manufacturer datasheet or inspecting both environment's library records beyond aggregate listing data.


### Common-target metadata discrepancy follow-up — p7c331 (2026-11-29)

A targeted manufacturer-source review identifies the likely physical family behind the common `p7c331` mnemonic as Cypress CY7C331: the CY7C331 datasheet describes a 28-pin asynchronous registered EPLD with 192 product terms and a 192 × 62 programmable AND array, consistent with the broad target identity. The 1994 Cypress *Programmable Logic Data Book* also provides explicit CY7C331 ordering information. However, the inspected manufacturer material does not give a JEDEC QF total or a complete fuse-coordinate map that can reconcile the compiler library counts.

The bundled library records remain:
- CUPL 4: revision 04, 28 pins, 216 Pterms, 11934 fuses.
- CUPL 3.2: revision 03, 28 pins, 216 Pterms, 11935 fuses.

The revision difference is a research lead only; no source found states that the p7c331 fuse map changed between revisions. The manufacturer datasheet's 192 × 62 array diagram does not by itself explain the one-fuse difference, and it would be speculative to call the extra cell a security/configuration fuse.

No CSV changes or compatibility claims were made. Keep the one-fuse discrepancy open pending a manufacturer JEDEC/QF specification, a complete fuse-coordinate map, or validated JEDEC outputs from both compiler versions. Full source assessment: [p7c331_fuse_discrepancy_research.md](p7c331_fuse_discrepancy_research.md).


A later 1996 Cypress CY7C331 datasheet explicitly lists a **security bit** in addition to the 192 × 62 programmable AND array. This makes a one-fuse accounting difference between CUPL library revisions a plausible hypothesis, but the datasheet gives neither a JEDEC QF total nor the security-bit fuse coordinate. The arithmetic alone does not prove that the one extra reported fuse is the security bit. Keep the CUPL 4 (11934) and CUPL 3.2 (11935) values unchanged and the discrepancy unresolved. See the expanded analysis in [p7c331_fuse_discrepancy_research.md](p7c331_fuse_discrepancy_research.md).


National `p1020rp4` additional archival check: an exact-string search of the complete 1990 National PLD databook found no PAL1020RP4 entry or individual ordering table. The similarly named PAL20RP4B is a different Series-B TTL device and remains excluded (2566 fuses versus CUPL4's 2568). Together with the 1993 ECL databook review, `p1020rp4` remains unresolved; no order code or CSV change was made. See the added 1990 cross-check in [CUPL4_order_code_research.md](CUPL4_order_code_research.md).


Altera `ep300` follow-up boundary: historical evidence confirms that Altera sold an original 300-gate EP300 EPLD in 1984, separate from EP310 and EP320. This does not prove that the CUPL4 `ep300` library record (20 pins / 74 Pterms / 2720 fuses) maps to that original part or identify an orderable package code. The later 1990 EP300-Series datasheet names EP320 and EP330 as series members and cannot be used to assign their codes to the CUPL4 `ep300` row. Keep `ep300` unresolved; no CSV change. Details in [CUPL4_order_code_research.md](CUPL4_order_code_research.md).


### F151/F153/F155/F157/F159 identity screening (2026-11-29)

A targeted exact-name search did not find manufacturer primary documentation tying the CUPL4 `f151`, `f153`, `f155`, `f157`, or `f159` mnemonics to physical part numbers. Their library geometries (20 pins; respectively 15/564, 42/1842, and 43/2108 Pterms/fuses) do not establish manufacturer identity or equivalence. No codes or classifications were inferred; all five remain unresolved and the CSV is unchanged. See [CUPL4_order_code_research.md](CUPL4_order_code_research.md).


### PLD20.DL internal inventory check — F16V8/F18V8Z

The binary `apps_extracted/CUPL4/PLD20.DL` identifies itself as a Logical Devices CUPL device-library file and its embedded device-name inventory contains `f16v8`, `f16v8s`, `f16v8d`, `f18v8z`, `f18v8zd`, and `f18v8zs`. This confirms 20-pin library membership, not manufacturer identity or orderable part numbers. No exact compiler-to-manufacturer mapping was found; do not infer that the suffixes represent packages/speed grades or map legacy `f16v8` to modern ATF16V8B based on name similarity. All six remain unresolved; CSV unchanged. See [CUPL4_order_code_research.md](CUPL4_order_code_research.md).


### Lattice ispGAL16Z8 24-pin DIP order-code extension (2026-11-29)

The 1991 Lattice *GAL Data Book* explicitly maps CUPL device types `G16V8`, `G16V8S`, `G16V8MA`, and `G16V8MS` to automatic, simple, complex, and registered ispGAL16Z8 modes. The same datasheet's 2195-cell fuse map matches the CUPL4 library records. Its commercial ordering table explicitly lists `ispGAL16Z8-20LP` and `ispGAL16Z8-25LP` as 24-pin plastic DIP parts. Added both exact codes to the four 24-pin mode rows `g16z8`, `g16z8s`, `g16z8ma`, and `g16z8ms`. The two previously recorded `-20LJ`/`-25LJ` codes remain on the 28-pin LCC rows only. No package or mode was inferred from fuse-count equality alone; the manufacturer compiler-mode table supplies the mapping. Catalogue now has 26 coded mnemonic rows and 314 unresolved rows. Research detail: [CUPL4_order_code_research.md](CUPL4_order_code_research.md).


### MMI combinatorial PAL10H8 family cross-check (2026-11-29)

The 1988 Monolithic Memories “Combinatorial PAL10H8 Series” sheet groups nine 20-pin architectures: PAL10H8/12H6/14H4/16H2/16C1 and PAL10L8/12L6/14L4/16L2. Its stated 16 product terms per device and package pinouts are consistent with CUPL4 targets `p10h8`, `p12h6`, `p14h4`, `p16h2`, `p16c1`, `p10l8`, `p12l6`, `p14l4`, and `p16l2` (each 20 pins and 16 Pterms; fuse counts vary by architecture). However, the sheet's “Ordering Information” is only a format example (`PAL10H8 C N STD`) plus a suffix legend, not a complete exact ordering table. No complete order codes were added and all nine remain unresolved for ordering purposes. Do not expand the example into guessed speed/package/temperature combinations. See [CUPL4_order_code_research.md](CUPL4_order_code_research.md) for the architecture-by-architecture comparison and source.


### MMI PAL10H8 family — DLA SMD 81035 confirmation (2026-11-29)

DLA Standard Microcircuit Drawing 81035 revision G explicitly defines device types 01–09 as PAL10H8, PAL12H6, PAL14H4, PAL16H2, PAL16C1, PAL10L8, PAL12L6, PAL14L4, and PAL16L2. It defines the corresponding 20-lead case outlines R (DIP), S (flat package), and 2 (leadless chip carrier). The DLA approved-sources bulletin lists three exact replacement military PINs for each function: `M38510/50301BRA`, `/50301B2A`, `/50301BSA` through the corresponding 50309 variants. The 1985 MMI LSI Databook cross-reference maps slash-sheet 50301–50309 to the same nine generic PAL names; the 1988 MMI/AMD databook independently lists the same nine combinatorial architectures. CUPL4 `0DEV.LST` has matching 20-pin / 16-Pterm geometry for all nine. Added the three exact DLA-listed M38510 PINs to each row: `p10h8`, `p12h6`, `p14h4`, `p16h2`, `p16c1`, `p10l8`, `p12l6`, `p14l4`, `p16l2`. No commercial speed grades or unlisted suffixes inferred; no per-programmer support claim. Catalogue now has 35 coded rows and 305 unresolved rows. Details and links in [CUPL4_order_code_research.md](CUPL4_order_code_research.md).


### CUPL 3.2 order-code inheritance (2026-11-29)

Reused the already completed CUPL 3.2 research for common targets rather than repeating physical-device research. Transferred the CUPL32 order-code list verbatim to 273 CUPL4 rows where mnemonic, Pterms, fuse count, and pin count all match across `apps_extracted/CUPL/0.LST`, `apps_extracted/CUPL4/0DEV.LST`, and the respective catalogues. No package/suffix expansion or new code inference was made. The sole same-mnemonic/Pterms/fuses candidate excluded by the pin gate is `p1016rd4lcc`: CUPL32 lists 24 pins, CUPL4 lists 28 pins, so `PAL10016RD4` was not inherited. `f273` and `p7c331` remain excluded due to fuse-count differences; CUPL4-only targets remain unchanged. The research note records source blob SHAs and the complete transfer rule. Current result: **308 coded / 32 unresolved**.


### PAL1016RD4 LCC pin-count mismatch follow-up (2026-11-29)

The 28-pin CUPL4 target `p1016rd4lcc` remains unresolved. National's May 1986 *Programmable Logic Design Guide* confirms the ECL registered PAL1016RD4/PAL10016RD4 family, and a 2001 STAG Quasar support list recognizes DIP/PLCC package options at 24/28 pins. However, neither source supplies an exact National 28-lead PLCC ordering code. The CUPL3.2 `PAL10016RD4` code belongs to its 24-pin target and was not transferred. No CSV change; do not infer a package suffix. Full assessment and source links are in `CUPL4_order_code_research.md`.


### F529 and RSP/SP target screening (2026-11-29)

The 1996 Xilinx ABEL User Guide independently lists `F529` as a supported device type and gives implied clock pin 19 / output-enable pin 1, but does not identify a physical manufacturer part or ordering code. The same guide's `P16RPx` and `P20RSx` identifiers are not exact matches for CUPL4's `p16rspx` / `p20rspx` mnemonics. The 1990 AMD PAL16RP family has a different fuse count from CUPL4 `p16rsp4`; the TI TIBPAL20SP8 preview is only a possible lead for `p20sp8`, without explicit CUPL4 mapping or matching JEDEC fuse evidence. No codes or CSV changes. Keep `f529` and these eight RSP/SP targets unresolved: `p16rsp4`, `p16rsp6`, `p16rsp8`, `p16sp8`, `p20rsp4`, `p20rsp6`, `p20rsp8`, and `p20sp8lcc`. `p20sp8` itself is already coded. Full evidence boundary and source links are in `CUPL4_order_code_research.md`.

### PAL22RX8A 28-pin LCC follow-up and RSP correction (2026-11-29)

The unresolved CUPL4 target p22rx8lcc (28 pins / 82 Pterms / 3616 fuses) was checked against AMD/MMI's 1988 PAL Device Handbook and the STAG Quasar Q2 2001 support list. The manufacturer handbook describes PAL22RX8A as a 24-pin device and the reviewed order information does not establish a 28-lead PLCC order code. STAG lists PAL22RX8 with DIP/PLCC/SOIC and 24/28-pin options, but supplies no manufacturer order code or proof of the CUPL4 LCC JEDEC map. No code was added; do not copy the 24-pin p22rx8 list or synthesize a package suffix. Full source assessment is in CUPL4_order_code_research.md.

Correction: the prior F529/RSP/SP note incorrectly described all eight RSP/SP entries as unresolved. p20sp8 is already coded in the current master with TIBPAL20SP8-20CJT and TIBPAL20SP8-30MJT. The unresolved members are p16rsp4/6/8, p16sp8, p20rsp4/6/8, and p20sp8lcc; f529 also remains unresolved. The unresolved total remains 32.


### PALCE29MA16 — p29ma16lcc resolved (2026-11-29)

The 28-pin CUPL4 target p29ma16lcc (188 library Pterms / 10460 fuses / rev08) now has the exact manufacturer-listed PLCC code PALCE29MA16H-25JC/4. The Lattice PALCE29MA16 datasheet explicitly lists the 28-pin PLCC package and its valid order combination JC/4. Its 58 x 178 AND-array plus 136 macrocell configuration cells totals 10460 fuses, matching the CUPL4 target. The CUPL library's 188 Pterm count is retained as its own metadata and is not equated to the datasheet's 178 physical array terms. The 24-pin p29ma16 row retains its separate AmPALC29MA16-45PC code. Full source and reasoning: CUPL4_order_code_research.md.

Current expected catalogue count after this addition: 310 coded / 30 unresolved of 340.


### p7c331 — extended Cypress datasheet review (2026-11-29)

Cypress's 1994/1995 *Programmable Logic Data Book* confirms CY7C331 as a 28-pin asynchronous registered EPLD with twelve I/O macrocells, 192 physical product terms and a security bit; it also supplies exact order-code examples including CY7C331-20JC (28-lead plastic PLCC). However, CUPL4 and CUPL3.2 both report 216 library Pterms and differ by one fuse (11934 vs 11935; library rev04 vs rev03). The manufacturer source does not publish a JEDEC QF total or a complete fuse-coordinate map sufficient to establish that the CUPL target is this device or to attribute the one-fuse difference to the security bit. The order codes remain candidates only; no CSV change. See p7c331_fuse_discrepancy_research.md.


### Altera EP1200 identity and ordering follow-up (2026-11-29)

The unresolved CUPL4 `ep1200` target (40 pins / 236 Pterms / 15146 fuses / revision 03) is strongly identified as Altera EP1200: Altera's US Patent 4,609,986 explicitly describes a 40-pin EP1200 with 236 P-terms, matching the target's pin and Pterms metadata. However, the inspected 1988 Altera databook names EP1200 historically but omits an EP1200 datasheet/order table from its selector/index; the 1990 databook's listed EP-series datasheets likewise do not include EP1200. A STAG programmer list recognizes DIP/PLCC 40/44-pin package options, but supplies no manufacturer order code. No code was added. Keep `ep1200` unresolved; do not infer EP1200D/P suffixes from other Altera families. See `CUPL4_order_code_research.md`.


### F30K12 cross-tool screening (2026-11-29)

CUPL4 `f30k12` is 28 pins / 72 Pterms / 7424 fuses / revision 02. The January 1996 Data I/O ABEL-6 Version 6.2 Standard PLD Device Kit list also includes exact mnemonic `F30K12`, confirming cross-tool target-name recognition. The accessible list does not identify a silicon manufacturer or order code, and no manufacturer datasheet/order table was located in this bounded pass. No catalogue code was added; `f30k12` remains unresolved. See `CUPL4_order_code_research.md`.

### F501/F502 Signetics PML cross-check (2026-11-29)

A CUPL reference guide names F501 and F502 as the only devices supporting the `.CA` complementary-array-node extension. Signetics' 1987 PLD manual documents PLHS501/PLHS502 PML devices, while the 1991 Data I/O wall chart lists PLHS502 as a 68-pin PLCC with device file F502 and PLHS501 as a 52-pin PLCC with device file PML501. The latter distinction matters: the Data I/O PLHS501 file name is not an exact F501 match, and its 72 internal NAND terms do not reconcile with CUPL4 F501's 112 Pterms / 15780 fuses. Do not assign the tempting PLHS501A order code to `f501` without stronger CUPL target mapping and fuse evidence. The 68-pin PLHS502 evidence corroborates the already-coded `f502lcc` / `PLHS502A-T` row. It does not resolve the 64-pin `f502` target; the 1987 PLHS502 preliminary sheet describes 52 pins. No CSV changes; `f501` and `f502` remain unresolved. See `CUPL4_order_code_research.md`.

### RA5P16 / RA6P16 screening (2026-11-29)

The exact identifiers `RA5P16` and `RA6P16` appear in the Data I/O ABEL-6 6.2 Standard PLD Device Kit list and in a reproduced ABEL supported-device appendix. This confirms cross-tool recognition, not manufacturer identity or a physical order code. CUPL4 metadata is 24 pins / 32 Pterms / 512 fuses for `ra5p16`, and 24 pins / 64 Pterms / 1024 fuses for `ra6p16`. Exact-name manufacturer/datasheet searches did not locate a primary device sheet, pinout, JEDEC fuse map, or ordering table. No codes or CSV changes; both remain unresolved. Do not infer a manufacturer from the RA prefix. See `CUPL4_order_code_research.md`.

### PAL64R32 / 'p64r32' — 84-pin LCC identity corroborated, exact order code still open (2026-11-29)

CUPL4 lists 'p64r32' as 84 pins / 256 Pterms / 33316 fuses / rev16. MMI's 1985 LSI Databook identifies the MegaPAL PAL64R32 as a 64-input / 32-registered-output device, with 84-pin LCC (package code L) and 88-pin PGA (package code P) variants. MMI's 1987 PALASM 2 manual independently specifies the PAL64R32 pinout for 84 pins, gives Data I/O family pin code 2284, and documents .JED generation. Thus the physical 84-pin CUPL target is strongly corroborated as the MMI PAL64R32 LCC variant. However, the only complete order string found, 'PAL64R32CP', is an 88-pin PGA part; it must not be copied to the 84-pin target. The generic MMI suffix key makes 'PAL64R32CL' plausible but no device-specific valid-combinations table or primary printed exact code was found. No CSV change; 'p64r32' remains unresolved for exact order code. See 'CUPL4_order_code_research.md'.

### National PAL20P8 false-positive screen — CUPL4 'p1020p8' pair remains unresolved (2026-11-29)

CUPL4 'p1020p8' (24 pins / 32 Pterms / 1352 fuses / rev06) and 'p1020p8lcc' (28 pins / 32 Pterms / 1352 fuses / rev06) were screened against National Semiconductor's 1990 databook. That book documents a similarly named PAL20P8 TTL Polarity PAL with N/J/V/XV package choices, including 28-lead PLCC. It is not a valid mapping: National's ordering key distinguishes PAL10 (10-kH ECL) from PAL (TTL), and the PAL20P8 fuse-map diagram is a different, substantially larger map (fuse addresses in the 2500 range), not the CUPL4 1352-fuse target. Exact-name searches for PAL1020P8/PAL10020P8 found no manufacturer device sheet or order table establishing the CUPL4 target. Do not transfer the National PAL20P8 suffixes to either CUPL4 row. No CSV change; both remain unresolved. Details and source pages in 'CUPL4_order_code_research.md'.

### MMI PAL20RS M-suffixed target variants (2026-11-29)

The unresolved CUPL4 rows 'p20rs10mlcc' (28/80/3338/rev20), 'p20rs8mlcc' (28/80/3338/rev20) and 'p20rs4mlcc' (28/80/3330/rev22) were checked against MMI's 1988 PAL Device Data Book. Its PAL20RS10 Series sheet documents PAL20RS10/RS8/RS4, 16 shared product terms per output pair, and commercial NL plastic leaded chip carrier package options. The 1985 MMI databook independently lists these as 24(28)-pin devices. The exact commercial NL order codes PAL20RS10CNL, PAL20RS8CNL and PAL20RS4CNL are already present in CUPL4 for the corresponding non-M targets 'p20rs10lcc', 'p20rs8lcc' and 'p20rs4lcc' with matching pin/Pterm/fuse counts. However, the CUPL4 and CUPL32 libraries separately list the M-suffixed target identifiers at later library revisions and leave their order-code fields empty. No manufacturer source found explains the CUPL 'M' distinction or proves the M-suffixed target aliases the non-M target's JEDEC map. No codes transferred; all three M-suffixed rows remain unresolved. Details in 'CUPL4_order_code_research.md'.

### TI TIBPAL20SP8 28-pin carrier target coded (2026-11-29)

CUPL4 'p20sp8lcc' (28 pins / 64 Pterms / 2680 fuses / rev01) is now coded with 'TIBPAL20SP8-30MFK' and 'TIBPAL20SP8-20CFN'. TI's 1987 D3088 data sheet (in the 1988 Programmable Logic Data Book) documents 56 shared product terms + 8 enable terms, a 40×64 array, and the 28-pin carrier package split: M suffix/FK ceramic LCC and C suffix/FN plastic PLCC. Exact complete order strings and terminal/package details are independently corroborated by distributor catalog listings. The sheet is marked PRODUCT PREVIEW; this limitation is documented in the research note. Existing 24-pin 'p20sp8' codes remain unchanged. Master and both derived views updated; unresolved count reduced by one. See 'CUPL4_order_code_research.md'.

### Generic 16SP8 architecture lead — CUPL4 'p16sp8' remains unresolved (2026-11-29)

CUPL4 'p16sp8' is 20 pins / 64 Pterms / 2168 fuses / rev01. A targeted exact-name search for PAL16SP8/PAL16SP8A/TIBPAL16SP8 found no manufacturer device sheet, ordering table, package drawing, or fuse map. A secondary historical architecture table lists 16SP8 as a 1986 architecture with 10 inputs, 8 outputs, 6 I/Os and product-term steering, but does not identify a vendor or orderable part. National's 1986 guide does not list 16SP8 in its own 20-pin PAL family. No CSV change; do not map by architecture-name resemblance. See 'CUPL4_order_code_research.md'.

### AMD AmPAL20XRP4 near-name candidate — 'p20rsp4' remains unresolved (2026-11-29)

The 1988 AMD/MMI PAL Device Data Book lists 24-pin AmPAL20XRP4 devices (TTL, XOR-gate-and-polarity architecture, 30/22/14 ns classes) and programmer support/order variants. However, the family mnemonic is XRP, not CUPL4's RSP; the same book separately identifies PAL20RS4 as a product-term-sharing architecture. No CUPL4 cross-reference or matching fuse map/QF ties AmPAL20XRP4 to CUPL4 'p20rsp4' (24/64/2688/rev01). No codes assigned; keep unresolved. See 'CUPL4_order_code_research.md'.


### CUPL4 'pc508' exact-name screening — unresolved (2026-11-29)

Target metadata: 28 pins / 8 Pterms / 256 fuses / rev01. Exact-name searches across PLD, programmable-logic, datasheet, JEDEC and historical-device contexts found no manufacturer device sheet, compiler mapping, programmer personality, package drawing or ordering table. Search-index PC508 results were unrelated/ambiguous (notably TI MPC508 analog multiplexers). No CSV change; do not infer a device or order code from the mnemonic or geometry. Details in 'CUPL4_order_code_research.md'.


### PAL16RP6/PAL16RP8 candidate check — CUPL4 'p16rsp6' and 'p16rsp8' remain unresolved (2026-11-29)

MMI 1985 databook and 1986 device-sheet indexes establish real 20-pin PAL16RP6A/PAL16RP8A registered programmable-polarity devices; National's 20AP-series datasheet also lists the A variants. But these are near-name candidates, not an exact CUPL4 mnemonic mapping. MAME's JEDEC type table gives standard PAL16RP6/RP8 QP20/QF2056, while CUPL4 'p16rsp6' is 20/64/2180/rev01 and 'p16rsp8' is 20/64/2184/rev01 (differences +124/+128 fuses). No manufacturer QF/fuse map or CUPL cross-reference reconciles the gap. No codes transferred; both remain unresolved. See 'CUPL4_order_code_research.md'.


### PAL20RS near-family screen — CUPL4 RSP targets remain unresolved (2026-11-29)

AMD/MMI 1988 documents PAL20RS10/8/4 (registered product-term steering), but no PAL20RS6; it separately lists AmPAL20XRP and AmPAL20RP families. CUPL4 'p20rsp8' is 24/64/2696, unlike the distinct 'p20rs8lcc' target (28/80/3338/rev21), already coded as PAL20RS8CNL. Therefore that code is not transferable to 'p20rsp8' or 'p20rsp8lcc'. No exact PAL20RSP6/RSP8 compiler mapping, manufacturer order table or matching fuse map was found. No CSV change; keep 'p20rsp6', 'p20rsp6lcc', 'p20rsp8' and 'p20rsp8lcc' unresolved. See 'CUPL4_order_code_research.md'.


### F529 follow-up screening — remains unresolved (2026-11-29)

Xilinx's 1996 ABEL guide lists F529 (implied clock pin 19, OE pin 1), and the January 1996 ABEL-6 Standard PLD Device Kit also includes it. These establish tool-level device support, not manufacturer identity or a physical orderable part. Fresh exact-name searches found no manufacturer datasheet, ordering table or matching fuse map. No CSV change; keep 'f529' unresolved. See 'CUPL4_order_code_research.md'.


### PAL64R32 package/order-code follow-up — remains unresolved (2026-11-29)

MMI's databook identifies PAL64R32 in 84-pin LCC ('L') and 88-pin PGA ('P') packages; PALASM documents the 84-pin pinout. CUPL4 'p64r32' is the 84-pin target. The generic MMI ordering key makes 'PAL64R32CL' a plausible commercial-LCC construction, but the device-specific table does not print that complete string. The exact observed 'PAL64R32CP' is the 88-pin PGA variant, not the CUPL target. No CSV change; keep 'p64r32' unresolved. See 'CUPL4_order_code_research.md'.


### RA5P16 / RA6P16 exact-name screen — remains unresolved (2026-11-29)

ABEL-6 6.2's January 1996 Standard PLD Device Kit includes both device types. Exact-name searches found no manufacturer datasheet, physical orderable part mapping, package/order table or fuse map. CUPL4 metadata is 24/32/512 for 'ra5p16' and 24/64/1024 for 'ra6p16'. No CSV change; both remain unresolved. See 'CUPL4_order_code_research.md'.


### F273 follow-up — unresolved

A 1993 *Broadcast Engineering* article provides a contemporary F273 compiler example with JEDEC ('J') output suitable for an IC programmer, but no manufacturer/base-part identity or ordering table. It does not resolve the 2714-versus-2698 fuse discrepancy. No CSV change; 'f273' remains unresolved. Details in 'CUPL4_order_code_research.md'.


### PAL1016RD4 LCC follow-up — unresolved

STAG Quasar Plus lists PAL1016RD4 and PAL10016RD4 in DIP/PLCC, 24/28-pin forms, corroborating programmer support for the 28-pin package. The suffix-bearing distributor records found for these names (PAL1016RD4WC/B+ and PAL10016RD4WC/A+) are 24-terminal flatpacks, not PLCC. No exact manufacturer order code for the 28-lead LCC form was established. No CSV change; 'p1016rd4lcc' remains unresolved. See 'CUPL4_order_code_research.md'.


### PAL20RS M-suffixed LCC follow-up — unresolved

Exact-family searches located PAL20RS10MJS/883B and PAL20RS4MJS/883B military order strings; the latter is indexed as CDIP24. These MJS ceramic-DIP variants do not provide the required 28-lead LCC ordering evidence. No MNL order codes were verified for the three CUPL4 M-suffixed LCC targets; no CSV change. See 'CUPL4_order_code_research.md'.


### PAL16RSP4 follow-up — unresolved

The exact 'PAL16RSP4' identity/order-code search found no manufacturer datasheet, package ordering table, or fuse map. MMI documentation lists nearby but differently named PAL16RP4/PAL16RP4A devices; the CUPL Programmer's Reference Guide likewise names PAL16RP4, not RSP4. No architecture or order-code equivalence is established. No CSV change; keep 'p16rsp4' unresolved. See 'CUPL4_order_code_research.md'.


### PAL20RSP4 28-pin LCC follow-up — unresolved

The exact 'PAL20RSP4'/'PAL20RSP4LCC' search found no manufacturer device sheet, valid ordering combination or 28-lead package evidence. PAL20RS10/8/4 and AmPAL20XRP are separately named families; neither proves the CUPL4 RSP target identity. The 24-pin and 28-pin rows are kept distinct. No CSV change; 'p20rsp4lcc' remains unresolved. See 'CUPL4_order_code_research.md'.


### PAL10H20P8 candidate for PAL10/20P8 targets — unresolved

A stronger ECL candidate for 'p1020p8'/'p1020p8lcc' is MMI/AMD PAL10H20P8: sources describe 20 logic inputs, 8 outputs, and 32 shared product terms; AMD's 1988 programmer reference lists it as an ECL combinatorial device, and PALASM 2 also supports the exact device name. This is a lead, not a confirmed CUPL mapping: no complete 1352-fuse map, CUPL cross-reference, or exact 24-/28-pin LCC order matrix was established. National PAL20P8 is a separate 24-pin TTL polarity PAL and must not be substituted. No CSV change; both CUPL4 rows remain unresolved. Details and sources in 'CUPL4_order_code_research.md'.


### PAL10H20P8 primary-source follow-up — candidate strengthened, mapping unresolved

MMI's 1986 manufacturer sheet and AMD/MMI's 1988 handbook identify PAL10H20P8 as a combinatorial 10KH ECL PAL with 20 logic inputs (12 external + 8 feedback), 8 programmable-polarity outputs, and 32 shared/steered product terms. The 1988 AMD programmer guide lists the ECL device family (303A-ECL), and PALASM 2 supports the exact device type and provides an example design. An AMD-attributed exact order record 'PAL10H20P8NSSTD' is described as 28-pin plastic skinny DIP, not LCC. These facts strengthen the candidate but do not yet establish CUPL4's 1352-fuse map, direct compiler mnemonic mapping, or the required 28-pin LCC order code. No CSV change; 'p1020p8' and 'p1020p8lcc' remain unresolved pending fuse-map and package-specific proof. See 'CUPL4_order_code_research.md'.


### PAL10H20P8 package-variant check — unresolved

The original MMI 1986 PAL10H20P8 scan is indexed with both 24-pin and 28-pin package references. A separate AMD-attributed exact-part record 'PAL10H20P8NSSTD' specifies a 28-pin plastic skinny DIP, not a leaded chip carrier. This does not establish a 28-pin LCC order code or a complete 24-pin ordering row. The 32-term architecture and PALASM/programmer support remain useful candidate evidence, but no matching 1352-fuse JEDEC map or direct CUPL4 mnemonic cross-reference was found. No CSV change; 'p1020p8' and 'p1020p8lcc' remain unresolved. See 'CUPL4_order_code_research.md'.


### PAL64R32 — 84-pin LCC established; order code unresolved

The 84-pin LCC physical variant is corroborated by the MMI 1985/1986 LSI Databooks, PALASM 2's explicit 84-pin pinout and programmer-family code 2284, and Data I/O's 1988 programmer-pak listing that distinguishes 84-pin LCC from 88-pin PGA. A distributor listing for 'PAL64R32CP' is specifically the 88-pin ceramic PGA, not the CUPL4 84-pin target. Although 'PAL64R32CL' appears plausible from generic package selectors, no device-specific valid-combination order table was found. No CSV change; p64r32 remains unresolved. See CUPL4_order_code_research.md.


### RA5P16 / RA6P16 — ABEL support only; manufacturer identity unresolved

ABEL-6 Version 6.2's January 1996 Standard PLD Device Kit lists exact device types RA5P16 and RA6P16. CUPL4 metadata is 24 pins / 32 Pterms / 512 fuses for ra5p16 and 24 pins / 64 Pterms / 1024 fuses for ra6p16. No manufacturer datasheet, architecture cross-reference, pinout, matching JEDEC QF/fuse map, package drawing, or order-code table was located. A later book appendix merely reproduces the ABEL support names. No CSV change; both remain unresolved. Do not infer a manufacturer or generic PAL mapping from the 'RA' prefix. See CUPL4_order_code_research.md.



### PAL22RX8A 28-pin target package check (2026-11-29)

An additional AMD/MMI 1988 handbook check places PAL22RX8 in the 24-pin registered PAL product group; its overview does not establish a 28-lead PLCC ordering variant for CUPL4 `p22rx8lcc` (28/82/3616/rev05). The handbook's PAL22RX8A family overview and a secondary ordering-text OCR hit do not provide the required 28-pin package/order row or matching JEDEC fuse map. No code transferred or added; `p22rx8lcc` remains unresolved. See `CUPL4_order_code_research.md`.


### PC508 re-screen (2026-11-29)

CUPL4 `pc508` remains unresolved (28 pins / 8 Pterms / 256 fuses / rev01). A fresh exact-name search found no manufacturer device sheet, PLD compiler cross-reference, programmer support record, package drawing, matching JEDEC fuse map, or ordering table. Search-index hits were unrelated schematic reference designators and MPC508 analog-multiplexer material. No architecture or order code is inferred; no CSV change. See `CUPL4_order_code_research.md`.


### F30K12 re-screen (2026-11-29)

CUPL4 `f30k12` remains unresolved (28 pins / 72 Pterms / 7424 fuses / rev02). A fresh exact-name and shortened-name search reconfirmed historical ABEL support: the January 1996 ABEL-6 6.2 Standard PLD Device Kit lists `F30K12`, and *The Art of PCB Reverse Engineering* Appendix E reproduces the name in an ABEL-supported-device list. Neither source identifies a manufacturer, silicon family, physical package, orderable part, or matching JEDEC map. No manufacturer ordering table or device-specific datasheet was located. No CSV change; do not infer a vendor or architecture from the F-prefix or metadata. See `CUPL4_order_code_research.md`.


### PAL1016RD4 28-pin PLCC follow-up — unresolved

STAG's Quasar Plus 1044/1084 programmer list (Q2 2001 Rev C, p.46) explicitly supports PAL1016RD4 and PAL10016RD4 in DIP/PLCC packages with 24/28 pins. This corroborates the 28-pin physical package variant, but the list supplies no manufacturer order code. National's 1986 guide identifies the RD4 family; the reviewed 1993 National databook does not list RD4. Previously located suffix-bearing RD4 strings are 24-terminal flatpacks, not PLCC. No manufacturer-confirmed 28-lead PLCC order code or full CUPL4 fuse-map match was established. No CSV change; \`p1016rd4lcc\` remains unresolved. See \`CUPL4_order_code_research.md\`.


### Altera EP1200 follow-up — architecture confirmed; order code unresolved

Altera patent 4,609,986 identifies EP1200 as a 40-pin device with 236 Pterms, matching CUPL4's 40/236 target metadata. Altera's September 1988 databook index/device selector does not include EP1200 as a current datasheet entry (EP1210 is listed). A reseller advertises EP1200-ES in a 40-pin ceramic DIP, but no Altera manufacturer ordering table or device-specific valid-combination row was found to verify that exact suffix. Existing programmer evidence does not establish the order code or a matching 15146-fuse JEDEC map. No CSV change; EP1200 remains unresolved. See CUPL4_order_code_research.md.


### MMI PAL20RS military LCC suffix follow-up (2026-11-29)

A targeted check of the MMI ordering key, PAL20RS10 Series sheet and later AMD databook did not verify military NL-package order codes for the three CUPL4 M-suffixed rows. `PAL20RS10MJS/883B` appears as a military ceramic skinny-DIP listing, not an LCC part; exact `MNL` searches found no manufacturer valid-combination evidence. The generic `M` temperature and `NL` package keys do not justify constructing `PAL20RSxMNL`. No CSV change; `p20rs10mlcc`, `p20rs8mlcc` and `p20rs4mlcc` remain unresolved. See `CUPL4_order_code_research.md`.


### PAL64R32 84-pin LCC follow-up (2026-11-29)

MMI's 1985 device selector and PAL64R32 logic diagram confirm the 84-pin LCC variant separately from the 88-pin PGA. PALASM 2 documents the 84-pin pinout and Data I/O programmer family code 2284; Data I/O's 1988 price list has separate programming/test pak models for the 84-pin LCC and 88-pin PGA. The existing `PAL64R32CP` order code is specifically indexed as an 88-pin ceramic PGA and remains only on CUPL4 `p64r32pga`. No manufacturer valid-combination row or authenticated order record for the 84-pin LCC was found; do not construct `PAL64R32CL` from the generic package selector. No CSV change; `p64r32` remains unresolved. See `CUPL4_order_code_research.md`.


### CUPL4 p16sp8 follow-up (2026-11-29)

A historical 2005 UNAM PLD comparison table lists a generic 16SP8 architecture (16 inputs, 8 outputs, product-term steering, 1986), but gives no manufacturer, package pinout, fuse map or orderable part number. The CUPL4 row is 20 pins / 64 Pterms / 2168 fuses; no primary source ties those figures to the generic 16SP8 reference. Searches of the 1982 and 1985 MMI databooks and AMD/MMI 1990 valid-combination tables did not identify a matching manufacturer product/order code. No CSV change; keep `p16sp8` unresolved. Do not construct a PAL16SP8 ordering string. See `CUPL4_order_code_research.md`.


### RA5P16 / RA6P16 architecture clarification (2026-11-29)

Logical Devices' *CUPL Programmer's Reference Guide* explicitly defines the `RA` mnemonic prefix as Bipolar PROM and explains that the numeric suffix gives the address-input count and data-output width. Thus `ra5p16` is a 32 × 16 (512-bit) bipolar PROM target and `ra6p16` is a 64 × 16 (1024-bit) bipolar PROM target. CUPL4 `0DEV.LST` agrees: 32/64 Pterms and 512/1024 fuses, respectively, with 24 pins for each. The `arch` field is now `bipolar-prom` for these two rows. This establishes architecture and array geometry only; no manufacturer, package pinout, exact physical part number, or order code was found. Both remain in the unresolved-order-code view; no order codes were added. Source: [CUPL Programmer's Reference Guide, section 2.1](https://ece-classes.usc.edu/ee459/library/documents/CUPL_Reference.pdf).


### CUPL mnemonic-prefix architecture classification (2026-11-29)

The CUPL Programmer's Reference Guide, section 2.1 Table 2.1, explicitly defines `EP` as EPLD and `G` as GAL. The 10 CUPL4 `ep*` targets are now `epld`; the 33 `g*` targets are now `gal`. This includes the unresolved-order-code target `ep1200`, whose architecture is now known while its physical order code remains unresolved. The same table assigns multiple meanings to `F` (FPLA/FPGA/FPLS/FPSG) and `P` (PAL/PLD/PEEL), so those prefixes remain unclassified pending target-specific evidence. Existing `ra5p16`/`ra6p16` = `bipolar-prom` classifications remain. No order codes were added or removed. Details and complete mnemonic lists: [`CUPL4_order_code_research.md`](CUPL4_order_code_research.md). Source: [CUPL Programmer's Reference Guide, Table 2.1](https://ece-classes.usc.edu/ee459/library/documents/CUPL_Reference.pdf).


### PAL10H20P8 ECL family clarification — order codes still unresolved (2026-11-29)

AMD/MMI's 1988 *PAL Device Handbook* Table 13 explicitly defines ECL PAL architecture code `P` as combinatorial with programmable polarity and uses `PAL10H20P8` as its example. Table 14 gives 20 logic inputs (including feedback), 8 outputs, no flip-flops, product-term steering, and 6 ns; the programmer-reference section lists PAL10H20P8 in the 24-pin ECL-combinatorial family. This materially strengthens the family-level interpretation of CUPL4 `p1020p8` (24 pins / 32 Pterms / 1352 fuses) and its LCC sibling `p1020p8lcc` (28 / 32 / 1352).

However, the exact AMD-attributed order string `PAL10H20P8NSSTD` found in the device-sheet archive is described as a **28-pin plastic skinny DIP**, not a 24-pin DIP and not a 28-pin LCC. Do not place it on either CUPL4 row, and do not synthesize an N/FN/J suffix. The handbook source examined does not provide a manufacturer QF=1352 fuse-map or a 28-pin LCC ordering row. **No CSV change; both target rows remain unresolved for ordering.** Details and source references are in [`CUPL4_order_code_research.md`](CUPL4_order_code_research.md).


### PAL22RX8 28-pin LCC target screen (2026-11-29)

AMD/MMI's 1988 handbook identifies PAL22RX8 as a 24-pin TTL registered-XOR PAL; its Programmer Reference Guide lists PAL22RX8A in the 24-pin/MegaPAL family. PALASM 2 (July 1987) supports PAL22RX8 and assigns Data I/O family pin code 2278, but supplies no 28-pin LCC variant. None of the reviewed sources gives a manufacturer QF=3616 map, 28-lead package drawing, or LCC ordering row for CUPL4 `p22rx8lcc` (28 pins / 82 Pterms / 3616 fuses / rev05). No CSV change; keep the target unresolved. Do not copy a 24-pin code or synthesize an LCC suffix. Details: [CUPL4_order_code_research.md](CUPL4_order_code_research.md).


### ABEL 6.2 cross-tool screen (2026-11-29)

The published Data I/O ABEL-6 Version 6.2 device-support list (January 1996) contains exact base-mnemonic overlaps with unresolved CUPL4 targets: `f273`, `f30k12`, `f529`, `p20rs4`, `p20rs8`, `ra5p16`, and `ra6p16`. It also lists `P20RS10` (family-level only for CUPL4's M-suffixed LCC variants) and `P22RX8A` (not an exact match for `p22rx8lcc`). `P508` is not treated as an alias for `pc508`. This is historical compiler/device-library support evidence only, not manufacturer identity, package mapping, fuse-map confirmation, or ordering evidence. No CSV change; all 30 unresolved rows remain unresolved. Details in [CUPL4_order_code_research.md](CUPL4_order_code_research.md).


### XL78C800 ERASIC classification update (2026-11-29)

The 1991 Data I/O Wall Chart lists EXEL 78C800 as ERASIC in 24-pin DIP and 28-pin PLCC packages. CUPL4 release notes explicitly map Exel XL78C800 to mnemonic `xl78c800`. Together these sources support `xl78c800.arch = erasic`; the CUPL4 target is the 24-pin variant (66 Pterms / 6400 fuses / rev01). The chart does not provide a manufacturer orderable part number. No order code added; `xl78c800` remains in the unresolved-order-code view. Details: [XL78C800 follow-up](XL78C800_followup_research.md) and [CUPL4_order_code_research.md](CUPL4_order_code_research.md).


### p7c331 fuse-count revision correction and order-code inheritance (2026-11-29)

CUPL4 4.0a's own release notes explicitly say `p7c331 rev 04` “Corrected total number of fuses.” The source lists show CUPL3.2 rev03 at 28 pins / 216 Pterms / 11935 fuses and CUPL4 rev04 at 28 / 216 / 11934. The release-note statement resolves the one-fuse mismatch as a library correction. Therefore the exact, previously audited 26-code CUPL32 `p7c331` list is now inherited verbatim; no suffixes or new part numbers were inferred. Architecture is set to `epld` from the exact CUPL32 mnemonic classification. CUPL4's corrected 11934 fuse metadata and rev04 remain unchanged. The separate `f273` fuse mismatch remains unresolved. Current result: **311 coded / 29 unresolved**. Details: [CUPL4_order_code_research.md](CUPL4_order_code_research.md) and [p7c331_fuse_discrepancy_research.md](p7c331_fuse_discrepancy_research.md).


### CUPL4 binary device-library cross-check (2026-11-29)

The six binary `PLD*.DL` libraries and `PROMS.DL` were inspected in addition to the authoritative `0DEV.LST`. Their embedded device records contain the exact mnemonic strings for **all 29 currently unresolved targets**. The target names are distributed as follows (a mnemonic can occur in more than one library):

| Binary library | Unresolved mnemonics found |
|---|---|
| `PLD20.DL` | `f529`, `p16rsp4`, `p16rsp6`, `p16rsp8`, `p16sp8` |
| `PLD24.DL` | `f273`, `p1020p8`, `p20rsp4`, `p20rsp6`, `p20rsp8`, `xl78c800` |
| `PLD28.DL` | `f30k12`, `p1020rp4`, `pc508` |
| `PLD28SMT.DL` | `p1016rd4lcc`, `p1020p8lcc`, `p20rsp4lcc`, `p20rsp6lcc`, `p20rsp8lcc`, `p22rx8lcc`, `p20rs10mlcc`, `p20rs4mlcc`, `p20rs8mlcc` |
| `PLD40.DL` | `f501`, `f502`, `ep1200`, `p64r32` |
| `PLD44SMT.DL` | `f502`, `p64r32` |
| `PROMS.DL` | `ra5p16`, `ra6p16` |

This is a first-party compiler-library cross-check that these unresolved mnemonic records are present in CUPL4's package-grouped binary libraries; it is not an independent physical-part identification. The records contain opaque binary fields and mnemonic strings, not manufacturer order codes or readable JEDEC fuse maps. The binary-library names are not used to override `0DEV.LST` pin counts or to infer package/order-code suffixes. The full seven-library record-level cross-check is documented below. No catalogue CSV changed, and all 29 targets remain unresolved for order-code purposes.


### Complete CUPL4 binary-library inventory cross-check (2026-11-29)

A record-level comparison was performed across all seven binary device libraries, not just the unresolved subset. Each library has a 199-byte header followed by fixed 24-byte records: a 16-byte NUL-terminated mnemonic field and an 8-byte opaque descriptor. The descriptor's semantics were not decoded and are not used as device metadata.

| Binary library | Record count |
|---|---:|
| `PLD20.DL` | 69 |
| `PLD24.DL` | 115 |
| `PLD28.DL` | 18 |
| `PLD28SMT.DL` | 109 |
| `PLD40.DL` | 12 |
| `PLD44SMT.DL` | 5 |
| `PROMS.DL` | 14 |
| **Total** | **342** |

All 342 binary-library mnemonic records are unique. Their set matches the 342 device records in `apps_extracted/CUPL4/0DEV.LST` exactly: no missing mnemonic, no extra mnemonic and no duplicate. The two non-physical records are exactly `virtual` and `pld9000`; removing them leaves the catalogue's 340 physical targets.

This establishes that the binary-library inventory and the authoritative text inventory have exact one-to-one mnemonic coverage. It strengthens the compiler-support/inventory audit, but does **not** decode the 8-byte descriptors, prove manufacturer part identity, or supply order codes, package suffixes or a JEDEC fuse map. The CSV inventory and the 311 coded / 29 unresolved decision therefore remain unchanged.


## Deferred unresolved-target research (2026-11-29)

The 29 unresolved CUPL4 target rows are intentionally parked for now; do not continue target-by-target order-code or architecture research in this catalogue as the immediate next task. Resume only after the broader PLD development-environment research is sufficiently complete, including ABEL4, ABEL5, PALASM2, PALASM4, PLDShell, PALCE and other planned environments. Cross-environment results may provide new identification, architectural or order-code evidence and should be assessed together rather than repeatedly screening CUPL4 in isolation.

Preserve the unresolved catalogue rows and all existing research notes as-is. At the final cross-environment consolidation stage, return to these 29 unresolved targets, using the current notes as a handoff: `CUPL4_order_code_research.md`, prior exact-name screens and cross-tool corroboration, the unresolved CSV, and the complete binary-library inventory audit. The unresolved targets are not abandoned or considered closed; they are deferred pending the broader matrix and shared evidence. Avoid repeating searches already documented unless new cross-tool evidence or a materially new primary source appears.
