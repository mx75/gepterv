# ABEL4 PLD research

Scope: only the Data I/O ABEL4 environment and its own installed/source device data. Vendor ordering-code claims will be evidence-tracked separately from compiler target support.

## Initial source discovery (2026-11-29)

- Repository: `mx75/gepterv`, branch `main`.
- Environment files: `apps_extracted/DATAIO/ABEL4.EXE`, `ABEL4BAT.BAT`, and `LIB4/`.
- Primary device database candidate: `apps_extracted/DATAIO/LIB4/DEVICES.TXT` (fixed-width text; readable and records include vendor, manufacturer part string, family, package/pin field, compiler target mnemonic, and a one-character status).
- Device selector-related files: `LIB4/DEVICES/` and `LIB4/DBASE/`; supplemental binary database structures should be examined next, not assumed redundant.
- Library: `apps_extracted/DATAIO/LIB4/ABEL4LIB.INC`, reports VERSION 4.30. Includes examples of architecture-specific macros and fuse-address constants, but is not itself the target list.
- Target selector file: `apps_extracted/DATAIO/LIB4/ABEL4PLD.DEV` is present, but its encoding prevents reading it as UTF-8 through the GitHub file connector; inspect locally/download or alternate encoding next.
- Existing exporter `tools/abel4_export/export_abel4_devices.py` parses DEVICES.TXT with fixed offsets and checks expected totals (2521 records, 1247 vendor-part pairs, 829 unique part strings, 26 vendors, 264 targets, 42 package/pin combinations). It exports aggregated vendor/part data, not a normalized target catalogue. This script is an established parser candidate and should be tested/reused rather than re-invented.
- Export workflow `.github/workflows/abel4-device-export.yml` runs the exporter and uploads artifacts, but recent workflow status was not established in this initial pass.

## Initial strategy

1. Treat DEVICES.TXT as the initial source for the broad target/vendor/package relationship, preserving raw fields and status values without interpreting O/N/R.
2. Compare the database with ABEL4PLD.DEV, DEVSEL database files, menu/selector behavior and compilation output where possible to establish what is actually selectable and supported.
3. Extract target mnemonic list and counts, map architecture-family groupings, then examine representative target records for pin/fuse/Pterm details only when supported by evidence.
4. Vendor ordering codes are not automatically considered confirmed merely because they occur in DEVICES.TXT; track the source database record as a source-level part designation and independently verify manufacturer ordering code claims.

## Next work item

Decode/inspect `ABEL4PLD.DEV` and the device-selector database/menu files, and reconcile their target list with the 264 target mnemonics from DEVICES.TXT. Do not start bulk external order-code verification until this target-level reconciliation is complete.
