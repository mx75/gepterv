# ABEL4 research handoff

- Date: 2026-11-29
- Branch: `main`
- Scope: ABEL4 only

## Current state

Initial repository reconnaissance completed. The primary source candidate is `apps_extracted/DATAIO/LIB4/DEVICES.TXT`, a fixed-width text database. The repository's exporter script documents and validates its expected source counts and field offsets. The source contains target mnemonic, family, package/pin combination, vendor, part designation and status fields. The meaning of status codes is not yet established.

ABEL4 library file `ABEL4LIB.INC` identifies library VERSION 4.30. `ABEL4PLD.DEV` exists but could not be decoded through the UTF-8-only file-fetch path, so its contents remain unread.

## Avoid repeating

- Do not repeat initial tree discovery or re-read the exporter script as if its fixed-width layout were uninvestigated.
- Do not bulk-search manufacturer ordering codes yet.
- Do not assume the status letters indicate order-code confidence or lifecycle without evidence.

## Next task

Inspect the device selector (`ABEL4PLD.DEV`, `DEVICES/`, `DBASE/`) and reconcile it against `DEVICES.TXT`'s target mnemonic inventory. Identify whether the list represents selectable compiler targets, library aliases or other device distinctions. Establish target-list extraction/validation before order-code research.

## CI

Initial check of the latest 30 repository Actions runs did not reveal a run for `abel4-device-export.yml`. The exporter workflow file exists. CI status remains unverified; check the workflow-specific runs next.


## 2026-11-29 — selector investigation update

- Inspected `DEVICES/DEVSEL.VER`: selector data release marker is 5.2 for MS-DOS; this is distinct from ABEL4LIB.INC version 4.30.
- Inspected `DEVICES/ABELSEL.MNU`: mixed text/binary manufacturer menu resource, not a plain target list.
- Inspected `DEVICES/DEVSEL.DBD`: VISTA database dictionary (V3.00) with fields for device name, part/manufacturer IDs, pin nodes and architecture/logic properties.
- Populated selector data files are binary: D02 (88,494 bytes; header value 335), D03 (5,208 bytes; header value 25), K01 (1,057,724 bytes; header value 1016). These header values are not interpreted as target counts.
- `DEVICES/DEVSEL.D01` is empty; DBASE-side DEVSEL files are small VISTA 3.10 metadata/stub-like files. Relationship unresolved.
- `ABEL4PLD.DEV` is 265,212 bytes and begins with text `252388`, followed by binary-looking data; decoding unresolved.
- The selector records cannot yet be reconciled to the 264 mnemonic inventory from DEVICES.TXT. Do not claim GUI-selectable target support until the binary selector records are decoded.
- Latest five Actions runs at start of this work were CUPL4 validations (all completed/success); no ABEL4 export run was present.
- Detailed observations: `tools/abel4_catalog/selector-investigation-2026-11-29.md`.

### Next concrete task

Identify/decode the VISTA selector database and the ABEL4PLD.DEV binary format, then crosswalk decoded selector records to DEVICES.TXT's 264 target mnemonics. Do not repeat initial source-tree discovery, DEVICES.TXT parser inspection, or the selector-file header inventory. Do not begin bulk manufacturer ordering-code searches yet.


## 2026-11-29 — BDS source discovery

- Found the readable original selector build inputs under `apps_extracted/DATAIO/LIB4/BDS/`: `ARCH.BDS` plus 22 manufacturer BDS files.
- `DEVICES/DEVSEL.D03` contains explicit `DEVBLD.EXE` / `DEVMRG.EXE` build-log references to `LIB4\BDS\ARCH.BDS` and manufacturer BDS files, targeting `LIB4\DEVICES`.
- Manufacturer `$C2` records provide part, type, technology, package, internal `devname`, pin count, family/pinout and other data. First-pass count: 4,635 `$C2` records across 22 manufacturer files.
- `ARCH.BDS` provides `$HARDWIRE` definitions, architecture `$C2` records and 13 `$ALIAS` directives. Example: `$ALIAS MACH110_GEN MACH110A MACH110`.
- BDS internal device names and architecture aliases are not always literal matches for the 264 compiler mnemonics in `DEVICES.TXT`; a real crosswalk is required.
- Corrected earlier binary size interpretation: `DEVICES/DEVSEL.D01` is 1,694,720 bytes in the Git tree, not empty. The fetch endpoint returned an empty payload for this large binary file. Other corrected sizes: D02 87,040; D03 5,120; K01 1,040,384; ABEL4PLD.DEV 260,862 bytes.
- Detailed evidence: `tools/abel4_catalog/bds-source-investigation-2026-11-29.md`.

### Next task

Implement a parser for manufacturer `$C2` rows and `ARCH.BDS` `$HARDWIRE`, `$ALIAS`, and architecture `$C2` records, then create a target-to-device crosswalk report against `DEVICES.TXT`. Preserve unresolved aliases and `NO_ABEL` records. Do not repeat initial tree discovery, VISTA header inspection, or the initial fixed-width parser inspection. Do not bulk-search ordering codes yet.


## 2026-11-29 — BDS parser and initial crosswalk implementation

