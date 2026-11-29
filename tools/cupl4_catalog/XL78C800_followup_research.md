# Exel XL78C800 — follow-up name cross-check

**Date:** 2026-11-29

## Finding

A Xeltek SP580/SP580U device list (dated 2010) lists the related ERASIC families XLE78C800 and XLS78C800 in P and S package variants, with -25, -35 and -45 speed suffixes. These strings are not accepted as order codes for CUPL4 mnemonic `xl78c800`: they use different base prefixes and the list does not establish a mapping from the CUPL4 target to the exact device family or package variant.

The available XL78C800 device-sheet OCR continues to identify the base XL78C800 as a 600–800 gate-equivalent ERASIC in a 24-pin skinny DIP, package P3, but no complete manufacturer ordering table has been found.

## Catalogue action

None. Keep `xl78c800` unresolved. Do not normalize XLE/XLS-prefixed names to XL78C800 or infer a speed suffix.

## Sources

- Xeltek, SP580/SP580U device list, 2010: https://www.xeltek.com/software/sp580/sp580uDevice.pdf
- DatasheetArchive XL78C800 index/OCR: https://www.datasheetarchive.com/?q=XL78C800
