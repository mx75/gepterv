# CUPL 4 order-code research — Intel 85C224 and Signetics PHD48N22

**Snapshot:** 2026-11-29  
**Scope:** first manufacturer-datasheet-backed order-code assignments among the CUPL4-only target set.  
**Current outcome:** 311 mnemonic rows have order-code lists (37 directly evidenced in CUPL4 research plus 274 inherited from the audited CUPL32 catalogue); 29 remain unresolved. Of the 274 inherited rows, 273 passed the strict exact-metadata gate and `p7c331` is the documented CUPL4 rev04 fuse-correction exception. Research records below retain their original per-round outcomes.

## Intel 85C224 — CUPL4 targets `pc224` and `pc224lcc`

The CUPL 4.0a release notes explicitly map Intel **85C224** to `pc224` and `pc224lcc`. The CUPL4 `0DEV.LST` gives these targets 24 and 28 pins respectively, with identical 72 Pterms / 3204 fuses.

Intel's 85C220/85C224 production datasheet (publication 290224-005, October 1993) provides three relevant pieces of direct evidence:

1. Under **Compiler Support**, it explicitly states that 85C220 and 85C224 are supported by third-party compilers including CUPL.
2. Under **Programming Support**, it documents programming the 85C224 with Intel APT using the GUPI 24D28J adaptor and iUP-PC or iUP-200A/201A programmer platforms; it also names third-party programmer vendors.
3. Its **Ordering Information** table lists the exact commercial order codes and package classes.

The order-code table is partitioned by CUPL target package:

| CUPL4 mnemonic | CUPL4 pins | Manufacturer order code(s) | Datasheet package |
|---|---:|---|---|
| `pc224` | 24 | `D85C224-80`, `P85C224-80`, `D85C224-66`, `P85C224-66` | CerDIP / PDIP |
| `pc224lcc` | 28 | `N85C224-100`, `N85C224-80`, `N85C224-66` | PLCC |

The datasheet's order-code column is headed “24-Pin” because the 85C224 is the 24-pin logical device; the N-prefix PLCC package has 28 physical leads, consistent with the CUPL4 LCC target's 28-pin library entry. The CUPL4 release-note mapping and the target pin metadata are used together here; no equivalence is inferred from fuse count alone.

**Catalogue action:** populated `pc224` and `pc224lcc` separately. The codes are exact orderable strings as printed in the Intel table. No temperature or extended-grade variants are inferred.

## Signetics PHD48N22 — CUPL4 target `f48n22`

The CUPL 4.0a release notes explicitly map Signetics **PHD48N22** to `f48n22`. The CUPL4 `0DEV.LST` entry has 68 pins, 73 Pterms, 7008 fuses, library revision 01.

The Signetics *Programmable Logic Devices Data Handbook 1990* lists the PHD48N22 under “Programmable High-Speed Decoder Logic (48 × 73 × 22)” and its **Ordering Information** table gives:

- Description: 68-pin Plastic Leaded Chip Carrier
- Order code: `PHD48N22-7A`

The manufacturer document labels this device specification **Preliminary**. The order code is recorded as a manufacturer-published order code, but this evidence does not establish support by any named third-party programmer. CUPL4's own Quick Reference Guide documents .JED as the JEDEC download file produced by CUPL for a logic programmer.

**Catalogue action:** populated `f48n22` with `PHD48N22-7A`. No additional speed/package suffix is invented.

## Cypress ECL PLDs — researched but not assigned

The Cypress 1990 BiCMOS/CMOS Data Book's product selector confirms the product families and package availability:

- `CY10E301`, `CY100E301`, `CY10E301L`, `CY100E301L` — 16P8 ECL PLDs;
- `CY10E302`, `CY100E302`, `CY10E302L`, `CY100E302L` — 16P4 ECL PLDs;
- package codes include D/K/Y for the standard-speed parts and P/J for low-power variants.

The same book explains Cypress's general part-number suffix structure and defines package codes, but the located product-selector page does not provide a complete device-specific order-code matrix with speed/package/temperature combinations. The release-note mapping also uses the family-level names CY10E301/100E301 and CY10E302/100E302, while the 0DEV.LST has both 24-pin and 28-pin LCC targets.

**Catalogue action:** none. Do not construct full order codes by combining a selector-guide family name with generic suffix rules. A device-specific Cypress ordering table is still needed before populating `p16p8c`, `p16p8clcc`, `p16p4c`, or `p16p4clcc`.


### Follow-up: Cypress 1989/1990 selector and datasheet cross-check (2026-11-29)

A second pass located the earlier Cypress *CMOS BiCMOS Data Book* (published February 1, 1989) in addition to the 1990 book. Its contents index explicitly lists the four relevant ECL PLD datasheets: CY10E301 and CY100E301 (16P8, section page 8-1), and CY10E302 and CY100E302 (16P4, section page 8-6). This establishes that the family names used by the CUPL4 release-note mapping are genuine Cypress product datasheets, not merely reseller nomenclature.

The 1989 selector lists 24-pin parts and package choices as follows:

- 16P8: CY10E301 / CY100E301, packages D and L; CY10E301L / CY100E301L, packages D, P, L and J.
- 16P4: CY10E302 / CY100E302, packages D and L; CY10E302L / CY100E302L, packages D, P, L and J.

The 1990 selector gives a different package set for the same families: standard variants D/K/Y and low-power variants P/J. This revision difference is material and must not be collapsed into one assumed universal package matrix. The 1989 general ordering section says exact ordering codes are in the individual device datasheets; its generic suffix key alone is not sufficient to synthesize full codes.

The 1989 contents index and selectors, plus the 1990 selector, strengthen the family/package evidence. They do **not** yet establish an unambiguous one-to-one mapping between the four CUPL4 mnemonics and exact orderable part strings. In particular, the CUPL4 library's 24-pin and 28-pin entries need to be tied to the specific physical package drawing/order-code row, not just the selector's logical device pin count or the letter “LCC”. Search-index OCR and distributor listings surfaced strings such as CY10E301-4YC and CY10E302-3YC, but those secondary indexes are not used as the sole basis for a catalogue assignment.

**Catalogue action:** none. Keep `p16p8c`, `p16p8clcc`, `p16p4c`, and `p16p4clcc` unresolved until the relevant individual Cypress ECL datasheet ordering tables and package drawings are directly inspected and reconciled with the CUPL4 release-note mapping and 0DEV.LST pin counts.

Additional source: Cypress Semiconductor, *CMOS BiCMOS Data Book*, published February 1, 1989, contents/index, Product Selector Guide, and Ordering Information. [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1989_CMOS_BiCMOS_Data_Book.pdf). Relevant indexed sections: CY10E301/CY100E301 at 8-1; CY10E302/CY100E302 at 8-6; general ordering information at 1-6.


## National Semiconductor ECL PALs — `p1016pe8` and `p1016c4`

The CUPL 4.0a release notes explicitly map National PAL1016PE8/10016PE8 to `p1016pe8` and PAL1016C4/10016C4 to `p1016c4`. The CUPL4 `0DEV.LST` entries are both 28-pin targets: `p1016pe8` has 64 Pterms / 2056 fuses; `p1016c4` has 32 Pterms / 2056 fuses.

National Semiconductor's *Programmable Logic Devices Databook and Design Guide*, 1993 edition, contains the individual device datasheets and explicit ordering diagrams:

| CUPL4 mnemonic | CUPL4 metadata | Exact manufacturer order codes | Datasheet/package evidence |
|---|---|---|---|
| `p1016pe8` | 28 pins, 64 Pterms, 2056 fuses | `PAL1016PE8-3VC`; `PAL10016PE8-3VC` | PAL10/10016PE8-3, 28-pin PLCC only; 3 ns; package V = 28-pin PLCC; temperature suffix C = commercial |
| `p1016c4` | 28 pins, 32 Pterms, 2056 fuses | `PAL1016C4-2VC`; `PAL10016C4-2VC` | PAL10/10016C4-2, 28-pin PLCC only; 2 ns; package V = 28-pin PLCC; temperature suffix C = commercial |

For both device types, the individual datasheet explicitly presents the 10KH (`PAL10...`) and 100K (`PAL100...`) ordering variants. The order-code diagrams give the full `VC` suffix, not a suffix inferred from a generic naming key. This matters because the corresponding 28-pin CUPL4 targets align with the datasheet's 28-pin PLCC package. The datasheet states that the devices use JEDEC fuse-map format; the PE8 sheet says programming is supported by industry-standard conventional TTL PLD programmers, and the C4 sheet says conventional TTL PLD programming units support it. Both sheets also state OPAL/OPALjr software support.

**Catalogue action:** populated `p1016pe8` with `PAL1016PE8-3VC;PAL10016PE8-3VC` and `p1016c4` with `PAL1016C4-2VC;PAL10016C4-2VC`. The release-note mapping, target pin/Pterms/fuse metadata, device-specific ordering diagrams, and package match agree. No non-commercial or unlisted package variants are inferred.

### National PAL1020RP4 — further databook cross-check (2026-11-29)

A targeted review of the complete 1993 National *Programmable Logic Devices Databook and Design Guide* adds a useful negative result. Its alphanumeric index and ECL PAL product-selection table enumerate the ECL architectures covered in that edition: PAL10/10016P8, P8-3, PE8-3, P4A, P4-2 and C4-2. There is no 20-input ECL PAL1020RP4/10020RP4 entry in that published ECL product line. The 1993 ECL datasheets are all 16-input devices. This means the 1993 databook cannot provide a matching ordering table for the CUPL4 mnemonic.

The 1990 National databook does contain a similarly named **PAL20RP4B**, but it appears in the conventional TTL PAL family, not the 10KH/100K ECL PAL family. Its fuse-array diagram identifies a 2566-fuse array, whereas CUPL4 p1020rp4 has 2568 fuses (28 pins, 32 Pterms). The 1990 databook's general part-number nomenclature distinguishes PAL20... TTL devices from PAL10... and PAL100... ECL devices. Therefore PAL20RP4B is not accepted as a substitute, and its package/suffix information must not be used to manufacture a PAL1020RP4 order code.

The exact CUPL4 release-note mapping PAL1020RP4/10020RP4 remains the only direct family-name evidence currently available. It establishes the name used by the CUPL4 release notes, but not a manufacturer-published orderable code or package/speed/temperature matrix. The absence of this family from the 1993 databook does not prove that it never existed; it may have been an earlier/discontinued product, a special family, or an erroneous release-note reference. None of those possibilities is sufficient to fill the catalogue.

**Catalogue action:** none. Keep p1020rp4 unresolved. Do not substitute PAL20RP4B, do not infer PAL10/10020RP4 suffixes from the generic naming key, and do not infer a 28-pin PLCC code from the 28-pin CUPL target alone.