- Added `tools/abel4_catalog/parse_bds_sources.py`: parses all 22 manufacturer BDS files, `ARCH.BDS` and the verified compiler target field in `DEVICES.TXT`.
- Parses 19-token `$C2` rows, continued `$HARDWIRE` vectors and canonical/member `$ALIAS` pairs. Preserves the special `$ALIAS NO_ABEL` sentinel.
- Exports manufacturer parts, architecture records, hardwire vectors, aliases, target crosswalk and unmatched target report under `build/abel4_bds/`.
- Crosswalk distinguishes literal exact matches, punctuation/case-normalized candidates and unresolved targets. Normalized candidates are explicitly not promoted to confirmed mappings. No family/suffix guesswork is used.
- Parser has a guard for 4,635 manufacturer `$C2` rows and exact 19-token row shape. This guard has not yet run in CI.
- Updated `.github/workflows/abel4-device-export.yml` to execute the parser after the existing DEVICES.TXT export and upload its artifacts.
- Detailed implementation notes: `tools/abel4_catalog/bds-parser-crosswalk-2026-11-29.md`.
- No ABEL4 Actions run was observed after the workflow update at documentation time; latest available runs remained CUPL4 validations.

### Next task

Run the updated ABEL4 workflow, inspect artifacts and resolve parser errors. Then examine exact/normalized/unmatched compiler target rows and create explicit architecture/alias/manufacturer-part mappings. Do not infer JEDEC support from selector presence alone; eventually test actual JEDEC generation. Do not start bulk external order-code research yet.


## 2026-11-29 — BDS parser CI passed; measured crosswalk

- The first CI attempt found 11 20-token `$C2` rows in `ATM.BDS`; parser now preserves the extra pre-timing token without assigning it meaning and right-anchors the documented five timing/cost fields. Remaining 4,624 vendor rows have 19 tokens.
- Explicit slash-form target resolution was added, but only where every component maps to members of the same declared `ARCH.BDS` alias group.
- Final workflow run 14 completed/success: https://github.com/mx75/gepterv/actions/runs/46277601644
- Validated totals: 22 manufacturer BDS files; 4,635 vendor `$C2` rows; 302 architecture `$C2` rows; 321 HARDWIRE definitions; 25 alias member pairs plus `NO_ABEL`; 318 vendor rows marked `NO_ABEL`.
- Of the 264 compiler mnemonics, 239 have literal exact source-name matches and 10 have explicit alias-group slash-form matches. 15 remain unmatched. Crosswalk has 946 evidence rows.
- Unmatched targets: `E1210`, `F9804Cx`, `FPGA2020`, `H2020A84`, `ISPGDS14`, `ISPGDS18`, `ISPGDS22`, `P16V8HDC`, `P16Z8C`, `P20CG10C`, `P20RA10G`, `P22V10GC`, `P24V10C/R/S`, `XC727268`, `XC7723644`.
- Artifact inspected; parser output count validation passed. This establishes selector-source name reconciliation, not JEDEC-generation success.
- Full results and caveats: `tools/abel4_catalog/bds-parser-crosswalk-2026-11-29.md`.

### Next task

Investigate the 15 unmatched compiler mnemonics one at a time against the existing BDS source records, aliases and `DEVICES.TXT` manufacturer/part rows. Distinguish:
1. a different but explicit BDS/ARCH alias or naming convention;
2. a `NO_ABEL` selector entry;
3. no corresponding selector source entry;
4. an unresolved case requiring binary/compiler evidence.

Do not infer mappings from similar family names alone. Do not start bulk external order-code research. Once the source crosswalk is understood, select representative matched and unmatched targets for actual ABEL4 JEDEC-generation tests.


## 2026-11-29 — unmatched target investigation, batch 1

- Rechecked `main` and ABEL4 Actions before work: latest branch HEAD was `11ed0486a124473f5bea893e7ed98ac466fe479a`; latest ABEL4 run 15 completed/success. Inspected its exported CSV artifact.
- Investigated `E1210`, `F9804Cx`, `FPGA2020`, `H2020A84`, `ISPGDS14`, `ISPGDS18`, and `ISPGDS22` against `DEVICES.TXT`, all parsed BDS manufacturer records, architecture records and aliases.
- `F9804Cx`: Toshiba selector parts 9804P/9805P map to `F9804Cx`; TOS.BDS records TC9804P/TC9805P use internal `F9804Cx_GEN`; ARCH.BDS has `F9804CX_GEN` and explicit aliases F9804C1/C2/C4. This is a strong architecture candidate but not a literal alias member.
- `FPGA2020`: Plus Logic BDS includes FPGA2020-* parts mapped internally to XC727284, but DEVICES.TXT only has generic part 2020. Shared naming/pin count is insufficient for a confirmed mapping.
- `E1210`, `H2020A84`, and the three ISPGDS targets have no corresponding exact part/device-name/architecture rows in the readable BDS data examined. Do not infer from neighboring device families.
- No matching `NO_ABEL` selector row was found for this batch.
- Detailed evidence and classifications: `tools/abel4_catalog/unmatched-targets-batch1-2026-11-29.md`.

### Next task

Investigate the remaining eight unmatched mnemonics (`P16V8HDC`, `P16Z8C`, `P20CG10C`, `P20RA10G`, `P22V10GC`, `P24V10C/R/S`, `XC727268`, `XC7723644`) using exact DEVICES.TXT vendor/part joins to BDS records and explicit aliases. Do not repeat this first seven-target batch, infer mappings from family resemblance, or begin order-code web research. After the eight-target pass, assess what binary/compiler evidence is still required.


