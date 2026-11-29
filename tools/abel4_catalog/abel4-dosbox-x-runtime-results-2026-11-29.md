# ABEL4 DOSBox-X runtime probe results — 2026-11-29

## Summary

**The test harness runs, but the ABEL compiler did not reach a target-specific result. No new JEDEC file was generated.** All three probes and the known-source control stop at the same FPU-emulation diagnostic while processing the source's `DEVICE` declaration. This is an execution-environment failure, not evidence that any of the three target mnemonics is supported or unsupported.

## Environment and reproducibility

- Host: GitHub Actions `ubuntu-24.04`.
- Emulator: DOSBox-X `2024.03.01 SDL2`.
- CPU profile used in final runs: `cputype=386`, `fpu=387`, `core=normal`.
- The DOSBox-X `CONFIG -get` diagnostics independently confirmed `cpu cputype = 386` and `cpu fpu = 387`.
- Original DATAIO directory was copied to an isolated working tree for each probe.
- Original `ABEL4BAT.BAT` was preserved. A working copy `RTWRAP.BAT` differs only by commenting out deletion of the generated `<basename>.BAT`, so the generated commands remain available for inspection.
- `RTTEST.BAT` invokes the wrapper using `CALL` and records whether the wrapper returned a nonzero DOS ERRORLEVEL.
- The known `ACTLOW.ABL` control was run after deleting all of its old generated outputs from the disposable copy. Its historical `.JED` was therefore not mistaken for a new result.

## Final run

- Workflow run #6: [46282873704](https://github.com/mx75/gepterv/actions/runs/46282873704)
- Commit tested: `a6cec7c8555fef4c3cafbd4609c64fcac379ddc4`
- Conclusion: `completed/success` (the evidence-collection workflow completed; the compiler probes themselves failed as described below).
- Artifact: `abel4-dosbox-x-runtime-probes`, ID `15319170507`.

The same outcome appeared in earlier attempts:
- #1 `46282275471`: initial DOSBox-X run.
- #2 `46282398967`: explicit 386/387 command-line settings.
- #3 `46282490197`: added the known-source `ACTLOW` control and corrected batch return handling.
- #4 `46282648839`: moved the CPU/FPU profile into an explicit config file.
- #5 `46282785431`: added in-DOS `CONFIG -get` diagnostics.
- #6 `46282873704`: final reproducibility run with effective CPU/FPU values captured.

## Observed results

| Input | Target declaration | DOS wrapper status | Compiler output | New JEDEC |
|---|---|---|---|---|
| Known control `ACTLOW.ABL` | `p22v10` | `ABEL4BAT_ERRORLEVEL_GE_1` | Stops at source line 9, `actlow DEVICE 'p22v10';` | No |
| `RTEXACT.ABL` | `p22v10` | `ABEL4BAT_ERRORLEVEL_GE_1` | Stops at source line 5, device declaration | No |
| `RTSUFFIX.ABL` | `p16v8hdc` | `ABEL4BAT_ERRORLEVEL_GE_1` | Stops at source line 5, device declaration | No |
| `RTUNRES.ABL` | `e1210` | `ABEL4BAT_ERRORLEVEL_GE_1` | Stops at source line 5, device declaration | No |

Across all four runs:
- DOSBox-X host process exit status was 0; this is not the compiler's status.
- The DOS batch-level status file records `ABEL4BAT_ERRORLEVEL_GE_1`.
- The generated target-specific `.BAT` file is only 11 bytes (`@echo off`), indicating that the normal command sequence was not emitted.
- The generated `.LST` ends immediately after the `DEVICE` declaration.
- No new `.FIT`, `.DOC`, `.TT1`, `.TT2`, `.TT3`, or `.JED` was emitted for any probe.
- The DOSBox-X log contains the same diagnostic in each run:
  `ERROR FPU:8087 only fpu code used esc 3: group 4: subfunction :1`.
- The DOSBox-X console log also shows the shell's redirection notices. The per-run redirected `.LOG` files are empty.

## Interpretation

The known `ACTLOW` control fails at the same point as the three test inputs. That makes a target-specific rejection interpretation untenable: the compiler has not progressed far enough to distinguish `P22V10`, `P16V8HDC`, and `E1210`.

The FPU configuration was verified from inside DOSBox-X as 387, so the error is not explained simply by the emulator silently retaining its default FPU setting. It indicates a DOSBox-X FPU-instruction/emulation compatibility problem (or another low-level interaction that presents as this FPU diagnostic). Do not attribute the failure to the ABEL4 target database.

No conclusion is drawn about JEDEC support for any of the three targets.

## Next action

Stop trying source or target variants under this same DOSBox-X profile. The next useful step is to establish a second, independent DOS execution environment—preferably a booted FreeDOS image under QEMU or a PC emulator with a configurable 386/387 pair—and first rerun the known `ACTLOW` control. Only after the control reaches the later compiler stages should the three target probes be repeated. Preserve the current DOSBox-X artifacts as evidence of the failed emulator path.
