# CUPL 4 device catalogue

**Status:** 311 of 340 physical target mnemonics have order-code lists; 29 remain unresolved  
**Source environment:** Logical Devices, Inc. CUPL 4.0a  
**Repository:** `mx75/gepterv`, branch `main`

## Scope

This catalogue covers physical PLD/PAL/GAL/FPLA/FPLS/PROM targets represented by the CUPL 4.0a device library in `apps_extracted/CUPL4/0DEV.LST`, and only manufacturer order codes for which the CUPL 4 toolchain's JEDEC capability can be defended. It is not a general manufacturer catalogue.

The target inventory is derived only from the CUPL 4.0a `CBLD` device-library listing. The generic `VIRTUAL` and `pld9000` entries are excluded. The library revision, pin count, Pterms and fuse count are preserved as reported; these fields are not proof that any particular commercial part is supported.

## Canonical data

- Master: [`CUPL4_devices.csv`](CUPL4_devices.csv)
- With established order codes: [`CUPL4_devices_with_order_codes.csv`](CUPL4_devices_with_order_codes.csv)
- Unresolved order codes: [`CUPL4_devices_without_order_codes.csv`](CUPL4_devices_without_order_codes.csv)
- Handoff: [`PROJECT_HANDOFF.md`](PROJECT_HANDOFF.md)
- Validator: [`validate_cupl4_catalog.py`](validate_cupl4_catalog.py)

The master is the only editable catalogue. The two order-code files are exact, mutually exclusive derived views. Do not edit them independently.

Schema:

`arch,mnemonic,pins,pterms,fuses,library_rev,order_codes`

- `mnemonic` is the exact CUPL 4 target mnemonic.
- `pins`, `pterms`, `fuses`, and `library_rev` are transcribed from `0DEV.LST`.
- `arch` remains `unclassified` until the architecture is established.
- `order_codes` is empty until a specific manufacturer order code is supported by defensible evidence; multiple codes are separated by semicolons.

## Initial inventory

- 340 unique physical mnemonics from `0DEV.LST`.
- 317 mnemonics also occur in the frozen CUPL 3.2 master.
- 23 mnemonics are CUPL 4-only relative to CUPL 3.2.
- 6 CUPL 3.2 mnemonics are absent from the CUPL 4 list.
- Two common mnemonics have raw Pterms/fuse metadata differences: `f273` (42 / 2714 vs 42 / 2698) and `p7c331` (216 / 11934 vs 216 / 11935). The `p7c331` delta is explicitly documented in CUPL4 release notes as a rev04 fuse-count correction; `f273` remains the only unresolved mismatch.

These are inventory comparisons, not claims of JEDEC-map compatibility. Equal Pterms/fuse totals do not prove equal fuse coordinates or programming algorithms. Different totals must remain explicitly unresolved.

## Evidence rules

1. A target must be present in the CUPL 4 device library.
2. Manufacturer evidence is required for exact device identity, orderable suffix and package.
3. A manufacturer catalogue entry alone is not enough to prove CUPL 4 can produce the correct JEDEC.
4. Keep architecture, pin count, Pterms, fuse count, package and fuse map distinctions intact.
5. For programming equivalence, seek an exact JEDEC QF value and complete fuse-coordinate/programming map, or a validated JEDEC comparison.
6. Never inherit CUPL 3.2 order codes automatically.
7. Keep unresolved targets unresolved after bounded research; do not manufacture closure.
8. Group research by related targets and reopen parked items only on genuinely new evidence.

## Validation

Run from the repository root:

```sh
python tools/cupl4_catalog/validate_cupl4_catalog.py
```

The validator checks the canonical schema, unique mnemonic set, exact metadata against `apps_extracted/CUPL4/0DEV.LST`, and exact derived-view partitions. Structural CI success does not certify manufacturer order-code validity or JEDEC fuse-map equivalence.


## Current evidence count

