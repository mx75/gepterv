# VISTA DEVSEL.DBD descriptor examination — 2026-11-29

## Scope and baseline

This pass examines the dictionary file itself, not the D01/D02/K01 data records. Goal: determine whether the dictionary can safely assign physical table and field meanings to the already observed K01 index joins.

- Repository baseline: `main` at `17627ad773822e4d602a9a879f93587b5391deab`.
- Latest ABEL4 workflow run known at start: #18, run ID `46280081531`, completed/success; artifact ID `15317204369`.
- Input: original `DEVICES/DEVSEL.DBD` from that artifact, 3,215 bytes.
- No workflow or source data changes were made.

## Directly observed dictionary structure

- Bytes 0–4 are ASCII `V3.00`; this is the dictionary's own version marker.
- Four embedded file-name entries are present:
  - offset 0x0016: `devsel.d01`
  - offset 0x0072: `devsel.d02`
  - offset 0x00ce: `devsel.d03`
  - offset 0x012a: `devsel.k01`
- The populated VISTA data files retrieved from the same selector artifact identify themselves as VISTA 3.10. The DBD marker and data-file marker therefore describe different file components/version fields; do not report them as one common version.
- A binary descriptor/control region begins around 0x0178 and continues to the string pool around 0x090a. It contains compact repeated structures and short type-like strings such as `uc`, `nc`, `ni`, `uk`, and `di`.
- The printable schema-name pool begins around 0x090a and ends around 0x0c8e. It includes logical table names:
  - `ARCH_INFO`
  - `CHIP_INFO`
  - `MAN_INFO`
- It also includes field names for device/architecture properties, part/manufacturer metadata and relations, including:
  - `DEV_NAME`, `DEVFILE_NAME`, `TERMS`, `HARDWIRED`
  - `PINS_TOT`, `PINS_OUT`, `PINS_IN`, `PINS_NODE`, `PINS_ENABLE`
  - `REG_*`, `COMB_*`, `TERM_*), `ASYM_*`
  - `PART_NAME`, `STOCK_NAME`, `FAMILY`, `PINOUT`, `NUM_PINS`, `DEVTYPE`, `PACKAGE`, `TECHNOLOGY`
  - `MAN`, `MAN_NAME`, `PART_ID`, `MAN_ID`
  - `ARCH_TO_CHIP`, `ARCH_ALIASES`, `MAN_TO_CHIP`

## What this establishes

1. DBD is a dictionary/schema companion that explicitly names the four VISTA files and exposes logical table/field vocabulary.
2. The schema contains both architecture/chip/manufacturer concepts and relation fields, which is consistent with the separate D01 and D02 identifier joins already measured in K01.
3. DBD is not a plain text schema. Its binary descriptor/control region is needed to interpret the string pool.

## What remains unproven

- The exact binary layout and boundaries of each descriptor record.
- The mapping from descriptor entries to the string-pool offsets and logical table definitions.
- Whether D01 corresponds to `CHIP_INFO`, D02 to `ARCH_INFO`, and how D03/K01 participate. These are plausible hypotheses, not established facts.
- The semantic meaning, width, signedness and storage location of individual field values.
- Whether the two K01 index patterns are formally named relation fields such as `ARCH_TO_CHIP` or `MAN_TO_CHIP`.

The type-like byte pairs are not assigned meanings based solely on their appearance. The dictionary header's small numeric fields are also left uninterpreted.

## Decision

The DBD provides useful schema vocabulary and confirms its companion-file registry, but this examination does not provide a defensible field-to-offset mapping. Further manual byte-pattern speculation would risk false semantic assignments.

The next useful step is therefore to test the actual ABEL4 executable's device lookup and compilation behavior in a DOS-compatible environment. Use a small controlled set: one literal exact-match target, one unresolved target, and one known suffix/alias candidate. Record the exact source, command line, return status, diagnostics and whether a JEDEC file is emitted. Do not treat selector presence or successful device lookup alone as proof of valid JEDEC generation.

Do not restart the BDS crosswalk, repeat unmatched-target batches, or begin ordering-code research in this step.
