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