As of 2026-11-29, **311 of 340** CUPL4 mnemonic rows have order-code lists and **29 remain unresolved**. The total comprises 37 rows researched directly in this CUPL4 project and 274 rows whose previously audited CUPL32 order-code lists were inherited. The p7c331 inheritance is a documented exception to exact fuse-count equality because CUPL4's own release notes explicitly say revision 04 corrected its fuse total; mnemonic, Pterms and physical pin count are unchanged. No fresh manufacturer claims were created for the inherited rows; the existing CUPL32 evidence is reused. One candidate, `p1016rd4lcc`, was withheld because CUPL32 lists 24 pins while CUPL4 lists 28. The `f273` fuse-count mismatch and some CUPL4-only target order codes remain unresolved; the `p7c331` difference is resolved by the documented CUPL4 rev04 correction. Full transfer rule, source snapshots and exclusion are documented in `CUPL4_order_code_research.md` and `PROJECT_HANDOFF.md`.


### Latest unresolved-target screening (2026-11-29)

The F529/RSP/SP group received an additional historical-tool and manufacturer-source screen. Xilinx ABEL documentation confirms F529's pin-function semantics, but not a physical order code; similarly named AMD/TI/Xilinx PAL targets were not conflated with CUPL4's exact mnemonics. The TI TIBPAL20SP8 preview remains a lead only. No CSV changes; these targets remain unresolved. See `CUPL4_order_code_research.md`.

### PAL22RX8 LCC and unresolved-count correction (2026-11-29)

The 28-pin p22rx8lcc row remains unresolved: AMD/MMI's 1988 handbook documents PAL22RX8A as a 24-pin device, while a STAG programmer list recognizes DIP/PLCC/SOIC and 24/28-pin support but does not give a manufacturer PLCC order code or establish the CUPL4 JEDEC mapping. No code was added. Also, p20sp8 is already coded in the master; only p20sp8lcc and the seven RSP rows remain open in that group. See CUPL4_order_code_research.md for details.


### PALCE29MA16 PLCC target resolved (2026-11-29)

CUPL4 p29ma16lcc now includes the exact manufacturer-listed 28-pin PLCC order code PALCE29MA16H-25JC/4. The 24-pin p29ma16 code remains separate. The manufacturer fuse geometry matches 10460 cells; see CUPL4_order_code_research.md for the Pterm-count distinction and source details. Catalogue status: 310 coded / 30 unresolved.


### p7c331 fuse discrepancy remains open (2026-11-29)

The 1994/1995 Cypress data book confirms CY7C331 package options and order-code examples, but states 192 physical product terms and does not provide a complete JEDEC QF/fuse-coordinate map. CUPL4 and CUPL3.2 each report 216 library Pterms and differ by one fuse. The security-bit existence is not enough to explain that delta. No code added; see p7c331_fuse_discrepancy_research.md.


### Altera EP1200 target identity confirmed; order code still unresolved (2026-11-29)

Altera's US Patent 4,609,986 describes EP1200 as a 40-pin device with 236 P-terms, matching CUPL4 `ep1200` metadata. The period Altera databook and STAG programmer list corroborate the historical device and package availability but do not provide a complete manufacturer order code for the 40-pin CUPL4 target. No suffix was inferred and no CSV change was made. See `CUPL4_order_code_research.md`.


### F30K12 cross-tool target corroboration (2026-11-29)

The exact `F30K12` mnemonic also appears in the January 1996 Data I/O ABEL-6 Version 6.2 Standard PLD Device Kit list. This independently corroborates tool support but does not identify the silicon manufacturer or establish an order code. No CSV change; the target remains unresolved. See `CUPL4_order_code_research.md`.

F501/F502 follow-up: CUPL's `.CA` extension documentation and Signetics PLHS501/PLHS502 PML datasheets suggest a family relationship, but the evidence does not safely resolve the CUPL4 52-pin `f501` or 64-pin `f502` rows. The Signetics PLHS501 ordering code `PLHS501A` is not assigned because the manufacturer reports 72 internal terms versus CUPL4's 112 Pterms, and the 1991 Data I/O wall chart uses device file `PML501`, not `F501`. The 68-pin PLHS502 entry corroborates the already-coded `f502lcc` row only. No CSV change; details in `CUPL4_order_code_research.md`.

RA5P16/RA6P16 follow-up: both exact identifiers are present in the 1996 Data I/O ABEL-6 Standard PLD Device Kit list, but no manufacturer primary datasheet or ordering table was found. The cross-tool listing does not establish physical identity or order codes. Both remain unresolved; no CSV change. Details in `CUPL4_order_code_research.md`.

