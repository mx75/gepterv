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
