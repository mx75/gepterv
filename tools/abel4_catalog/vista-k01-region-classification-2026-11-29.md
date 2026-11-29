# VISTA K01 index-region classification — 2026-11-29

## Scope and input baseline

This pass classifies repeated K01 name/index entries against the already retrieved VISTA files. It does not attempt to assign DBD field names or infer JEDEC-generation capability.

- Repository baseline: `main` at `6cce61cb58b56a233e54483c589abe5edc1b169f`.
- Latest ABEL4 workflow run observed before analysis: #18, run ID `46280081531`, completed/success; artifact ID `15317204369`.
- Artifact files used: D01 (1,694,720 bytes), D02 (87,040 bytes), DBD (3,215 bytes), K01 (1,040,384 bytes).
- No workflow change was made during this pass.

## Record-pattern observations

K01 contains repeated 56-byte-spaced entries. Printable strings appear at different offsets within those entries/regions, so a single fixed string offset is not a safe global record locator. The useful join fields are relative to the beginning of each candidate name string:

- D01-oriented candidate: little-endian 32-bit value at K01 name offset +16. In D01, the corresponding value is 24 bytes before the device/part name associated with a `no_stock_number` marker.
- D02-oriented candidate: little-endian 16-bit value at K01 name offset +46. In D02, the corresponding identifier is a 32-bit little-endian value 32 bytes before the corresponding name.
- These are distinct identifier spaces. Values must never be compared across them.

D01 name extraction was constrained to the repeated D01 pattern: the name begins 40 bytes before each `no_stock_number\0` marker, and the candidate 32-bit key is 24 bytes before that name. This avoids treating arbitrary printable strings elsewhere in a D01 record as names.

## Measured joins

### D01-oriented references

Scanning K01 strings and checking the +16 field against the D01 marker-associated key/name records produced:

- 527 K01 occurrences with a D01-key candidate that exists in the D01 key index.
- 303 distinct K01 (name, D01-key) pairs.
- 514 occurrences where the K01 name is also an exact name in the D01 record group for that key.
- 13 distinct non-literal name cases: `F9804CX_GEN`, `MACH110_GEN`, `MACH120_GEN`, `MACH130_GEN`, `MACH210_GEN`, `MACH215_GEN`, `MACH220_GEN`, `MACH230_GEN`, `NO_ABEL`, `P5016_GEN`, `P5024_GEN`, `P5032C_GEN`, and `P5032_GEN`. These share a D01 key with related physical part/device names, but are not literal D01 names under that key. Preserve them as special cross-reference cases; do not normalize them into exact matches.
- Exact D01 joins occur in contiguous runs of 56-byte-spaced K01 entries. The exact-match scan produced 45 runs; 23 runs contain 17 consecutive entries. This supports a repeated index-entry stride, but does not by itself prove every table boundary or row type.

### D02-oriented references

Checking the K01 +46 16-bit value against the D02 name/identifier pairs produced:

- 609 raw candidate occurrences.
- 585 occurrences where the K01 name exactly matches the D02 name associated with that identifier.
- 290 distinct exact (name, D02-ID) pairs.
- The remaining 24 candidate occurrences have a +46 value that exists in the D02 identifier set, but the K01 string is not the name associated with that ID. They are false positives from a numeric-slot-only scan and are excluded from the exact join.
- Exact D02 joins occur in 56-byte-spaced runs: 79 runs, including 19 runs of 17 consecutive entries.

## Cross-index comparison

The exact D01 and D02 joins share 290 names. The 13 additional D01-side names are the `*_GEN` / `NO_ABEL` cases listed above. The D02-side set has 13 different names not present as exact D01-side names: `A1225-PG100B`, `F9804`, `MACH110`, `MACH120`, `MACH130`, `MACH210`, `MACH215`, `MACH220`, `MACH230`, `P5016`, `P5024`, `P5032`, and `P5032C`.

This pattern is consistent with K01 carrying separate references into two related but non-identical VISTA record collections. It is not yet a formal proof that these collections correspond exactly to particular DBD logical tables such as `CHIP_INFO` or `ARCH_INFO`.

## Interpretation limits

- The +16 D01 key and +46 D02 identifier correlations are byte-level joins supported by many exact name matches, not guesses based on family names.
- D01 keys may group multiple manufacturer part designations under a shared device key. The key must not be interpreted as a unique physical order code.
- The 56-byte spacing is a repeated entry pattern. K01 also contains other printable strings and multiple regions; the 56-byte pattern alone is not enough to assign every string a record type.
- DBD logical labels (`ARCH_INFO`, `CHIP_INFO`, `MAN_INFO`, `ARCH_TO_CHIP`, `ARCH_ALIASES`, `MAN_TO_CHIP`) still have not been tied to physical byte offsets.
- No conclusion about successful JEDEC generation follows from these selector database joins.

## Next bounded step

Inspect DBD descriptor structures and determine whether the physical D01/D02 record groups can be tied to the logical DBD table names and field types. If the dictionary cannot resolve that mapping, stop binary-format speculation and move to an ABEL4.EXE runtime/device-lookup test in a DOS-compatible environment. Do not repeat the BDS unmatched-target review or begin order-code research.