## 2026-11-29 — unmatched target investigation, batch 2 completed

- Rechecked `main` HEAD (`883bee48f9c47dffe5633265dbf24809071358e5`) and latest ABEL4 Actions run #16 (completed/success); inspected its export artifact.
- Completed the remaining eight unmatched target checks: `P16V8HDC`, `P16Z8C`, `P20CG10C`, `P20RA10G`, `P22V10GC`, `P24V10C/R/S`, `XC727268`, `XC7723644`.
- Several are represented by matching manufacturer part/family records under an internal BDS name with a different suffix: P16V8HD, P16Z8, P20CG10, P22V10G/P22V10C, and P24V10. These are source-backed candidates, not explicit aliases.
- P20RA10G has related P20RA10/P20RA10C records but no direct Lattice/National part join or G alias.
- XC727268 has BDS evidence for the 84-pin sibling XC727284 only; no 68-pin record found.
- XC7723644 has 44-pin Plus Logic BDS rows under internal name XC723644, plus separate XC7236 rows marked NO_ABEL. This is not sufficient to classify the compiler target itself as NO_ABEL; spelling discrepancy remains unresolved.
- Detailed per-target evidence and conservative classifications: `tools/abel4_catalog/unmatched-targets-batch2-2026-11-29.md`.
- Across both batches, all 15 previously unmatched target strings have been checked against DEVICES.TXT vendor/part associations and readable BDS sources. None should be silently promoted to exact alias status based on naming/package resemblance alone.

### Next task

Move from readable-source crosswalk to selector/compiler evidence: decode or otherwise inspect the binary selector records and/or trace ABEL4's device lookup behavior to establish how these non-literal target names are handled. Then select representative exact-match and unresolved targets for actual JEDEC-generation tests. Do not repeat the two unmatched-target batches or start bulk ordering-code research.


## 2026-11-29 — binary selector cross-check

- Rechecked `main` HEAD (`fedc4e27e36ad051ebb42727f7903291fbaa4ef6`) and latest ABEL4 Actions run #16 (completed/success). No new CI run was needed for source inspection.
- Scanned ABELSEL.MNU, DEVSEL.D02, DEVSEL.K01 and DEVSEL.DBD at byte level.
- ABELSEL.MNU has a `*DEVICE` section with exactly 316 device-name entries, including `NO_ABEL`.
- D02 (87,040 bytes) is a VISTA 3.10 structured file containing device names and architecture records, including `F9804C1/C2/C4`, `F9804CX_GEN`, `P16V8HD`, `P16Z8`, `P20CG10`, `P20RA10/C/N`, `P22V10/G/C`, `P24V10`, `XC723644`, `XC727284`, and `NO_ABEL`. `F9804CX_GEN` is followed by `dummy parent`.
- K01 (1,040,384 bytes) contains repeated 56-byte-stride index-like records with device names and vendor part strings. `FPGA2020` hits are only prefixes of part designations (e.g. `FPGA2020-40C-84PG`), not standalone device-name entries.
- None of the 15 unmatched target strings is an exact `*DEVICE` menu token or exact standalone name in the extracted D02/K01 strings. Several related names exist without the suffix or spelling in the unmatched target.
- DBD schema includes ARCH_INFO, CHIP_INFO, MAN_INFO, DEV_NAME, PART_NAME, PART_ID, MAN_ID and relation fields, but the physical table/record layout remains undecoded.
- DEVSEL.D01 was retrieved unchanged through the Actions artifact after the GitHub file-fetch endpoint returned an empty payload. First-pass scan: 1,694,720 bytes, VISTA 3.10, 4,937 `no_stock_number` markers, variable record extents, and a provisional device-name-like section followed by part-designation-like records. None of the 15 unmatched target strings occurs as an exact full string; `FPGA2020` occurs only as a part-name prefix. Full evidence: `tools/abel4_catalog/selector-d01-first-read-2026-11-29.md`.
- Full evidence: `tools/abel4_catalog/selector-binary-crosscheck-2026-11-29.md`.

### Next task

Use the now-retrieved DEVSEL.D01 together with DBD and K01 to decode VISTA record boundaries and key/index relationships. Start with known control device names (`P16V8HD`, `P20RA10`, `XC723644`) and their part rows. If field-level selector evidence still cannot explain compiler target resolution, inspect ABEL4.EXE or test the compiler in a DOS-compatible environment. Do not repeat the BDS unmatched-target batches, begin order-code research, or infer JEDEC support from selector/database presence alone.


## 2026-11-29 — DEVSEL.D01 retrieved from Actions artifact

- Workflow update commit `ba956f087c6a2f4b15d1fc55f29f2283546818a` adds the original `DEVSEL.D01` to the existing export artifact and its path filter.
- Workflow run #17 (`46279381462`) completed/success; artifact ID `15316759160`. Extracted D01 is exactly 1,694,720 bytes and begins with the VISTA 3.10 header.
- First-pass scan: 17,398 printable strings, 4,937 `no_stock_number` markers, with marker-position gaps of 268/488/536/756 bytes. This is a structured record collection, but record boundaries/field meanings remain undecoded.
- The first 336 name/marker pairs appear to be device-name-like records, followed by part-designation-like names. This is a provisional boundary inferred from the transition in names, not a decoded DBD schema mapping.
- None of the 15 unmatched target strings occurs as an exact full string in D01. `FPGA2020` appears only as a prefix of full part designations such as `FPGA2020-40C-84PP`. Related but distinct device names are present.
- Detailed report: `tools/abel4_catalog/selector-d01-first-read-2026-11-29.md`.

