# CUPL 3.2 project handoff

**Status:** cataloguing baseline frozen for transition to the next development environment  
**Snapshot date:** 2026-11-29  
**Repository:** [mx75/gepterv](https://github.com/mx75/gepterv), branch `main`

## Purpose and project boundary

This project records only physical PLD/PAL/GAL/PROM devices represented by
the device mnemonics in the bundled **CUPL 3.2** device library and only
specific manufacturer ordering codes supported by defensible evidence.
It is not a general manufacturer catalogue.

A manufacturer family resemblance, ABEL or later WinCUPL support, PALASM
support, or a programmer's device list is a research lead—not proof that
the bundled CUPL 3.2 toolchain can generate the correct JEDEC file.
Do not conflate different architectures, package variants, pinouts or
fuse maps merely because their names are similar.

## Canonical data and derived views

- Canonical master: [`CUPL32_devices.csv`](../../CUPL32_devices.csv)
- Devices with one or more order codes:
  [`CUPL32_devices_with_order_codes.csv`](CUPL32_devices_with_order_codes.csv)
- Devices whose order-code field is unresolved:
  [`CUPL32_devices_without_order_codes.csv`](CUPL32_devices_without_order_codes.csv)
- Full research notes and source links:
  [`README.md`](README.md)
- Structural validator:
  [`validate_cupl32_catalog.py`](validate_cupl32_catalog.py)

The master is the only authoritative editable catalogue. The two lists are
derived, mutually exclusive views, not independent databases. Their rows
must preserve the master's order and all five fields exactly. The validator
checks that both derived files are exact partitions of the master.

The CSV schema is fixed at five columns:

`arch,tipus,pterms,fuses,rendelesi kod`

- `tipus` is the exact CUPL 3.2 mnemonic.
- `pterms` and `fuses` must match `apps_extracted/CUPL/0.LST`.
- `rendelesi kod` contains one or more specific manufacturer ordering
  codes separated by semicolons, or is empty when no defensible code has
  been established.
- Do not add columns without a project-level schema decision.

## Frozen snapshot

| Measure | Value |
|---|---:|
| Canonical catalogue rows | 323 |
| Unique physical CUPL 3.2 mnemonics | 323 |
| Rows with at least one order code | 293 |
| Rows with blank order-code field | 30 |
| Nonempty order-code entries | 1,388 |
| Distinct order-code strings | 1,185 |
| Shared order-code strings across mnemonics | 97 |
| Shared strings spanning different Pterms/fuses pairs | 0 |
| 0.LST device records | 326 |
| Physical 0.LST records before duplicate collapse | 324 |
| Unique physical 0.LST mnemonics | 323 |

The 0.LST contains one repeated `p1016et6` entry (identical metadata) and
two nonphysical generic targets, `VIRTUAL` and `pld9000`. The two
pseudo-targets are excluded and the repeated mnemonic is represented once.
The catalogue and 0.LST have exact physical mnemonic coverage; there are no
missing or extra target names and no Pterms/fuse-count mismatches.

### The 30 unresolved rows

- `f529`
- `p16rsp4`
- `p16rsp6`
- `p16rsp8`
- `p16sp8`
- `p1020p8`
- `p20rsp4`
- `p20rsp6`
- `p20rsp8`
- `f30k12`
- `f22v8z`
- `f22v8zd`
- `f22v8zs`
- `pc508`
- `f501`
- `f502`
- `ep1200`
- `p64r32`
- `ra5p16`
- `ra6p16`
- `p1020p8lcc`
- `p20rsp4lcc`
- `p20rsp6lcc`
- `p20rsp8lcc`
- `p20sp8lcc`
- `p22rx8lcc`
- `p29ma16lcc`
- `p20rs4mlcc`
- `p20rs10mlcc`
- `p20rs8mlcc`

An empty order-code field means **unresolved**, not unsupported and not
incompatible. These rows are deliberately parked for a later, evidence-led
research phase. Earlier investigations and their bounded conclusions are
documented in the research sections of `README.md`; do not repeat them
unless a genuinely new primary source, JEDEC file, programming algorithm
or exact physical specimen becomes available.

## Validation baseline and CI

Baseline file blob SHAs at the start of the handoff work:

- `CUPL32_devices.csv`: `c2f9a8ad26bb619e4454b1a4e56bc00e79dec718`
- `tools/cupl32_catalog/README.md`: `012bdea9c50b1bfb00c4f8c4833ef1574cefbe35`
- `apps_extracted/CUPL/0.LST`: `870c184a24b9afbdd63c31bd83441dfa70a58172`
- `validate_cupl32_catalog.py`: `5052babde007721bab596ccbbe2747dada30f18e`

The previous baseline GitHub Actions validation on commit
`d9ad2c212892b4bb666ebcb4afc677f3a86210ad` completed successfully:
[run 46234162712](https://github.com/mx75/gepterv/actions/runs/46234162712).

The validator checks the five-column schema, unique mnemonics, integer
metadata, exact 0.LST coverage and Pterms/fuses, and ordering-code list
structure. The handoff adds checks that the two derived lists exactly match
the corresponding rows of the canonical master. A successful structural
check does **not** certify the manufacturer validity of every order code
or prove complete JEDEC fuse-map equivalence.

Run from the repository root:

```sh
python tools/cupl32_catalog/validate_cupl32_catalog.py
```

GitHub Actions workflow:
`.github/workflows/cupl32-catalog-validation.yml`.

## Research rules and scope discipline

1. Investigate only targets belonging to the current development environment.
2. Require manufacturer evidence for device identity and exact orderable
   package/suffix; treat third-party listings as corroboration only.
3. Keep architecture, pin count, Pterms, fuse count and package variants
   distinct. Matching one property is not enough.
4. For a programming-equivalence claim, seek an exact JEDEC `QF` value
   and complete fuse-coordinate/programming map, or a validated JEDEC
   comparison. Do not equate equal total fuse counts with identical maps.
5. Add only specific, manufacturer-valid order codes. Never fill blanks
   merely to make the list look complete.
6. Group related targets into a single research package. Once the relevant
   primary sources have been exhausted, record the bounded result and park
   it. Do not append repetitive negative-search notes.
7. Reopen a parked item only on genuinely new evidence.

The existing README records the research packages and the investigations
already completed (including the Ricoh EPL16 Group-II mapping, package
corrections, and the later device-specific follow-ups). It is the research
history; this handoff is the concise operational state.

## Starting a separate CUPL 4 project

**One project = one development environment.** Do not continue CUPL 4
research in this CUPL 3.2 project.

In the new CUPL 4 project, the first task is to inspect this handoff and the
three CUPL 3.2 CSV files above. Then:

1. Build a fresh CUPL 4 target list from the CUPL 4 files actually present
   in the repository; do not assume the CUPL 3.2 list is identical.
2. Compare CUPL 4 mnemonics with the complete CUPL 3.2 master, not only
   the 293 coded rows. Use mnemonic as the first comparison key, then
   compare Pterms/fuses and any available pin/package metadata.
3. Treat same mnemonic with different metadata as a distinct unresolved
   compatibility question. Do not silently inherit CUPL 3.2 order codes.
4. Prioritize CUPL 4 targets that are not represented in CUPL 3.2.
   Common targets are already known identities, but CUPL 4-specific
   differences still require checking.
5. Maintain CUPL 4's own canonical master, coded/uncoded derived views,
   README and handoff. Do not edit the CUPL 3.2 catalogue from the CUPL 4
   project.

The later cross-environment phase can revisit the 30 parked CUPL 3.2 rows
after all repository development environments have been catalogued.
