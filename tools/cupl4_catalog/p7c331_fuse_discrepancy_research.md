# CUPL 4 / CUPL 3.2 common-target discrepancy — p7c331

**Date:** 2026-11-29  
**Status:** identity strongly corroborated; one-fuse discrepancy unresolved  
**Catalogue action:** none; no CSV fields changed.

## Environment records

The bundled device-library listings contain the following exact records:

| Source | Mnemonic | Library revision | Pins | Fuses | Pterms |
|---|---|---:|---:|---:|---:|
| CUPL 4 `apps_extracted/CUPL4/0DEV.LST` | `p7c331` | 04 | 28 | 11934 | 216 |
| CUPL 3.2 `apps_extracted/CUPL/0.LST` | `p7c331` | 03 | 28 | 11935 | 216 |

The mnemonic, pin count and Pterms match; the aggregate fuse count differs by one. The library revision also differs (04 versus 03). Neither difference alone explains the actual fuse-map structure.

## Manufacturer identity evidence

Cypress Semiconductor's CY7C331 datasheet identifies the device as an asynchronous registered EPLD with twelve I/O macrocells, 192 product terms, a 28-pin package, and a programmable AND array described as 192 × 62. The pin count and broad architecture are consistent with the CUPL `p7c331` record. The Cypress 1990 *BiCMOS/CMOS Data Book* also indexes CY7C331 as an asynchronous registered EPLD and lists its 28-pin family/package availability.

The 1994 Cypress *Programmable Logic Data Book* gives an explicit CY7C331 ordering table. Commercial examples include `CY7C331-20HC`, `CY7C331-20JC`, `CY7C331-20PC`, and `CY7C331-20WC`; military entries include several -25/-30/-40 variants. This is strong evidence for the likely manufacturer device family behind the mnemonic, but it does not resolve why the two CUPL library revisions report different total fuse counts.

## Why the discrepancy remains open

The CY7C331 datasheet describes a 192 × 62 programmable AND array (11,904 array intersections) and 192 product terms, but the inspected manufacturer material does not provide an explicit JEDEC `QF` total or a complete programming-coordinate map that can be compared directly with either CUPL library record. The datasheet's block diagram and functional description are not enough to determine whether the one-count difference is a security/configuration fuse, a reserved cell, a library accounting convention, or an actual target-map change.

The two bundled listings identify library revisions 03 and 04, respectively. A revision change is a plausible research lead, not an explanation: no revision history or device-library change log was found that states what changed in the p7c331 fuse map.

## Conclusion

- Treat `p7c331` as a likely Cypress CY7C331 mapping, supported by manufacturer architecture and 28-pin evidence.
- Do **not** claim fuse-map equivalence between CUPL 3.2 and CUPL 4.
- Do **not** infer that the one extra CUPL 3.2 fuse is merely a security bit.
- Keep the discrepancy open until a manufacturer JEDEC/QF specification, a complete fuse-coordinate map, or a validated JEDEC output from each compiler version is available.
- No catalogue or order-code CSV change is justified by this evidence.

## Sources