### Next task

Decode D01 record prefixes and K01 index references against DBD metadata. Begin with known control names `P16V8HD`, `P20RA10`, and `XC723644`, then connect their part rows. Do not repeat BDS crosswalk work or start ordering-code research.


## 2026-11-29 — K01 index / D01 record correlation

- Starting HEAD `c1986c71018dde23f9ad7b2644ebad6d471b193e`; latest workflow run #17 (`46279381462`) completed/success.
- K01 exhibits repeated 56-byte index entries. In inspected entries the key string begins at entry offset +24 and a 32-bit identifier candidate sits at entry offset +40.
- Three control names have exact K01-to-D01 identifier matches:
  - `P16V8`: `0x010000A7`
  - `P20RA10`: `0x010000D9`
  - `XC723644`: `0x01000140`
  In D01 the same value occurs 24 bytes before the corresponding name string. This is direct byte-level evidence of a shared record key; field semantics are not yet fully proven.
- D02 contains the same device names in a separate record region, with repeated 222-byte name spacing in the inspected subset. Its nearby numeric identifiers differ from the D01/K01 keys, so D02 has not yet been joined unambiguously.
- Full evidence: `tools/abel4_catalog/vista-index-record-correlation-2026-11-29.md`.

### Next task

Decode K01's entry classes and D02 identifiers systematically, using the three proven controls. Determine whether K01 has distinct index entries for D01 part/device records and D02 architecture/chip records. Decode DBD field descriptors only as needed to assign semantics to numeric slots. Do not restart BDS crosswalk work or order-code research.


## 2026-11-29 — K01-to-D02 identifier join

- Starting HEAD: `d5f49dda10d2ef8e99ec2201fe61d5a6f468cb49`; run #17 was completed/success.
- Extended the ABEL4 artifact workflow to include `DEVSEL.D02`, `DEVSEL.DBD`, and `DEVSEL.K01` alongside D01. Run #18 (`46280081531`) completed/success; artifact ID `15317204369`.
- Demonstrated a K01-to-D02 join: for control names, the 16-bit value at K01 name offset +46 equals the D02 32-bit little-endian identifier located 32 bytes before the D02 name:
  - P16V8: 0x0099
  - P16V8HD: 0x009A
  - P20RA10: 0x00CB
  - P20RA10C: 0x00CC
  - XC723644: 0x012E
- Broader scan found 585 matching K01 name occurrences representing 290 distinct (name, D02 ID) pairs. Duplicated pairs occur in separate K01 regions; their meaning remains open.
- Together with the previous K01-to-D01 join (32-bit key at K01 name offset +16), this shows at least two distinct K01 index-reference patterns. Do not conflate D01 and D02 identifier spaces.
- Full evidence: `tools/abel4_catalog/vista-k01-d02-correlation-2026-11-29.md`.

### Next task

Classify K01 regions and repeated 56-byte layouts by D01-key and D02-ID patterns; map names and identifiers systematically to the two data files. Decode DBD descriptors only as needed to verify field semantics. Avoid repeating BDS crosswalk work or starting order-code research.



## 2026-11-29 — K01 index-region classification

- Rechecked repository baseline before work: `main` HEAD `6cce61cb58b56a233e54483c589abe5edc1b169f`. Latest ABEL4 run observed was #18 (`46280081531`), completed/success; artifact `15317204369` was re-downloaded and inspected. No workflow changes were made.
- Systematic scan found K01 repeated 56-byte-spaced entries, with name strings at more than one offset phase. Do not assume one global fixed name offset or classify every printable K01 string as a record.
- D01-oriented join: K01 little-endian 32-bit value at name offset +16 matched the D01 key 24 bytes before a name associated with the `no_stock_number` marker pattern. Scan produced 527 candidate occurrences / 303 distinct (name,key) pairs; 514 occurrences are literal name matches. The 13 non-literal cases are `F9804CX_GEN`, `MACH110_GEN`, `MACH120_GEN`, `MACH130_GEN`, `MACH210_GEN`, `MACH215_GEN`, `MACH220_GEN`, `MACH230_GEN`, `NO_ABEL`, `P5016_GEN`, `P5024_GEN`, `P5032C_GEN`, and `P5032_GEN`.
- D02-oriented join: K01 little-endian 16-bit value at name offset +46 matched the D02 32-bit identifier 32 bytes before the corresponding name. There were 609 numeric-slot candidates; 585 are exact name/ID matches representing 290 distinct pairs. Exclude 24 numeric-only false positives where the K01 string is not the D02 name associated with that ID.
- The exact D01 and D02 joins share 290 names. D02 has 13 additional names not present as exact D01-side names: `A1225-PG100B`, `F9804`, `MACH110`, `MACH120`, `MACH130`, `MACH210`, `MACH215`, `MACH220`, `MACH230`, `P5016`, `P5024`, `P5032`, and `P5032C`. This is consistent with two related but non-identical record collections; formal DBD table mapping remains unproven.
- Exact matches occur in 56-byte-spaced runs: 45 D01 runs (23 of length 17) and 79 D02 runs (19 of length 17). These repeated runs support the index stride but do not alone prove all table boundaries or row semantics.
- Detailed evidence: `tools/abel4_catalog/vista-k01-region-classification-2026-11-29.md`.
- Do not conflate D01 keys with D02 IDs; do not infer physical order-code identity from a D01 key; do not infer JEDEC success from selector presence.

