# ABEL4 device selector investigation — 2026-11-29

## Repository baseline

At the start of this work, `main` pointed to commit `24a8b8ecdc1a5fb6b531acc943b6917fb58b4f9c` (the initial ABEL4 reconnaissance commit). The latest five repository Actions runs were all CUPL4 catalogue validations and completed successfully; none was an ABEL4 export run. The ABEL4 export workflow exists at `.github/workflows/abel4-device-export.yml`; it is a manual/scheduled export workflow, not a selector-validation workflow.

## Selector files inspected

All paths below are under `apps_extracted/DATAIO/LIB4`.

| File | Observed facts | Interpretation / limitation |
|---|---|---|
| `DEVICES/DEVSEL.VER` | ASCII: `Released 5.2`, `MSDOS` | Version marker for the device-selector data set; do not confuse with ABEL4 compiler/library version 4.30. |
| `DEVICES/ABELSEL.MNU` | Starts with readable `*MANUFACTURER` and manufacturer labels (e.g. ACT / Actel Corp.), followed by binary/control bytes | Menu/resource file with mixed text and binary data; not a plain-text target inventory. |
| `DEVICES/DEVSEL.DBD` | Starts `V3.00`; contains `devsel.d01`, `devsel.d03`, and schema names including `VERSION_INFO`, `SYSTEM`, `DEVFILE_NAME`, `DEV_NAME`, `PINS_NODE`, `PART_NAM`, `PART_ID`, `MAN_ID`, plus architecture/logic-related fields such as `METRIC`, `ASYM_PINS`, `ASYM_TERMS`, `ASYM_MAX`, `RASABLE`, `PRELOADABLE` | This is database dictionary/schema metadata. It proves the selector database stores device and architectural attributes, but field names alone do not prove any particular target mapping. |
| `DEVICES/DEVSEL.D02` | 88,494 bytes; binary header contains little-endian value 335 at offset 4 | Binary VISTA database component. Do not equate 335 with target mnemonic count without decoding records. |
| `DEVICES/DEVSEL.D03` | 5,208 bytes; header value 25 at offset 4 | Binary VISTA database component; meaning of this count is not yet established. |
| `DEVICES/DEVSEL.K01` | 1,057,724 bytes; header value 1016 at offset 4 | Binary index/component; meaning of count is not yet established. |
| `DEVICES/DEVSEL.D01` | Empty (0 bytes) in the extracted tree | The dictionary refers to D01, but the selector directory's D01 file is empty. This may be an extraction/layout artifact or an unused component; unresolved. |
| `DBASE/DEVSEL.DBD`, `DBASE/DEVSEL.D01/D02/D03/K01` | Small VISTA 3.10 metadata/stub-like files; DBD names `devsel.d01` | These do not appear to be the populated selector payload seen under `DEVICES/`; exact role unresolved. |
| `ABEL4PLD.DEV` | 265,212 bytes; begins with readable line `252388` then binary-looking data | Not UTF-8 plain text. Base64 retrieval works, but its payload has not been decoded. The leading number is recorded literally, not interpreted as a target count. |

## Reconciliation status

The plain-text `DEVICES.TXT` and the selector's VISTA database are distinct data sources. The existing exporter parses `DEVICES.TXT` into 264 unique target mnemonics (per its established summary/count checks). The selector schema confirms that the GUI selector database has device names, manufacturer/part identifiers, pin and architecture-related attributes. However, the populated selector records are not yet decoded, so there is no defensible one-to-one reconciliation of the 264 mnemonics against selectable devices.

The selector database appears to be a DataFlex/VISTA-style proprietary binary database (the files themselves identify `db_VISTA Version 3.10`); this is a format lead, not a confirmed parser implementation. The menu and `ABEL4PLD.DEV` are also mixed/binary resources. No vendor ordering-code research was performed in this work item.

## Concrete next step

Reverse/identify the selector database format and recover records from `DEVICES/DEVSEL.D02`, `D03`, and `K01`, using the `DEVSEL.DBD` dictionary as the schema. In parallel, identify the encoding/container format of `ABEL4PLD.DEV`. Then compare decoded selector device names and part/manufacturer fields against the 264 `DEVICES.TXT` target mnemonics. Until that is possible, label GUI selectability as unresolved; do not infer it from `DEVICES.TXT` alone.


## Correction from subsequent BDS-source investigation (2026-11-29)

The earlier binary-size observations in this note were affected by a large-file fetch issue and must not be relied on:
- `DEVICES/DEVSEL.D01` is 1,694,720 bytes in the Git tree; it is not an empty file. The file-fetch connector returned an empty payload for this large binary.
- `DEVICES/DEVSEL.D02` is 87,040 bytes.
- `DEVICES/DEVSEL.D03` is 5,120 bytes.
- `DEVICES/DEVSEL.K01` is 1,040,384 bytes.
- `ABEL4PLD.DEV` is 260,862 bytes.

The readable original build inputs have now been found under `LIB4/BDS/`. See `bds-source-investigation-2026-11-29.md` for the stronger source-level evidence and next steps. The earlier conclusion that the VISTA database must first be reverse-engineered is superseded: parse the BDS sources first.
