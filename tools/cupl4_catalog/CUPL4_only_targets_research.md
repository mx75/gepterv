# CUPL 4-only target research — first manufacturer mapping pass

**Snapshot:** 2026-11-29  
**Scope:** the 23 physical mnemonics present in CUPL 4.0a but absent from the frozen CUPL 3.2 master.  
**Status:** manufacturer/device-family associations transcribed from the CUPL 4.0a release notes; exact orderable suffixes and JEDEC-programmer part numbers are not established by this source.

## Primary evidence

The bundled [CUPL 4.0a README / release notes](../../apps_extracted/CUPL4/README) identify the following entries under “New Device Architectures”:

| Manufacturer as printed | Device name as printed | CUPL mnemonic(s) | Evidence strength |
|---|---|---|---|
| Cypress | CY10E301/100E301 | `p16p8c`, `p16p8clcc` | Explicit mnemonic mapping |
| Cypress | CY10E302/100E302 | `p16p4c`, `p16p4clcc` | Explicit mnemonic mapping |
| Cypress | PLDC18G8 | `p18g8` | Explicit mnemonic mapping |
| Exel | XL78C800 | `xl78c800` | Explicit mnemonic mapping |
| Intel | 85C224 | `pc224`, `pc224lcc` | Explicit mnemonic mapping |
| National | PAL1016C4/10016C4 | `p1016c4` | Explicit mnemonic mapping |
| National | PAL1016PE8/10016PE8 | `p1016pe8` | Explicit mnemonic mapping |
| National | PAL1020RP4/10020RP4 | `p1020rp4` | Explicit mnemonic mapping |
| Signetics | PHD48N22 | `f48n22` | Explicit mnemonic mapping |

The same release notes' “Device changes” section says that the **G20V8A LCC** and **G16Z8 LCC** mnemonics were added. This is family-level evidence for the LCC additions, but it does not identify a manufacturer orderable part number or enumerate every package/suffix variant represented in the CUPL library.

## Remaining CUPL 4-only mnemonics without a specific device-name mapping in these notes

- `g16v8a`
- `g16v8as`
- `g20v8a`
- `g20v8as`
- `g16z8lcc`
- `g16z8malcc`
- `g16z8mslcc`
- `g16z8slcc`
- `g20v8alcc`
- `g20v8aslcc`
- `g22v10lcc`

The G16Z8/G20V8A LCC family-level addition above is relevant context for several of these, but the release note does not spell out their complete suffix-level device mapping. They remain unresolved at the individual mnemonic level.


## Cross-check against the actual CUPL 4.0a device library

The 0DEV.LST inventory independently confirms all 23 CUPL4-only mnemonics as physical library entries and gives their library revision, pin count, Pterms, and fuse count. The following values are transcribed from that inventory:

| Mnemonic | Pins | Pterms | Fuses | Library rev |
|---|---:|---:|---:|---:|
| `g16v8a` | 20 | 64 | 2194 | 02 |
| `g16v8as` | 20 | 64 | 2194 | 01 |
| `p18g8` | 20 | 72 | 2624 | 01 |
| `g20v8a` | 24 | 64 | 2706 | 02 |
| `g20v8as` | 24 | 64 | 2706 | 01 |
| `p16p4c` | 24 | 32 | 2056 | 01 |
| `p16p8c` | 24 | 64 | 2056 | 01 |
| `pc224` | 24 | 72 | 3204 | 01 |
| `xl78c800` | 24 | 66 | 6400 | 01 |
| `p1016c4` | 28 | 32 | 2056 | 01 |
| `p1016pe8` | 28 | 64 | 2056 | 01 |
| `p1020rp4` | 28 | 32 | 2568 | 01 |
| `f48n22` | 68 | 73 | 7008 | 01 |
| `g16z8lcc` | 28 | 64 | 2195 | 03 |
| `g16z8malcc` | 28 | 64 | 2195 | 03 |
| `g16z8mslcc` | 28 | 64 | 2195 | 03 |
| `g16z8slcc` | 28 | 64 | 2195 | 03 |
| `g20v8alcc` | 28 | 64 | 2706 | 02 |
| `g20v8aslcc` | 28 | 64 | 2706 | 01 |
| `g22v10lcc` | 28 | 132 | 5892 | 02 |
| `p16p4clcc` | 28 | 32 | 2056 | 01 |
| `p16p8clcc` | 28 | 64 | 2056 | 01 |
| `pc224lcc` | 28 | 72 | 3204 | 01 |

### What the library cross-check adds

- The Cypress CY10E301/100E301 and CY10E302/100E302 mappings each have both a 24-pin and a 28-pin LCC mnemonic. The paired entries have matching Pterms/fuse counts, while the package pin count differs.
- The Intel 85C224 pair `pc224` / `pc224lcc` likewise has matching 72 Pterms and 3204 fuses, with 24-pin and 28-pin library targets respectively.
- The G16Z8 LCC variants all carry 64 Pterms, 2195 fuses, revision 03, and 28 pins. The G20V8A LCC variants carry 64 Pterms and 2706 fuses; `g20v8alcc` is revision 02 and `g20v8aslcc` revision 01.
- `g22v10lcc` is a 28-pin library target with 132 Pterms and 5892 fuses. The release notes list it as a new LCC mnemonic, but do not name a manufacturer/device order code for it.
- These library fields describe the CUPL target implementation. They do not prove that two different mnemonics are interchangeable, nor do equal fuse counts establish silicon compatibility.

The Quick Reference Guide's file-flow diagram explicitly identifies `.JED` as the JEDEC download file produced by CUPL and consumed by a logic programmer. This confirms that JEDEC is a supported output format of the environment. It does **not** by itself certify a specific third-party programmer or exact manufacturer ordering suffix for each device.


## Interpretation and limits

1. These notes are direct evidence that CUPL 4.0a added the named device/mnemonic associations to its supported device architectures.
2. The slash-separated manufacturer device strings are reproduced as printed. They are **not** normalized into a single exact orderable part number.
3. An LCC mnemonic is a package/library target designation; it is not, by itself, proof of an orderable suffix.
4. No `order_codes` field should be populated from this evidence alone. Exact manufacturer datasheets/catalogues and evidence that the specific order code is programmable through the relevant JEDEC workflow are still required.
5. The canonical CSV remains unchanged: all 340 targets stay present, and no architecture or order-code claim is inferred from this note.

## Sources

- [CUPL 4.0a README / Release Notes](../../apps_extracted/CUPL4/README), sections “New Device Architectures” and “Device changes”.
- [CUPL 4.0a physical target inventory](../../apps_extracted/CUPL4/0DEV.LST), which establishes that the listed mnemonics are in the CUPL 4 device library.
- [CUPL 4 catalogue handoff](PROJECT_HANDOFF.md), for the comparison baseline and evidence rules.