### Next bounded task

Inspect DBD descriptor structures and determine whether D01/D02 physical record groups can be tied to the logical DBD table names and field types. If the dictionary cannot resolve the mapping, stop binary-format speculation and move to an ABEL4.EXE runtime/device-lookup test in a DOS-compatible environment. Do not repeat BDS unmatched-target review or begin order-code research.


## 2026-11-29 — DBD descriptor examination

- Starting HEAD: `17627ad773822e4d602a9a879f93587b5391deab`; latest known ABEL4 run #18 (`46280081531`) completed/success.
- Examined the 3,215-byte `DEVSEL.DBD` directly from the validated run-18 artifact.
- DBD has its own `V3.00` marker and explicitly registers `devsel.d01`, `devsel.d02`, `devsel.d03`, and `devsel.k01`. The populated data files carry VISTA 3.10 markers; keep these component version markers distinct.
- The dictionary's printable schema-name pool contains `ARCH_INFO`, `CHIP_INFO`, `MAN_INFO`, device/pin/logic fields, part/manufacturer metadata, and relation names `ARCH_TO_CHIP`, `ARCH_ALIASES`, `MAN_TO_CHIP`.
- A compact binary descriptor/control region precedes the string pool and includes short type-like codes (`uc`, `nc`, `ni`, `uk`, `di`). Their meanings and offsets have not been established.
- The DBD confirms logical schema vocabulary and the companion-file registry, but it does not yet provide a defensible physical mapping of D01/D02/K01 records to named tables or fields. Do not claim D01=CHIP_INFO or D02=ARCH_INFO without further evidence.
- Detailed report: `tools/abel4_catalog/vista-dbd-descriptor-examination-2026-11-29.md`.

### Next task

Stop manual VISTA descriptor speculation for now. Move to a controlled ABEL4.EXE runtime/device-lookup test in a DOS-compatible environment. Test one exact-match target, one unresolved target and one suffix/alias candidate. Preserve command lines, diagnostics, return status and JEDEC output evidence. Successful lookup alone is not proof of valid JEDEC generation. Do not repeat BDS crosswalk work, unmatched-target batches, or start ordering-code research.


## 2026-11-29 — ABEL4 runtime test preparation

- Starting HEAD: `174acbc08811d68047d146f2cff68bc7b0d97e8e`. Latest known ABEL4 export run remains #18 (`46280081531`), completed/success; the five newest repository-wide runs did not include a newer ABEL4 run.
- Inspected the original `ABEL4BAT.BAT`: it invokes `AHDL2PLA <basename> -list -batch`, then runs the generated `<basename>.BAT` through `COMMAND /C` and deletes that generated batch. `ABELBAT2.BAT` documents the downstream PLAOPT → FUSEASM → JEDSIM chain.
- Added three minimal, same-logic ABL test fixtures:
  - `runtime-tests/RTEXACT.ABL`: `p22v10` literal exact-match control.
  - `runtime-tests/RTSUFFIX.ABL`: `p16v8hdc` suffix/family candidate (not a confirmed alias).
  - `runtime-tests/RTUNRES.ABL`: `e1210` unresolved target.
- Existing `ACTLOW.ABL` and output files are not a fresh test. Its FIT identifies `p22v10`, but its JEDEC header says EZ-ABEL 4.32 while the inspected ABEL4LIB.INC says 4.30. Do not treat it as a validated current ABEL4 run.
- The current Linux x86_64 analysis container has none of `dosbox`, `dosbox-x`, `dosemu`, `wine`, or `qemu-system-i386`. Runtime execution was not possible; no test result is claimed.
- Detailed test protocol, output capture requirements and interpretation rules: `tools/abel4_catalog/abel4-runtime-test-preparation-2026-11-29.md`.

### Next task

Run the three fixtures in a DOS-compatible environment using a clean copy of the complete DATAIO installation tree. Capture console diagnostics, generated batch contents, intermediate outputs, final JEDEC files and checksum validation. Do not infer success from target recognition alone. If a DOS-compatible execution host is not available, obtain one before proceeding; do not resume VISTA byte speculation or start order-code research.


## 2026-11-29 — DOSBox-X runtime probe outcome