PAL64R32 follow-up: CUPL4 'p64r32' is strongly identified as MMI PAL64R32 in its 84-pin LCC package by the MMI 1985 databook and 1987 PALASM 2 pinout/programming documentation. The exact LCC order code remains unverified: the found 'PAL64R32CP' is the 88-pin PGA variant, and the plausible 'PAL64R32CL' string is not promoted without a device-specific ordering source. No CSV change; 'p64r32' remains unresolved. Details in 'CUPL4_order_code_research.md'.

CUPL4 'p1020p8' / 'p1020p8lcc' follow-up: National's 1990 databook PAL20P8 is a tempting name/package match but is a TTL Polarity PAL with a different fuse map, not the CUPL4 1352-fuse target. Its 28-pin PLCC suffixes were not transferred. Exact PAL1020P8/PAL10020P8 manufacturer mapping remains unverified; both CUPL4 rows remain unresolved. No CSV change. See 'CUPL4_order_code_research.md'.

MMI PAL20RS M-suffixed follow-up: manufacturer documentation confirms PAL20RS10/RS8/RS4 family architecture and 28-lead NL package variants. The corresponding non-M CUPL4 targets already carry PAL20RS10CNL/PAL20RS8CNL/PAL20RS4CNL with identical pin/Pterm/fuse geometry. The separate M-suffixed targets are present in both CUPL4 and CUPL32 at different library revisions, but the meaning of the M variant and JEDEC-map equivalence are unproven. No code transfer was made; the three M-suffixed targets remain unresolved. See 'CUPL4_order_code_research.md'.

TI TIBPAL20SP8 follow-up: the 28-pin 'p20sp8lcc' target is now coded with 'TIBPAL20SP8-30MFK' (ceramic FK LCC) and 'TIBPAL20SP8-20CFN' (plastic FN PLCC). TI's D3088 data sheet confirms the device architecture and package-suffix mapping; exact complete part strings are cross-checked against distributor catalog records. The datasheet is marked PRODUCT PREVIEW, which is noted in the research log. The 24-pin 'p20sp8' codes are unchanged. See 'CUPL4_order_code_research.md'.

CUPL4 'p16sp8' follow-up: a secondary historical architecture table identifies 16SP8 as a 1986 product-term-steering architecture (10 inputs, 8 outputs, 6 I/Os), but no manufacturer-specific device sheet, package/order table or fuse map was found. National's 1986 20-pin PAL guide does not list 16SP8 as one of its own devices. No mapping or order code is assigned; 'p16sp8' remains unresolved. See 'CUPL4_order_code_research.md'.

CUPL4 'p20rsp4' follow-up: AMD's 1988 databook documents AmPAL20XRP4 as a 24-pin XOR/polarity architecture, distinct from its PAL20RS4 shared-product-term family. The XRP spelling is not the CUPL RSP mnemonic, and no fuse-map or CUPL mapping was found. No order codes assigned; target remains unresolved. See 'CUPL4_order_code_research.md'.


CUPL4 'pc508' exact-name screening found no manufacturer datasheet, compiler cross-reference, programmer record, package drawing or ordering table. Search results were unrelated/ambiguous (including MPC508 analog multiplexers); no mapping is assigned and 'pc508' remains unresolved. See 'CUPL4_order_code_research.md'.


CUPL4 'p16rsp6'/'p16rsp8' follow-up: MMI/National PAL16RP6A/PAL16RP8A products are real 20-pin near-name candidates, but no exact CUPL4 mapping was found. Standard PAL16RP6/RP8 JEDEC references show QF2056, unlike CUPL4's 2180/2184 fuse counts. No order codes assigned; both targets remain unresolved. See 'CUPL4_order_code_research.md'.


CUPL4 RSP-family screen: AMD/MMI documents PAL20RS10/8/4 but no PAL20RS6; its RS family is distinct from XRP/RP. PAL20RS8 is not a match for CUPL4 'p20rsp8' (64 Pterms/2696 fuses), while the separate 'p20rs8lcc' target has 80/3338 and is already coded. No RSP mapping or codes assigned; p20rsp6/8 and their LCC variants remain unresolved. See 'CUPL4_order_code_research.md'.


