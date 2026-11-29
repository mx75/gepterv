# ABEL4.EXE runtime test preparation — 2026-11-29

## Baseline and execution feasibility

- Repository baseline before this task: `main` HEAD `174acbc08811d68047d146f2cff68bc7b0d97e8e`.
- The five most recent repository-wide Actions runs did not include a newer ABEL4 export run; the latest known ABEL4 export remains run #18 (`46280081531`), completed/success. This task does not change the ABEL4 export workflow.
- The current analysis container is Linux x86_64. Checked for `dosbox`, `dosbox-x`, `dosemu`, `wine`, and `qemu-system-i386`; none is installed. No ABEL4 runtime execution was possible in this environment. No compiler result is claimed.

## Original command path established from repository files

The original `apps_extracted/DATAIO/ABEL4BAT.BAT` documents the entry point:

```bat
ABEL4BAT source_basename
```

It verifies `source_basename.ABL`, invokes:

```bat
AHDL2PLA source_basename -list -batch
```

and, if that step succeeds, executes the generated `source_basename.BAT` through `COMMAND /C`. The generated batch is then deleted. Therefore preserve the console output and copy generated intermediates before cleanup if needed.

The separate `ABELBAT2.BAT` documents the downstream ABEL-PLA stages:

1. `PLAOPT source.TT1`
2. `FUSEASM source.TT2`
3. `JEDSIM output.JED`

The actual generated batch is the authoritative record of which options and stages were invoked for a given run; do not assume undocumented defaults.

## Existing sample is not a fresh validation

The repository includes `ACTLOW.ABL`, `ACTLOW.LST`, `ACTLOW.FIT`, `ACTLOW.DOC`, and `ACTLOW.JED`. The source declares `DEVICE 'p22v10'`, and the FIT output records `$DEVICE p22v10`. However, the existing JEDEC header identifies its generator as **EZ-ABEL 4.32**, while the inspected `ABEL4LIB.INC` identifies library version **4.30**. These historical outputs demonstrate an example artifact set, not a fresh run of the current `ABEL4.EXE` plus this repository's current library. Do not use ACTLOW.JED as the exact-match control result for this investigation.

## Controlled test fixtures added

The three source files are deliberately minimal and use the same two-input AND function. They differ only in the declared device mnemonic:

| Fixture | Device declaration | Purpose | Prior evidence |
|---|---|---|---|
| `RTEXACT.ABL` | `p22v10` | Literal exact-match control | Existing DEVICES.TXT/BDS crosswalk and ACTLOW example |
| `RTSUFFIX.ABL` | `p16v8hdc` | Suffix/family candidate | Related P16V8HD BDS records; no explicit alias proof |
| `RTUNRES.ABL` | `e1210` | Unresolved mnemonic | No matching readable BDS part/device/architecture record found |

Files:
- `tools/abel4_catalog/runtime-tests/RTEXACT.ABL`
- `tools/abel4_catalog/runtime-tests/RTSUFFIX.ABL`
- `tools/abel4_catalog/runtime-tests/RTUNRES.ABL`

These are test inputs only; they have not been compiled or validated by ABEL4 yet.

## Run protocol for a DOS-compatible installation

1. Make a clean copy of the complete DATAIO installation tree, including the root executables and the `LIB4` directory. Do not run experiments in the only archival copy.
2. Place one fixture at a time in the DATAIO working directory beside `ABEL4BAT.BAT` and the executable tools. Preserve the `LIB4` relative directory and the installation's normal environment/configuration.
3. Start a fresh working directory for each fixture so stale `.BAT`, `.TT1`, `.TT2`, `.TT3`, `.FIT`, `.DOC`, or `.JED` files cannot be mistaken for new output.
4. Invoke exactly one fixture at a time, for example:
   ```bat
   ABEL4BAT RTEXACT
   ```
   Then repeat with `RTSUFFIX` and `RTUNRES`.
5. Capture the complete console transcript. Before the wrapper deletes its generated `.BAT`, preserve that file too. Keep all generated files with the fixture name.
6. For every run, record:
   - executable/library versions and environment;
   - exact command line and generated batch contents;
   - whether AHDL2PLA accepted the device declaration;
   - whether PLAOPT and FUSEASM completed;
   - whether JEDSIM produced a non-empty JEDEC file;
   - JEDEC header/device identification and checksum validity;
   - exact diagnostics and DOS ERRORLEVEL, where available.

## Interpretation rules

- AHDL2PLA accepting a device name is evidence of compiler recognition, not proof of JEDEC generation.
- A successful PLAOPT/FUSEASM path without a final valid JEDEC file is not a positive result.
- A generated, structurally valid JEDEC file is the positive outcome for this specific source/device test. It still does not establish all packages, ordering codes, or programming hardware support.
- If `RTUNRES` fails at device lookup, retain the exact diagnostic. If it proceeds, the current BDS crosswalk is incomplete for that target and must be revisited with the runtime evidence.
- If `RTSUFFIX` proceeds, record whether the generated JEDEC header names `P16V8HDC`, `P16V8HD`, or another target; do not infer alias equivalence from success alone.
- If even `RTEXACT` fails, first diagnose environment/library path and source syntax before drawing conclusions about device support.

## Current status and next action

**Prepared, not executed.** The current container has no DOS-compatible runtime, so the next step requires a real MS-DOS/FreeDOS/DOSBox-X environment or another validated DOS execution host. Once results are available, append the raw evidence and classify each target separately. Do not begin ordering-code research until this runtime check is complete.