1. Cypress Semiconductor, *CY7C331 Asynchronous Registered EPLD*, January 1989, revised December 1992, especially the 192 × 62 array diagram and device architecture. [CY7C331-20JC datasheet mirror](https://www.alldatasheet.com/html-pdf/256682/CYPRESS/CY7C331-20JC/299/1/CY7C331-20JC.html).
2. Cypress Semiconductor, *BiCMOS/CMOS Data Book* (1990), CY7C331 product selector row and device index, [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1990_Cypress_BiCMOS_CMOS_Data_Book.pdf).
3. Cypress Semiconductor, *Programmable Logic Data Book* (1994), CY7C331 device description and explicit ordering table, [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1994_Cypress_Programmable_Logic_Data_Book.pdf).
4. Bundled CUPL 4 target listing: [`0DEV.LST`](../../apps_extracted/CUPL4/0DEV.LST).
5. Bundled CUPL 3.2 target listing: [`0.LST`](../../apps_extracted/CUPL/0.LST).


## Additional manufacturer clue: explicit security-bit feature (1996)

A later Cypress *Programmable Logic Data Book* (1996, printed page 2-69) explicitly lists a **security bit** among the CY7C331 features. The same datasheet confirms the 192 × 62 programmable AND array and the 28-pin package. This adds a plausible architectural explanation worth testing: the CUPL library totals differ by exactly one, and one implementation may count a security-related fuse while the other does not.

That remains only a hypothesis. The datasheet does not state the total JEDEC fuse count, does not identify the security bit's fuse coordinate, and does not say whether the security bit is included in the compiler's aggregate fuse total. The arithmetic 192 × 62 = 11,904, leaving 30 or 31 cells beyond the raw array in the two library totals, is not enough to assign those cells to specific functions.

The manufacturer document also does not provide a JEDEC `QF` value; a text search of the full 1996 databook finds no `QF` entry for CY7C331. Therefore the new source strengthens the security-bit hypothesis but does not close the discrepancy.

**Updated conclusion:** keep both library values as recorded and keep the compatibility question open. Do not normalize either fuse count or claim that the one-count difference is explained by the security bit without a complete fuse map or explicit manufacturer programming specification.

Additional source: Cypress Semiconductor, *Programmable Logic Data Book*, 1996, CY7C331 datasheet, printed page 2-69, especially the Features list and 192 × 62 array diagram, [Bitsavers PDF](https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1996_Cypress_Programmable_Logic_Data_Book.pdf).


## Additional manufacturer-source review — Cypress 1994/1995 data book (2026-11-29)

A later primary Cypress source was inspected: *1994/1995 Programmable Logic Data Book*, document 38-00066-D, CY7C331 section, printed pages 2-112 through 2-125. It confirms the family identity and provides a device-specific ordering table.

Manufacturer-confirmed facts:
- CY7C331 is an asynchronous registered EPLD with twelve I/O macrocells and a security bit.
- The datasheet states **192 product terms** and a 28-pin slim-line DIP, also available in 28-pin PLCC.
- Its I/O/macrocell arrangement, pin descriptions, and 28-pin package are consistent with the previously identified likely CY7C331 family.
- The ordering table lists exact commercial codes `CY7C331-20HC`, `CY7C331-20JC`, `CY7C331-20PC`, `CY7C331-20WC`, and `CY7C331-25HC`, `-25JC`, `-25PC`, `-25WC`; it also lists military -25/-30/-40 variants with package suffixes. The table identifies `J64` as 28-lead plastic PLCC, `H64` as windowed leaded chip carrier, `L64` as square leadless chip carrier, and other package classes.

This source does **not** close the CUPL discrepancy:
- CUPL4 `p7c331` is 28 pins / 216 Pterms / 11934 fuses / library rev04.
- CUPL3.2 `p7c331` is 28 pins / 216 Pterms / 11935 fuses / library rev03.
- Cypress specifies 192 physical product terms, not CUPL's 216 library Pterms. The two counts must not be treated as identical fields.
- The 1994 data book confirms the existence of a security bit, but does not publish an explicit JEDEC QF count or a complete fuse-coordinate map that locates the security bit relative to the 11934/11935 compiler totals. Therefore the one-fuse delta cannot responsibly be attributed to the security bit.
- The CY7C331 ordering codes are valid manufacturer order codes for the device family, but the CUPL4 mnemonic-to-device mapping remains unproven at the required fuse-map level. They are retained here as candidates only and are **not** added to the catalogue.

**Decision:** no CSV changes. Keep `p7c331` unresolved until an exact manufacturer JEDEC/QF specification, a complete programming map, or validated JEDEC output from each compiler revision is available.

Primary source: Cypress Semiconductor, *1994/1995 Programmable Logic Data Book*, document 38-00066-D, CY7C331 device description, architecture, logic diagrams and Ordering Information, printed pp. 2-112–2-125, [PDF](https://device.report/m/dc9f3bfae52a411e636281888fd89d421efc876ad8cbf993ac9aa2c69a8b51f7). In particular, the device description and security-bit statement are on p. 2-112; macrocell/product-term structure is on pp. 2-113–2-114; ordering codes and package classes are on p. 2-124.


## Resolution via CUPL4 revision history (2026-11-29)

The CUPL4 4.0a release notes explicitly state that `p7c331` revision 04 **corrected the total number of fuses**. The source lists confirm the before/after: CUPL3.2 rev03 = 28 pins / 216 Pterms / 11935 fuses; CUPL4 rev04 = 28 / 216 / 11934. This establishes that the one-fuse delta is a compiler-library correction, not evidence of a different physical target. The exact mnemonic, pins and Pterms are unchanged.

Accordingly, the previously audited 26-code CUPL32 `p7c331` list is now inherited verbatim into CUPL4, and architecture is classified `epld` from the exact CUPL32 target classification. CUPL4 metadata stays at its corrected 11934 fuse count and rev04. This resolves the transfer exception; it does not prove a specific JEDEC fuse-coordinate explanation and does not justify ignoring unexplained fuse mismatches on other targets. The other mismatch `f273` remains unresolved.

No new order code was inferred: all 26 exact CY7C331 strings come from the already audited CUPL32 canonical master. Current CUPL4 result after this change: 311 coded / 29 unresolved.