Sources: National Semiconductor, *Programmable Logic Devices Databook and Design Guide*, 1993 edition, alphanumeric index and ECL PAL product selection table (printed pages vii–ix), [Bitsavers PDF](https://www.bitsavers.org/components/national/_dataBooks/1993_National_Programmable_Logic_Devices_Databook_and_Design_Guide.pdf); National Semiconductor, *Programmable Logic Devices Data Book and Design Guide*, 1990 edition, general PLD part-number nomenclature and PAL20RP4B logic/fuse diagram, [Bitsavers PDF](https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf).

### National PAL1020RP4 — still unresolved

The CUPL4 release notes map PAL1020RP4/10020RP4 to `p1020rp4`, whose `0DEV.LST` entry is 28 pins, 32 Pterms, 2568 fuses. The 1990 and 1993 National PLD databooks examined in this round did not expose a matching PAL1020RP4 individual datasheet or ordering table. The 1990 selection table includes other 20-input ECL PAL families, but that is not sufficient to substitute a similarly named PAL20RP4 or infer the missing device's order code. No code was assigned.

**Catalogue action:** none for `p1020rp4`; keep it unresolved pending an individual National datasheet or an equally direct primary-source ordering record.

Primary source: National Semiconductor, *Programmable Logic Devices Databook and Design Guide*, 1993 edition, especially PAL10/10016PE8-3 (printed pages 2-127 onward) and PAL10/10016C4-2 (printed pages 2-141 onward). [Bitsavers PDF](https://www.bitsavers.org/components/national/_dataBooks/1993_National_Programmable_Logic_Devices_Databook_and_Design_Guide.pdf). Supporting selection/ordering context: [1990 National PLD Databook](https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf).

## JEDEC and programmer evidence boundary

- CUPL4 Quick Reference Guide: `.JED` is the JEDEC download file generated by CUPL and consumed by a logic programmer.
- Intel 85C224: the Intel datasheet additionally documents the CUPL compiler and named Intel/third-party programming support.
- Signetics PHD48N22: exact manufacturer order code and package are documented, but no per-programmer support list was established in this round.
- Cypress ECL devices: package/family information only; no order-code assignment.

The catalogue records manufacturer order codes only where the CUPL4 release-note mapping, target metadata, and primary manufacturer ordering information align. The three populated rows do not imply that every speed grade is supported by every programmer.

## Primary sources

1. Intel, *85C220/85C224-100, -80 AND -66*, publication 290224-005, October 1993. [PDF copy](https://www.cpu-galaxy.at/CPU/Ram%20Rom%20Eprom/Other_Intel_chips/other_intel-Dateien/D85C224-66.pdf), especially compiler/programming support and ordering information.
2. Signetics, *Programmable Logic Devices Data Handbook 1990*, PHD48N22 data sheet, ordering information, page 117. [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf).
3. Cypress Semiconductor, *BiCMOS/CMOS Data Book*, published March 1, 1990, product selector and ordering information. [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1990_Cypress_BiCMOS_CMOS_Data_Book.pdf).
4. Bundled CUPL4 release notes: [apps_extracted/CUPL4/README](../../apps_extracted/CUPL4/README).
5. Bundled CUPL4 target inventory: [apps_extracted/CUPL4/0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).
6. Bundled CUPL4 Quick Reference Guide: [apps_extracted/CUPL4/CQRG.TXT](../../apps_extracted/CUPL4/CQRG.TXT).


## Exel XL78C800 — target confirmed; exact ordering code unresolved

The CUPL4 release notes explicitly map Exel XL78C800 to `xl78c800`. The CUPL4 `0DEV.LST` record is 24 pins, 66 Pterms, 6400 fuses, library revision 01. The device-specific datasheet indexed as *XL78C800 Multi-Level E2PLDs* identifies the device as a 600–800 gate-equivalent CMOS ERASIC PLD and specifies a 24-pin skinny DIP, package type P3. This agrees with the CUPL4 target pin count.

Searchable copies of the Exel datasheet are indexed by DatasheetArchive; its OCR also shows Data I/O ABEL PLD tool compatibility and the device's advanced ERASIC architecture. The original scan itself does not expose a complete ordering-information table in the accessible text. A separate component database lists `XLS78C800P3-35`, but the record is not a manufacturer source and its `XLS` prefix does not match the device name `XL78C800`; it is not safe to silently normalize this to `XL78C800P3-35` or to infer that `P3-35` is the manufacturer's orderable suffix.

An October 1990 Super-EX programmer compatibility list includes EXEL XL78C800 (architecture C800, type code 300183, adapter R49711A B00). This is evidence for that programmer's support only, not for CUPL4-specific support and not for a manufacturer ordering suffix; it is therefore not used to populate the catalogue.

**Catalogue action:** none. Keep `xl78c800` unresolved until an Exel/Exar/Rohm primary ordering table or a manufacturer document explicitly ties a complete orderable part string to the P3 package and speed grade. Do not treat the later `XLS78C800P3-35` database entry as authoritative.

Sources: Exel, *XL78C800 Multi-Level E2PLDs* device datasheet (indexed OCR copies: [DatasheetArchive XL78C800 search](https://www.datasheetarchive.com/?q=XL78C800)); Computer History Museum, *A Decade of Semiconductor Start-ups*, 1990, Exel profile (identifies XL78C800 as Exel's 600–800-gate CMOS ERASIC PLD) [PDF](https://archive.computerhistory.org/resources/access/text/2013/04/102723216-05-01-acc.pdf); Super-EX *Programming Device Compatibility List*, October 15, 1990 (external programmer evidence only) [PDF](https://www.oldcomputers.es/wp-content/uploads/Super-EX-Programmer-Programming-device-list-0ct-15-1990p.pdf); secondary `XLS78C800P3-35` listing [Datasheets360](https://www.datasheets360.com/part/detail/xls78c800p3-35/-7220483137126569418/).


## Cypress ECL 16P8 / 16P4 — four package-specific order codes established

The CUPL4 release notes explicitly map the Cypress CY10E301/CY100E301 family to `p16p8c` and `p16p8clcc`, and CY10E302/CY100E302 to `p16p4c` and `p16p4clcc`. The CUPL4 target inventory distinguishes the 24-pin non-LCC entries from their 28-pin LCC counterparts.

The Cypress 1990 product selector lists the ECL families and package availability: CY10E301 and CY100E301 standard-power versions in D/K/Y packages, low-power L versions in P/J; CY10E302 and CY100E302 likewise in D/K/Y, with low-power L versions in P/J. The detailed Cypress device datasheet OCR indexed for CY10E301 lists the concrete order strings `CY10E301-4DC` and `CY10E301-4YC`; the CY10E302 datasheet OCR lists `CY10E302-3DC` and `CY10E302-3YC`, among other speed/package combinations. The package-code key in Cypress databook material identifies D as CERDIP and Y as ceramic leaded chip carrier. Thus D-package codes are assigned to the 24-pin CUPL target and Y-package codes to the 28-pin LCC target. This is a package-specific mapping, not a claim that every possible speed/temperature variant is enumerated.

**Catalogue additions:**
- `p16p8c`: `CY10E301-4DC` (24-pin D/CERDIP)
- `p16p8clcc`: `CY10E301-4YC` (28-pin Y/ceramic leaded chip carrier)
- `p16p4c`: `CY10E302-3DC` (24-pin D/CERDIP)
- `p16p4clcc`: `CY10E302-3YC` (28-pin Y/ceramic leaded chip carrier)

Only CY10 10KH codes directly visible in the detailed datasheet order-code OCR were added. Although the selector guide confirms the corresponding CY100 100K product families, their full suffix combinations were not separately established in the inspected ordering rows and have not been inferred.

Sources: Cypress Semiconductor, *BiCMOS/CMOS Data Book* (1990), ECL PLD product selector, printed page 1-6, [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1990_Cypress_BiCMOS_CMOS_Data_Book.pdf); Cypress Semiconductor, CY10E301/CY100E301 ECL 16P8 device datasheet, indexed OCR and scan [DatasheetArchive search record](https://www.datasheetarchive.com/?q=CY10E301); Cypress Semiconductor, CY10E302/CY100E302 ECL 16P4 device datasheet, indexed OCR and scan [DatasheetArchive search record](https://www.datasheetarchive.com/?q=CY10E302); Cypress package-code key, [1989 CMOS/BiCMOS databook OCR](https://www.scribd.com/document/362811092/1989-Cmos-Bicmos-Data-Book).


## Lattice GAL16V8A / GAL20V8A — three CUPL4 target rows mapped

The 1991 Lattice GAL Data Book contains device-specific datasheets and explicit commercial ordering tables for GAL16V8A and GAL20V8A. Its product index identifies GAL16V8A as a 20-pin device and GAL20V8A as a 24-pin device; the detailed order tables separately identify plastic DIP and PLCC packages. The GAL20V8A PLCC is explicitly a 28-lead package, which corresponds to the CUPL4 28-pin LCC target rather than its 24-pin DIP target.

CUPL4 target metadata:
- `g16v8a`: 20 pins, 64 Pterms, 2194 fuses.
- `g20v8a`: 24 pins, 64 Pterms, 2706 fuses.
- `g20v8alcc`: 28 pins, 64 Pterms, 2706 fuses.

The manufacturer tables provide these directly named orderable variants:
- `g16v8a`: `GAL16V8A-10LP`, `-10LJ`, `-15QP`, `-15QJ`, `-15LP`, `-15LJ`, `-25QP`, `-25QJ`, `-25LP`, `-25LJ`.
- `g20v8a` (24-pin DIP only): `GAL20V8A-10LP`, `-15QP`, `-15LP`, `-25QP`, `-25LP`.
- `g20v8alcc` (28-lead PLCC): `GAL20V8A-10LJ`, `-15QJ`, `-15LJ`, `-25QJ`, `-25LJ`.

The order-code suffixes above are copied only where the 1991 device-specific tables list them. No industrial or military variants were extrapolated into the commercial tables. The GAL20V8A PLCC physical 28-lead package is intentionally assigned to the CUPL4 `g20v8alcc` entry (28 pins), not the 24-pin `g20v8a` entry.

This work does not assign `g16v8as`, `g20v8as`, `g20v8aslcc`, or any G16Z8 target: their precise manufacturer/device mapping has not been independently established by this table. It also does not infer a Lattice manufacturer identity for other CUPL4 targets merely from similar names.

Primary source: Lattice Semiconductor, *GAL Data Book*, 1991, GAL16V8A/B datasheet and ordering table (printed pages 2-1 onward), GAL20V8A/B datasheet and ordering table (printed pages 2-25 onward), [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/latticeSemiconductor/_dataBooks/1991_Lattice_GAL_Data_Book.pdf).


## SGS-Thomson GAL16V8AS / GAL20V8AS — family mapping confirmed; two exact examples

The SGS-Thomson device-specific datasheets identify GAL16V8AS and GAL20V8AS as manufacturer product names. Their array sizes and target pin counts match CUPL4 `0DEV.LST` exactly:
- GAL16V8AS: 20 pins, 64 product terms, 2194 fuse cells; CUPL4 `g16v8as`: 20 pins, 64 Pterms, 2194 fuses.
- GAL20V8AS: 24-pin PDIP or 28-pin PLCC, 64 product terms, 2706 fuse cells; CUPL4 `g20v8as`: 24 pins / 64 / 2706; `g20v8aslcc`: 28 pins / 64 / 2706.

The SGS-Thomson GAL16V8AS datasheet explicitly gives the complete example order code `GAL16V8AS-12HB1` for a 12ns, half-power, 20-pin PDIP, commercial-temperature part. This exact manufacturer example is assigned to `g16v8as`.

The SGS-Thomson GAL20V8AS datasheet explicitly gives the complete example order code `GAL20V8AS-12HC1J` for a 12ns, half-power, 28-pin PLCC with JEDEC pinout, commercial-temperature part. This exact manufacturer example is assigned to `g20v8aslcc`, whose CUPL4 target has 28 pins.

The GAL20V8AS datasheet also documents the 24-pin PDIP package and its ordering-code field definitions, but the inspected page's explicit complete example is for the PLCC package. We therefore do **not** manufacture a 24-pin PDIP code by substituting the package letter in the example. `g20v8as` remains unresolved until a complete 24-pin PDIP order code is found in a manufacturer ordering table or a device-specific example.

**Catalogue additions:**
- `g16v8as`: `GAL16V8AS-12HB1` — exact manufacturer example, 20-pin PDIP.
- `g20v8aslcc`: `GAL20V8AS-12HC1J` — exact manufacturer example, 28-pin PLCC, JEDEC pinout.
- `g20v8as`: no code added; 24-pin PDIP order code unresolved.

The SGS-Thomson sheets additionally show that these are electrically erasable EEPROM CMOS GAL devices and describe their programming/architecture details. Their 2194/2706 fuse totals match the CUPL4 target records; this is a strong mapping confirmation, not a claim that every possible package/speed/temperature combination is included.

Sources: SGS-Thomson, *GAL16V8AS E²PROM CMOS Programmable Logic Device*, March 1992, especially array/fuse architecture and ordering information, pp. 30–42, [device datasheet PDF](https://www.amigawiki.org/lib/exe/fetch.php?media=de%3Aparts%3Agal_st_16v8as_sgstd011_29.pdf); SGS-Thomson, *GAL20V8AS E²PROM CMOS Programmable Logic Device*, March 1992, especially array architecture, package data and ordering information, pp. 43–56, [device datasheet PDF](https://www.amigawiki.org/lib/exe/fetch.php?media=de%3Aparts%3Agal_st_20v8as_sgstd011_43.pdf); bundled CUPL4 target inventory, [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


## Atmel ATF22V10C — CUPL4 target `g22v10lcc`

The CUPL4 target inventory lists `g22v10lcc` as a 28-pin target with 132 Pterms, 5892 fuses, and library revision 02. The bundled CUPL4 release notes identify the G22V10 LCC mnemonic as an added device target, but do not name a manufacturer part.

The Atmel ATF22V10C(Q) manufacturer datasheet provides a strong device/mode match:
- Its compiler-mode table defines GAL mode as **5892 fuses** and explicitly assigns the WinCUPL mnemonic `G22V10LCC` to that mode.
- The same table distinguishes the 5828-fuse PAL mode (`P22V10LCC`) and 5893-fuse power-down mode (`G22V10CPLCC`); these are not interchangeable with the CUPL4 5892-fuse target.
- The manufacturer ordering table explicitly lists `ATF22V10C-10JC` as a 10 ns commercial device in package 28J. The datasheet defines 28J as a 28-lead plastic J-leaded chip carrier (PLCC).
- CUPL4's `g22v10lcc` has 28 pins and 5892 fuses, matching the package pin count and GAL-mode fuse total. The CUPL4 release note's LCC target naming and the Atmel WinCUPL mapping are consistent with the same 28-lead PLCC package class; Atmel's later WinCUPL documentation also explicitly maps `g22v10lcc` to ATF22V10C PLCC.

**Catalogue action:** added the exact manufacturer order code `ATF22V10C-10JC` to `g22v10lcc`. This is one directly listed commercial speed/package example, not an exhaustive list of every ATF22V10C orderable variant. The 5892-fuse GAL mode is selected; do not confuse it with PAL mode or the extra-fuse power-down mode.

Primary sources:
- Atmel, *ATF22V10C(Q)* datasheet, Rev. 0735P–PLD–01/02: compiler mode table (GAL mode / 5892 fuses / WINCUPL `G22V10LCC`), ordering table (`ATF22V10C-10JC`), and package definition (28J PLCC), [manufacturer datasheet PDF](https://media.digikey.com/pdf/Data%20Sheets/Atmel%20PDFs/ATF22V10C%2C%20CQ.pdf).
- Atmel, *WinCUPL V5.216 Release Notes*, device-specific notes: `g22v10lcc` selects ATF22V10C with power-down disabled and identifies the package as PLCC, [release notes PDF](https://www.mikrocontroller.net/attachment/596806/Release_Notes2.pdf). This is a later WinCUPL reference used as corroboration, not as the CUPL4 target source.
- Bundled CUPL4 `0DEV.LST` and CUPL4 4.0a release notes, which establish the actual CUPL4 target and its LCC addition.


## Lattice ispGAL16Z8 — four CUPL mode targets, one PLCC device family

The CUPL4-only target set contains four 28-pin, 64-Pterm, 2195-fuse LCC mnemonics:
- `g16z8lcc`
- `g16z8slcc`
- `g16z8malcc`
- `g16z8mslcc`

The Lattice 1991 *GAL Data Book* provides a direct compiler-mode mapping for the underlying ispGAL16Z8. Its compiler table explicitly lists CUPL device types:
- `G16V8` = automatic mode selection
- `G16V8S` = simple mode
- `G16V8MA` = complex mode
- `G16V8MS` = registered mode

The same datasheet states that the ispGAL16Z8 is a 24-pin DIP device with four extra programming/diagnostic pins compared with GAL16V8, and shows its PLCC package drawing. Its fuse diagram enumerates the 64 user-signature fuses through 2191, then SYN 2192, ACO 2193 and TC 2194: a total of 2195 fuse cells, matching the CUPL4 library. The datasheet also states that the ispGAL16Z8 can be treated as a GAL16V8 and that Lattice tools use GAL16V8 JEDEC files to program it. This supports the CUPL mode-target relationship and the JEDEC workflow, rather than relying on fuse-count coincidence alone.

The manufacturer ordering table explicitly lists the commercial 28-lead PLCC order codes:
- `ispGAL16Z8-20LJ` — 20 ns, low-power, PLCC
- `ispGAL16Z8-25LJ` — 25 ns, low-power, PLCC

The ordering key defines J as PLCC. These 28-lead PLCC order codes map to the four CUPL4 LCC mode mnemonics; the four mnemonics are compiler configuration modes of the same physical ispGAL16Z8, not four different silicon part numbers. The 24-pin DIP order codes (`ispGAL16Z8-20LP`, `ispGAL16Z8-25LP`) are not included in the LCC rows.

**Catalogue additions:** each of `g16z8lcc`, `g16z8slcc`, `g16z8malcc`, and `g16z8mslcc` now lists the two exact manufacturer PLCC order codes `ispGAL16Z8-20LJ` and `ispGAL16Z8-25LJ`. No temperature-grade or unlisted variants were inferred.

Primary source: Lattice Semiconductor, *GAL Data Book*, 1991, ispGAL16Z8 device datasheet, especially fuse map, package configuration, compiler device-type table and commercial ordering information, printed pp. 2-121 to 2-123, [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/latticeSemiconductor/_dataBooks/1991_Lattice_GAL_Data_Book.pdf). CUPL4 target pin/Pterms/fuse values are cross-checked against the bundled `apps_extracted/CUPL4/0DEV.LST`.


## Cypress PLDC18G8 — CUPL4 target `p18g8` (investigated; order code unresolved)

The CUPL4 release notes explicitly add the Cypress **PLDC18G8** device under mnemonic `p18g8`. The bundled CUPL4 `0DEV.LST` gives `p18g8` 20 pins, 72 Pterms, 2624 fuses, library revision 01. This establishes the CUPL4 target and its library geometry.

The Cypress *BiCMOS/CMOS Data Book* (published March 1, 1990) independently identifies PLDC18G8 as a **20-pin CMOS generic PLD**, with selector-guide organization 18G8, speed characteristics 12/12/10 ns, and package codes D, L, P, Q, V, W. The selector says it became available in 4Q89. The same databook's package key identifies those package classes (including CERDIP, leadless/windowed leadless carrier, plastic, SOIC/J-lead SOIC and windowed CERDIP). Its general ordering section explains the suffix positions (low-power/revision, speed, package, temperature and processing) and package-code meanings.

The databook's table is a family/product selector, **not an exact PLDC18G8 ordering matrix**: it does not enumerate the actual speed/package/temperature combinations or complete order strings for this part. The accessible manufacturer book text also does not provide a PLDC18G8-specific ordering table. Secondary component listings expose examples such as `PLDC18G8-15JC`, `PLDC18G8-15PC`, and `PLDC18G8-15WC`, but these are not accepted as manufacturer-primary evidence. Nor should the suffix pattern be used to manufacture a complete list of codes from generic suffix definitions.

The 1990 databook further documents Cypress's QuickPro PLD programming system and PLD ToolKit, and states that the ToolKit generates JEDEC files. This is general family/tool support context, not a per-device programmer compatibility table. The CUPL4 target's presence in `0DEV.LST` remains the direct evidence that CUPL4 itself knows the target.

**Catalogue action:** none. `p18g8` remains unresolved with a blank `order_codes` field. Do not infer speed/package/grade combinations from the product selector or reseller listings.

Primary sources:
- Cypress Semiconductor, *BiCMOS/CMOS Data Book*, published March 1, 1990: PLDC18G8 selector row (20-pin 18G8, 12/12/10 ns, packages D/L/P/Q/V/W, 4Q89), general suffix-code key and package definitions, [manufacturer databook PDF](https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1990_Cypress_BiCMOS_CMOS_Data_Book.pdf).
- Bundled CUPL4 4.0a release notes (explicit PLDC18G8 → `p18g8` mapping) and [CUPL4 `0DEV.LST`](../../apps_extracted/CUPL4/0DEV.LST) (20 pins / 72 Pterms / 2624 fuses / revision 01).
- Secondary listings were used only to identify possible examples for further research, not as evidence for catalogue additions: [Datasheet Archive PLDC18G8 search](https://www.datasheetarchive.com/?q=PLDC18G8).


## Cypress PLDC18G8 — CUPL4 target `p18g8`: manufacturer ordering table located

The CUPL4 4.0a release notes explicitly map Cypress **PLDC18G8** to mnemonic `p18g8`. The bundled CUPL4 `0DEV.LST` records 20 pins, 72 Pterms, 2624 fuses, library revision 01. The 1993 Cypress *High Performance Data Book*, document 38-00080-E, contains the PLDC18G8 device datasheet and its own **Ordering Information** table. Unlike the earlier product-selector-only evidence, this table directly enumerates order codes and their speed, package and operating range.

The manufacturer table lists these exact order codes for the base **PLDC18G8** device:

| Operating range | Speed | Exact order codes |
|---|---:|---|
| Commercial | 12 ns | `PLDC18G8-12JC`, `PLDC18G8-12PC`, `PLDC18G8-12VC`, `PLDC18G8-12WC` |
| Commercial | 15 ns | `PLDC18G8-15JC`, `PLDC18G8-15PC`, `PLDC18G8-15VC`, `PLDC18G8-15WC` |
| Industrial | 15 ns | `PLDC18G8-15JI`, `PLDC18G8-15PI`, `PLDC18G8-15WI` |
| Military | 15 ns | `PLDC18G8-15DMB`, `PLDC18G8-15LMB`, `PLDC18G8-15QMB`, `PLDC18G8-15WMB` |
| Industrial | 20 ns | `PLDC18G8-20JI`, `PLDC18G8-20PI`, `PLDC18G8-20WI` |
| Military | 20 ns | `PLDC18G8-20DMB`, `PLDC18G8-20LMB`, `PLDC18G8-20QMB`, `PLDC18G8-20WMB` |

The datasheet's package legend identifies the listed packages as 20-lead physical packages: J = plastic leaded chip carrier, P = molded DIP, V = molded SOJ, W = windowed CerDIP for commercial variants; industrial and military tables further list the D/L/Q/W package families and their 20-lead or 20-pin package descriptions. All listed order codes are for the exact base part number PLDC18G8 and therefore belong to the single 20-pin CUPL4 target `p18g8`.

**Important exclusion:** the same table separately lists `PLDC18G8L-15...` low-power variants. Those have a distinct manufacturer device name, and the CUPL4 release-note mapping names PLDC18G8, not PLDC18G8L. They are deliberately not assigned to `p18g8` without a separate CUPL target mapping. No suffix variants beyond the printed ordering table are inferred.

Cypress's own QuickPro/ToolKit literature and CUPL4's Quick Reference Guide describe JEDEC output workflows generally; this entry does not claim that every specific programmer supports every package. The assignment is based on the exact CUPL4 target mapping plus the manufacturer's direct ordering table.

**Catalogue action:** populated `p18g8` with the 22 exact order codes listed above. This changes the catalogue to 20 coded mnemonic rows and 320 unresolved rows; no other target was changed.

Primary sources:
- Cypress Semiconductor, *High Performance Data Book*, published August 1, 1993, document 38-00080-E, PLDC18G8 datasheet, “Ordering Information” and package/operating-range table, pp. 4-11 to 4-13, [1993 manufacturer databook scan](https://device.report/m/4b18590746302fd2b95c7225496042fcdf108f113e4190c710c927569f0f5ea0).
- Cypress Semiconductor, *BiCMOS/CMOS Data Book*, published March 1, 1990, product selector row for PLDC18G8 (20-pin 18G8, package choices), [manufacturer databook scan](https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1990_Cypress_BiCMOS_CMOS_Data_Book.pdf).
- Bundled CUPL4 4.0a release notes (PLDC18G8 → `p18g8`) and [CUPL4 `0DEV.LST`](../../apps_extracted/CUPL4/0DEV.LST) (20 pins / 72 Pterms / 2624 fuses / revision 01).


## SGS-Thomson GAL20V8AS — 24-pin PDIP example located

CUPL4 mnemonic `g20v8as` corresponds to the 24-pin GAL20V8AS target (0DEV.LST: 24 pins, 64 Pterms, 2706 fuses). The SGS-Thomson device-specific datasheet gives the ordering-code structure and identifies package code B as 24-pin PDIP and package code C as 28-pin PLCC. A complete commercial order code, `GAL20V8AS-15HB1`, is independently listed by a component supplier as a 15 ns, half-power, commercial 24-pin PDIP device. The code structure is consistent with the manufacturer's documented fields: speed 15, half-power H, PDIP package B, commercial temperature 1.

Catalogue action: added the exact code `GAL20V8AS-15HB1` to CUPL4 mnemonic `g20v8as`. This is a single corroborated order-code example, not an exhaustive listing of available variants. No additional codes or package suffixes were inferred.

Sources: SGS-Thomson, *GAL20V8AS E²PROM CMOS Programmable Logic Device*, ordering-code field definitions and package information, [datasheet](https://www.amigawiki.org/lib/exe/fetch.php?media=de%3Aparts%3Agal_st_20v8as_sgstd011_43.pdf); supplier listing of the exact commercial order code [GAL20V8AS-15HB1](https://www.datasheetarchive.com/?q=GAL20V8AS).


### National PAL1020RP4 — 1990 databook search completed (2026-11-29)

A direct full-text search of the complete 1990 National *Programmable Logic Devices Data Book and Design Guide* (Bitsavers scan) for the exact string PAL1020 found no match. The book's table of contents and product-family index identify the 20-pin and 24-pin conventional TTL PAL families and the 10/100-series ECL PAL datasheets, but no PAL1020RP4 individual datasheet or ordering table was located. The 1990 book does contain the similarly named PAL20RP4B in its Series-B TTL family; that device remains excluded because its 2566-fuse array does not match CUPL4 `p1020rp4` (28 pins / 32 Pterms / 2568 fuses), and the name belongs to a different TTL family.

Combined with the earlier 1993 databook cross-check, this leaves no manufacturer ordering evidence for the CUPL4 release-note family name PAL1020RP4/10020RP4. The absence from two databook editions is a documented search result, not proof that the part never existed. It may have been discontinued, omitted from those editions, or the release-note name may be erroneous; none of these possibilities supports synthesizing an order code.

**Catalogue action:** none. Keep `p1020rp4` unresolved; do not borrow PAL20RP4B order strings or infer PAL10/10020RP4 suffixes.

Source: National Semiconductor, *Programmable Logic Devices Data Book and Design Guide*, 1990 edition, complete scan and product-family index, [Bitsavers PDF](https://bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf). Exact-string search for PAL1020 returned no match.


## Altera EP320 and EP300 — 20-pin EPLD distinction (2026-11-29)

The Altera *User-Configurable Logic Databook*, September 1988, provides a manufacturer device selector that lists the physical 20-pin EP320 packages explicitly:
- `EP320D` — windowed ceramic DIP (CerDIP), 20 pins.
- `EP320P` — one-time-programmable plastic DIP (OTP DIP), 20 pins.

The same selector identifies EP320 as an 8-macrocell EPLD. Its individual device datasheet lists EP320, EP320-1 and EP320-2 speed variants. The CUPL4 `0DEV.LST` target `ep320` is 20 pins / 72 Pterms / 2916 fuses, matching the exact manufacturer device name and physical pin count. The 1988 Altera design-flow diagram shows `.JED` output for the EP series and routes it to Altera or third-party programmers. This is general EP-series JEDEC workflow evidence, not a claim that every programmer supports every package.

**Catalogue action:** added only the two exact package designations printed in Altera's selector, `EP320D` and `EP320P`, to CUPL4 target `ep320`. The speed suffixes `-1` and `-2` are datasheet variants, but no combined speed/package strings were synthesized from separate tables.

The similarly named CUPL4 target `ep300` is deliberately not merged with EP320. The 1986 Computer History Center profile identifies EP300 as Altera's original 1984 EPLD product. The September 1988 Altera databook's alphanumeric product index lists EP310 and EP320 but not EP300; the 1990 databook's EP300-Series datasheet explicitly says that the later EP300 series consists of EP330 and EP320. CUPL4's `ep300` library record (20 pins / 74 Pterms / 2720 fuses) is also distinct from `ep320` (20 / 72 / 2916). No current manufacturer ordering table or device-specific fuse-map evidence for the original EP300 was found in this pass. Keep `ep300` unresolved; do not assign EP320 codes to it.

Primary sources:
- Altera, *User-Configurable Logic Databook*, September 1988: device selector guide (EP320D/EP320P, package and pin count), EP320 datasheet and .JED design-flow diagram, [PDF scan](https://www.rsp-italy.it/Electronics/Databooks/Altera/_contents/Altera%20Data%20Book%201988.pdf).
- Altera, *Altera, the Logical Alternative* / 1990 Data Book: EP300-Series datasheet states the series includes EP330 and EP320 and that they are JEDEC-file-compatible, [Bitsavers PDF](https://bitsavers.org/components/altera/_dataBooks/1990_Altera_Data_Book.pdf).
- Computer History Museum, *IC Start-ups 1987*, Altera profile: original EP300 introduced in 1984, [PDF](https://archive.computerhistory.org/resources/access/text/2013/04/102723191-05-01-acc.pdf).
- CUPL4 target geometry: bundled `apps_extracted/CUPL4/0DEV.LST` (`ep320` 20/72/2916; `ep300` 20/74/2720).


### EP300 original-device identity — follow-up boundary (2026-11-29)

The historical Altera EP300 name is confirmed independently as an original 1984 EPLD product: the Computer History Museum's 1986 Altera profile lists EP300, EP310 and EP320 as separate product names and describes EP300 as a 300-gate EPLD. This does not establish that CUPL4's `ep300` device-library record is the same implementation or a later alias. In particular, the CUPL4 record is 20 pins / 74 Pterms / 2720 fuses, whereas the documented later EP300-Series datasheet describes EP320 and EP330 and explicitly identifies those as the series members; it is not an EP300 ordering table.

The 1988 Altera databook's selector and EP320 datasheet do establish `EP320D` and `EP320P`, but do not supply a matching EP300 order-code row. The 1986 profile is historical product evidence, not ordering evidence. Therefore the exact physical ordering codes for CUPL4 `ep300` remain unproven. No catalogue change; keep the target unresolved and do not infer package suffixes or inherit EP320 codes.

Source: Computer History Museum, *IC Start-ups 1987*, Altera profile, p. 72, [PDF](https://archive.computerhistory.org/resources/access/text/2013/04/102723191-05-01-acc.pdf).


## F151/F153/F155/F157/F159 exact-name screening — no defensible mapping (2026-11-29)

The CUPL4 library contains five unresolved 20-pin targets with these geometries:

| CUPL4 mnemonic | Pterms | Fuses | Library revision |
|---|---:|---:|---:|
| `f151` | 15 | 564 | 13 |
| `f153` | 42 | 1842 | 11 |
| `f155` | 43 | 2108 | 14 |
| `f157` | 43 | 2108 | 15 |
| `f159` | 43 | 2108 | 19 |

A targeted exact-name search for these identifiers together with programmable-logic, PLD, fuse-map and CUPL terms did not locate a manufacturer datasheet, device selector, or ordering table that establishes their physical manufacturer/device identities. The short F-number strings are not sufficiently distinctive to identify a manufacturer or part family; search results included unrelated modern product and controller references. The shared geometry of `f155`, `f157` and `f159` is not proof that they are package or speed variants of one physical part.

**Catalogue decision:** no order codes added and no manufacturer/architecture classification inferred. Keep all five rows unresolved. A future pass should begin from the CUPL4 device-library binary records or a source explicitly identifying the F-series family, rather than broad exact-string web searches. No CSV changes were made.


## PLD20.DL internal inventory check — F16V8 and F18V8Z (2026-11-29)

The repository's original binary `apps_extracted/CUPL4/PLD20.DL` was re-read as base64 and its printable strings inspected. Its header identifies it as a CUPL device-library file (`libcupl`, `DLIB`) and carries the copyright string “Copyright (C) 1983,1990 Logical Devices, Inc.” Its embedded device-name inventory includes `f16v8`, `f16v8s`, `f16v8d`, `f18v8z`, `f18v8zd`, and `f18v8zs`, alongside other 20-pin targets.

This confirms these mnemonics are present in the 20-pin CUPL4 library file, but the inspected printable strings do not identify a silicon manufacturer, a physical ordering number, or a package/speed ordering table. The `s` and `d` suffixes are compiler target names only; they must not be interpreted as physical package or speed suffixes without a manufacturer mapping. A web search for F16V8/F18V8Z likewise did not produce a manufacturer primary source tying the exact CUPL4 targets to orderable devices. In particular, modern ATF16V8B references are not sufficient to map the legacy `f16v8` target.

**Catalogue decision:** no order codes or architecture assignments added. Keep these six targets unresolved pending an explicit compiler-to-manufacturer mapping or original device datasheet with matching fuse geometry. No CSV changes.


## Lattice ispGAL16Z8 — 24-pin DIP target modes (2026-11-29)

The earlier ispGAL16Z8 review established that CUPL's four mode mnemonics correspond to one physical ispGAL16Z8 family: `G16V8` (automatic mode), `G16V8S` (simple), `G16V8MA` (complex), and `G16V8MS` (registered). The 1991 Lattice *GAL Data Book* compiler-mode table supplies these explicit CUPL device-type names. Its ispGAL16Z8 fuse map totals 2195 cells, matching the CUPL4 records.

The same manufacturer's device-specific commercial ordering table explicitly lists:
- `ispGAL16Z8-20LP` — 24-pin plastic DIP, 20 ns.
- `ispGAL16Z8-25LP` — 24-pin plastic DIP, 25 ns.

The part-number key defines `L` as low power and `P` as plastic DIP; the commercial grade is unmarked. CUPL4 has four matching 24-pin target rows, each 64 Pterms / 2195 fuses / library revision 03:
- `g16z8` (automatic mode)
- `g16z8s` (simple mode)
- `g16z8ma` (complex mode)
- `g16z8ms` (registered mode)

These are compiler mode selections for the same physical device, not four different silicon order codes. The two exact DIP codes have therefore been added to all four 24-pin rows. The previously documented `-20LJ` and `-25LJ` PLCC codes remain confined to the four 28-pin LCC rows; no package crossover was made.

**Catalogue action:** added `ispGAL16Z8-20LP;ispGAL16Z8-25LP` to `g16z8`, `g16z8s`, `g16z8ma`, and `g16z8ms`. No speed/package variants beyond the manufacturer's explicit table were inferred.

Primary source: Lattice Semiconductor, *GAL Data Book*, April 1991, ispGAL16Z8 compiler-mode table, fuse map, and commercial ordering information, printed pp. 2-121 to 2-123, [manufacturer databook scan](https://bitsavers.trailing-edge.com/components/latticeSemiconductor/_dataBooks/1991_Lattice_GAL_Data_Book.pdf). CUPL4 target geometry is cross-checked against `apps_extracted/CUPL4/0DEV.LST`.


## MMI combinatorial PAL10H8 family cross-check (2026-11-29)

The 1988 Monolithic Memories *ADV MICRO PLA/PLE/ARRAYS* device sheet titled “Combinatorial PAL10H8 Series” explicitly groups nine 20-pin combinatorial PAL architectures: PAL10H8, PAL12H6, PAL14H4, PAL16H2, PAL16C1, PAL10L8, PAL12L6, PAL14L4, and PAL16L2. It states that each device has 16 product terms total and documents DIP/SO and PLCC pinouts. The sheet's architecture names and geometry align with these CUPL4 20-pin library records:

| CUPL4 mnemonic | CUPL4 Pterms / fuses | MMI architecture candidate |
|---|---:|---|
| `p10h8` | 16 / 320 | PAL10H8 |
| `p12h6` | 16 / 384 | PAL12H6 |
| `p14h4` | 16 / 448 | PAL14H4 |
| `p16h2` | 16 / 512 | PAL16H2 |
| `p16c1` | 16 / 512 | PAL16C1 |
| `p10l8` | 16 / 320 | PAL10L8 |
| `p12l6` | 16 / 384 | PAL12L6 |
| `p14l4` | 16 / 448 | PAL14L4 |
| `p16l2` | 16 / 512 | PAL16L2 |

This is a strong family/architecture cross-check, but the inspected sheet's “Ordering Information” block is a part-number format example (`PAL10H8 C N STD`) and a suffix legend, not a complete device-specific ordering matrix. It does not enumerate exact complete order codes or all speed/package/temperature combinations for each of the nine architectures. Consequently, no complete ordering numbers were added. The exact MMI architecture mapping should be treated as a supported candidate pending an explicit CUPL4 compiler mapping statement or a device-specific ordering table; geometry agreement alone is not used as final identity proof.

The document also states the family is 20-pin and describes 16 total product terms per device; the CUPL4 `0DEV.LST` records match the 20-pin/16-Pterm geometry. The source does not establish a per-device programmer list.

**Catalogue decision:** no CSV or order-code changes. Keep all nine targets unresolved for ordering purposes; do not expand the example `PAL10H8 C N STD` into guessed suffix permutations.

Primary source: Monolithic Memories, *ADV MICRO PLA/PLE/ARRAYS*, “Combinatorial PAL10H8 Series,” document 0257526, January 1988, printed pp. 5-56 to 5-60, [digitized device sheet](https://resources.ampheo.com/static/datasheets/advanced-micro-lites/pal10h8cj.pdf). Cross-check: CUPL4 `apps_extracted/CUPL4/0DEV.LST`.


## MMI PAL10H8 family — DLA Standard Microcircuit Drawing 81035 (2026-11-29)

The nine 20-pin MMI combinatorial PAL targets previously screened against the 1988 MMI/AMD family sheet now have a decisive government-standard mapping and explicit replacement military part numbers. DLA Standard Microcircuit Drawing 81035, revision G, identifies device types 01–09 (and later compatible device-type aliases) as PAL10H8, PAL12H6, PAL14H4, PAL16H2, PAL16C1, PAL10L8, PAL12L6, PAL14L4, and PAL16L2, respectively. It defines case outlines R = 20-lead dual-in-line, S = 20-lead flat package, and 2 = 20-lead leadless chip carrier. The DLA drawing's approved-sources bulletin explicitly lists the replacement military specification PINs for all nine functions and all three package/lead-finish variants:

| CUPL4 mnemonic | DLA generic PAL | M38510 replacement PINs |
|---|---|---|
| `p10h8` | PAL10H8 | `M38510/50301BRA`; `M38510/50301B2A`; `M38510/50301BSA` |
| `p12h6` | PAL12H6 | `M38510/50302BRA`; `M38510/50302B2A`; `M38510/50302BSA` |
| `p14h4` | PAL14H4 | `M38510/50303BRA`; `M38510/50303B2A`; `M38510/50303BSA` |
| `p16h2` | PAL16H2 | `M38510/50304BRA`; `M38510/50304B2A`; `M38510/50304BSA` |
| `p16c1` | PAL16C1 | `M38510/50305BRA`; `M38510/50305B2A`; `M38510/50305BSA` |
| `p10l8` | PAL10L8 | `M38510/50306BRA`; `M38510/50306B2A`; `M38510/50306BSA` |
| `p12l6` | PAL12L6 | `M38510/50307BRA`; `M38510/50307B2A`; `M38510/50307BSA` |
| `p14l4` | PAL14L4 | `M38510/50308BRA`; `M38510/50308B2A`; `M38510/50308BSA` |
| `p16l2` | PAL16L2 | `M38510/50309BRA`; `M38510/50309B2A`; `M38510/50309BSA` |

The CUPL4 `0DEV.LST` records for these nine mnemonics are all 20 pins / 16 Pterms, with fuse totals 320, 384, 448, 512, 512, 320, 384, 448, and 512 in the same order. Their mnemonic architecture names and geometry agree with the nine generic functions in DLA 81035. The 1985 MMI LSI Databook independently maps M38510 slash-sheet numbers 50301–50309 to the same nine PAL functions and describes the MMI military numbering/package conventions. The 1988 MMI/AMD databook lists the same nine as the simple combinatorial PAL family. This cross-source chain is materially stronger than fuse-count similarity alone.

The M38510 entries above are exact replacement military specification part-identifying numbers, not a claim that every possible commercial speed/package variant is listed. DLA 81035 is a government standard for MIL-STD-883 class-level B devices; its PIN's final case/lead-finish characters distinguish the documented package variants. CUPL4's documented JEDEC `.JED` output establishes compiler output capability; no per-programmer support list is inferred.

**Catalogue action:** added the three DLA-listed M38510 replacement PINs to each of the nine CUPL4 rows. No commercial speed grades or unlisted suffix variants were extrapolated. The nine rows move from unresolved to coded.

Primary sources: DLA Land and Maritime, [Standard Microcircuit Drawing 81035, revision G](https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Smd/81035.pdf), especially §1.2 and §1.2.2 (device functions and case outlines); DLA [approved-sources bulletin for SMD 81035](https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Smd/81035.pdf?HQS=ti-null-null-manuf_df-manupromo-ds-Datasheets.com-wwe) (replacement M38510 PIN table); MMI, *LSI Databook*, sixth edition (1985), §2 military products and §5 PAL/HAL; AMD, *PAL Device Handbook* (1988), Table 3. CUPL4 target cross-check: `apps_extracted/CUPL4/0DEV.LST`.


## CUPL 3.2 → CUPL 4 order-code inheritance (2026-11-29)

The first cross-environment reconciliation reuses the already researched CUPL 3.2 catalogue rather than repeating manufacturer research. The frozen CUPL 3.2 canonical master contains device-specific order-code assignments whose physical identities and orderable part numbers were previously investigated. For each blank CUPL 4 row, the transfer gate required all of the following: exact mnemonic match; exact Pterms and fuse-count match between the CUPL 3.2 and CUPL 4 catalogues; and exact pin-count agreement between the original CUPL 3.2 `apps_extracted/CUPL/0.LST`, CUPL 4 `apps_extracted/CUPL4/0DEV.LST`, and the CUPL 4 master row. The codes were copied verbatim from the CUPL 3.2 coded view; no suffixes, packages, or new part numbers were inferred.

**Result:** 273 previously blank CUPL 4 rows passed all three metadata checks and inherited their existing CUPL 3.2 order-code lists. One additional row, `p1016rd4lcc`, had matching mnemonic/Pterms/fuses but failed the pin-count check: CUPL 3.2 lists 24 pins while CUPL 4 lists 28 pins. Its `PAL10016RD4` code was therefore deliberately not transferred; it remains unresolved pending package-specific evidence. The two Pterms/fuse mismatches (`f273`, `p7c331`) were not eligible, and CUPL4-only targets remain unaffected.

The source snapshots used were `CUPL32_devices.csv` (blob `c2f9a8ad26bb619e4454b1a4e56bc00e79dec718`), CUPL32 coded view (blob `792284d146c07b66152399152710c1f608c654b4`), CUPL32 `0.LST` (blob `870c184a24b9afbdd63c31bd83441dfa70a58172`), and CUPL4 `0DEV.LST` (blob `f4483019ffb113c86f04d975f67030c8316e4285`). This is reuse of prior audited evidence, not a new independent manufacturer validation round.

**Catalogue result:** 308 of 340 CUPL 4 mnemonic rows now have order-code lists; 32 remain unresolved. The 273 inherited rows retain `arch=unclassified`; this update changes only the `order_codes` field.


## National PAL1016RD4 / PAL10016RD4 — CUPL4 28-pin LCC follow-up (2026-11-29)

The unresolved CUPL4 target `p1016rd4lcc` is 28 pins / 64 Pterms / 2056 fuses. The audited CUPL3.2 row with the same mnemonic family geometry is a 24-pin target, and its inherited `PAL10016RD4` code was deliberately not transferred because the physical pin counts differ.

A primary National Semiconductor source now confirms the likely device family: the May 1986 *Programmable Logic Design Guide* lists both `PAL1016RD4` and `PAL10016RD4` in its ECL registered PAL table (printed page viii; the registered family entry is on the guide's selection pages). This establishes the National ECL RD4 family names and registered/four-output function, but that selection table does not give a 28-lead PLCC ordering suffix or package-specific order code. The same guide's RD4 listing is therefore not enough to assign the DIP code to the CUPL4 LCC row.

A later STAG Quasar Plus 1044/1084 programmer compatibility list (Q2 2001, revision C) lists `PAL1016RD4` and `PAL10016RD4` with package options “DIP/PLCC” and pin counts “24/28”. This is useful corroboration that 28-pin PLCC implementations were recognized by that programmer, but it is a programmer support list, not a National manufacturer ordering table; it does not print a complete PLCC part number or show whether every speed/temperature variant existed. A reseller record for `PAL1016RD4WC/B+` identifies a 24-terminal flatpack, not a 28-lead PLCC, so it is not applicable to this target.

**Catalogue decision:** no order code added. Keep `p1016rd4lcc` unresolved. Do not copy `PAL10016RD4` from the 24-pin CUPL3.2 row, and do not synthesize a PLCC suffix from generic National package conventions. A device-specific National ordering table or primary order-code record explicitly pairing the RD4 family with a 28-lead PLCC is still required.

Sources: National Semiconductor, *Programmable Logic Design Guide*, May 1986, document 320100 Rev. 1, ECL registered PAL selection table, [PDF](https://ftpmirror.your.org/pub/misc/bitsavers/pdf/national/_dataBooks/1986_National_Programmable_Logic_Design_Guide.pdf); STAG, *Quasar Plus 1044 & 1084 Device Support List*, Q2 2001 Rev. C, p. 46, [PDF](https://www.darlas.gr/products/stag/dsl/quasar_p.pdf); secondary component record for `PAL1016RD4WC/B+`, [Vyrian](https://www.vyrian.com/p/national-semiconductor/pal1016rd4wc-b/100127160) (24-terminal flatpack only; excluded from assignment).


## F529 and RSP/SP target screening — exact-name evidence boundary (2026-11-29)

This pass screened the unresolved CUPL4 group `f529`, `p16rsp4`, `p16rsp6`, `p16rsp8`, `p16sp8`, `p20rsp4`, `p20rsp6`, `p20rsp8`, and `p20sp8` against historical tool-vendor and manufacturer material. No new order codes were established.

### F529

CUPL4 `0DEV.LST` identifies `f529` as a 20-pin target with 8 Pterms and 128 fuses (library revision 01). Xilinx's 1996 *ABEL User Guide*, Appendix C, includes the exact device type `F529` in its supported-device table and specifies implied clock pin 19 and output-enable pin 1, with buffer/invert output attributes. This is independent confirmation that F529 was a recognized PLD tool target with a defined pin-function model. It does **not** identify a silicon manufacturer, a physical orderable base part, a package/speed suffix, or an exact JEDEC fuse map. The guide's role is ABEL language/device semantics, not manufacturer ordering evidence.

The 1996 guide also lists other target names such as `P16RP4`, `P16RP6`, `P16RP8`, and `P20RS4`; these are not identical strings to CUPL4's `p16rsp4/6/8` or `p20rsp4/6/8`. No alias relationship is asserted. Likewise, the standard AMD `PAL16RP4` family documented in the 1990 AMD PAL databook has a different published fuse geometry from CUPL4's `p16rsp4` (CUPL4: 20 pins / 64 Pterms / 2176 fuses; AMD PAL16RP4: 20 pins / 64 Pterms / 2056 fuses). It is not a valid substitute.

### RSP/SP group

The unresolved CUPL4 entries are:

| CUPL4 mnemonic | Pins | Pterms | Fuses | Revision |
|---|---:|---:|---:|---:|
| `p16rsp4` | 20 | 64 | 2176 | 01 |
| `p16rsp6` | 20 | 64 | 2180 | 01 |
| `p16rsp8` | 20 | 64 | 2184 | 01 |
| `p16sp8` | 20 | 64 | 2168 | 01 |
| `p20rsp4` | 24 | 64 | 2688 | 01 |
| `p20rsp6` | 24 | 64 | 2692 | 01 |
| `p20rsp8` | 24 | 64 | 2696 | 01 |
| `p20sp8` | 24 | 64 | 2680 | 01 |

Exact-string searches for the RSP mnemonic forms did not locate a manufacturer device sheet or complete ordering table. Xilinx's ABEL list contains superficially similar but non-identical types (`P16RPx`, `P20RSx`); the names alone do not authorize mapping. TI's 1987 *TIBPAL20SP8* preliminary datasheet does establish a real 20-input product-term-sharing device with 56 shared logic terms plus 8 enable terms, and provides 24-pin and 28-pin package drawings. However, the CUPL4 `p20sp8` record is 24 pins / 64 Pterms / 2680 fuses; the datasheet is marked PRODUCT PREVIEW and the inspected material does not supply a fuse total or explicit CUPL4 mapping. Treat it as a plausible lead only, not a confirmed match. Do not assign the TI codes or expand it to the distinct `p20rsp*` records.

AMD's 1990 PAL databook documents ordinary `PAL16RP4/6/8` valid combinations and the generic order-code structure, but its `PAL16RP4` fuse geometry (2056) does not match the CUPL4 `p16rsp4` 2176-fuse record. Similarly, no evidence found ties the CUPL4 `p16sp8` or `p20rsp*` names to the TI device or to a particular manufacturer family.

**Catalogue decision:** no CSV changes. Keep `f529` and all eight RSP/SP rows unresolved. Further progress requires a CUPL4 release-note mapping, original manufacturer device sheet with matching pin/fuse map, or exact order-code table tied to the compiler target. Do not infer identity from abbreviated mnemonic similarity or aggregate Pterm count.

Primary/tool-vendor sources:
- Xilinx, *ABEL User Guide*, document 0401317-01 (1996), Appendix C, Table C-1, printed pp. C-1 to C-7, [text-accessible copy](https://studylib.net/doc/8290409/xilinx-abel-user-guide).
- AMD, *PAL Device Data Book: Bipolar and CMOS* (1990), PAL16RP4 ordering information and valid combinations, [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf).
- Texas Instruments, *TIBPAL20SP8-30M, TIBPAL20SP8-20C*, document D3088 (December 1987), PRODUCT PREVIEW, [1988 TI Programmable Logic Data Book scan](https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf).
- CUPL4 target geometries: bundled [`apps_extracted/CUPL4/0DEV.LST`](../../apps_extracted/CUPL4/0DEV.LST).

## PAL22RX8A / CUPL4 p22rx8lcc package-specific follow-up (2026-11-29)

CUPL4 has a 24-pin p22rx8 target with an inherited order-code list, and a separate unresolved 28-pin p22rx8lcc target (82 Pterms / 3616 fuses / library revision 05). The package-specific row cannot inherit the 24-pin list solely because the mnemonic and array geometry are related.

AMD/MMI's 1988 *PAL Device Handbook* identifies PAL22RX8A as a 24-pin registered XOR PAL and describes the 24-pin architecture. Its 1988 contents and device overview identify PAL22RX8A as the product, but the inspected manufacturer text does not show a 28-lead PLCC ordering table or a complete order code explicitly assigned to that package. The manufacturer datasheet's OCR-visible ordering example is PAL22RX8A C NS STD; the N package family is not evidence of a 28-lead PLCC variant.

The STAG Quasar Plus 1044/1084 Q2 2001 device support list includes PAL22RX8 among parts with package choices “DIP/PLCC/SOIC” and physical pin counts “24/28”. This supports that a 28-pin PLCC implementation was accepted by that programmer, but it does not provide a complete manufacturer order code, and does not prove that the CUPL4 p22rx8lcc JEDEC map matches that implementation. The CUPL4 LCC row's 82 Pterms / 3616 fuses must remain distinct from the 24-pin master row's evidence until a manufacturer PLCC drawing/order table or exact JEDEC map is found.

**Catalogue decision:** no code added to p22rx8lcc; keep unresolved. Do not invent a J/L/other package suffix from the DIP example, and do not transfer the 24-pin p22rx8 list to the 28-pin target. The programmer list is corroborating package-support evidence only.

Sources: AMD/MMI, *PAL Device Handbook*, 1988, product overview and PAL22RX8A device description (printed pp. 1-7 and 2-114; [PDF](https://xdevs.com/doc/HP_Agilent_Keysight/3458A/pdf/1988_AMD_PAL_Device_Handbook.pdf)); STAG, *Quasar Plus 1044 & 1084 Device Support List*, Q2 2001 Rev. C, p. 7 ([PDF](https://www.darlas.gr/products/stag/dsl/quasar_p.pdf)); CUPL4 target geometry in [apps_extracted/CUPL4/0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).

## Correction to the preceding F529/RSP/SP screening note (2026-11-29)

The preceding section's statement “keep f529 and all eight RSP/SP rows unresolved” was too broad and is corrected here. The current CUPL4 master already contains order codes for p20sp8 (TIBPAL20SP8-20CJT;TIBPAL20SP8-30MJT), so p20sp8 is **not** unresolved and must not be counted among the open rows. The unresolved 28-pin counterpart is p20sp8lcc. The current unresolved CSV confirms that the still-open members of this family are p16rsp4, p16rsp6, p16rsp8, p16sp8, p20rsp4, p20rsp6, p20rsp8, and p20sp8lcc; f529 is also unresolved. The earlier research discussion remains relevant to the eight open rows, but its final count/wording must be read with this correction.

No CSV change was made in this round. The unresolved total remains 32.


## AMD/Lattice PALCE29MA16 — CUPL4 p29ma16lcc (2026-11-29)

The unresolved CUPL4 target p29ma16lcc is 28 pins / 188 library Pterms / 10460 fuses / library revision 08. Its 24-pin counterpart p29ma16 is already mapped to AmPALC29MA16-45PC and has the same 188-Pterm / 10460-fuse geometry. The manufacturer datasheet for PALCE29MA16 explicitly documents both the 24-pin 300-mil skinnyDIP and 28-pin PLCC packages, and its order-number key identifies J as 28-pin PLCC, C as commercial temperature, H as half-power, -25 as 25 ns, and /4 as the programming revision. Its valid-combinations table explicitly lists PALCE29MA16H-25 with JC/4, i.e. the exact PLCC ordering combination PALCE29MA16H-25JC/4.

The manufacturer device architecture has 16 I/O macrocells and a 58 x 178 programmable AND array. The documented fuse structure is consistent with the CUPL4 10460-fuse record: 58 x 178 array cells plus the macrocell configuration cells (eight dual-feedback macrocells with eight cells each and eight single-feedback macrocells with nine cells each = 136), totaling 10460. The CUPL4 device library reports 188 Pterms; this is its compiler-library Pterm accounting and is not substituted for the manufacturer's 178 physical array product terms. The exact fuse total, matching 24/28-pin package family, macrocell architecture, and the already established 24-pin P29MA16 CUPL target together support the 28-pin LCC mapping without treating the Pterm labels as numerically interchangeable.

**Catalogue action:** added the one manufacturer-listed valid order code PALCE29MA16H-25JC/4 to CUPL4 p29ma16lcc. No additional speed, temperature, or package variants were inferred. The 24-pin AmPALC29MA16-45PC code remains on p29ma16 only; the two package-specific order-code strings are not merged.

Primary source: Lattice Semiconductor, *PALCE29MA16H-25 Data Sheet*, publication 08811 Rev. G, June 1993, printed pp. 2-349 to 2-351 (device packages, architecture, array geometry, order-number key and valid combinations), [manufacturer PDF](https://www.latticesemi.com/-/media/LatticeSemi/Documents/DataSheets/PAL/PALCE29MA16DataSheet.ashx?la=en). CUPL4 target rows are cross-checked against [apps_extracted/CUPL4/0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST); CUPL's P29MA16 architecture is described in the *CUPL User's Guide*.


## Altera EP1200 — target identity confirmed; order code unresolved (2026-11-29)

The CUPL4 target inventory lists `ep1200` as 40 pins / 236 Pterms / 15146 fuses / library revision 03. The Altera EP1200 identity is strongly corroborated by period primary material:

- Altera's September 1988 *User-Configurable Logic Databook* names EP1200 among its trademarks and historical products (printed front matter, lines/pages ii–iii), but its device-selector guide and datasheet index do not provide an EP1200 package/order table or an EP1200 device datasheet. The same guide does provide exact package-order identifiers for other EPLDs (for example EP900D/P/J/L and EP320D/P), showing the type of explicit ordering evidence that is missing for EP1200.
- The Altera EP1200 patent, US 4,609,986, explicitly identifies the device as Altera EP1200, describes it as a 40-pin device, and specifies 236 P-terms. These are an exact match to the CUPL4 `ep1200` target's pin and Pterms metadata. The patent is architectural evidence, not an ordering table; it does not identify a complete commercial order code or package/speed/temperature suffix.
- The STAG Quasar Plus 1044/1084 Q2 2001 support list records EP1200 with DIP/PLCC package choices and 40/44 pins. This is programmer-vendor evidence for package variants, not manufacturer ordering evidence, and it does not distinguish exact Altera order codes or establish that the 44-pin variants correspond to this 40-pin CUPL4 row.
- A 1986 Altera corporate profile records the EP1200 as a marketed product and describes a 40-pin DIP version, but likewise does not provide an orderable suffix.

The 1988 Altera databook's selector guide does not list EP1200 among the current selector entries; its device datasheet index likewise has no EP1200 datasheet. The 1990 Altera databook contents focus on EP300-, EP600-, EP900- and EP1800-series devices, without an EP1200 datasheet entry. These omissions are consistent with an older/discontinued product, but do not establish that the device had no orderable variants.

**Catalogue decision:** no order code added. Keep `ep1200` unresolved. In particular, do not synthesize `EP1200D`, `EP1200P`, or package suffixes from the order-code conventions of other Altera devices. A manufacturer ordering table, price list, or exact primary-source order-code record is still required. The exact 40-pin / 236-Pterm architecture match establishes the likely target identity, not a complete orderable part number.

Sources:
- Altera, *User-Configurable Logic Databook*, September 1988, front matter, device selector guide and device datasheet index, [Bitsavers PDF](https://bitsavers.org/components/altera/_dataBooks/1988_Altera_Data_Book.pdf).
- Altera, US Patent 4,609,986, *An improved programmable logic array device using CMOS EPROM floating gate technology*, [Google Patents](https://patents.google.com/patent/US4609986A/en).
- STAG, *Quasar Plus 1044 & 1084 Device Support List*, Q2 2001 Rev. C, [PDF](https://www.darlas.gr/products/stag/dsl/quasar_p.pdf) (programmer/package corroboration only).
- Altera corporate profile, *IC Start-Ups 1987*, [archival scan](https://device.report/m/29bc1d6aeed7123f436bb7b24879b3a27afe973aa21c96a47026216e43b8cb6a.pdf) (historical product evidence only).
- Logical Devices, *CUPL Programmer's Reference Guide*, section 2.1, device-mnemonic prefix table and RA10P8 array-size example: [USC-hosted PDF](https://ece-classes.usc.edu/ee459/library/documents/CUPL_Reference.pdf).
- CUPL4 target metadata: [`apps_extracted/CUPL4/0DEV.LST`](../../apps_extracted/CUPL4/0DEV.LST).


## F30K12 — ABEL target corroboration; physical identity and order code unresolved (2026-11-29)

The CUPL4 unresolved target `f30k12` is listed in `0DEV.LST` as 28 pins / 72 Pterms / 7424 fuses / library revision 02. A separately published copy of the Data I/O ABEL-6 Version 6.2 device-support list (dated January 1996) includes the exact mnemonic `F30K12` in the Standard PLD Device Kit. This confirms that the exact target string was also recognized by the ABEL toolchain, independently of CUPL4.

This is a tool-support cross-reference only. The located ABEL list does not name a silicon manufacturer, identify a physical base part, give pinout/fuse geometry, or provide an orderable part number. Exact-string web searches did not locate a manufacturer device datasheet, ordering table, or primary package drawing for F30K12. The ABEL support-list appearance therefore cannot be used to infer a manufacturer or to establish that a specific 28-pin commercial device is equivalent to CUPL4's 28-pin / 72-Pterm / 7424-fuse record.

**Catalogue decision:** no CSV change. Keep `f30k12` unresolved. Do not treat the mnemonic's F-prefix or ABEL inclusion as a manufacturer identity, and do not assign an order code without a manufacturer source tying a physical part and package to the target.

Sources:
- Data I/O, *ABEL-6 Version 6.2 PLD and CPLD*, device support list as of January 1996 (accessible reprint; exact `F30K12` entry in Standard PLD Device Kit), [document](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php).
- CUPL4 target inventory: [`apps_extracted/CUPL4/0DEV.LST`](../../apps_extracted/CUPL4/0DEV.LST).

### Signetics PLHS501/PLHS502 and CUPL F501/F502 cross-check (2026-11-29)

A targeted follow-up examined the unresolved CUPL4 targets `f501` (52 pins / 112 library Pterms / 15780 fuses) and `f502` (64 pins / 144 Pterms / 23464 fuses), and checked the already-coded `f502lcc` (68 pins / 144 Pterms / 23464 fuses).

**CUPL architecture evidence.** The CUPL Programmer's Reference Guide identifies `.CA` as the complementary-array-node extension and explicitly names F501 and F502 as devices supporting it. This is a useful architectural discriminator, but the guide does not identify a silicon manufacturer, physical package, or orderable part number. Source: [CUPL Programmer's Reference Guide, .CA extension](https://ece-classes.usc.edu/ee459/library/documents/CUPL_Reference.pdf), printed page 30.

**Signetics PLHS501.** The Signetics 1987 PLD Data Manual documents PLHS501 as a 52-pin PML device, 32 × 72 × 24, with 72 internal NAND foldback terms. Its device-specific ordering table explicitly lists `PLHS501A` for the 52-pin plastic leaded chip carrier. The 52-pin physical package matches CUPL4 `f501`, and the PML architecture is a plausible lead given CUPL's complementary-array feature. However, the available Signetics specification reports 72 internal terms while CUPL4 records 112 Pterms; it describes a NAND-foldback architecture and a matrix roughly the size of a 16-kbit PROM, but does not publish a fuse-map/QF total that reconciles the CUPL library's 15780 fuses. Further, the 1991 Data I/O Wall Chart lists the Signetics PLHS501 as an FPLA with device file/family code `PML501`, not `F501`. The available material therefore does not prove that CUPL mnemonic `f501` is the same programming target as Signetics PLHS501. `PLHS501A` is recorded as a candidate only, not assigned.

**Signetics PLHS502.** The 1987 manual's preliminary PLHS502 specification describes a 52-pin device (32 × 64 × 24), so that early document does not match either CUPL4 64-pin `f502` or 68-pin `f502lcc`. The 1991 Data I/O Wall Chart later lists Signetics PLHS502 as a 68-pin PLCC device, family/pinout code `F502`, with Data I/O device file `F502`. This matches the physical pin count and mnemonic of CUPL4 `f502lcc` (68 / 144 / 23464), which already carries the inherited order-code entry `PLHS502A-T`. This is independent cross-tool corroboration of that existing row; no catalogue change was needed. It does not establish a 64-pin package or ordering code for CUPL4 `f502`.

**Catalogue action:** no CSV changes. Keep `f501` and the 64-pin `f502` unresolved. Do not copy candidate `PLHS501A` to `f501`, and do not transfer the 68-pin `PLHS502A-T` code from `f502lcc` to the 64-pin `f502` target. The already-coded `f502lcc` row remains unchanged.

Primary/supporting sources:
- Signetics, *Application Specific Products — PLD Data Manual*, 1987, PLHS501 pp. 3-9–3-18 and PLHS502 pp. 3-19 onward. [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1987_Signetics_pldData.pdf).
- Data I/O, *1991 Wall Chart of Programmable Devices*, complex PLD listings, Signetics PLHS502 (68-pin PLCC, F502 device file) and PLHS501 (52-pin PLCC, PML501 device file). [PDF](https://ftpmirror.your.org/pub/misc/bitsavers/test_equipment/dataIO/wall_chart/1991_DIO_Wall_Chart.pdf).
- CUPL Programmer's Reference Guide, `.CA` extension. [PDF](https://ece-classes.usc.edu/ee459/library/documents/CUPL_Reference.pdf).

### RA5P16 / RA6P16 — ABEL cross-tool recognition; manufacturer identity unresolved (2026-11-29)

The CUPL4 target inventory lists:
- `ra5p16`: 24 pins / 32 Pterms / 512 fuses / library revision 02.
- `ra6p16`: 24 pins / 64 Pterms / 1024 fuses / library revision 02.

The January 1996 Data I/O ABEL-6 Version 6.2 device-support list includes the exact device identifiers `RA5P16` and `RA6P16` in its Standard PLD Device Kit. The same identifiers also appear in a later reproduced ABEL supported-device appendix. This independently confirms that both names were recognized by the ABEL toolchain, but it does not identify a silicon manufacturer or provide a physical package drawing, pinout, fuse-map definition, JEDEC QF, or orderable part number.

**New compiler-documentation finding.** Logical Devices' *CUPL Programmer's Reference Guide* explicitly defines the `RA` device-mnemonic prefix as **Bipolar Programmable Read-Only Memory (PROM)**. It states that for bipolar PROMs the suffix describes the array size and gives `RA10P8` as a 1024 × 8 example, explaining that the number before `P` is the address-input count and the number after `P` is the data-output width. Applied to the two CUPL4 targets:
- `RA5P16` = 5 address bits × 16 data outputs = **32 × 16** (512-bit array).
- `RA6P16` = 6 address bits × 16 data outputs = **64 × 16** (1024-bit array).

This interpretation agrees with CUPL4 `0DEV.LST`: `ra5p16` is 24 pins / 32 Pterms / 512 fuses, while `ra6p16` is 24 pins / 64 Pterms / 1024 fuses. The Pterm counts equal the address-space word counts, and the fuse totals equal the array bit capacities. This is strong evidence for the **logical architecture and array geometry**, not proof of a specific manufacturer, package pinout, commercial device identity, or order code. The reference guide is CUPL documentation for the mnemonic convention; it does not name a physical supplier for these two target variants.

**Catalogue action:** classify the `arch` field of both rows as `bipolar-prom`. Keep both rows in the unresolved-order-code view. No order codes are added. Do not assign a manufacturer or synthesize physical part numbers from the architecture mnemonic.

Sources:
- Data I/O, *ABEL-6 Version 6.2 PLD and CPLD*, device support list as of January 1996, Standard PLD Device Kit (exact `RA5P16` and `RA6P16` entries), [accessible reprint](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php).
- Keng Tiong Ng, *The Art of PCB Reverse Engineering*, Appendix E, reproduced ABEL supported-device list (corroborating tool-name inventory only), [accessible copy](https://www.scribd.com/document/838078373/The-Art-of-PCB-Reverse-Engineering-Keng-Tiong-Ng-Z-Library-1).
- Logical Devices, *CUPL Programmer's Reference Guide*, section 2.1, device-mnemonic prefix table and RA10P8 array-size example: [USC-hosted PDF](https://ece-classes.usc.edu/ee459/library/documents/CUPL_Reference.pdf).
- CUPL4 target metadata: [`apps_extracted/CUPL4/0DEV.LST`](../../apps_extracted/CUPL4/0DEV.LST).

### PAL64R32 / CUPL4 'p64r32' — target identity strongly corroborated; 84-pin LCC order code unresolved (2026-11-29)

The unresolved CUPL4 target 'p64r32' is listed as 84 pins / 256 Pterms / 33316 fuses / library revision 16.

**Manufacturer architecture and package evidence.** Monolithic Memories' 1985 *LSI Databook*, sixth edition, identifies the MegaPAL 64R32 as a 64-input / 32-registered-output device. Its PAL/HAL selection chart lists the physical package choices as 84(88) pins, with package codes L and P. The same databook's package-code legend defines L as leadless-ceramic (leadless chip carrier) and P as pin-grid array. The package-information section specifically says that the MegaPAL 64R32 is offered in an 84-square LCC and an 88-pin PGA. This is an exact physical package match for the 84-pin CUPL4 target, not a basis for moving the 88-pin PGA into the same row.

The 1985 MMI device sheet and logic diagram describe the PAL64R32's 64-input / 32-registered-output MegaPAL architecture and an 84-pin LCC (88-pin PGA alternate). The diagram labels the programmable AND array as 32K fuses. CUPL4's 33316-fuse library count is consistent with the large 32K-array implementation, although the databook's abbreviated 32K label is not a full JEDEC QF declaration and is not treated as an exact fuse-map proof by itself.

**Independent programming-tool evidence.** MMI's July 1987 *PALASM 2 Software User Documentation* explicitly says the PAL64R32 pinout is specified for an 84-pin package. Its Data I/O programmer family-pin-code table assigns PAL64R32 the device family pin code 2284, and its programming instructions describe generating a .JED file for the PAL64R32. This independently corroborates the 84-pin programming target and JEDEC workflow.

**Order-code limitation.** The 1985 MMI databook defines the package suffixes L (leadless-ceramic/LCC) and P (PGA), and its PAL64R32 selector row gives 84(88) pins with L,(P). A 1986 MMI databook scan indexed by Datasheet Archive and a distributor aggregation show the exact string 'PAL64R32CP' as an 88-pin ceramic PGA. That is the PGA package and cannot be assigned to CUPL4's 84-pin 'p64r32' row. The reviewed manufacturer material does not expose a device-specific valid-combinations/order-number table for the 84-pin LCC, nor a primary source explicitly printing a complete 'PAL64R32CL' order code. The suffix construction makes that string plausible, but it is not promoted from a plausible construction to a verified manufacturer order code.

**Catalogue action:** no CSV change. Keep 'p64r32' unresolved for order-code purposes. Do not copy 'PAL64R32CP' (88-pin PGA) into the 84-pin row, and do not synthesize 'PAL64R32CL' from the generic suffix key. The physical target identity is strongly corroborated as MMI PAL64R32 in the 84-pin LCC package; the exact orderable LCC code remains unverified.

Sources:
- Monolithic Memories, *LSI Databook*, Sixth Edition, 1985, PAL/HAL ordering key and package-code legend (printed pp. 1-3 to 1-4), PAL64R32 selection/package row (p. 5-20), PAL64R32 device data and logic diagram (pp. 5-38 to 5-39), [archival scan](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf).
- Monolithic Memories, *PALASM 2 Software User Documentation*, July 1987, 84-pin PAL64R32 pinout note, Data I/O family-pin code 2284, and .JED programming workflow, [Bitsavers PDF](https://www.bitsavers.org/components/mmi/palasm_pleasm/PALASM_2_Software_Jul87.pdf) (also available as an accessible [Scribd scan](https://www.scribd.com/document/521300944/PALASM-2-Software-Jul87)).
- Data I/O, *U.S. Programmer Price List & Delivery Guide*, July 1, 1988, lists programming/test support packs for MMI PAL64R32 84-pin LCC and 88-pin PGA, [archival copy](https://manuals.plus/m/1deb13801c33a7a3b0a1b131880512ac3ac48421b9929218ab8c7d18f756b597).
- PAL64R32CP as an 88-pin ceramic PGA is independently indexed in the [Datasheet Archive PAL64R32 listing](https://www.datasheetarchive.com/?q=pal64r32); this is distributor/catalog corroboration, not the basis for the unresolved 84-pin order code.
- CUPL4 target metadata: ['apps_extracted/CUPL4/0DEV.LST'](../../apps_extracted/CUPL4/0DEV.LST).

### National PAL20P8 false-positive screening and unresolved CUPL4 'p1020p8' / 'p1020p8lcc' (2026-11-29)

CUPL4 unresolved targets:
- 'p1020p8': 24 pins / 32 Pterms / 1352 fuses / library revision 06.
- 'p1020p8lcc': 28 pins / 32 Pterms / 1352 fuses / library revision 06.

A targeted review of National Semiconductor's 1990 *Programmable Logic Devices Databook and Design Guide* found a documented device named PAL20P8 in the 24-pin Polarity PAL family (datasheet section 2-95 onward). The same book's ordering key defines package N as 24-pin plastic DIP, J as 24-pin ceramic DIP, V as 28-lead PLCC with JEDEC pinout, and XV as 28-lead PLCC with non-JEDEC pinout. It also documents PAL20P8-specific fuse-map diagrams and JEDEC-compatible programming support.

However, this is not sufficient to map the CUPL4 'p1020p8' target to National PAL20P8. The CUPL4 mnemonic contains the additional '10' family designation, which National's general ordering key uses for 10-kH ECL PAL devices; the National PAL20P8 documented here is a TTL Polarity PAL. More importantly, the CUPL4 target has 1352 fuses, whereas the National PAL20P8's own fuse-map diagram is a separate, much larger map with terminal fuse addresses in the 2500 range. Thus the apparent string similarity and 24/28-pin package pair are not an architecture/fuse-map match. The 28-pin PLCC order suffix options in the National PAL20P8 sheet must not be copied to CUPL4 'p1020p8lcc'.

Exact-name searches for 'PAL1020P8' and 'PAL10020P8' did not produce a manufacturer device sheet or ordering table establishing those devices, nor a direct CUPL4 mapping. This review therefore does not prove that the target is National Semiconductor's PAL20P8 or any particular alternative vendor device.

**Catalogue action:** no CSV change. Both 'p1020p8' and 'p1020p8lcc' remain unresolved. Do not assign PAL20P8 N/J/V/XV order-code variants based on name resemblance or pin count. The 24-pin and 28-pin CUPL4 rows remain separate package-specific targets pending an exact manufacturer mapping and matching fuse geometry.

Sources:
- National Semiconductor, *Programmable Logic Devices Databook and Design Guide*, 1990 edition: product-number nomenclature and package suffix key (printed pp. 1-7; PDF lines 843-917); 24-pin Polarity PAL family selection (printed p. 1-16; PDF lines 1098-1117); PAL20P8 ordering information and fuse-map diagram (printed pp. 2-103 to 2-104; PDF lines 9480-9623), [Bitsavers PDF](https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf).
- CUPL4 source target metadata: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).

### MMI PAL20RS shared-product-term family — 'p20rs10mlcc', 'p20rs8mlcc', 'p20rs4mlcc' (2026-11-29)

The unresolved CUPL4 rows are:
- 'p20rs10mlcc': 28 pins / 80 Pterms / 3338 fuses / library revision 20.
- 'p20rs8mlcc': 28 pins / 80 Pterms / 3338 fuses / library revision 20.
- 'p20rs4mlcc': 28 pins / 80 Pterms / 3330 fuses / library revision 22.

**Manufacturer family evidence.** Monolithic Memories' 1988 *PAL Device Data Book* contains a device-specific PAL20RS10 Series data sheet (printed pp. 5-103 to 5-108). It names PAL20S10, PAL20RS10, PAL20RS8 and PAL20RS4; describes product-term steering, programmable polarity, register preload, power-up reset and a security fuse; and states that the commercial family is available in plastic SKINNYDIP (NS), ceramic SKINNYDIP (JS), plastic leaded chip carrier (NL), and small-outline gull-wing (SG) packages. The ordering key explicitly defines NL as plastic leaded chip carrier and C as commercial operating conditions. The product selector states 20 array inputs and the RS10/RS8/RS4 registered/combinatorial output arrangements. It also describes 16 product terms shared between each pair of outputs. This family architecture is consistent with the CUPL library's 80-Pterm totals (five output pairs × 16 shared terms); the CUPL fuse totals are 3338 for RS10/RS8 and 3330 for RS4.

The 1985 MMI *LSI Databook* independently lists PAL20RS10, PAL20RS8 and PAL20RS4 as 24(28)-pin devices, with package options N, J, W, and the 28-pin LCC/PLCC options L and NL. The 1988 data book supplies the specific NL package name and device-family ordering syntax. Thus the manufacturer family includes a physical 28-lead PLCC variant and valid standard commercial order-code forms include PAL20RS10CNL, PAL20RS8CNL and PAL20RS4CNL. The exact strings are independently present in the distributor catalog for these products; for the non-M CUPL4 mnemonics they are already recorded in the master catalogue:
- 'p20rs10lcc' — 'PAL20RS10CNL' (28 / 80 / 3338 / rev19).
- 'p20rs8lcc' — 'PAL20RS8CNL' (28 / 80 / 3338 / rev19).
- 'p20rs4lcc' — 'PAL20RS4CNL' (28 / 80 / 3330 / rev21).

**Why the three M-suffixed CUPL targets are not yet coded.** CUPL4 separately lists the three M-suffixed mnemonics with the same pin/Pterm/fuse geometry but different library revisions (20/20/22 rather than 19/19/21). The CUPL32 master also contains the exact M-suffixed mnemonic rows with matching Pterm/fuse data but empty order-code fields. No manufacturer document located in this round explains what the additional 'M' in the CUPL mnemonic means, states that these M-suffixed compiler targets are aliases for the non-M PAL20RS family targets, or confirms that the same JEDEC fuse map is used by both target variants. The manufacturer's PAL20RS family datasheet proves the physical device family and its 28-lead NL package, but it does not resolve that compiler-target distinction. Identical pin/Pterm/fuse counts are strong corroboration, not proof that two separate compiler target identifiers have identical JEDEC behavior.

**Catalogue action:** no CSV change. Do not copy the existing non-M 'PAL20RSxCNL' codes into the M-suffixed rows until the CUPL M-variant mapping or identical JEDEC-map behavior is independently established. Keep all three M-suffixed rows unresolved.

Sources:
- Monolithic Memories, *PAL Device Data Book*, 1988, PAL20RS10 Series device sheet, ordering information and package list (printed pp. 5-103 to 5-108), [Bitsavers PDF](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf).
- Monolithic Memories, *LSI Databook*, Sixth Edition, 1985, PAL/HAL selection chart, PAL20RS10/RS8/RS4 24(28)-pin package options (printed p. 5-18), [archival scan](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf).
- Monolithic Memories, *PALASM 2 Software User Documentation*, July 1987, PAL20RS10/RS8/RS4 device family pin-code and programming notes, [Bitsavers PDF](https://www.bitsavers.org/components/mmi/palasm_pleasm/PALASM_2_Software_Jul87.pdf).
- CUPL4 target metadata: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST); CUPL32 canonical target/code records: [CUPL32_devices.csv](../../CUPL32_devices.csv).

### TI TIBPAL20SP8 28-pin chip-carrier variants — CUPL4 'p20sp8lcc' (2026-11-29)

CUPL4 target 'p20sp8lcc' is 28 pins / 64 Pterms / 2680 fuses / library revision 01. Its 24-pin counterpart 'p20sp8' was already coded with 'TIBPAL20SP8-20CJT' and 'TIBPAL20SP8-30MJT'.

**Manufacturer device and architecture evidence.** Texas Instruments' December 1987 TIBPAL20SP8 data sheet (D3088), reproduced in the 1988 TI *Programmable Logic Data Book*, identifies the exact TIBPAL20SP8-20C and TIBPAL20SP8-30M devices. It describes 56 shared product terms plus eight output-enable terms, yielding 64 terms total, and a 40 × 64 logic array. This is a strong architectural match for the CUPL4 library's 64-Pterm, 2680-fuse target. The datasheet identifies both 24-pin and 28-pin chip-carrier package drawings:
- M suffix: FK package, the ceramic leadless chip carrier (28 terminals).
- C suffix: FN package, the plastic leaded chip carrier / PLCC (28 terminals).
The 24-pin M/JT and C/JT-or-NT variants remain assigned only to the existing 'p20sp8' row.

**Exact order-code corroboration.** Exact complete 28-pin part strings are independently listed in distributor catalog records:
- 'TIBPAL20SP8-30MFK' — 30 ns, military-temperature M variant, 28-pin ceramic leadless chip carrier (FK).
- 'TIBPAL20SP8-20CFN' — 20 ns, commercial-temperature C variant, 28-pin plastic leaded chip carrier (FN).
The distributor records identify the exact device strings and terminal/package details; the TI data sheet independently confirms the suffix-to-package mapping. The 1987 TI sheet is marked PRODUCT PREVIEW, so this combination of manufacturer package/architecture documentation and exact distributor orderable-part records is recorded explicitly rather than presented as a fully printed TI ordering table.

**Catalogue action:** added 'TIBPAL20SP8-30MFK;TIBPAL20SP8-20CFN' to CUPL4 'p20sp8lcc'. No codes were copied from the 24-pin row; the 28-pin package suffixes are explicitly confirmed by the TI data sheet. The master and both derived views were updated as an exact partition.

Sources:
- Texas Instruments, *TIBPAL20SP8-30M, TIBPAL20SP8-20C — High-Performance IMPACT PAL Circuits with Product-Term Sharing*, D3088, December 1987, reproduced in *The Programmable Logic Data Book*, 1988, printed pp. 2-139 to 2-143. Device identity, 56 shared terms + 8 enable terms, 40×64 array, and 24/28-pin FK/FN package drawings: [archival PDF](https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf); [text-extracted copy](https://device.report/m/d27471fc77f5c05f4820290e1cf5be7e06652ab8dc7aa98773d8465e6ddfe531).
- Exact 'TIBPAL20SP8-30MFK' part and 28-terminal ceramic LCC/FK details: [Partstack listing](https://partstack.com/p/texas-instruments/tibpal20sp8-30mfk/1439673685); also indexed in [AllDatasheet distributor listing](https://www.alldatasheet.com/distributor/view.jsp?Searchword=P830A).
- Exact 'TIBPAL20SP8-20CFN' part and 28-terminal plastic chip-carrier details: [Partstack listing](https://partstack.com/p/texas-instruments/tibpal20sp8-20cfn/1439673682); also indexed in [AllDatasheet distributor listing](https://www.alldatasheet.com/distributor/view.jsp?Searchword=SP820).
- CUPL4 target metadata: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).

### Generic 16SP8 architecture lead — CUPL4 'p16sp8' remains unassigned (2026-11-29)

CUPL4 target 'p16sp8' is listed in 'apps_extracted/CUPL4/0DEV.LST' as 20 pins / 64 Pterms / 2168 fuses / library revision 01.

A targeted search for 'PAL16SP8', 'PAL16SP8A', and 'TIBPAL16SP8' did not locate a manufacturer device sheet, complete ordering table, package drawing, or fuse-map. The available secondary historical reference, a university thesis reproducing a PLD architecture chronology/table, lists '16SP8' as a 1986 device architecture with 10 inputs, 8 outputs, 6 I/Os and a product-term distribution pattern '7, 3(7/7), 7'. Its accompanying text explains product-term steering as the architectural distinction of 16SP8 and 20S10 examples. This is a useful architectural lead, but it does not identify a manufacturer or an exact orderable silicon part. It also does not give a JEDEC fuse count/map or package-specific ordering codes.

The National Semiconductor 1986 *Programmable Logic Design Guide* does not list a 16SP8 family member in its 20-pin PAL device-family tables; it lists its own PAL16R4/R6/R8 architectures and separate PAL families. Therefore the similar product-term steering concept must not be used to assign a National part number. No TI TIBPAL16SP8 exact-name record was found either.

**Catalogue action:** no CSV change. Keep 'p16sp8' unresolved. Do not infer a vendor or an order code from the generic 16SP8 architecture label or from other SP/RSP families.

Sources:
- CUPL4 device metadata: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).
- Secondary historical architecture reference: Universidad Nacional Autónoma de México thesis, *Control de un brazo robótico utilizando un FPGA*, table 1.1.7(a), 16SP8 entry (10 inputs, 8 outputs, 6 I/Os, product-term distribution; 1986) and product-term steering discussion, [PDF](https://tesiunamdocumentos.dgb.unam.mx/pd2005/0602277/0602277.pdf).
- National Semiconductor, *Programmable Logic Design Guide*, May 1986, 20-pin PAL family selection table, printed pp. iv-v, [Bitsavers PDF](https://www.bitsavers.org/components/national/_dataBooks/1986_National_Programmable_Logic_Design_Guide.pdf).

### AMD AmPAL20XRP4 near-name candidate screened against CUPL4 'p20rsp4' (2026-11-29)

CUPL4 target 'p20rsp4' is 24 pins / 64 Pterms / 2688 fuses / library revision 01. The 1988 AMD/MMI *PAL Device Data Book* confirms a distinct 24-pin product family named AmPAL20XRP10/8/6/4. The manufacturer overview identifies these devices as TTL parts with an XOR-gate-and-polarity architecture, and lists 30/22/14 ns speed classes. The book's product index and programming reference guide list exact AmPAL20XRP4 variants including -20, -30, -30L and -40L. These are legitimate manufacturer devices and programmer-supported parts, but the reviewed manufacturer overview does not provide a CUPL4 mnemonic cross-reference or a fuse-map/QF that ties AmPAL20XRP4 to the CUPL target 'p20rsp4'.

The spelling is not an exact mnemonic match: AMD's family is 'XRP' (XOR / registered / polarity family designation), while CUPL4 uses 'RSP'. The 1988 databook separately lists the PAL20RS4 shared-product-term family, showing that the 'RS' and 'XRP' architectures are distinct manufacturer families. The CUPL target's 2688-fuse metadata and 64 Pterms alone are not sufficient to choose between these or another implementation. In particular, do not treat AmPAL20XRP4 as an alias for PAL20RS4 or as the silicon behind 'p20rsp4' without a compiler mapping or matching fuse map.

**Catalogue action:** no CSV change. Keep 'p20rsp4' unresolved. This manufacturer candidate is recorded as a lead only; none of the AmPAL20XRP4 order codes are assigned to CUPL4.

Sources:
- AMD/MMI, *PAL Device Data Book*, 1988: 24-pin registered device overview identifies AmPAL20XRP4 as TTL, XOR-gate-and-polarity architecture, with 30/22/14 ns classes (printed pp. ix-x); product index lists AmPAL20XRP4-20/-30/-30L/-40L (printed pp. xi-xiii); Data I/O programmer support table lists AmPAL20XRP4 products (printed pp. 3-81 to 3-86), [Bitsavers PDF](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf).
- CUPL4 metadata: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### Exact-name screening: CUPL4 'pc508' remains unresolved (2026-11-29)

CUPL4 'pc508' is listed as 28 pins / 8 Pterms / 256 fuses / library revision 01. Targeted searches for the exact identifier in programmable-logic, PLD, datasheet, JEDEC and historical-device contexts did not locate a manufacturer device sheet, a CUPL/compiler cross-reference, a programmer personality record, a package drawing, or an ordering table. The indexed 'PC508' datasheet-archive results are unrelated/ambiguous (including modern TI MPC508 analog multiplexer results); they do not establish a PLD identity. Generic PAL-family documents and similarly shaped part numbers are not evidence of a match.

**Catalogue action:** no CSV change. Keep 'pc508' unresolved; do not infer a manufacturer or order code from the 'PC' prefix or from the 28/8/256 library geometry alone.

Sources checked:
- Exact-name search results in PLD/programmable-logic contexts: no relevant manufacturer result.
- Datasheet Archive PC508 index: [search results](https://www.datasheetarchive.com/?q=pc508), which returns unrelated MPC508 analog multiplexers and no identified PC508 PLD datasheet.
- CUPL4 source metadata: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### PAL16RP6/PAL16RP8 near-match screening — CUPL4 'p16rsp6' and 'p16rsp8' remain unresolved (2026-11-29)

CUPL4 target metadata:
- 'p16rsp6': 20 pins / 64 Pterms / 2180 fuses / rev01.
- 'p16rsp8': 20 pins / 64 Pterms / 2184 fuses / rev01.

The 1985 MMI LSI databook lists PAL16RP6A and PAL16RP8A as 20-pin registered AND-OR PALs with programmable polarity, with N/J/L/NL package options. A 1986 MMI device-sheet search index identifies manufacturer-specific PAL16RP6A/PAL16RP8A documentation; a separate National Semiconductor 20AP-series datasheet also lists PAL16RP6A/PAL16RP8A. Thus there are genuine, physically plausible near-name products and the family is not merely an invented mnemonic.

However, the candidate names are 'PAL16RP6/8' (or 'PAL16RP6A/8A'), not the exact CUPL4 mnemonics 'p16rsp6/8'. More importantly, the secondary JEDEC implementation reference in MAME's jedutil.cpp assigns the standard PAL16RP4, PAL16RP6 and PAL16RP8 devices QP20/QF2056. That differs from CUPL4 by 124 fuses for p16rsp6 and 128 fuses for p16rsp8. No reviewed manufacturer document supplies a matching 2180/2184 QF, a CUPL4 cross-reference, or a JEDEC map that reconciles this difference. The National 20AP datasheet search index confirms the family exists but does not establish that it is the CUPL target or resolve the fuse discrepancy.

The programmer manuals and device-list sources that name PAL16RP6/8 are corroboration of those candidate devices only; they do not prove CUPL4 target equivalence. Do not copy MMI/AMD/National PAL16RP6/8 ordering codes to the CUPL4 RSP targets, and do not infer package suffixes.

**Catalogue action:** no CSV change. Keep both 'p16rsp6' and 'p16rsp8' unresolved pending an exact compiler mapping or manufacturer JEDEC/fuse-map evidence matching the CUPL4 library geometry.

Sources:
- MMI, *LSI Databook*, 1985, printed pp. 5-18 onward: PAL16RP8A/PAL16RP6A family and 20-pin N/J/L/NL package options, [reproduced scan/OCR](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf).
- Datasheet Archive PAL16RP6A search index: identifies separate MMI 1986 LSI Data Book and National Semiconductor 20AP-series documents; [search results](https://www.datasheetarchive.com/?q=pal16rp6a).
- MAME 'jedutil.cpp', known JEDEC type table: PAL16RP4/RP6/RP8 = QP20 QF2056, [source lines](https://github.com/mamedev/mame/blob/master/src/tools/jedutil.cpp#L2182-L2217). This is secondary implementation evidence, not a manufacturer datasheet.
- Data I/O PALASM 2 programmer manual: device-family pin-code table includes PAL16RP6 and PAL16RP8, [reproduced manual](https://www.scribd.com/document/521300944/PALASM-2-Software-Jul87).
- CUPL4 target geometry: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### PAL20RS family screening — CUPL4 'p20rsp6' and 'p20rsp8' remain unresolved (2026-11-29)

CUPL4 target metadata:
- 'p20rsp6': 24 pins / 64 Pterms / 2692 fuses / rev01; its 28-pin counterpart 'p20rsp6lcc' has the same logic/fuse geometry.
- 'p20rsp8': 24 pins / 64 Pterms / 2696 fuses / rev01; its 28-pin counterpart 'p20rsp8lcc' has the same logic/fuse geometry.

The AMD/MMI 1988 PAL Device Data Book identifies a real PAL20RS family, but the family consists of PAL20RS10, PAL20RS8 and PAL20RS4 — no PAL20RS6. It classifies these as registered, product-term-steering devices, distinct from the separate AmPAL20XRP10/8/6/4 XOR-and-polarity family and from the AmPAL20RP10/8/6/4 programmable-polarity family. This is a useful identity screen, not proof that the CUPL 'RSP' targets are aliases for the manufacturer's 'RS' family.

The MMI 1985 LSI databook lists PAL20RS8 as a 24(28)-pin registered device with product-term sharing and package options N/J/W/(L)/(NL). But the corresponding CUPL4 target geometries are not equal: CUPL4 'p20rsp8' is 64 Pterms / 2696 fuses, whereas the separate CUPL4 'p20rs8lcc' target is 80 Pterms / 3338 fuses (library rev21); the latter is already coded as PAL20RS8CNL. Thus the PAL20RS8 identity and its NL package order code cannot be transferred to the 64-Pterm 'p20rsp8' target. The same warning applies to 'p20rsp8lcc'.

No PAL20RS6 manufacturer device was found in the reviewed AMD/MMI family tables. Exact searches for PAL20RSP6/PAL20RSP8 did not return a manufacturer data sheet or ordering table. The existence of PAL20RS8 therefore does not identify either CUPL4 RSP target, and no exact order code or matching JEDEC fuse map has been established.

**Catalogue action:** no CSV change. Keep 'p20rsp6', 'p20rsp6lcc', 'p20rsp8' and 'p20rsp8lcc' unresolved. Do not copy the PAL20RS8 code from 'p20rs8lcc' or confuse the RSP targets with the RS, XRP or RP families.

Sources:
- AMD/MMI, *PAL Device Data Book*, 1988, product overview: PAL20RS10/8/4 are product-term-steering devices, while AmPAL20XRP and AmPAL20RP are separately listed architectures, [Bitsavers PDF](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf).
- AMD/MMI, *PAL Device Data Book*, 1988, contents and programmer support index for PAL20RS10/8/4, [PDF](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf).
- MMI, *LSI Databook*, 1985, printed pp. 5-18 onward: PAL20RS8 24(28)-pin product-term-sharing family and N/J/W/(L)/(NL) packages, [reproduced scan/OCR](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf).
- CUPL4 target geometry: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST); existing distinct 'p20rs8lcc' coded row is in [CUPL4_devices.csv](CUPL4_devices.csv).


### F529 follow-up screening — CUPL4 'f529' remains unresolved (2026-11-29)

CUPL4 lists 'f529' as 20 pins / 8 Pterms / 128 fuses / library revision 01. The Xilinx 1996 *ABEL User Guide* includes F529 in its supported-device table and gives implied clock pin 19 and implied output-enable pin 1. The ABEL-6 6.2 Standard PLD Device Kit list (January 1996) also includes F529. These records establish that F529 was a real programmable-logic device type supported by multiple development tools, but neither source identifies a manufacturer, a physical base part number, a package/order suffix, or a manufacturer JEDEC fuse map.

A fresh exact-name screen for 'F529' in PLD/programmable-logic, PAL, JEDEC and programmer contexts produced no relevant manufacturer datasheet or ordering table. Datasheet-archive exact-name results were unrelated or ambiguous. A separate exact search for 'PAL16RSP4' did not return a credible manufacturer device record, so it provides no basis to revisit the earlier near-name PAL16RP4 candidate for CUPL4 'p16rsp4'.

**Catalogue action:** no CSV change. Keep 'f529' unresolved. Do not treat ABEL/Xilinx device-type support as proof of silicon identity or use the 20/8/128 geometry to infer an order code.

Sources:
- Xilinx, *ABEL User Guide*, 1996, Appendix C, supported device types: F529, implied clock pin 19 and implied OE pin 1, [reproduced manual](https://manualzilla.com/doc/6865783/xilinx-abel-user-guide).
- Data I/O, *ABEL-6 Version 6.2 PLD and CPLD*, January 1996 device support list: F529 in the Standard PLD Device Kit, [reproduced list](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php).
- Exact-name F529 search index returned unrelated/ambiguous documents, [Datasheet Archive](https://www.datasheetarchive.com/?q=f529).
- CUPL4 target geometry: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### PAL64R32 package/order-code follow-up — CUPL4 'p64r32' remains unresolved (2026-11-29)

CUPL4 lists 'p64r32' as 84 pins / 256 Pterms / 33316 fuses / library revision 16. The MMI *LSI Databook* PAL/HAL selection table identifies the physical PAL64R32 as an 84-pin device in package 'L' (leadless chip carrier) or an 88-pin device in package 'P' (pin-grid array). Its logic diagram separately labels the 84-pin LCC and 88-pin PGA packages and shows a 32K-fuse array. The PALASM 2 manual states that the PAL64R32 pinout is specified for the 84-pin package. These manufacturer/compiler records make the 84-pin LCC physical form a strong fit for the CUPL4 target.

The MMI databook's generic ordering-code key defines 'C' as commercial temperature and 'L' as leadless chip carrier, and its example shows the field order after the device designation. Combining the PAL64R32 base designation, commercial temperature and LCC package suggests 'PAL64R32CL'. However, the device-specific PAL64R32 selection row prints only the base part number 'PAL64R32' and package options 'L,(P)'; no device-specific full ordering row explicitly prints 'PAL64R32CL'. The only separately observed exact suffix-bearing order code is 'PAL64R32CP', which is for the 88-pin PGA and therefore does not match the CUPL4 84-pin target. The Data I/O 1988 price list confirms programmer support for PAL64R32 in an 84-pin LCC programming pak, but is not a manufacturer order-code source.

**Catalogue action:** no CSV change. Keep 'p64r32' unresolved. Record 'PAL64R32CL' as a plausible code-key construction only, not as a verified order code. Do not assign 'PAL64R32CP' to the 84-pin CUPL target; it denotes the 88-pin PGA package.

Sources:
- MMI, *LSI Databook*, PAL/HAL ordering-code key (printed p. 5-16), PAL64R32 selection row (p. 5-20), PAL64R32 electrical data (pp. 5-38–5-39), and 84-pin LCC / 88-pin PGA logic diagram (p. 5-79), [scanned databook pages](https://datasheet.datasheetarchive.com/originals/scans/Scans-107/DSASCANS15-58650.pdf).
- MMI, *PALASM 2 Software*, July 1987, states PAL64R32 pinout is for the 84-pin package and lists Data I/O family pin code 2284, [Bitsavers PDF](https://www.bitsavers.org/components/mmi/palasm_pleasm/PALASM_2_Software_Jul87.pdf).
- Data I/O, *U.S. Programmer Price List & Delivery Guide*, July 1, 1988, lists a dedicated MMI PAL64R32 84-pin LCC programming pak, [PDF](https://bitsavers.trailing-edge.com/test_equipment/dataIO/brochures/Data_IO_Price_List_1988.pdf).
- Datasheet Archive PAL64R32 result shows exact distributor-listed 'PAL64R32CP' as an 88-pin ceramic PGA, [search result](https://www.datasheetarchive.com/?q=pal64r32).
- CUPL4 target metadata: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### RA5P16 / RA6P16 exact-name screen — both CUPL4 targets remain unresolved (2026-11-29)

CUPL4 target metadata from '0DEV.LST':
- 'ra5p16': 24 pins / 32 Pterms / 512 fuses / library revision 02.
- 'ra6p16': 24 pins / 64 Pterms / 1024 fuses / library revision 02.

The Data I/O ABEL-6 6.2 Standard PLD Device Kit list (January 1996) includes both RA5P16 and RA6P16, alongside related RA-family types RA5P8, RA8P4/P8, RA9P4/P8/R8 and RA10–RA13 variants. This corroborates that these are recognized programmable-logic device types in the ABEL ecosystem. A separate later reproduction of the ABEL device list repeats both identifiers, but does not add manufacturer or physical-part information.

Targeted exact-name searches for 'RA5P16' and 'RA6P16' with PLD, programmable logic, semiconductor, PAL, JEDEC and PALASM terms did not locate a manufacturer datasheet, device-specific ordering table, package drawing, compiler cross-reference to a manufacturer's base part, or manufacturer fuse map. Search results were dominated by copies of the ABEL support list or unrelated text. The 24/32/512 and 24/64/1024 library geometry alone is not sufficient to infer an orderable device or package suffix.

**Catalogue action:** no CSV change. Keep 'ra5p16' and 'ra6p16' unresolved. Do not assign a manufacturer or construct order codes from the ABEL mnemonic alone.

Sources:
- Data I/O, *ABEL-6 Version 6.2 PLD and CPLD*, January 1996, Standard PLD Device Kit list includes RA5P16 and RA6P16, [reproduced device-support list](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php).
- A separate reproduced ABEL device-list appendix also includes both RA5P16 and RA6P16, [The Art of PCB Reverse Engineering, Appendix E](https://it.scribd.com/document/838078373/The-Art-of-PCB-Reverse-Engineering-Keng-Tiong-Ng-Z-Library-1).
- Exact-name searches: no relevant manufacturer datasheet/order table located; indexed results largely reproduce the ABEL support list.
- CUPL4 metadata: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### F273 historical compiler/J EDEC evidence — orderable identity still unresolved (2026-11-29)

A newly located contemporary article, John T. McGaughey, “PLD basics: Circuit design,” *Broadcast Engineering*, April 1993, p. 16, prints a sample CUPL-like logic-description header selecting device type 'F273' and output format 'J'. The accompanying explanation explicitly says the selected type is F273, the output is JEDEC format, and the compiled result is suitable for an IC programmer. This is independent period evidence that F273 was used as a physical PLD device type in a compiler workflow that generated programmer-ready JEDEC output. It does not name the semiconductor manufacturer, a base silicon part number, package, ordering code, or fuse-map geometry. It therefore does not explain the CUPL4/CUPL32 fuse-count difference (CUPL4 2714 versus CUPL32 2698).

**Catalogue action:** no CSV change. Keep 'f273' unresolved. Treat this article as compiler/JEDEC workflow evidence only, not as manufacturer identity or an order-code source.

Source:
- John T. McGaughey, “PLD basics: Circuit design,” *Broadcast Engineering*, vol. 35, no. 4, April 1993, p. 16; F273 device selection and JEDEC ('J') output example, [full issue scan](https://www.worldradiohistory.com/Archive-Broadcast-Engineering/BE/90s/BE-1993-04.pdf).
- CUPL4 target geometry: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST); CUPL32 comparator: [CUPL32_devices.csv](../../CUPL32_devices.csv).


### PAL1016RD4 / PAL10016RD4 package-code distinction — LCC target remains unresolved (2026-11-29)

A fresh cross-check found two different kinds of evidence that must not be conflated for CUPL4 'p1016rd4lcc' (28 pins / 64 Pterms / 2056 fuses / revision 01):

- The STAG Quasar Plus 1044/1084 device-support list (Q2 2001, rev. C) explicitly lists both 'PAL1016RD4' and 'PAL10016RD4' as supported in DIP/PLCC packages, with 24/28 pin choices. This corroborates programmer support for the PLCC physical form, but the list contains only base device names and no manufacturer order-code suffix.
- Distributor-indexed records expose exact suffix-bearing strings 'PAL1016RD4WC/B+' and 'PAL10016RD4WC/A+'. Their specifications identify 24 terminals and a flatpack (QFF) package, not the 28-lead PLCC required by this CUPL4 LCC row. They cannot be assigned to 'p1016rd4lcc'.
- National's 1986 *Programmable Logic Design Guide* lists the PAL1016RD4 and PAL10016RD4 family types, but the reviewed listing does not supply a 28-lead PLCC ordering code. Previously reviewed National documentation and programmer lists likewise did not expose a manufacturer order string for that PLCC variant.

**Catalogue action:** no CSV change. Keep 'p1016rd4lcc' unresolved. In particular, do not treat the suffix-bearing 24-terminal flatpack codes as LCC codes, and do not construct a suffix for the programmer-supported PLCC form from the generic package evidence.

Sources:
- STAG, *Quasar Plus 1044 & 1084 Device Support List*, Q2 2001 Rev. C, lists PAL1016RD4 and PAL10016RD4 as DIP/PLCC, 24/28-pin devices, [PDF](https://www.darlas.gr/products/stag/dsl/quasar_p.pdf).
- National Semiconductor, *Programmable Logic Design Guide*, 1986, ECL Registered PAL family table lists PAL1016RD4 and PAL10016RD4, [PDF](https://ftpmirror.your.org/pub/misc/bitsavers/pdf/national/_dataBooks/1986_National_Programmable_Logic_Design_Guide.pdf).
- Distributor-indexed PAL1016RD4WC/B+ and PAL10016RD4WC/A+ records identify 24-terminal flatpack versions, [Vyrian PAL1016RD4WC/B+](https://www.vyrian.com/p/national-semiconductor/pal1016rd4wc-b/100127160), [Vyrian PAL10016RD4WC/A+](https://www.vyrian.com/p/national-semiconductor/pal10016rd4wc-a/100127331).
- CUPL4 target geometry: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).



### PAL20RS military-suffix package screen — M-suffixed LCC targets remain unresolved (2026-11-29)

CUPL4 still has three unresolved 28-pin M-suffixed rows:
- 'p20rs10mlcc': 80 Pterms / 3338 fuses / library revision 20.
- 'p20rs8mlcc': 80 Pterms / 3338 fuses / library revision 20.
- 'p20rs4mlcc': 80 Pterms / 3330 fuses / library revision 22.

A fresh exact-family search located distributor-indexed military order strings for the underlying PAL20RS family, notably 'PAL20RS10MJS/883B' and 'PAL20RS4MJS/883B' (also an MJS/883B listing for PAL20RS8). The PAL20RS4 listing explicitly classifies 'PAL20RS4MJS/883B' as CDIP24. The 'J' package position is consistent with the MMI package key's ceramic DIP designation; these are not 28-lead PLCC/LCC order strings. The previously documented commercial LCC codes ('PAL20RS10CNL', 'PAL20RS8CNL', 'PAL20RS4CNL') do not establish corresponding military MNL codes.

The 1985 MMI LSI databook lists PAL20RS10/8/4 as the shared-product-term registered family and shows 24(28)-pin package options, including leadless-carrier forms. The 1988 AMD/MMI programmer reference confirms PAL20RS10/8/4 as a distinct supported shared-product-term family. Neither source supplies a military 28-lead PLCC order-code row for the CUPL4 M-suffixed LCC variants. Exact searches for 'PAL20RS10MNL', 'PAL20RS8MNL' and 'PAL20RS4MNL' returned no relevant manufacturer ordering evidence.

**Catalogue action:** no CSV change. Keep 'p20rs10mlcc', 'p20rs8mlcc' and 'p20rs4mlcc' unresolved. Do not copy the MJS/883B ceramic-DIP evidence to LCC targets, and do not manufacture MNL suffixes by analogy with the commercial CNL codes.

Sources:
- MMI, *LSI Databook*, 1985, PAL I/O/function/performance chart: PAL20RS10/8/4 shared-product-term family, 24(28)-pin package options, [reproduced scan](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf).
- AMD/MMI, *PAL Device Data Book*, 1988, Programmer Reference Guide lists PAL20RS10/8/4 as a shared-product-term family, [Bitsavers PDF](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf).
- Datasheet Archive PAL20RS4 results identify 'PAL20RS4MJS/883B' as CDIP24; PAL20RS10 results list 'PAL20RS10MJS/883B', [PAL20RS4](https://www.datasheetarchive.com/?q=pal20rs4), [PAL20RS10](https://www.datasheetarchive.com/?q=pal20rs10).
- CUPL4 target metadata: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### PAL16RSP4 exact-name and architecture screen — unresolved (2026-11-29)

CUPL4 target metadata: 'p16rsp4' = 20 pins / 64 Pterms / 2176 fuses / library revision 01. The mnemonic must not be silently normalized to PAL16RP4 or PAL16RP4A.

A fresh exact-name search for 'PAL16RSP4' and 'P16RSP4' with manufacturer, datasheet, JEDEC and ordering terms did not locate a manufacturer device sheet, valid-combination table, package drawing, or fuse map. The strongest nearby primary-source evidence is MMI's 1985 *LSI Databook*, which lists PAL16RP4A as a 20-pin registered AND-OR array with programmable polarity and package options N, J, L and NL. That is a distinct printed device name ('RP4A'), not 'RSP4'; the databook's architecture description alone does not establish that CUPL4's 'p16rsp4' is the same silicon. Separately, the CUPL Programmer's Reference Guide uses 'PAL16RP4' in an example target-device list, again without an RSP4 spelling or a fuse-map equivalence. The standard PAL16RP4 family also appears in MMI/AMD documentation, but its identity cannot be promoted to the CUPL4 RSP mnemonic without a direct compiler cross-reference or matching fuse geometry.

**Catalogue action:** no CSV change. Keep 'p16rsp4' unresolved. Do not copy PAL16RP4/PAL16RP4A ordering codes or construct an 'RSP4' order number by analogy.

Sources:
- MMI, *LSI Databook*, 1985, PAL I/O/function/performance chart lists PAL16RP4A and its 20-pin package options, [reproduced scan](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf).
- Logical Devices, *CUPL Programmer's Reference Guide*, example target list names PAL16RP4 (not PAL16RSP4), [reference scan](https://www.scribd.com/document/432728307/CUPL-Reference-pdf).
- AMD/MMI, *PAL Device Data Book*, 1990, PAL16RP4 family/order-code context, [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/amd/_dataBooks/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf).
- CUPL4 target geometry: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### PAL20RSP4 28-pin LCC target — exact package identity remains unresolved (2026-11-29)

CUPL4 target 'p20rsp4lcc' is 28 pins / 64 Pterms / 2688 fuses / library revision 01. This is a separate physical target from the 24-pin 'p20rsp4' row (also 64 Pterms / 2688 fuses); matching logic geometry does not itself establish a package-specific order code.

A fresh exact-name search for 'PAL20RSP4' and 'PAL20RSP4LCC' with PLCC, LCC, ordering-information and manufacturer-datasheet terms returned no relevant manufacturer datasheet, valid-combination table, package drawing or exact order string. The earlier AMD/MMI 1988 PAL Device Data Book review identifies PAL20RS10/8/4 as the shared-product-term registered family, but does not document a PAL20RSP4 device or a 28-lead package ordering variant. It also distinguishes AmPAL20XRP devices from PAL20RS devices; neither naming family can be substituted for CUPL's 'RSP' spelling without a compiler cross-reference and matching fuse map. The existence of 28-pin LCC variants for other PAL20RS family members cannot be used to manufacture a suffix for this separate RSP target.

**Catalogue action:** no CSV change. Keep 'p20rsp4lcc' unresolved. Do not copy the 24-pin target's status or infer a 28-pin package suffix from PAL20RS family conventions.

Sources:
- AMD/MMI, *PAL Device Data Book*, 1988, identifies PAL20RS10/8/4 shared-product-term family and separately documents XRP families, [Bitsavers PDF](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf).
- Exact-name searches for PAL20RSP4/PAL20RSP4LCC with manufacturer/order/package terms: no relevant manufacturer ordering evidence located.
- CUPL4 target metadata: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### PAL10H20P8 candidate screen for CUPL4 'p1020p8' / 'p1020p8lcc' — not yet mapped (2026-11-29)

CUPL4 target rows:
- 'p1020p8': 24 pins / 32 Pterms / 1352 fuses / library revision 06.
- 'p1020p8lcc': 28 pins / 32 Pterms / 1352 fuses / library revision 06.

A more focused search surfaced a plausible ECL-family candidate that is distinct from National's similarly named TTL PAL20P8: **PAL10H20P8**, documented in MMI/AMD ECL literature. The indexed device-specific material describes 20 logic inputs (12 external plus 8 feedback), eight outputs with programmable polarity, and 32 product terms with term sharing. The 32-term count is consistent with the CUPL target's Pterms field and the ECL/20-input naming is a materially better lead than the previously screened National PAL20P8 TTL device. The AMD 1988 PAL Device Data Book Programmer Reference Guide lists PAL10H20P8 in its ECL combinatorial device family and gives a programmer family code (303A-ECL); PALASM 2 documentation also names PAL10H20P8 as a supported device type.

However, this is **not sufficient to assign an order code**. The accessible MMI/AMD records do not yet establish a direct CUPL4 mnemonic cross-reference, a complete manufacturer fuse map/QF value that can be compared with CUPL's 1352 fuses, or a reliable mapping between the 24-pin CUPL target and the 28-pin LCC target. Indexed product listings disagree in their package descriptions, and the MMI advance-information sheet / AMD product record should not be used to infer missing suffix/package combinations. No specific 28-lead LCC ordering code was verified.

National's 1990 databook confirms why the earlier PAL20P8 lead is a false friend: it places PAL20P8 in a **24-pin TTL polarity PAL** family, separate from the ECL PAL10/10016 family. Its fuse geometry and device identity cannot be transferred to CUPL's p1020p8 rows merely because of the similar string. The 1990 databook's ECL section lists PAL10/10016P8, not PAL10H20P8, so it is not the needed device-specific source.

**Catalogue action:** no CSV change. Retain both 'p1020p8' and 'p1020p8lcc' as unresolved, but record PAL10H20P8 as a high-value candidate for a future primary-source/fuse-map investigation. Do not copy National PAL20P8 or construct 24-/28-pin order codes by suffix analogy.

Sources:
- MMI, *LSI Databook*, 1986, PAL10H20P8 advance-information data sheet, indexed as a 20-input / 8-output ECL PAL with 32 shared product terms and ordering-information heading: [Datasheet Archive record](https://www.datasheetarchive.com/?q=pal10h).
- AMD, *PAL Device Data Book*, 1988, Programmer Reference Guide lists PAL10H20P8 under ECL combinatorial / ECL latched and assigns programmer family code 303A-ECL: [Bitsavers PDF](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf).
- MMI, *PALASM 2 Software*, July 1987, supported-device list and CHIP example name PAL10H20P8: [manual scan](https://www.scribd.com/document/521300944/PALASM-2-Software-Jul87).
- National Semiconductor, *Programmable Logic Devices Databook and Design Guide*, 1990, lines 1100–1116 and 9220–9265 place PAL20P8 in the separate 24-pin TTL polarity family and show its DIP/PLCC conversion: [Bitsavers PDF](https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf).
- CUPL4 target geometry: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### PAL10H20P8 — primary-source confirmation, but CUPL fuse/package mapping still open (2026-11-29)

This round strengthened the previously recorded candidate with primary manufacturer documentation:

- MMI's 1986 *LSI Databook* PAL10H20P8 advance-information sheet identifies the device as a **combinatorial ECL PAL**. It specifies 20 logic inputs (12 external, 8 feedback), 8 outputs with programmable polarity, and 32 product terms with term sharing. Its ordering-information heading prints the base designation with the selector string 'NS STD'.
- AMD/MMI's 1988 *PAL Device Handbook* independently describes PAL10H20P8 as the 10KH-compatible combinatorial programmable-polarity device, with product-term steering and 0–8 terms/output. The architecture table records 20 inputs (including feedback), 8 outputs, no flip-flops, and 6 ns propagation delay.
- The 1988 AMD *PAL Device Data Book* programmer reference groups PAL10H20P8 under ECL combinatorial devices and assigns programmer family code 303A-ECL. The 1987 MMI PALASM 2 manual lists the exact device type as supported, includes a PAL10H20P8 example CHIP declaration and an Octal Latch design example. Its Data I/O family-pin appendix lists PAL10H20PB under family code 2242; retain the manual's printed PB spelling rather than silently treating that pin-code entry as a full orderable part number.
- A manufacturer-attributed AMD datasheet record for exact order string 'PAL10H20P8NSSTD' describes a 6 ns, -4.94 V, 28-lead plastic skinny-DIP part. This is **not** a PLCC/LCC package. It therefore cannot be assigned to CUPL4's 28-pin LCC row. It also does not by itself establish the specific 24-pin physical package variant represented by CUPL4 'p1020p8'.

The 32-term architecture is consistent with both CUPL4 targets' 32-Pterm metadata. However, the evidence still does **not** provide (a) a complete manufacturer fuse map/QF value that can be compared with CUPL4's 1352 fuses, (b) a direct CUPL4 release-note/compiler cross-reference from 'p1020p8' to PAL10H20P8, or (c) a manufacturer ordering row for the 28-lead LCC package. The 24-pin and 28-pin CUPL target rows must remain distinct; package count and term count alone do not prove the mapping.

**Catalogue action:** no CSV change. PAL10H20P8 is now a well-supported primary-source candidate for 'p1020p8' and 'p1020p8lcc', but neither CUPL4 row is promoted to a confirmed device/order-code mapping. Do not assign 'PAL10H20P8NSSTD' to the LCC row: the documented package is skinny DIP. Do not synthesize a 24-pin suffix from the 'NS STD' selector key.

Sources:
- MMI, *LSI Databook*, 1986, PAL10H20P8 advance-information sheet, device features and ordering-information heading; indexed manufacturer scan: [Datasheet Archive PAL10H20P8](https://www.datasheetarchive.com/?q=pal10h).
- AMD/MMI, *PAL Device Handbook*, 1988, ECL PAL overview and architecture tables, [Bitsavers PDF](https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf), especially the ECL overview and Tables 12–15.
- AMD/MMI, *PAL Device Data Book*, 1988, Programmer Reference Guide, [Bitsavers PDF](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf).
- MMI, *PALASM 2 Software User Documentation*, July 1987, Table 1-1, example CHIP declaration, Data I/O family-pin table and Octal Latch design example, [Bitsavers PDF](https://www.bitsavers.org/components/mmi/palasm_pleasm/PALASM_2_Software_Jul87.pdf).
- AMD-attributed exact part record 'PAL10H20P8NSSTD': 6 ns, -4.94 V, 28-pin plastic skinny DIP, [Datasheet Archive PAL10H search](https://www.datasheetarchive.com/?q=pal10h).
- CUPL4 target geometry: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### PAL10H20P8 package-variant screen — 24/28-pin evidence is not an LCC order-code proof (2026-11-29)

A targeted pass over the MMI/AMD PAL10H20P8 source records clarifies the package evidence, but does not close either CUPL4 row:

- The Datasheet Archive index exposes an original MMI *LSI Data Book 1986* PAL10H20P8 scan (2 pages) and a separate AMD-attributed exact-part record for **PAL10H20P8NSSTD**, described as 6 ns, -4.94 V, **28-pin plastic skinny DIP**. The MMI record's OCR is tagged with both 24-pin and 28-pin PAL10H20P8 package searches; this corroborates that multiple physical package drawings/variants were in circulation, but the searchable index does not expose a complete device-specific order matrix distinguishing them.
- The 28-pin AMD record is explicitly skinny DIP, not a leaded chip carrier. It must not be assigned to CUPL4 mnemonic 'p1020p8lcc'. The existence of a 28-pin physical version does not mean every 28-pin target is LCC.
- The 1988 AMD programmer reference lists PAL10H20P8 under the ECL combinatorial family with programmer family 303A-ECL. The 1987 PALASM 2 manual identifies PAL10H20P8 as an exact supported device type and includes an Octal Latch example. These prove historical software/programmer recognition, not CUPL4's exact mapping or a JEDEC QF.
- No complete manufacturer fuse map/QF value has been located to reconcile the CUPL4 1352-fuse count. The 32 product-term architecture is consistent, but is not sufficient to prove the fuse-map identity.

**Catalogue action:** no CSV change. Both 'p1020p8' (24 pins) and 'p1020p8lcc' (28 pins) remain unresolved. 'PAL10H20P8NSSTD' is recorded only as a 28-pin skinny-DIP candidate string and explicitly excluded from the LCC row. No suffix/package extrapolation is permitted.

Sources:
- MMI, *LSI Data Book*, 1986, PAL10H20P8, 2-page manufacturer scan and OCR package references: [Datasheet Archive record](https://www.datasheetarchive.com/?q=pal10h).
- AMD, PAL10H20P8NSSTD, manufacturer-attributed 5-page record, 28-pin plastic skinny DIP: [Datasheet Archive exact-part listing](https://www.datasheetarchive.com/?q=pal10h).
- AMD/MMI, *PAL Device Data Book*, 1988, Programmer Reference Guide, [Bitsavers PDF](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf).
- MMI, *PALASM 2 Software User Documentation*, July 1987, supported-device table and Octal Latch example: [Scribd scan](https://www.scribd.com/document/521300944/PALASM-2-Software-Jul87).
- CUPL4 target geometry: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### PAL64R32 — 84-pin LCC package confirmed, exact order code still unproven (2026-11-29)

CUPL4 unresolved target: 'p64r32' = 84 pins / 256 Pterms / 33316 fuses / library rev16.

New source review:
- MMI 1985 LSI Databook (6th ed.) selection table identifies PAL64R32 as an 84-pin device (88-pin alternate is PGA) and lists package selectors 'L,(P)'. The accompanying package/logic material labels the 84-pin LCC and 88-pin PGA geometries separately. The table establishes the package classes, not a fully printed order-code combination.
- MMI 1986 LSI Data Book PAL64R32 device-sheet scan is indexed as a manufacturer source. Its 1986 device-family listing likewise gives 84(88) pins and L,(P) package options.
- PALASM 2 Software User Documentation (July 1987) explicitly says the PAL64R32 pinout is specified for an 84-pin package. It also documents PAL64R32 in the programmer family-pin code table as 2284, and explains JEDEC .JED file transfer to the programmer. This supports historical design/programming workflow but does not state a commercial manufacturer ordering number.
- Data I/O's July 1988 price list identifies separate programmer/test pak configurations for 'MMI PAL64R32, 84-pin LCC' and 'MMI PAL64R32, 88-pin PGA'. This independently confirms that the 84-pin LCC was a real, programmer-supported physical variant.
- A searchable distributor record shows 'PAL64R32CP' as an 88-pin ceramic PGA item. It must not be assigned to the 84-pin target. The suffix 'CL' looks plausible from the generic package selector but no device-specific manufacturer valid-combination row printing 'PAL64R32CL' was found. Do not synthesize it.

**Catalogue action:** no CSV change. 'p64r32' remains unresolved. The 84-pin LCC identity is now well-supported, but the exact commercial order code and direct CUPL4-to-manufacturer order-code mapping remain unproven. Do not copy the PGA code or infer 'CL'.

Sources:
- MMI, *LSI Databook*, 1985, 6th ed., PAL64R32 selection/package table and die configuration, scan/OCR: [Scribd scan](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf).
- MMI, *LSI Data Book*, 1986, PAL64R32 device-sheet scan: [Datasheet Archive record](https://www.datasheetarchive.com/?q=pal64r32).
- MMI, *PALASM 2 Software User Documentation*, July 1987, 84-pin pinout and programmer code 2284: [Bitsavers PDF](https://www.bitsavers.org/components/mmi/palasm_pleasm/PALASM_2_Software_Jul87.pdf).
- Data I/O, *U.S. Programmer Price List & Delivery Guide*, July 1, 1988, separate 84-pin LCC / 88-pin PGA programmer pak entries: [PDF](https://bitsavers.trailing-edge.com/test_equipment/dataIO/brochures/Data_IO_Price_List_1988.pdf).
- Distributor-indexed 'PAL64R32CP' 88-pin ceramic PGA listing: [Datasheet Archive search](https://www.datasheetarchive.com/?q=pal64r32).
- CUPL4 target geometry: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### RA5P16 / RA6P16 — ABEL support confirmed, silicon identity and order codes unresolved (2026-11-29)

CUPL4 unresolved targets:
- 'ra5p16': 24 pins / 32 Pterms / 512 fuses / library rev02.
- 'ra6p16': 24 pins / 64 Pterms / 1024 fuses / library rev02.

Evidence located:
- The ABEL-6 Version 6.2 device support list, dated January 1996, includes both exact device types 'RA5P16' and 'RA6P16' in the Standard PLD Device Kit. This is a genuine historical compiler/device-library support reference, but it does not identify a manufacturer, underlying silicon family, package drawing, pinout, JEDEC QF/fuse map, or orderable manufacturer part number.
- The same RA5P16/RA6P16 names appear in a later published appendix reproducing ABEL-supported device types. That is a secondary reproduction of the software support list, not independent manufacturer evidence.
- Targeted exact-name searches for 'RA5P16' and 'RA6P16' with PLD/PAL/GAL, datasheet, ordering, and manufacturer terms did not locate a manufacturer datasheet, device selector, valid-combination table, package drawing, or matching JEDEC map. Search results were dominated by unrelated modern part-number fragments and copied ABEL lists.

The 24-pin / 32- and 64-Pterm / 512- and 1024-fuse CUPL4 metadata is not enough to assign a generic PAL family: no matching architecture or QF evidence was found. Do not interpret 'RA' as an assumed manufacturer or architecture prefix, and do not manufacture a part number from the mnemonic.

**Catalogue action:** no CSV change. Both targets remain unresolved. The ABEL support listing is retained as historical software support evidence only; it does not satisfy the physical-device/order-code evidence threshold.

Sources:
- ABEL-6 Version 6.2, *Device Support List as of January, 1996*, Standard PLD Device Kit, exact entries RA5P16 and RA6P16: [transcribed list](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php).
- Keng Tiong Ng, *The Art of PCB Reverse Engineering*, Appendix E, secondary reproduction of supported-device names: [scan/transcription](https://www.scribd.com/document/838078373/The-Art-of-PCB-Reverse-Engineering-Keng-Tiong-Ng-Z-Library-1).
- CUPL4 target metadata: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).



### PAL22RX8A package cross-check — CUPL4 `p22rx8lcc` remains unresolved (2026-11-29)

A further check of AMD/MMI's 1988 *PAL Device Handbook* does not establish a 28-lead package for the CUPL4 target `p22rx8lcc` (28 pins / 82 Pterms / 3616 fuses / revision 05). The handbook's product overview places PAL22RX8 in the 24-pin registered TTL/CMOS PAL group and gives its 24-pin device-sheet reference (section 5, page 5-87). The same handbook's state-machine selection table lists PAL22RX8A as a registered-XOR product, but does not give a 28-pin package/order-code variant in that overview. A separate datasheet-index OCR exposes an ordering string formatted `PAL22RX8A C NS STD`; the indexed text does not establish a 28-lead PLCC package, and it is not sufficient to map that part string to this LCC target.

This reinforces the earlier distinction between the 24-pin PAL22RX8/PAL22RX8A family evidence and the CUPL4 28-pin `p22rx8lcc` library entry. Neither the device-family name nor the fact that a programmer list mentions generic PLCC support proves that this exact target's JEDEC map is the 28-pin variant. No matching manufacturer 28-lead ordering row, package drawing, or fuse-map/QF evidence was found in this pass. No code was added; keep `p22rx8lcc` unresolved and do not transfer a 24-pin PAL22RX8A order string.

Sources: AMD/MMI, *PAL Device Handbook*, 1988, product overview (24-pin registered PAL group) and state-machine device table, [PDF](https://xdevs.com/doc/HP_Agilent_Keysight/3458A/pdf/1988_AMD_PAL_Device_Handbook.pdf); DatasheetArchive OCR index for PAL22RX8A ordering text (secondary index only), [search](https://www.datasheetarchive.com/?q=pal22r).


### PC508 exact-name re-screen — no physical PLD identity established (2026-11-29)

CUPL4 unresolved target: `pc508` = 28 pins / 8 Pterms / 256 fuses / library revision 01.

A fresh exact-name pass searched the literal identifier with programmable-logic, PLD/PAL, manufacturer, datasheet, JEDEC and ordering terms. The indexed results did not produce a manufacturer device sheet, compiler cross-reference, programmer device-list entry, package drawing, fuse-map/QF record, or valid ordering table. The DatasheetArchive exact-name context search returned unrelated schematic references to a PC508 capacitor designator and unrelated part-number material; nearby search hits such as MPC508 concern an analog multiplexer, not a programmable logic device. These are false positives, not candidate mappings.

The 28-pin / 8-Pterm / 256-fuse CUPL4 metadata alone is not enough to assign a generic PROM/PAL architecture or manufacturer. No physical silicon identity or complete orderable part string is established by this pass.

**Catalogue action:** none. Keep `pc508` unresolved; no CSV change and no order-code inference. Reopen only if a primary device sheet, an exact compiler cross-reference, or a programmer record tied to a manufacturer package/order table emerges.

Sources: CUPL4 target inventory, [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST); exact-name DatasheetArchive context search [PC508](https://www.datasheetarchive.com/?q=pc508) (results reviewed as false positives only).


## F30K12 — cross-tool support reconfirmed; manufacturer identity unresolved (2026-11-29)

CUPL4 target `f30k12`: 28 pins / 72 Pterms / 7424 fuses / library revision 02.

A fresh search of the exact identifier and the shortened form `30K12` with PLD, programmable logic, semiconductor, manufacturer, datasheet, JEDEC and ordering terms returned no manufacturer device sheet, package drawing, valid-ordering table, or matching JEDEC QF/fuse-coordinate record. The useful hits resolve to historical tool-support references only:

- Data I/O ABEL-6 Version 6.2's January 1996 Standard PLD Device Kit explicitly lists `F30K12`.
- Keng Tiong Ng's *The Art of PCB Reverse Engineering*, Appendix E, reproduces `F30K12` in a list titled “Devices Supported by [ABEL]”; the book's surrounding explanation identifies ABEL 6.00 / JED2AHDL and Data I/O. This is corroboration of tool vocabulary/support, not independent manufacturer identification.

The searches did not connect `F30K12` to a silicon vendor, device family, physical package, or commercial orderable part. The CUPL4 metadata (28/72/7424) is not sufficient to infer an architecture or a vendor from the F-prefix. No candidate with a matching fuse map was established.

**Catalogue action:** none. Keep `f30k12` unresolved; no CSV change and no order-code inference. Reopen only on a manufacturer datasheet/ordering table, a direct compiler cross-reference tied to a physical device, or a matching JEDEC map.

Sources: Data I/O ABEL-6 Version 6.2 device support list, January 1996 [indexed copy](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php); Keng Tiong Ng, *The Art of PCB Reverse Engineering*, Appendix E and ABEL 6.00 JED2AHDL context [indexed copy](https://www.scribd.com/document/838078373/The-Art-of-PCB-Reverse-Engineering-Keng-Tiong-Ng-Z-Library-1); CUPL4 target inventory [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### PAL1016RD4 28-pin PLCC follow-up — package support corroborated, order code unresolved (2026-11-29)

CUPL4 target \`p1016rd4lcc\`: 28 pins / 64 Pterms / 2056 fuses / library revision 01.

A new check of STAG's Quasar Plus 1044/1084 Device Support List (Q2 2001, Rev C, page 46) explicitly lists both \`PAL1016RD4\` and \`PAL10016RD4\` with package \`DIP/PLCC\` and pin counts \`24/28\`. This is useful independent evidence that the registered ECL family was supported in a 28-pin PLCC as well as a 24-pin DIP by a commercial programmer. It strengthens the physical package case for keeping the CUPL4 28-pin target under the PAL1016RD4 family candidate; it is not a manufacturer ordering table and does not provide a suffix-bearing PLCC order number.

National's 1986 *Programmable Logic Design Guide* selection table independently lists PAL1016RD4 and PAL10016RD4 as registered ECL PAL devices, with four combinatorial and four registered outputs. The later 1993 National PLD Databook does not list these RD4 parts in its index or device-sheet contents, and no RD4-specific manufacturer ordering matrix or PLCC package code was found in the reviewed material. Previously located suffix-bearing strings \`PAL1016RD4WC/B+\` and \`PAL10016RD4WC/A+\` are documented as 24-terminal flatpacks, not 28-lead PLCCs; they must not be assigned to this LCC target.

The programmer package listing still does not establish a CUPL4 compiler-to-silicon cross-reference or a manufacturer-confirmed orderable PLCC code. Nor does it provide the target's full JEDEC QF/fuse-coordinate map. Do not construct a code by combining the generic package suffix key with the family name.

**Catalogue action:** none. Keep \`p1016rd4lcc\` unresolved; no CSV change. Reopen if a manufacturer RD4 ordering table or a device-specific order record explicitly ties a complete part number to the 28-lead PLCC.

Sources:
- STAG, *Device Support List for Quasar Plus 1044 & 1084*, Q2 2001 Rev C, p.46: [PDF](https://www.darlas.gr/products/stag/dsl/quasar_p.pdf).
- National Semiconductor, *Programmable Logic Design Guide*, 1986, selection table: [PDF](https://ftpmirror.your.org/pub/misc/bitsavers/pdf/national/_dataBooks/1986_National_Programmable_Logic_Design_Guide.pdf).
- National Semiconductor, *Programmable Logic Devices Databook and Design Guide*, 1993 edition: [PDF](https://bitsavers.trailing-edge.com/components/national/_dataBooks/1993_National_Programmable_Logic_Devices_Databook_and_Design_Guide.pdf).
- CUPL4 target inventory: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


## Altera EP1200 — 40-pin architecture corroborated; order code unresolved (2026-11-29)

CUPL4 target EP1200: 40 pins / 236 Pterms / 15146 fuses / library revision 03.

A review of Altera's own US patent 4,609,986, *Programmable logic array device using EPROM technology*, provides a strong device-identity/architecture cross-check: it explicitly names the Altera EP1200, calls it a 40-pin device, and specifies 236 product terms, 28 fixed sum terms, 28 D flip-flops, and 24 outputs. The 40-pin and 236-Pterm figures match the CUPL4 0DEV.LST entry. This corroborates the EP1200 physical-device identity and core library metadata, but the patent is not an ordering document and contains no commercial suffix/package ordering matrix.

A new check of Altera's September 1988 *User-Configurable Logic Databook* is also informative. Its alphanumeric product index and device-selector/datasheet contents enumerate the EP-series devices documented in that edition, including EP1210, but do not list EP1200 as a current device datasheet entry. The only occurrence of the string EP1200 in the searchable text is in the trademark/legal front matter. The book's general ordering-information appendix therefore cannot be used to infer an EP1200-specific valid order string from the current product suffix conventions.

A reseller listing offers EP1200-ES and describes a 40-pin ceramic 600-mil DIP, but this is secondary sales evidence, not an Altera manufacturer order table or a device-specific manufacturer drawing. It does not establish whether -ES is a valid production order code, a sample/engineering suffix, or how the target library's 40-pin mapping relates to any alternate package. Do not add EP1200-ES to the catalogue on this evidence alone.

Previously checked programming evidence (Altera PLE-12/PLE3-12 hardware references and programmer lists) shows that the EP1200 was a programmable device, but does not supply a manufacturer order code. No complete EP1200 JEDEC QF/fuse-coordinate map matching CUPL4's 15146-fuse accounting was located in this pass.

**Catalogue action:** none. Keep EP1200 unresolved; no CSV change. Reopen if an Altera/Intel manufacturer device sheet, valid-ordering table, or manufacturer-authenticated order record establishes the exact suffix and package. Do not infer EP1200-ES from the reseller listing or copy EP1210 suffix conventions.

Sources:
- Altera, US Patent 4,609,986, *Programmable logic array device using EPROM technology*: [Google Patents](https://patents.google.com/patent/US4609986A).
- Altera, *User-Configurable Logic Databook*, September 1988, front-matter index and device selector guide: [Bitsavers PDF](https://bitsavers.org/components/altera/_dataBooks/1988_Altera_Data_Book.pdf).
- Secondary reseller listing for EP1200-ES (candidate only, not accepted as manufacturer evidence): [Electronics Surplus](https://www.electronicsurplus.com/altera-ep1200-es-programmable-logic-device-pulls-clean).
- CUPL4 target inventory: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### MMI PAL20RS M-suffix / military-ordering cross-check — LCC variants remain unresolved (2026-11-29)

A targeted follow-up examined whether CUPL4's three unresolved M-suffixed targets could safely inherit the commercial PAL20RS LCC order codes with a military temperature/package suffix:

- `p20rs10mlcc`: 28 pins / 80 Pterms / 3338 fuses / library revision 20.
- `p20rs8mlcc`: 28 pins / 80 Pterms / 3338 fuses / library revision 20.
- `p20rs4mlcc`: 28 pins / 80 Pterms / 3330 fuses / library revision 22.

The MMI 1985 *LSI Databook* general ordering key defines `C` as commercial and `M` as military, and its PAL20RS10/RS8/RS4 product table lists 24(28)-pin variants with L/NL package options. The later MMI 1988 PAL20RS10 Series device sheet gives a commercial ordering example (`PAL20RS10CNS`) and documents the NL 28-pin plastic leadless-chip-carrier package. These sources establish that commercial `CNL` codes exist for the family; they do not print a military `MNL` valid-combination row for these three devices.

A search-indexed distributor catalogue does show `PAL20RS10MJS/883B`, a military-screened ceramic skinny-DIP variant, while the exact-string searches for `PAL20RS10MNL`, `PAL20RS8MNL`, and `PAL20RS4MNL` returned no corroborating manufacturer ordering record. The MJS item cannot be reassigned to the 28-pin LCC package. In addition, the 1990 AMD *PAL Device Data Book* (which incorporates former MMI products) has no PAL20RS10/RS8/RS4 device-sheet entry in its complete alphanumeric contents; it therefore supplies no later manufacturer confirmation of military LCC combinations.

This evidence does not establish that the CUPL mnemonic's embedded `M` means military grade, nor that an `MNL` string is a valid orderable combination. Even if that interpretation is plausible, constructing it from a generic suffix key would exceed the project's evidence threshold.

**Catalogue action:** no CSV change. Keep all three M-suffixed LCC rows unresolved. Do not copy the existing commercial `PAL20RSxCNL` codes or synthesize `PAL20RSxMNL`. Reopen only if a manufacturer valid-combinations table or manufacturer-authenticated order record explicitly ties the military PAL20RS device to the NL LCC package and the CUPL M-suffixed target.

Sources:
- MMI, *LSI Databook*, Sixth Edition, 1985, PAL ordering key and PAL20RS10/RS8/RS4 package selection table: [archival scan](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf).
- MMI, *PAL Device Data Book*, 1988, PAL20RS10 Series ordering information and NL package definition: [Bitsavers PDF](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf).
- Search-indexed distributor listing for `PAL20RS10MJS/883B` and family order-code results: [Datasheet Archive PAL20RS10](https://www.datasheetarchive.com/?q=PAL20RS10).
- AMD, *PAL Device Data Book*, 1990, complete contents/index (no PAL20RS10/RS8/RS4 device-sheet entry): [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf).
- CUPL4 target inventory: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


### PAL64R32 84-pin LCC — manufacturer package/programming cross-check; order code unresolved (2026-11-29)

A focused follow-up compared the 84-pin CUPL4 target against the MMI PAL64R32 device literature and the already-coded 88-pin PGA sibling:

- CUPL4 `p64r32`: 84 pins / 256 Pterms / 33316 fuses / library revision 16.
- CUPL4 `p64r32pga`: 88 pins / 256 Pterms / 33316 fuses / library revision 16; existing code `PAL64R32CP`.

**Manufacturer device/package evidence.** MMI's 1985 *LSI Databook*, sixth edition, lists PAL64R32 as an 84(88)-pin device with package selectors `L,(P)`; the package section separately identifies the 84-square-LCC class and the 88-pin PGA alternative. Its PAL64R32 logic diagram is explicitly captioned 84 PIN LCC (88 PGA). This is a device-specific manufacturer source for the physical package split, not merely a generic programmer capability. The 1986 MMI LSI Data Book PAL64R32 scan is separately indexed under Monolithic Memories and confirms that a device-specific manufacturer sheet exists.

**Programming/tool corroboration.** MMI's July 1987 *PALASM 2 Software User Documentation* states that the PAL64R32 pinout is specified for an 84-pin package, gives the MMI Data I/O programmer family pin code 2284, and documents transfer of generated JEDEC `.JED` files to the programmer. Data I/O's July 1988 price list separately identifies advanced programming/test pak model `350A-023-A+` for “MMI PAL64R32, 84-pin LCC” and `350A-023-B+` for “MMI PAL64R32, 88-pin PGA”. Together these sources establish that the 84-pin LCC was a real, distinct and historically programmable physical variant.

**Order-code boundary.** The exact distributor-indexed part `PAL64R32CP` is described as an 88-pin ceramic PGA and agrees with the already-coded CUPL4 `p64r32pga` row. No manufacturer valid-combination table or manufacturer-authenticated order record was located for the 84-pin LCC. The MMI selection table's generic `L` package selector is not itself a complete orderable part string; `PAL64R32CL` would be a constructed candidate, not an evidenced manufacturer order code. It is therefore not added to `p64r32`.

**Catalogue action:** no CSV change. Keep `p64r32` unresolved. Preserve the existing `PAL64R32CP` only on the 88-pin `p64r32pga` row. Do not copy the PGA code to the LCC row or synthesize an `L` suffix into a full order code. The physical LCC identity and programmer support are well established; the exact LCC orderable string remains open.

Sources:
- MMI, *LSI Databook*, Sixth Edition, 1985, PAL64R32 selector/package information and 84-pin LCC logic diagram, [archival scan](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf).
- MMI, *LSI Data Book*, 1986, PAL64R32 device-specific scan, [Datasheet Archive manufacturer record](https://www.datasheetarchive.com/?q=pal64r32).
- MMI, *PALASM 2 Software User Documentation*, July 1987, 84-pin pinout and Data I/O family pin code 2284, [Bitsavers PDF](https://www.bitsavers.org/components/mmi/palasm_pleasm/PALASM_2_Software_Jul87.pdf).
- Data I/O, *U.S. Programmer Price List & Delivery Guide*, July 1, 1988, models 350A-023-A+ (84-pin LCC) and 350A-023-B+ (88-pin PGA), [PDF](https://bitsavers.trailing-edge.com/test_equipment/dataIO/brochures/Data_IO_Price_List_1988.pdf).
- Distributor-indexed MMI `PAL64R32CP` listing, identified as 88-pin ceramic PGA, [Datasheet Archive search](https://www.datasheetarchive.com/?q=pal64r32).
- CUPL4 target inventory: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST); current CUPL4 master row: [CUPL4_devices.csv](CUPL4_devices.csv).


### CUPL4 `p16sp8` — historical 16SP8 name found; manufacturer and order code remain unverified (2026-11-29)

CUPL4 master target metadata: `p16sp8` = 20 pins / 64 Pterms / 2168 fuses / library revision 01.

A targeted search for `PAL16SP8`, `16SP8`, manufacturer, datasheet, JEDEC and fuse-count variants did not locate a manufacturer-authenticated device sheet, ordering table, package drawing, or JEDEC QF/fuse map tied to the CUPL4 record.

A 2005 UNAM engineering thesis includes a historical PLD comparison table that lists a device simply as `16SP8`, with 16 maximum inputs, eight outputs, programmable product-term distribution, a product-term distribution pattern shown as `7, 3(7/7), 7`, and a 1986 introduction year. The thesis text also describes product-term steering as a feature of some PALs, using 16SP8 and 20S10 as examples. This is a useful historical architecture lead, but it does not identify a manufacturer or commercial ordering code, and it does not provide a package pinout or fuse map. Its tabulated term distribution cannot be equated to CUPL's 64-Pterm / 2168-fuse library record without a primary device sheet.

The 1981/1982 MMI Bipolar LSI Databook's PAL product-selection table includes PAL16P8, PAL16R8, PAL16R6, PAL16R4, PAL16X4 and PAL16A4, but no 16SP8 entry. The 1985 MMI LSI Databook full-text search likewise returned no 16SP8 occurrence. This does not exclude a later product or another manufacturer; it only means those MMI editions do not supply the required identification. AMD/MMI 1990 PAL ordering documentation covers PAL16L8/R8/R6/R4, not a 16SP8 valid-combination row, and cannot be used to manufacture a suffix pattern for this target.

**Catalogue action:** no CSV change. Keep `p16sp8` unresolved. Do not equate the historical generic 16SP8 architecture reference with a manufacturer part, and do not synthesize a `PAL16SP8...` order code from the generic PAL suffix rules. Reopen if a manufacturer datasheet, device-specific order table, exact JEDEC fuse map, or compiler cross-reference connects the CUPL4 20-pin / 64-Pterm / 2168-fuse target to a physical device.

Sources:
- UNAM, *Control de un brazo robótico utilizando un FPGA*, 2005, historical PLD comparison table and product-term steering discussion, [institutional thesis PDF](https://tesiunamdocumentos.dgb.unam.mx/pd2005/0602277/0602277.pdf).
- MMI, *Bipolar LSI Databook*, Fourth Edition (1982), PAL product selection and ordering conventions, [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/mmi/_dataBooks/1981_MMI_Biploar_LSI_Databook_4ed.pdf).
- MMI, *LSI Databook*, Sixth Edition (1985), PAL ordering key and product index, [archival scan](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf).
- AMD/MMI, *PAL Device Data Book*, 1990, commercial valid-combination tables for PAL16L8/R8/R6/R4, [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf).
- CUPL4 target inventory: [0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST).


## CUPL4 mnemonic-prefix architecture classification: EP and G (2026-11-29)

The Logical Devices *CUPL Programmer's Reference Guide*, Table 2.1, explicitly defines the CUPL/CSIM device-mnemonic prefixes:
- `EP` = Erasable Programmable Logic Device (EPLD).
- `G` = Generic Array Logic (GAL).

The same table distinguishes these from ambiguous prefixes: `F` is used for several different families (FPLA, FPGA, FPLS and FPSG), while `P` is used for PAL, PLD and PEEL. Therefore this classification deliberately changes only `EP` and `G` prefixes; it does not infer a single architecture for all `F` or `P` targets.

Applied to the 340-target CUPL4 inventory:
- 10 `EP` targets are now classified as `epld`: `ep300`, `ep312`, `ep320`, `ep324`, `ep600`, `ep600lcc`, `ep900`, `ep900lcc`, `ep1200`, `ep1800`.
- 33 `G` targets are now classified as `gal`: `g16v8`, `g16v8ma`, `g16v8ms`, `g16v8s`, `g18v10`, `g16v8a`, `g16v8as`, `g16z8`, `g16z8s`, `g16z8ma`, `g16z8ms`, `g20v8`, `g20v8ma`, `g20v8ms`, `g20v8s`, `g20v8a`, `g20v8as`, `g22v10`, `g6001`, `g20ra10`, `g26cv12`, `g16z8lcc`, `g16z8malcc`, `g16z8mslcc`, `g16z8slcc`, `g20v8lcc`, `g20v8malcc`, `g20v8mslcc`, `g20v8slcc`, `g20v8alcc`, `g20v8aslcc`, `g22v10lcc`, `g6001lcc`.

The classification is based on the compiler's explicit mnemonic-prefix definitions, not on guessed manufacturer identities or order-code suffixes. Package suffixes such as `lcc` do not change the family classification. The unresolved `ep1200` remains unresolved for ordering purposes even though its architecture family is now known. The existing `ra5p16` and `ra6p16` `bipolar-prom` classification remains unchanged.

Source: Logical Devices, *CUPL Programmer's Reference Guide*, section 2.1, Table 2.1, printed page 74, [USC-hosted PDF](https://ece-classes.usc.edu/ee459/library/documents/CUPL_Reference.pdf). The table also documents the ambiguity of `F` and `P` prefixes, which is why those were not classified in this pass.


### PAL10H20P8 ECL architecture confirmation; order-code package mismatch remains (2026-11-29)

A fresh examination of AMD/MMI's 1988 *PAL Device Handbook* strengthens the identity of the CUPL4 `p1020p8` family beyond the earlier candidate-only note:

- Table 13 explicitly defines ECL PAL architecture code `P` as **combinatorial, programmable polarity**, with `PAL10H20P8` as its example.
- The accompanying 10KH-compatible device table lists `PAL10H20P8` as a 20-input (including feedback), 8-output, zero-flip-flop device, with product-term steering and 6 ns propagation delay.
- The 1988 AMD programmer-reference section places `PAL10H20P8` under the **24-pin and MegaPAL device families**, in the ECL combinatorial group. This supports the 24-pin CUPL4 row's family-level interpretation; it is not itself a manufacturer ordering table.
- The CUPL4 `0DEV.LST` rows remain `p1020p8` = 24 pins / 32 Pterms / 1352 fuses and `p1020p8lcc` = 28 pins / 32 Pterms / 1352 fuses. The manufacturer handbook's product overview and the archived device-sheet OCR support the 32-term combinatorial ECL architecture, but the handbook text examined here does **not** state a JEDEC QF value of 1352. Therefore the fuse-count agreement is not independently proven by a manufacturer QF/fuse-map.

**Order-code/package boundary.** The AMD-attributed exact ordering string `PAL10H20P8NSSTD` is indexed with the package description **28-pin plastic skinny DIP**. That is neither the CUPL4 24-pin `p1020p8` target nor the 28-pin LCC/PLCC `p1020p8lcc` target. A 28-pin skinny DIP must not be relabeled as an LCC merely because both have 28 leads. The 1988 programmer guide's 24-pin family listing confirms that the base device was supported in the 24-pin family, but the material found does not establish a valid 24-pin order-code string such as a guessed `N`-package variant. No exact 28-pin LCC ordering row was found either.

**Catalogue decision:** no CSV change. Both `p1020p8` and `p1020p8lcc` remain unresolved for order-code purposes. Do not add `PAL10H20P8NSSTD` to either row, and do not synthesize a 24-pin package suffix. The earlier National `PAL20P8` false-positive remains rejected: it is a separate TTL polarity PAL with a different fuse map. The new AMD evidence is useful family/architecture corroboration, but does not close either physical package's ordering gap.

Sources:
- AMD/MMI, *PAL Device Handbook*, 1988, ECL PAL architecture Table 13 and 10KH device Table 14 (printed pp. 1-15–1-16), plus the programmer-reference family table (printed pp. 3-86–3-91), [manufacturer handbook scan](https://xdevs.com/doc/HP_Agilent_Keysight/3458A/pdf/1988_AMD_PAL_Device_Handbook.pdf).
- AMD, *PAL10H20P8 Combinatorial ECL PAL Device*, device-specific sheet/order-code OCR (`PAL10H20P8 NS STD`, 32 product terms with term sharing), [archived scan index](https://www.datasheetarchive.com/?q=pal10h).
- AMD-attributed exact part record `PAL10H20P8NSSTD`, listed as 28-pin plastic skinny DIP, [archived manufacturer record](https://www.datasheetarchive.com/datasheet/PAL10H20P8NSSTD/Advanced-Micro-Devices).
- CUPL4 target metadata: [`apps_extracted/CUPL4/0DEV.LST`](../../apps_extracted/CUPL4/0DEV.LST).


### PAL22RX8 28-pin LCC target screen (2026-11-29)

The CUPL4 unresolved target `p22rx8lcc` is 28 pins / 82 Pterms / 3616 fuses / library revision 05. The relevant historical device is PAL22RX8 / PAL22RX8A, but the available manufacturer and programming references do not establish the 28-lead LCC variant:

- AMD/MMI's 1988 *PAL Device Handbook* explicitly lists PAL22RX8 as a **24-pin TTL registered-XOR PAL** (28.5 MHz, 210 mA) in its 24-pin device table. The Programmer Reference Guide lists PAL22RX8A in the 24-pin/MegaPAL device family. These are positive evidence for the 24-pin device family, not a 28-pin package.
- PALASM 2 (July 1987) explicitly supports PAL22RX8 and gives it Data I/O programmer family pin code 2278. Its device support list and pin-code table do not identify a 28-pin LCC variant. This demonstrates historical programming-tool support for the base 24-pin PAL22RX8, not for the CUPL4 LCC row.
- The 1988 AMD device handbook's registered-XOR entry is PAL22RX8A; the available ordering/programmer excerpts do not provide a valid manufacturer order-code row for a 28-lead PLCC/LCC package.
- CUPL4's 28-pin / 82-Pterm / 3616-fuse metadata is not a manufacturer fuse-map match. No manufacturer QF=3616 statement, 28-lead package drawing, or exact LCC ordering table was found in this screen.

**Catalogue decision:** no CSV change. Keep `p22rx8lcc` unresolved. Do not copy a 24-pin PAL22RX8/PAL22RX8A code into the 28-pin row, and do not synthesize an LCC suffix from the base family name. Reopen only if a manufacturer datasheet or valid-combination table explicitly ties a 28-lead LCC part to the matching CUPL4 fuse map.

Sources:
- AMD/MMI, *PAL Device Handbook*, 1988, 24-pin device selector and Programmer Reference Guide, [Bitsavers-hosted manufacturer handbook](https://xdevs.com/doc/HP_Agilent_Keysight/3458A/pdf/1988_AMD_PAL_Device_Handbook.pdf).
- MMI, *PALASM 2 Software*, July 1987, device support table, PAL22RX8 special syntax, and Data I/O family pin-code table, [Bitsavers PDF](https://www.bitsavers.org/components/mmi/palasm_pleasm/PALASM_2_Software_Jul87.pdf).
- CUPL4 target metadata: [`apps_extracted/CUPL4/0DEV.LST`](../../apps_extracted/CUPL4/0DEV.LST).


### ABEL 6.2 cross-tool screen of unresolved CUPL4 targets (2026-11-29)

A cross-check was made against the published Data I/O *ABEL-6 Version 6.2 PLD and CPLD* device-support list (dated January 1996). The list distinguishes its Standard PLD Device Kit from separate Atmel and Altera device kits. It is a compiler/device-library support inventory, not a semiconductor manufacturer's ordering catalogue.

Exact mnemonic overlaps with the current CUPL4 unresolved inventory include:
- `f273` / `F273`
- `f30k12` / `F30K12`
- `f529` / `F529`
- `p20rs4` / `P20RS4`
- `p20rs8` / `P20RS8`
- `ra5p16` / `RA5P16`
- `ra6p16` / `RA6P16`

The ABEL list also contains `P20RS10`, which is relevant family-level corroboration for the MMI PAL20RS family, but is not an exact match for the three CUPL4 M-suffixed LCC rows (`p20rs10mlcc`, `p20rs8mlcc`, `p20rs4mlcc`). It contains `P22RX8A`, but that is not an exact match for CUPL4's `p22rx8lcc`; the suffix and package cannot be discarded. Similarly, `P508` is not an exact mnemonic match for `pc508` and is not treated as an alias.

This cross-tool list adds historical evidence that the exact base mnemonics above appeared in another programmable-logic development environment. It does **not** identify manufacturers, package variants, fuse-map totals, or orderable part numbers. In particular, it does not resolve any of the CUPL4 package-specific or fuse-count discrepancies. No order codes are inferred from this list.

**Catalogue decision:** no CSV change. The 30 unresolved rows remain unresolved. Record this as cross-tool corroboration only; do not convert ABEL mnemonic similarity into manufacturer identity or package equivalence.

Source: Data I/O, *ABEL-6 Version 6.2 PLD and CPLD*, “Device Support List as of January, 1996,” [published reprint](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php). The source is a reprint rather than a manufacturer-hosted original, so its evidentiary use is limited to the displayed tool-support list.


### Exel 78C800 / CUPL4 XL78C800: ERASIC classification confirmed (2026-11-29)

The 1991 Data I/O *Wall Chart of Programmable Devices* lists manufacturer **EXEL**, device **78C800**, part type **ERASIC**, in both a **24-pin DIP** and a **28-pin PLCC**. The chart explicitly identifies the 24-pin DIP as an available physical package and shows programming-tool support columns including ABEL and multiple Data I/O programmer families. Separately, the CUPL4 release notes' “New Device Architectures” section explicitly maps **Exel XL78C800** to CUPL4 mnemonic `xl78c800`. Read together, the compiler release-note mapping and the contemporaneous Data I/O device chart support classifying the CUPL4 target as an **ERASIC**; the 24-pin DIP package in the chart agrees with CUPL4's 24-pin target record (66 Pterms / 6400 fuses / library rev01).

The chart uses the base device spelling `78C800`, while the CUPL4 release notes use `XL78C800`. This is sufficient for the family-level architecture classification in the context of the explicit CUPL4 mapping, but it is **not** a manufacturer ordering table and does not provide an exact commercial orderable code. The Data I/O chart's family/product and programmer pinout codes are programming-support metadata, not order codes. No speed/temperature/package suffix is inferred.

**Catalogue action:** set `xl78c800.arch = erasic`. Keep `order_codes` empty and retain the target in the unresolved-order-code view. The 28-pin PLCC row in the Data I/O chart is not a separate CUPL4 target here and must not be used to invent an LCC mnemonic or code. This supersedes the earlier follow-up's overly cautious “identity not established” wording: architecture family and 24-pin package are now supported; exact order code remains unresolved.

Sources:
- Data I/O, *The 1991 Wall Chart of Programmable Devices*, table rows for EXEL 78C800, ERASIC, 24-pin DIP and 28-pin PLCC, [Bitsavers mirror PDF](https://ftpmirror.your.org/pub/misc/bitsavers/test_equipment/dataIO/wall_chart/1991_DIO_Wall_Chart.pdf), table around printed pp. 30–31; searchable extract at [lines 2201–2236](https://ftpmirror.your.org/pub/misc/bitsavers/test_equipment/dataIO/wall_chart/1991_DIO_Wall_Chart.pdf).
- CUPL4 release notes, “New Device Architectures”: Exel XL78C800 -> `xl78c800` (repository source).
- CUPL4 device metadata: [`apps_extracted/CUPL4/0DEV.LST`](../../apps_extracted/CUPL4/0DEV.LST).


## p7c331 revision-04 fuse-count correction resolves CUPL32 inheritance gate (2026-11-29)

The original CUPL4 4.0a release notes (`apps_extracted/CUPL4/README`, “Mnemonic Revision Changes”) explicitly state: **“p7c331 rev 04 — Corrected total number of fuses.”** The two source inventories show the exact revision transition:

- CUPL 3.2 `apps_extracted/CUPL/0.LST`: `p7c331`, rev03, 28 pins, 11935 fuses, 216 Pterms.
- CUPL 4 `apps_extracted/CUPL4/0DEV.LST`: `p7c331`, rev04, 28 pins, 11934 fuses, 216 Pterms.

This is not an unexplained difference between two device identities: CUPL4's own release notes explicitly identify the rev04 change as a correction to the fuse total. Mnemonic, physical pin count and Pterms remain identical. The previous one-fuse discrepancy investigation had no such release-note evidence available and therefore correctly withheld inheritance at that time; the new primary compiler-source statement now resolves why the strict fuse-equality transfer gate failed.

The CUPL32 canonical master contains the already audited EPLD order-code list for the exact `p7c331` mnemonic: 26 codes, copied verbatim to CUPL4. This includes CY7C331-20HC/-20JC/-20PC/-20WC; commercial and military 25 ns variants; and the documented 30 ns and 40 ns military variants. No new suffix or part number was generated. CUPL32 classifies the exact same target mnemonic as `EPLD`, so CUPL4's architecture field is also set to `epld`.

**Catalogue action:** `p7c331` now has `arch=epld` and the 26 exact inherited codes. Its CUPL4 physical/library metadata remains unchanged at 28 pins / 216 Pterms / 11934 fuses / revision 04. This is a documented revision-correction exception to the initial exact-fuse transfer gate, not a general permission to ignore fuse mismatches. Other mismatched targets, notably `f273`, remain excluded absent comparable compiler-source evidence.

**Updated catalogue count:** 311 coded / 29 unresolved (340 total). The initial transfer report of 273 inherited rows and the earlier 310/30 status remain historical snapshots; this update adds one justified inherited row.

Sources: CUPL4 release notes and device inventory in this repository; CUPL32 canonical master and source inventory in this repository. The historical CY7C331 device-specific ordering evidence is retained in the CUPL32 catalogue research record and is reused verbatim, not re-asserted as a new CUPL4 manufacturer discovery.


## CUPL4 binary device-library cross-check of unresolved mnemonics (2026-11-29)

The binary compiler libraries were inspected directly rather than relying only on their file names or the text target listing. Each library begins with a Logical Devices library header/copyright string and contains repeated opaque binary records with embedded device mnemonic strings. Matching those strings against the current `CUPL4_devices_without_order_codes.csv` shows that **all 29 unresolved mnemonics occur in at least one CUPL4 binary device library**:

| Library | Exact unresolved mnemonic strings |
|---|---|
| `PLD20.DL` | `f529`, `p16rsp4`, `p16rsp6`, `p16rsp8`, `p16sp8` |
| `PLD24.DL` | `f273`, `p1020p8`, `p20rsp4`, `p20rsp6`, `p20rsp8`, `xl78c800` |
| `PLD28.DL` | `f30k12`, `p1020rp4`, `pc508` |
| `PLD28SMT.DL` | `p1016rd4lcc`, `p1020p8lcc`, `p20rsp4lcc`, `p20rsp6lcc`, `p20rsp8lcc`, `p22rx8lcc`, `p20rs10mlcc`, `p20rs4mlcc`, `p20rs8mlcc` |
| `PLD40.DL` | `f501`, `f502`, `ep1200`, `p64r32` |
| `PLD44SMT.DL` | `f502`, `p64r32` |
| `PROMS.DL` | `ra5p16`, `ra6p16` |

A mnemonic may occur in multiple files, so the table is a file-membership cross-check, not a unique device count per library. The binary records' surrounding bytes are opaque in this inspection; no manufacturer order strings, package suffixes, complete fuse coordinates or JEDEC QF maps were extracted. The library filenames are not treated as package proof, and no data from them overrides the physical pin/Pterms/fuse/revision fields in `0DEV.LST`.

**Catalogue decision:** no CSV change. This first-party compiler-library check corroborates that the 29 unresolved mnemonic records are embedded in CUPL4's own device libraries, but it does not identify the physical manufacturer part or close any order-code gap. Keep all 29 unresolved. The current count remains **311 coded / 29 unresolved / 340 total**.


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