CUPL4 'f529' follow-up: Xilinx ABEL 1996 and ABEL-6 6.2 list the device type, but no manufacturer identity, physical orderable part, ordering table or matching fuse map was found. No order code assigned; 'f529' remains unresolved. See 'CUPL4_order_code_research.md'.


CUPL4 'p64r32' follow-up: MMI documents PAL64R32 in 84-pin LCC and 88-pin PGA; CUPL4's 84-pin target matches the LCC. 'PAL64R32CL' is suggested by the generic order-code key but is not printed as a complete device-specific order code. The exact 'PAL64R32CP' belongs to 88-pin PGA and must not be assigned to this target. No code added; 'p64r32' remains unresolved. See 'CUPL4_order_code_research.md'.


CUPL4 'ra5p16' and 'ra6p16' are listed in ABEL-6 6.2's Standard PLD Device Kit, but no manufacturer identity, physical orderable part, package ordering table or matching fuse map was located. No codes assigned; both remain unresolved. See 'CUPL4_order_code_research.md'.


A 1993 *Broadcast Engineering* example confirms F273 as a compiler device type with programmer-ready JEDEC output, but does not identify a manufacturer or orderable part and does not resolve its fuse-count discrepancy. The target remains unresolved; see 'CUPL4_order_code_research.md'.


The PAL1016RD4 family is listed by a programmer vendor in DIP and PLCC (24/28-pin) forms, but the exact suffix-bearing codes located are 24-terminal flatpacks. No manufacturer PLCC order code was established for 'p1016rd4lcc'; it remains unresolved. See 'CUPL4_order_code_research.md'.


Military PAL20RS MJS/883B order strings were found, but the PAL20RS4 example is CDIP24, not the 28-lead LCC required by CUPL4's M-suffixed rows. No MNL order code was verified; those rows remain unresolved. See 'CUPL4_order_code_research.md'.


The PAL16RSP4 mnemonic remains unresolved: available MMI/CUPL references identify PAL16RP4 or PAL16RP4A, not an equivalent RSP4 device, and no matching manufacturer fuse map/order table was found. No suffix or device identity is inferred. See 'CUPL4_order_code_research.md'.


The 28-pin 'p20rsp4lcc' target remains unresolved. No manufacturer order code or 28-lead package evidence for PAL20RSP4 was found; do not infer a suffix from other PAL20RS devices or from the 24-pin row. See 'CUPL4_order_code_research.md'.


A promising but unconfirmed ECL candidate for 'p1020p8'/'p1020p8lcc' is MMI/AMD PAL10H20P8 (20 logic inputs, 8 outputs, 32 shared product terms). No exact CUPL cross-reference, matching 1352-fuse map, or verified package-specific order codes have been established. National PAL20P8 is a different TTL device. Both rows remain unresolved; see 'CUPL4_order_code_research.md'.


MMI/AMD primary sources now confirm PAL10H20P8 as a 20-input, 8-output combinatorial ECL PAL with 32 shared/steered product terms, and PALASM 2 supports the exact device type. The exact AMD-attributed code PAL10H20P8NSSTD is a 28-pin skinny DIP, not LCC. The CUPL4 1352-fuse map and 28-pin LCC ordering variant are still unverified, so neither 'p1020p8' row is coded. See 'CUPL4_order_code_research.md'.


The PAL10H20P8 package screen found an AMD-attributed exact code 'PAL10H20P8NSSTD' for a 28-pin plastic skinny DIP, not LCC. MMI source indexing also references 24-pin and 28-pin package drawings, but no complete order matrix, CUPL4 cross-reference, or 1352-fuse map has been verified. Both 'p1020p8' rows remain unresolved; no order code has been added. See 'CUPL4_order_code_research.md'.


The 84-pin LCC package for PAL64R32 is now corroborated by MMI databooks, PALASM 2's 84-pin pinout, and Data I/O programmer support. The indexed 'PAL64R32CP' is 88-pin PGA; the plausible 'PAL64R32CL' has not been verified in a manufacturer valid-combination table. No order code was added; p64r32 remains unresolved. See CUPL4_order_code_research.md.


ABEL-6 Version 6.2 lists RA5P16 and RA6P16 as supported device types, but no manufacturer/silicon identity, package evidence, matching fuse map, or order-code table has been found. Both CUPL4 targets remain unresolved; no order codes were added. See CUPL4_order_code_research.md.



