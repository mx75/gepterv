# ABEL4 BDS parser and first target crosswalk — 2026-11-29

## Baseline

This work began at `main` commit `ccff4b6515f5c63b5ac038a7fd3de6d4514349dd`. The latest five Actions runs at start were successful CUPL4 validations only; no ABEL4 run was present.

## Parser added

New script: `tools/abel4_catalog/parse_bds_sources.py`.

Inputs:
- all 22 manufacturer files matching `apps_extracted/DATAIO/LIB4/BDS/*.BDS`, excluding `ARCH.BDS`;
- `apps_extracted/DATAIO/LIB4/BDS/ARCH.BDS`;
- `apps_extracted/DATAIO/LIB4/DEVICES.TXT`.

Parsing rules:
- BDS logical lines join backslash continuations, retaining the starting physical line number.
- Manufacturer and architecture `$C2` rows must have exactly 19 whitespace-separated tokens. The parser maps all documented fields (manufacturer, part, type, technology, package, device name, pins, specification, erasable, preload, family, pinout, device ID, speed, setup, hold, power, price).
- `ARCH.BDS` `$HARDWIRE` rows preserve their numeric parameter vector and record its token count. The vector is not interpreted as pin/fuse behavior.
- `$ALIAS` rows are expanded into canonical-name / alias-name pairs. The one-token `$ALIAS NO_ABEL` directive is preserved as a sentinel in the summary, not treated as an ordinary pair.
- Vendor rows whose device name is `NO_ABEL` remain in the manufacturer source export but are excluded from the compiler-device-name match index.
- `DEVICES.TXT` targets are extracted with the already verified fixed-width slice [52:64].

Outputs under `build/abel4_bds/`:
- `manufacturer_parts.csv`
- `architecture_records.csv`
- `hardwire_definitions.csv`
- `aliases.csv`
- `target_crosswalk.csv`
- `unmatched_targets.csv`
- `summary.json`

Crosswalk evidence classes:
- `exact`: literal target name matches a BDS/ARCH/alias name.
- `normalized_candidate`: only case/punctuation-insensitive match. Candidate only, not a confirmed alias or supported compiler target.
- `unresolved`: no literal or normalized match.

This is deliberately conservative. It does not infer a match from family resemblance, suffix stripping, or a shared pin count. The manufacturer CSV retains physical part designation, package, pin count, and its internal device name, allowing later explicit joins.

## Validation guard

The parser currently asserts exactly 4,635 manufacturer `$C2` rows, the first-pass count established by reading the 22 source files. It also fails on any `$C2` record that does not contain exactly 19 tokens. This guard has not yet been executed by GitHub Actions at the time of this note; therefore the parser is committed but not yet CI-validated.

The existing `abel4-device-export.yml` workflow was updated to run the parser after the fixed-width DEVICES.TXT exporter and upload the new CSV/JSON outputs as artifacts. The workflow supports manual dispatch and daily schedule; no ABEL4 run was available after the change at documentation time.

## Current limitations / interpretation

- This crosswalk is a name-reconciliation report, not proof that each target generates a valid JEDEC file.
- A normalized candidate is never promoted to exact.
- `NO_ABEL` is preserved as a selector-source marker, but its exact compiler behavior should be verified before catalog status is assigned.
- The parser preserves the HARDWIRE numeric vector without assigning semantic meaning to its positions.
- No manufacturer ordering-code bulk research was started.

## Next step

Run the updated workflow and inspect its artifacts. Fix parser exceptions if any. Then analyze exact vs normalized vs unresolved target rows, and build an explicit evidence-backed mapping from each compiler mnemonic to architecture definition, alias chain, manufacturer part rows, package and pin count. Only after that should actual JEDEC generation be tested on representative targets.
