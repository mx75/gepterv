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

It also reports shared ordering-code strings across different CUPL mnemonics,
and separately flags cases where the same code is attached to different
pterms/fuses metadata. Equal-metadata overlaps may be intentional aliases;
different-metadata overlaps are higher-priority review items and must not be
silently treated as equivalent. Neither category is automatically removed
from the catalogue by the validator.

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
- 98 distinct ordering-code strings shared across more than one mnemonic;
- 9 shared-code strings span different pterms/fuses pairs and are flagged
  as metadata conflicts for manual review.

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

### Shared-code metadata conflicts requiring review

The current overlap scan identifies these nine strings as being assigned to
mnemonics with different CUPL numeric metadata:

| Ordering code | CUPL mnemonic | pterms | fuses |
|---|---:|---:|---:|
| EPL16P8BP | p16p8v | 64 | 2072 |
| EPL16P8BP | p16sp8 | 64 | 2168 |
| EPL16P8BD | p16p8v | 64 | 2072 |
| EPL16P8BD | p16sp8 | 64 | 2168 |
| EPL16RP4BP | p16rp4v | 64 | 2072 |
| EPL16RP4BP | p16rsp4 | 64 | 2176 |
| EPL16RP4BD | p16rp4v | 64 | 2072 |
| EPL16RP4BD | p16rsp4 | 64 | 2176 |
| EPL16RP6BP | p16rp6v | 64 | 2072 |
| EPL16RP6BP | p16rsp6 | 64 | 2180 |
| EPL16RP6BD | p16rp6v | 64 | 2072 |
| EPL16RP6BD | p16rsp6 | 64 | 2180 |
| EPL16RP8BP | p16rp8v | 64 | 2072 |
| EPL16RP8BP | p16rsp8 | 64 | 2184 |
| EPL16RP8BD | p16rp8v | 64 | 2072 |
| EPL16RP8BD | p16rsp8 | 64 | 2184 |
| AmPAL20RP8APC | p20rp8 | 64 | 2568 |
| AmPAL20RP8APC | p20rp8a | 82 | 3290 |

These are not yet declared errors. They are evidence conflicts between the
device-library fuse map and the ordering-code assignment. The Ricoh EPL rows
need their A/B package and programming-mode documentation reconciled against
the CUPL 0.LST variants; the AMD AmPAL20RP8APC mapping needs an exact match to
the 64-term versus 82-term CUPL entry. Do not remove or reassign these codes
until manufacturer ordering and fuse-map evidence resolves the mapping.
