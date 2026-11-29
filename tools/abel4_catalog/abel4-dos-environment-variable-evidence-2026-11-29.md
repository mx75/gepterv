# ABEL4 DOS environment variable and utility-path evidence — 2026-11-29

## Scope and baseline

- Repository: `mx75/gepterv`, branch `main`; baseline commit `fd422479ef92e7ee072c925a427718a9efbc871d`.
- This pass was limited to readable ABEL4-related batch/config files under `apps_extracted/DATAIO`; no emulation or compile test was performed.
- Runtime work remains paused pending the user's real DOS622 setup details.

## Findings

### 1. `ABEL4DEV` is a documented-in-code path variable

`apps_extracted/DATAIO/FINDDEV4.BAT` uses `%ABEL4DEV%` to locate `DEVICES.TXT`:

- When `ABEL4DEV` is set: `find "%1" %ABEL4DEV%\devices.txt`.
- When it is not set: fallback path is `c:\dataio\lib4\devices.txt`.

This is direct evidence of a recognized environment variable for the ABEL4 device-library directory, rather than a guessed variable. Note casing in the script is mixed (`ABEL4DEV`); DOS environment variable names are generally case-insensitive.

### 2. `ABELPROG.BAT` uses `ABEL4DEV` for programmer terminal configuration

`apps_extracted/DATAIO/ABELPROG.BAT` runs `HITERM` with:

- `%ABEL4DEV%\ABELPROG.CFG` when `ABEL4DEV` is defined;
- local `ABELPROG.CFG` otherwise.

The repository contains `apps_extracted/DATAIO/LIB4/ABELPROG.CFG`, whose content is a HiTerm programmer-mode configuration (mode P, baud 9600, parity N, 8 bits, 1 stop bit, COM1, auto computer detection). These settings concern programmer terminal setup; they are not demonstrated to be necessary for logic compilation/fitting.

### 3. Batch utility and compiler pipeline distinction

`ABEL4BAT.BAT` calls `AHDL2PLA <basename> -list -batch`, then invokes the generated `<basename>.BAT` through `COMMAND /C` and deletes it. It documents additional options passed through arguments or source `OPTIONS` statements.

`ABELBAT2.BAT` executes the downstream `PLAOPT`, `FUSEASM`, and `JEDSIM` stages, aborting on errorlevel 1 at the first two stages.

These scripts are workflow wrappers, not evidence that the full runtime is correctly configured in a given machine.

### 4. What is still unknown

- The user's real `PATH`, `ABEL4DEV` value, working directory, and any other variables or startup scripts are not yet available.
- The actual compiler/tool executable paths and whether the user's environment includes files beyond the repository extraction are not confirmed.
- `ABEL4DEV` is the only environment variable identified directly in the examined scripts. Do not infer additional variables from sibling environments or product versions.

## Conclusion

The first concrete DOS setup variable to ask the user to confirm is `ABEL4DEV`, along with the actual ABEL4 program directory and `PATH`. Its library path likely points to the directory containing `DEVICES.TXT` (the extracted repo layout uses `DATAIO\LIB4`), but do not assume the user's live path is identical.

## Next step

Once the user provides DOS622 environment details, mirror the actual `PATH`, `ABEL4DEV`, and launch/working-directory setup in a controlled runtime test. Until then, avoid emulation and compilation attempts.