- **`p22rx8lcc` remains unresolved:** AMD/MMI's 1988 handbook places PAL22RX8 in its 24-pin registered PAL group and does not establish a 28-lead PLCC order code or matching fuse map for the 28-pin CUPL4 target. Do not transfer a 24-pin PAL22RX8A code. See `CUPL4_order_code_research.md`.


### F30K12 re-screen (2026-11-29)

The exact `F30K12` identifier is corroborated in ABEL-6 6.2's January 1996 Standard PLD Device Kit and in an ABEL supported-device appendix, but no manufacturer identity, physical package, device-specific datasheet, order-code table or matching JEDEC fuse map was found. The 28-pin / 72-Pterm / 7424-fuse CUPL4 metadata does not justify an architecture or vendor assignment. No CSV change; `f30k12` remains unresolved. See `CUPL4_order_code_research.md`.


The PAL1016RD4 family has stronger package evidence: STAG's Quasar Plus programmer list explicitly supports PAL1016RD4/PAL10016RD4 in 24-pin DIP and 28-pin PLCC forms. However, the programmer list is not a manufacturer ordering table. The exact suffix-bearing RD4 codes located so far are 24-terminal flatpacks, not PLCCs; no 28-lead PLCC order code was verified. \`p1016rd4lcc\` remains unresolved and no code was added. See \`CUPL4_order_code_research.md\`.


CUPL4 EP1200 (40 pins / 236 Pterms / 15146 fuses) is corroborated by Altera patent 4,609,986, which describes a 40-pin EP1200 with 236 product terms. The 1988 Altera databook does not list EP1200 in its device index/selector, and the reseller-listed EP1200-ES has not been verified by an Altera ordering table. No code added; EP1200 remains unresolved. See CUPL4_order_code_research.md.


The M-suffixed PAL20RS LCC rows received a military-ordering cross-check. The MMI sources define the generic military-temperature and NL-package suffixes, but no manufacturer valid-combination record for the combined military LCC variants was found. The indexed `PAL20RS10MJS/883B` is a ceramic skinny-DIP, not the 28-pin LCC target. Do not construct `PAL20RSxMNL`; `p20rs10mlcc`, `p20rs8mlcc` and `p20rs4mlcc` remain unresolved. No CSV changes. See `CUPL4_order_code_research.md`.


PAL64R32 has confirmed manufacturer documentation for its 84-pin LCC and separate 88-pin PGA variants. PALASM 2 and Data I/O documentation confirm historical programming support for the 84-pin LCC. The already-recorded `PAL64R32CP` is the 88-pin ceramic PGA code and must remain only on `p64r32pga`; no manufacturer ordering evidence for the 84-pin LCC string was found. Do not construct `PAL64R32CL` from the generic package selector. `p64r32` remains unresolved; no CSV change. See `CUPL4_order_code_research.md`.


The unresolved CUPL4 `p16sp8` target received a historical identity screen. A 2005 UNAM thesis mentions a generic 16SP8 product-term-steering architecture, but no manufacturer, package pinout, fuse map or order code is established, and the historical data do not match the CUPL4 row closely enough to assign a device. No CSV change; `p16sp8` remains unresolved. Do not construct a PAL16SP8 order string. See `CUPL4_order_code_research.md`.


CUPL4 `ra5p16` / `ra6p16` architecture clarification: Logical Devices' CUPL Programmer's Reference Guide explicitly defines the `RA` prefix as bipolar PROM and the suffix as address-input count plus data-output width. The CUPL4 rows therefore represent 32 × 16 and 64 × 16 bipolar PROM arrays; their 32/64 Pterms and 512/1024 fuses agree with those capacities. Both rows are now classified as `bipolar-prom`, but no manufacturer-specific device, package pinout or order code has been established. They remain unresolved for ordering purposes. See `CUPL4_order_code_research.md`.


Architecture classification update: based on the explicit prefix table in the CUPL Programmer's Reference Guide, the 10 `EP` targets are classified as `epld` and the 33 `G` targets as `gal`. The two `RA` PROM targets remain `bipolar-prom`. Prefixes `F` and `P` are deliberately left unclassified because the same reference assigns each of them multiple family meanings. This changes architecture metadata only; it does not establish new order codes. See `CUPL4_order_code_research.md`.


