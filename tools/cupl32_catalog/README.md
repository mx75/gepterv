# CUPL 3.2 device catalogue

## Purpose and scope

`CUPL32_devices.csv` is a compatibility catalogue for the CUPL 3.2 toolchain
included in this repository. It is not a general PLD product catalogue.
A row belongs here only when its device mnemonic exists in the bundled
`apps_extracted/CUPL/0.LST`. The catalogue must not be expanded using
ABEL, later WinCUPL releases, or unrelated programmer support as if those
were proof of CUPL 3.2 compatibility.

## CSV contract

The file has exactly five columns, in this order:

`arch,tipus,pterms,fuses,rendelesi kod`

- `arch`: logical device family.
- `tipus`: exact CUPL 3.2 mnemonic from `0.LST`.
- `pterms` and `fuses`: exact numeric values from `0.LST`.
- `rendelesi kod`: specific manufacturer ordering code(s), separated by
  semicolons. Leave empty when an exact, defensible ordering code has not
  been established. Do not infer a code from a merely similar family name.

Do not add columns without an explicit project-level schema decision.

## Validation

Run locally from the repository root:

```sh
python tools/cupl32_catalog/validate_cupl32_catalog.py
```

GitHub Actions runs the same check when the catalogue, CUPL device list,
validator, or workflow changes.

The validator checks:
- exact header and five-column row structure;
- nonempty architecture and mnemonic fields;
- unique CUPL mnemonics;
- integer `pterms` and `fuses` values;
- exact coverage of physical mnemonics in `0.LST` (excluding its
  `VIRTUAL` pseudo-device);
- exact `pterms`/`fuses` agreement with `0.LST`;
- empty or repeated entries within a semicolon-separated code list.

It also reports shared ordering-code strings across different CUPL mnemonics.
Those overlaps are audit flags, not automatically errors: CUPL may expose
multiple mnemonics for the same physical programming architecture. Each
overlap still requires a deliberate alias/package/fuse-map review.

**A successful structural validation does not certify manufacturer ordering
codes.** Those require separate evidence, preferably manufacturer datasheets
or ordering tables, with programmer support lists used only as corroboration.
A programmer's support for a family does not by itself prove a particular
CUPL 3.2 mnemonic or ordering suffix.

## Audit snapshot — 2026-11-28

The catalogue snapshot currently contains:
- 324 data rows and 324 unique CUPL mnemonics;
- 38 rows with an intentionally empty ordering-code field;
- 1,373 nonempty ordering-code entries and 1,177 distinct strings;
- 0 structural errors and 0 numeric metadata mismatches in the latest
  successful GitHub Actions run;
- 98 distinct ordering-code strings shared across more than one mnemonic.
  These shared-code groups are reported by the validator for manual review;
  they are not all presumed to be errors.

The bundled `0.LST` contains 325 physical device records but 324 unique
mnemonics because `p1016et6` occurs twice with identical metadata. The
catalogue contains that mnemonic once. The `VIRTUAL` entry is not a physical
device and is excluded.

### Unresolved ordering-code rows

The following 38 rows remain blank because no sufficiently exact code has
been established yet:

`f529`, `g16z8`, `g16z8s`, `g16z8ma`, `g16z8ms`,
`p1020p8`, `p14p8`, `p16p6`, `p18p4`, `p20p2`,
`p20rsp4`, `p20rsp6`, `p20rsp8`, `f30k12`,
`f22v8z`, `f22v8zd`, `f22v8zs`, `pc508`, `f501`,
`f502`, `ep1200`, `pld9000`, `ra5p16`, `ra6p16`,
`p1020p8lcc`, `p12p10lcc`, `p14p8lcc`, `p16p6lcc`,
`p18p4lcc`, `p20p2lcc`, `p20rsp4lcc`, `p20rsp6lcc`,
`p20rsp8lcc`, `p22rx8lcc`, `p29ma16lcc`, `p18l4mlcc`,
`p20rs10mlcc`, `p20rs8mlcc`.

Blank means unresolved, not unsupported. Do not fill a blank merely to make
the catalogue look complete.
