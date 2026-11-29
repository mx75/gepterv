# ABEL4 full target-to-.DEV directory census — 2026-11-29

## Baseline and method

- Repository: mx75/gepterv, branch main.
- Starting HEAD: 19b7b641c1b20138ff479e4232a78882d627e3ca.
- Latest visible Actions runs were the previously recorded QEMU/FreeDOS run #6 (46291838314, completed/failure) and #5 (46289740669, completed/success). No runtime work was performed; QEMU remains paused.
- Read `DEVICES.TXT` using its verified target field slice `[52:64]` and enumerated the 328 unique `.DEV` names from the validated trailing directory of `ABEL4PLD.DEV`.
- Compared uppercased target strings to uppercased directory basenames using exact equality. No fuzzy, suffix, family, or slash-expansion guesses were counted as exact.

## Census result

- Unique compiler target mnemonics in `DEVICES.TXT`: 264.
- Unique `.DEV` directory entries: 328.
- Exact target-name / `.DEV` basename matches: 224 (84.8%).
- Target names without a literal same-name `.DEV` entry: 40 (15.2%).

This is a directory-name crosswalk, not proof that each exact target compiles or produces JEDEC. The 40 non-exact cases may include slash-form aliases, compiler naming conventions, architecture indirection, or genuinely absent device payloads; the census alone does not distinguish these.

## All 40 targets without literal same-name entry

`ACT1`, `E1210`, `E1800`, `E5AC312`, `E5AC324`, `F42VA12`, `F42VA12C`, `F9804CX`, `FMAPL128`, `FMAPL144`, `FPGA2020`, `H2020A84`, `LCA2000`, `LCA3000`, `MACH110/A`, `MACH120/A`, `MACH130/A`, `MACH210/A`, `MACH220/A`, `MACH230/A`, `P241`, `P24V10C/R/S`, `P2500`, `P448`, `P448C`, `P464`, `P464C`, `P48N22`, `P5000`, `P5016A/S`, `P5024A/S`, `P5032A/S`, `P5032AC/SC`, `P5100`, `P750`, `P750C`, `PML501`, `XC727268`, `XC727284`, `XC7723644`.

## Cross-checks against earlier findings

- The original 15 BDS-crosswalk unresolved targets are all within this 40-name set, except `P24V10C/R/S` has related exact component payloads `P24V10C.DEV`, `P24V10R.DEV`, and `P24V10S.DEV`; the combined slash-form target itself is not a literal basename.
- `F9804CX` still has only related `F9804C0/C1/C2/C4.DEV` entries, not a literal `F9804CX.DEV`.
- `XC727268`, `XC727284`, and `XC7723644` have no literal basename match. Do not infer the 68/84-pin or XC723644/XC7723644 relationships from neighboring names.
- Several slash-form names are compiler target strings, not necessarily literal file names. Any expansion must be backed by an explicit selector/compiler mapping or an independently documented naming rule; it is not counted in the 224 exact matches.

## Interpretation and next step

The full census broadens the previous 15-target investigation: there are 40 compiler target strings without literal `.DEV` filenames. The 224 exact matches give direct named-payload evidence for most of the compiler target list, while the 40 exceptions deserve a second-stage classification.

Next, classify the 40 exceptions into (a) slash-form/component names with matching component payloads, (b) explicit ARCH.BDS aliases or D02/K01 selector names, (c) related but non-exact `.DEV` entries, and (d) no corroborating static evidence. Keep these evidence classes separate. Do not call a directory match proof of JEDEC generation, and do not resume QEMU/FreeDOS until the DOS622 environment details are supplied.
