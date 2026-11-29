# Exel XL78C800 — architecture and package cross-check

**Date:** 2026-11-29

## Finding

The earlier Xeltek list screen was insufficient to identify an exact manufacturer order code, and that limitation remains. A stronger, contemporaneous source now resolves the family-level classification:

- CUPL4 release notes explicitly list **Exel XL78C800** under “New Device Architectures” and map it to mnemonic `xl78c800`.
- Data I/O's 1991 *Wall Chart of Programmable Devices* lists manufacturer **EXEL**, device **78C800**, part type **ERASIC**, in 24-pin DIP and 28-pin PLCC packages. It also lists support in ABEL and several Data I/O programmer families.
- CUPL4 `0DEV.LST` gives `xl78c800` as 24 pins / 66 Pterms / 6400 fuses / revision 01. The 24-pin DIP entry in the Data I/O chart is consistent with that physical package.

The CUPL4 release notes' XL78C800 spelling and the wall chart's 78C800 base spelling are not a full manufacturer order-code mapping. The chart's family/product and programmer pinout codes are not commercial part numbers. The 28-pin PLCC entry does not authorize an LCC order-code suffix or an additional CUPL4 target.

## Catalogue action

Set `xl78c800.arch = erasic`. Keep `order_codes` empty and leave the row in `CUPL4_devices_without_order_codes.csv`. No speed, temperature, or package suffix has been inferred. The earlier conclusion that even the architecture identity was unresolved is superseded; only the exact order code remains unresolved.

## Sources

- Data I/O, *The 1991 Wall Chart of Programmable Devices*, EXEL 78C800 entries (ERASIC; 24-pin DIP; 28-pin PLCC): https://ftpmirror.your.org/pub/misc/bitsavers/test_equipment/dataIO/wall_chart/1991_DIO_Wall_Chart.pdf
- CUPL4 release notes, “New Device Architectures” (repository source): Exel XL78C800 -> `xl78c800`.
- CUPL4 device metadata: `apps_extracted/CUPL4/0DEV.LST`.

## Previous lead retained with limitation

Xeltek SP580/SP580U's 2010 list contains XLE78C800 and XLS78C800 in P/S package variants and speed grades. Those differently prefixed names are not accepted as order codes for CUPL4's XL78C800. They do not replace the manufacturer ordering table that is still missing.