PAL10H20P8 follow-up: AMD/MMI's 1988 handbook identifies PAL10H20P8 as a 10KH ECL combinatorial, programmable-polarity PAL with 20 inputs, 8 outputs and product-term steering; the programmer-reference section places it in the 24-pin family. The only exact AMD-attributed order string found, `PAL10H20P8NSSTD`, is described as a 28-pin plastic skinny DIP, not a 24-pin package or an LCC. No manufacturer QF=1352 map or exact 28-pin LCC ordering row was found. Consequently neither `p1020p8` nor `p1020p8lcc` receives an order code; both remain unresolved and the CSV is unchanged. See `CUPL4_order_code_research.md`.


### PAL22RX8 28-pin LCC target screen (2026-11-29)

AMD/MMI's 1988 handbook and PALASM 2 documentation support the base PAL22RX8 as a 24-pin registered-XOR PAL (Data I/O family pin code 2278). They do not establish a 28-lead LCC package, a manufacturer QF=3616 fuse map, or an exact LCC order code for CUPL4 `p22rx8lcc` (28 pins / 82 Pterms / 3616 fuses). No CSV change; the LCC target remains unresolved. Do not copy a 24-pin part number or invent an LCC suffix. See `CUPL4_order_code_research.md`.


### ABEL cross-tool check of unresolved targets

Data I/O ABEL-6 Version 6.2's January 1996 support list independently includes the exact base mnemonics `F273`, `F30K12`, `F529`, `P20RS4`, `P20RS8`, `RA5P16`, and `RA6P16`. It also contains family-level near matches `P20RS10` and `P22RX8A`; neither establishes the CUPL4 M-suffix LCC variants or `p22rx8lcc`. `P508` is not equated with `pc508`. This is tool-support corroboration only, not physical-device or order-code evidence. At the time of this screen, the unresolved count was 30; the later documented `p7c331` revision correction brought the current count to 29. See `CUPL4_order_code_research.md`.


### XL78C800 architecture classification

CUPL4 release notes explicitly map Exel XL78C800 to `xl78c800`; Data I/O's 1991 device wall chart identifies EXEL 78C800 as an ERASIC and lists the 24-pin DIP package. The CUPL4 target is therefore classified as `erasic`. The wall chart does not supply a manufacturer ordering code, so `xl78c800` remains unresolved for order-code purposes. See `XL78C800_followup_research.md`.


### p7c331 revision-04 correction resolves one-fuse discrepancy

CUPL4's original 4.0a release notes explicitly say `p7c331 rev 04` “Corrected total number of fuses.” CUPL3.2 lists rev03, 28 pins / 216 Pterms / 11935 fuses; CUPL4 lists rev04, 28 / 216 / 11934. This establishes the one-fuse difference as a compiler-library correction. The 26 already audited CUPL32 CY7C331 order codes have therefore been copied verbatim to CUPL4, and the target architecture is classified `epld`. CUPL4's own 11934/rev04 metadata is preserved. No new code was extrapolated. The unrelated `f273` fuse discrepancy remains unresolved. Catalogue status: **311 coded / 29 unresolved**. See the detailed research and handoff notes.


### CUPL4 binary device-library cross-check (2026-11-29)

The embedded mnemonic records in CUPL4's `PLD20.DL`, `PLD24.DL`, `PLD28.DL`, `PLD28SMT.DL`, `PLD40.DL`, `PLD44SMT.DL` and `PROMS.DL` were checked against the unresolved CSV. All **29 of 29** unresolved target mnemonics occur in at least one of these first-party binary device libraries. This corroborates compiler-library presence only; the binary records do not expose manufacturer order codes or a readable JEDEC fuse map. A subsequent record-level audit found exact one-to-one mnemonic coverage between all seven binary libraries (342 unique records) and all 342 `0DEV.LST` records, including the two excluded generic entries `virtual` and `pld9000`. The 340 physical targets therefore have complete binary-library inventory coverage. No CSV change; 311 coded / 29 unresolved remains unchanged. Details and per-library mnemonic list: `PROJECT_HANDOFF.md` and `CUPL4_order_code_research.md`.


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