- A dedicated workflow now exists: `.github/workflows/abel4-runtime-tests.yml`. It installs DOSBox-X on Ubuntu 24.04, creates an isolated DATAIO copy for each input, preserves the generated batch file, records DOS batch status and uploads the raw evidence.
- The DOSBox-X command shell supports the original wrapper's `COMMAND /C` call. The test-specific wrapper changes only the final deletion of the generated batch file; the compiler command path is otherwise retained.
- Known-source control `ACTLOW.ABL` and all three fixtures (`RTEXACT`, `RTSUFFIX`, `RTUNRES`) were attempted. The final workflow run #6 (`46282873704`) completed/success and uploaded artifact `abel4-dosbox-x-runtime-probes` (artifact ID `15319170507`).
- The effective DOSBox-X CPU/FPU profile was independently queried inside DOSBox-X: `cputype=386`, `fpu=387`, `core=normal`. DOSBox-X version: `2024.03.01 SDL2`.
- All four inputs stop at the `DEVICE` declaration with the same diagnostic: `ERROR FPU:8087 only fpu code used esc 3: group 4: subfunction :1`. The wrapper records `ABEL4BAT_ERRORLEVEL_GE_1`; the generated per-target batch is only 11 bytes (`@echo off`); the listing ends at the device declaration; no new FIT/DOC/TT1/TT2/TT3/JED output is emitted.
- The known-source ACTLOW control fails identically, so these results do **not** establish any target-specific supported/unsupported status. DOSBox-X host process exit 0 is not the compiler's status. Do not interpret these as device lookup failures.
- Detailed report: `tools/abel4_catalog/abel4-dosbox-x-runtime-results-2026-11-29.md`.
- Preserve the raw artifact and do not repeat the same DOSBox-X profile.

### Next task

Find and validate a second DOS execution environment, preferably a booted FreeDOS image under QEMU or a PC emulator with a configurable 386/387 pair. First rerun the known ACTLOW control. Only if it passes beyond the DEVICE declaration should the three target probes be repeated. Do not change target mnemonics or infer order codes from the DOSBox-X failures. Do not resume VISTA binary speculation or begin order-code research.


## 2026-11-29 — FreeDOS / QEMU environment investigation

- Rechecked `main` and the latest ABEL4 runtime/export workflow state before the task. Initial HEAD was `ebace8c32b0e5cedb2890dce40cc9a0a3eddaabb`; prior DOSBox-X run #7 (`46282873704`) completed/success.
- Added `.github/workflows/abel4-freedos-qemu.yml` to validate QEMU installation and retrieve official FreeDOS media.
- Run #1 (`46287800569`) completed/success: Ubuntu 24.04 installed `qemu-system-x86`, `mtools`, and `unzip`; QEMU exposes `486` and `pentium` CPU models. The official FreeDOS 1.4 Floppy Edition was downloaded, but its README identifies the floppy images as installation media, not a preconfigured Live DOS environment.
- Switched to the official FreeDOS 1.4 LiveCD. Run #2 (`46287929453`) completed/success and confirmed the archive contains `FD14LIVE.iso` (316,557,312 bytes) and `FD14BOOT.img` (1,474,560 bytes). Archive SHA-256: `2020ff6bb681967fd6eff8f51ad2e5cd5ab4421165948cef4246e4f7fcaf6339`.
- Removed the 316 MB ISO archive from the uploaded evidence list; run #3 (`46288001971`) completed/success with a 4,234-byte metadata artifact (`15321086944`).
- The LiveCD has not yet been booted under QEMU. No ABEL4 runtime or target result is claimed.
- Detailed evidence: `tools/abel4_catalog/abel4-freedos-qemu-environment-2026-11-29.md`.

### Next bounded task

Boot the official FreeDOS 1.4 LiveCD under QEMU with a writable FAT volume containing a clean DATAIO copy. Capture boot diagnostics and verify access to the data volume. Run only the known-source `ACTLOW` control first. Repeat the three target fixtures only if ACTLOW passes beyond the `DEVICE` declaration. Do not repeat the DOSBox-X 386/387 setup, infer target support from the previous FPU error, resume VISTA binary speculation, or begin order-code research.


## 2026-11-29 — ABEL4PLD.DEV directory-index cross-check

- Starting HEAD for this step: `64c2fb38b41c8911c176b4fa77acc4e3dad9c8f9`.
- Read `ABEL4PLD.DEV` directly (260,862 bytes; blob SHA `4b21d17b52920edb0a9f0c0ca0b6a314f0d5b8e9`). Its trailing printable directory region contains records shaped `NAME.DEV offset length ""`; treat these as indexed payload entries, but validate offset/length semantics before decoding payloads.
- Exact directory entries were found for 9 of the 15 previously unmatched compiler targets: `ISPGDS14`, `ISPGDS18`, `ISPGDS22`, `P16V8HDC`, `P16Z8C`, `P20CG10C`, `P20RA10G`, `P22V10GC`, and the three component entries `P24V10C.DEV`, `P24V10R.DEV`, `P24V10S.DEV` for slash-group target `P24V10C/R/S`.
- `F9804Cx` has no literal entry, but `F9804C0/C1/C2/C4.DEV` entries exist. This still does not prove target expansion. `E1210`, `FPGA2020`, `H2020A84`, `XC727268`, and `XC7723644` have no exact directory entry; do not infer mappings from related BDS names.
- This materially improves the static evidence for nine targets, but a directory entry is not yet proof of successful compilation or JEDEC generation.
- Detailed offsets, lengths and caveats: `tools/abel4_catalog/abel4pld-dev-directory-crosscheck-2026-11-29.md`.

### Next bounded task

