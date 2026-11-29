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
