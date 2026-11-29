# CUPL 4 device catalogue

**Status:** 35 of 340 physical target mnemonics have evidence-backed manufacturer order codes; 314 remain unresolved  
**Source environment:** Logical Devices, Inc. CUPL 4.0a  
**Repository:** `mx75/gepterv`, branch `main`

## Scope

This catalogue covers physical PLD/PAL/GAL/FPLA/FPLS/PROM targets represented by the CUPL 4.0a device library in `apps_extracted/CUPL4/0DEV.LST`, and only manufacturer order codes for which the CUPL 4 toolchain's JEDEC capability can be defended. It is not a general manufacturer catalogue.

The target inventory is derived only from the CUPL 4.0a `CBLD` device-library listing. The generic `VIRTUAL` and `pld9000` entries are excluded. The library revision, pin count, Pterms and fuse count are preserved as reported; these fields are not proof that any particular commercial part is supported.

## Canonical data

- Master: [`CUPL4_devices.csv`](CUPL4_devices.csv)
- With established order codes: [`CUPL4_devices_with_order_codes.csv`](CUPL4_devices_with_order_codes.csv)
- Unresolved order codes: [`CUPL4_devices_without_order_codes.csv`](CUPL4_devices_without_order_codes.csv)
- Handoff: [`PROJECT_HANDOFF.md`](PROJECT_HANDOFF.md)
- Validator: [`validate_cupl4_catalog.py`](validate_cupl4_catalog.py)

The master is the only editable catalogue. The two order-code files are exact, mutually exclusive derived views. Do not edit them independently.

Schema:

`arch,mnemonic,pins,pterms,fuses,library_rev,order_codes`

- `mnemonic` is the exact CUPL 4 target mnemonic.
- `pins`, `pterms`, `fuses`, and `library_rev` are transcribed from `0DEV.LST`.
- `arch` remains `unclassified` until the architecture is established.
- `order_codes` is empty until a specific manufacturer order code is supported by defensible evidence; multiple codes are separated by semicolons.

## Initial inventory

- 340 unique physical mnemonics from `0DEV.LST`.
- 317 mnemonics also occur in the frozen CUPL 3.2 master.
- 23 mnemonics are CUPL 4-only relative to CUPL 3.2.
- 6 CUPL 3.2 mnemonics are absent from the CUPL 4 list.
- Two common mnemonics have Pterms/fuse metadata differences: `f273` (42 / 2714 vs 42 / 2698) and `p7c331` (216 / 11934 vs 216 / 11935).

These are inventory comparisons, not claims of JEDEC-map compatibility. Equal Pterms/fuse totals do not prove equal fuse coordinates or programming algorithms. Different totals must remain explicitly unresolved.

## Evidence rules

1. A target must be present in the CUPL 4 device library.
2. Manufacturer evidence is required for exact device identity, orderable suffix and package.
3. A manufacturer catalogue entry alone is not enough to prove CUPL 4 can produce the correct JEDEC.
4. Keep architecture, pin count, Pterms, fuse count, package and fuse map distinctions intact.
5. For programming equivalence, seek an exact JEDEC QF value and complete fuse-coordinate/programming map, or a validated JEDEC comparison.
6. Never inherit CUPL 3.2 order codes automatically.
7. Keep unresolved targets unresolved after bounded research; do not manufacture closure.
8. Group research by related targets and reopen parked items only on genuinely new evidence.

## Validation

Run from the repository root:

```sh
python tools/cupl4_catalog/validate_cupl4_catalog.py
```

The validator checks the canonical schema, unique mnemonic set, exact metadata against `apps_extracted/CUPL4/0DEV.LST`, and exact derived-view partitions. Structural CI success does not certify manufacturer order-code validity or JEDEC fuse-map equivalence.


## Current evidence count

As of 2026-11-29, 22 mnemonic rows have at least one evidence-backed manufacturer order code; 318 remain unresolved. The latest addition is `ATF22V10C-10JC` for `g22v10lcc`, supported by the Atmel ATF22V10C(Q) datasheet's 5892-fuse GAL-mode mapping, explicit WinCUPL `G22V10LCC` selection, and 28-lead PLCC ordering entry. See the handoff and order-code research note for the evidence and limitations.


Lattice ispGAL16Z8 follow-up: four 28-pin LCC mode targets now carry the exact commercial PLCC order codes `ispGAL16Z8-20LJ` and `ispGAL16Z8-25LJ`. The Lattice 1991 databook maps the CUPL G16V8/G16V8S/G16V8MA/G16V8MS compiler modes and confirms the 2195-fuse ispGAL16Z8 architecture. See `CUPL4_order_code_research.md`.


MMI PAL10H8 family update: the nine combinatorial 20-pin targets `p10h8`, `p12h6`, `p14h4`, `p16h2`, `p16c1`, `p10l8`, `p12l6`, `p14l4`, and `p16l2` now carry three exact M38510 replacement PINs each, based on DLA Standard Microcircuit Drawing 81035 and its approved-sources bulletin. See `CUPL4_order_code_research.md` for the device mapping, package variants, and evidence boundaries.