Validate the `ABEL4PLD.DEV` directory offset/length interpretation by extracting a few referenced `.DEV` payloads (including exact target `P22V10`, unmatched exact entry `P16V8HDC`, and related `F9804C1`). Compare payload headers and structural consistency. Keep QEMU/FreeDOS paused until the DOS622 PATH/environment details arrive. Do not repeat the 15-target BDS review, do not restart VISTA DBD speculation, and do not begin order-code web research.

- Follow-up validation: parsed all 328 directory records; names are unique, every nonzero range is in bounds, and no payload ranges overlap. The indexed region ends at byte 252,381, just before the directory region at 252,394. 327 device payloads share signature `4B 50 27 1F`; `VERSION.DEV` is the one exception. Sample target payloads (including P22V10, P16V8HDC, F9804C1, ISPGDS14 and P22V10GC) all resolve to in-bounds binary blocks. This validates the index/range structure, not the payload field schema or successful compilation.
- The payload blocks are not plain text; do not infer device semantics from printable strings or the common signature. Detailed validation is appended to `tools/abel4_catalog/abel4pld-dev-directory-crosscheck-2026-11-29.md`.


## 2026-11-29 — ABEL4PLD.DEV payload first structural comparison

- Starting HEAD: 8bffc90a66d5c9be2a8120e24b4bf6e2308eee46; the payload analysis used the original ABEL4PLD.DEV blob (260,862 bytes).
- Extracted indexed payloads for P22V10, P16V8HDC, P16Z8C, P20RA10G, P22V10GC, F9804C1 and ISPGDS14/18/22.
- All sampled payloads begin with signature 4B 50 27 1F and share an 11-byte prefix (4B 50 27 1F 77 20 24 6E 74 1B 60). P22V10 and P22V10GC share 14 initial bytes; ISPGDS14/18/22 share 16 initial bytes while their lengths differ (480/565/652).
- Payloads are binary, not plain text. No device field schema, compression/encryption algorithm, or semantic byte assignment has been established. These findings prove non-empty indexed data blocks only, not compiler acceptance or JEDEC generation.
- Detailed report: tools/abel4_catalog/abel4pld-dev-payload-structure-first-pass-2026-11-29.md.
- QEMU/FreeDOS remains paused; the last QEMU run #6 (46291838314) failed. Wait for DOS622 PATH/environment details before further runtime attempts.

### Next bounded task

Perform differential analysis of same-family payloads, beginning with ISPGDS14/18/22 and P22V10/P22V10GC. Look for repeated byte sequences, length-dependent regions and stable structural boundaries. Do not assign semantics without repeatable evidence. Do not repeat the initial payload-header scan, restart VISTA DBD speculation, or begin order-code research.


## 2026-11-29 — ISPGDS14/18/22 .DEV differential

- Starting HEAD: d89b1818bb76ff21210a9deb548d680045c0cc2e.
- Compared raw payload bytes at identical offsets for ISPGDS14 (480 B), ISPGDS18 (565 B), and ISPGDS22 (652 B).
- Within the common 480-byte span, five maximal identical runs of 3+ bytes occur across all three: offsets/lengths 0/17, 19/17, 49/18, 69/92, and 162/69; total 213 positions are identical at the same offsets.
- Payload lengths grow by +85 and +87 bytes. This is only correlation; no pin/term/fuse interpretation or per-pin record size is established.
- The payloads contain dense binary data (123/125/128 distinct byte values; 4/4/5 zero bytes). Printable fragments do not identify reliable field names.
- Detailed report: tools/abel4_catalog/abel4pld-dev-ispgds-differential-2026-11-29.md.
- No compiler/runtime or JEDEC claims. QEMU/FreeDOS remains paused pending DOS622 environment details.

### Next bounded task

Use shifted sequence alignment and inspect differing intervals after the long shared regions, looking for repeated internal blocks/constant strides. Do not infer field semantics from length deltas alone. If this yields no stable structure, stop this reverse-engineering branch and return to other static ABEL4 evidence.


## 2026-11-29 — shifted .DEV payload alignment

- Starting HEAD: edc114a6715b33e240dd841c8f462b24b3a94534.
- Pairwise exact-substring alignment of ISPGDS14/18/22 payloads confirms long common blocks at identical offsets: 92 bytes at offset 69 in all pairs; 69/69/90-byte common blocks beginning at offset 162; plus shorter shared blocks. Later matches shift by only 1–2 bytes inconsistently; no fixed-width repeated record structure demonstrated.
- P22V10 vs P22V10GC share only a 17-byte initial prefix among exact matching blocks of at least 8 bytes. Treat their bodies as distinct opaque payloads.
- No field semantics, compiler acceptance, JEDEC success, or order-code conclusions are established.
- Detailed report: tools/abel4_catalog/abel4pld-dev-shifted-alignment-2026-11-29.md.
- Stop this narrow binary-differential branch unless a new independent reference appears. Next: reconcile unresolved target names against exact .DEV directory entries and BDS/selector records. QEMU/FreeDOS remains paused pending DOS622 environment details.


## 2026-11-29 — full 264-target to .DEV directory census

- Starting HEAD: 19b7b641c1b20138ff479e4232a78882d627e3ca.
- Compared all 264 unique `DEVICES.TXT` target mnemonics (verified field slice `[52:64]`) against all 328 unique `.DEV` directory basenames in `ABEL4PLD.DEV`.
- 224/264 (84.8%) have exact same-name `.DEV` directory entries. 40/264 (15.2%) have no literal same-name entry. Exact basename matching only; no suffix/family/slash expansion was counted.
- The 40 exceptions are listed in `tools/abel4_catalog/abel4pld-dev-full-target-census-2026-11-29.md`. All 15 earlier BDS-unmatched targets are represented in this set, with the P24V10C/R/S slash target having three related component payloads (C/R/S).
- This is directory-name evidence only, not compile or JEDEC proof. Exact names do not prove compiler success; non-exact names may use selector aliases or slash conventions.

### Next bounded task

Classify the 40 non-literal targets using existing static evidence: slash-form component payloads, explicit ARCH.BDS aliases, D02/K01 selector names, and related-but-non-exact `.DEV` names. Keep exact, explicit-alias, related-candidate, and unresolved classes separate. Do not start new binary schema speculation or runtime work; QEMU/FreeDOS remains paused pending DOS622 environment details.

## 2026-11-29 — classification of all 40 non-literal .DEV targets

- Starting HEAD: `36b0ca210a0dd62b22d2f1737bc78a35cf0a104b`; latest ABEL4 export run #18 (`46280081531`) completed/success. No workflow/runtime run was required for this static-source task.
- Reconciled all 40 targets without literal same-name `.DEV` directory basenames against the `*DEVICE` menu section in `ABELSEL.MNU`, `$HARDWIRE` definitions and `$ALIAS` groups in `ARCH.BDS`, and the existing BDS/D02/K01/.DEV evidence.
- Classification:
  - 23 exact target names occur in both the selector `*DEVICE` menu and `ARCH.BDS` `$HARDWIRE` definitions: `ACT1`, `E1800`, `E5AC312`, `E5AC324`, `F42VA12`, `F42VA12C`, `FMAPL128`, `FMAPL144`, `LCA2000`, `LCA3000`, `P241`, `P2500`, `P448`, `P448C`, `P464`, `P464C`, `P48N22`, `P5000`, `P5100`, `P750`, `P750C`, `PML501`, `XC727284`.
  - 10 slash-form targets are backed by explicit ARCH alias groups: six MACH `.../A` variants and `P5016A/S`, `P5024A/S`, `P5032A/S`, `P5032AC/SC`.
  - `P24V10C/R/S` has all three component payloads `P24V10C/R/S.DEV`, but no matching explicit ARCH alias group was found.
  - Four are related but non-exact: `F9804CX` (parent `F9804CX_GEN` and C0/C1/C2/C4 payloads), `FPGA2020` (part-name prefix mapped to `XC727284`), `XC727268` (68-pin sibling of represented 84-pin `XC727284`), and `XC7723644` (distinct `XC723644` spelling in BDS/selector data).
  - Two have no corroborating static evidence in the examined sources: `E1210` and `H2020A84`.
- Counts total 40. Raw `DEVICES.TXT` status codes remain uninterpreted. Neither selector presence nor alias declarations prove successful compilation or JEDEC generation.
- Full per-target evidence and source coverage: `tools/abel4_catalog/abel4pld-dev-40-target-classification-2026-11-29.md`.
- QEMU/FreeDOS and DOSBox runtime work remains paused pending the user's DOS622 PATH/environment/install-layout details. Do not repeat the 40-target static classification, restart opaque .DEV/VISTA schema speculation, or begin order-code web research.

### Next bounded task

Wait for the user's DOS622 environment details, then design one controlled ABEL4 compiler lookup/JEDEC test using an exact menu/HARDWIRE control, an explicit alias candidate, and one unresolved target. If environment details are not yet available, ask for only the specific missing setup facts rather than constructing another arbitrary DOS image.

## 2026-11-29 — concrete DOS setup-variable evidence from ABEL4 scripts

- Examined original `FINDDEV4.BAT`, `ABELPROG.BAT`, `ABEL4BAT.BAT`, `ABELBAT2.BAT`, and `LIB4/ABELPROG.CFG`; no emulation/compile was performed.
- Direct variable evidence: `ABEL4DEV`. `FINDDEV4.BAT` uses `%ABEL4DEV%\\devices.txt` when defined and falls back to `C:\\DATAIO\\LIB4\\DEVICES.TXT`. `ABELPROG.BAT` uses `%ABEL4DEV%\\ABELPROG.CFG` when set, otherwise a local `ABELPROG.CFG`.
- The repository `LIB4/ABELPROG.CFG` is a HiTerm programmer-mode config (P, 9600, N, 8, 1, COM1, auto computer type). These terminal settings are not demonstrated to be necessary for compiler/fitter execution.
- `ABEL4BAT.BAT` launches `AHDL2PLA <basename> -list -batch`, then calls the generated batch; `ABELBAT2.BAT` describes PLAOPT → FUSEASM → JEDSIM. Wrapper scripts are not proof that runtime setup is complete.
- Only `ABEL4DEV` is confirmed by the inspected scripts as an environment variable. User's actual PATH, variable value, and working directory remain unknown; do not infer them.
- Report: `tools/abel4_catalog/abel4-dos-environment-variable-evidence-2026-11-29.md`.
- Runtime remains paused until user supplies DOS622 setup details; don't restart emulator attempts or repeat target static classifications.
