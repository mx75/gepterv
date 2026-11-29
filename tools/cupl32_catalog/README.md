# CUPL 3.2 device catalogue

## Purpose and scope

`CUPL32_devices.csv` is a compatibility catalogue for the CUPL 3.2 toolchain
included in this repository. It is not a general PLD product catalogue.
A row belongs here only when its device mnemonic exists in the bundled
`apps_extracted/CUPL/0.LST`. The catalogue must not be expanded using
ABEL, later WinCUPL releases, or unrelated programmer support as if those
were proof of CUPL 3.2 compatibility.

## Project handoff and derived lists

The current state, file roles, validation baseline and instructions for
starting a separate CUPL 4 project are recorded in
[`PROJECT_HANDOFF.md`](PROJECT_HANDOFF.md). The two derived CSV views are
[`CUPL32_devices_with_order_codes.csv`](CUPL32_devices_with_order_codes.csv)
and [`CUPL32_devices_without_order_codes.csv`](CUPL32_devices_without_order_codes.csv).
The root `CUPL32_devices.csv` remains the canonical master; these files are
not independently maintained databases.

## CSV contract

The file has exactly five columns, in this order:

`arch,tipus,pterms,fuses,rendelesi kod`

- `arch`: logical device family.
- `tipus`: exact CUPL 3.2 mnemonic from `0.LST`.
- `pterms` and `fuses`: exact numeric values from `0.LST`.
- `rendelesi kod`: specific manufacturer ordering code(s), separated by
  semicolons. Leave empty when an exact, defensible ordering code has not
  been established. Do not infer a code from a merely similar family name.

Do not add columns without an explicit project-level schema decision.

## Validation

Run locally from the repository root:

```sh
python tools/cupl32_catalog/validate_cupl32_catalog.py
```

GitHub Actions runs the same check when the catalogue, CUPL device list,
validator, or workflow changes.

The validator checks:
- exact header and five-column row structure;
- nonempty architecture and mnemonic fields;
- unique CUPL mnemonics;
- integer `pterms` and `fuses` values;
- exact coverage of physical mnemonics in `0.LST` (excluding its
  `VIRTUAL` and `pld9000` pseudo-targets);
- exact `pterms`/`fuses` agreement with `0.LST`;
- empty or repeated entries within a semicolon-separated code list.

It also reports shared ordering-code strings across different CUPL mnemonics,
and separately flags cases where the same code is attached to different
pterms/fuses metadata. Equal-metadata overlaps may be intentional aliases;
different-metadata overlaps are higher-priority review items and must not be
silently treated as equivalent. Neither category is automatically removed
from the catalogue by the validator.

**A successful structural validation does not certify manufacturer ordering
codes.** Those require separate evidence, preferably manufacturer datasheets
or ordering tables, with programmer support lists used only as corroboration.
A programmer's support for a family does not by itself prove a particular
CUPL 3.2 mnemonic or ordering suffix.

## Audit snapshot — 2026-11-29

The current repository snapshot contains:
- 323 data rows and 323 unique physical CUPL mnemonics;
- 293 rows with at least one ordering code and 30 rows with an empty ordering-code field;
- 1,388 nonempty ordering-code entries and 1,185 distinct strings;
- 97 distinct ordering-code strings shared across more than one mnemonic;
- 0 shared-code strings span different pterms/fuses pairs.

The bundled `0.LST` contains 326 device records: 324 physical records,
one duplicate `p1016et6` record, and two nonphysical generic targets
(`VIRTUAL` and `pld9000`). After excluding the two pseudo-targets and
collapsing the identical duplicate, 323 unique physical mnemonics remain.
The catalogue contains each physical mnemonic once. The current baseline
was checked by GitHub Actions on commit `d9ad2c212892b4bb666ebcb4afc677f3a86210ad`;
run `46234162712` completed successfully. Structural validation does not
independently certify manufacturer ordering-code assignments.

Two derived CSV views are maintained under `tools/cupl32_catalog/`:
- `CUPL32_devices_with_order_codes.csv`: the 293 rows with nonempty order-code fields;
- `CUPL32_devices_without_order_codes.csv`: the 30 rows still awaiting defensible order-code identification.

The root `CUPL32_devices.csv` remains the canonical master. The two
derived files must be exact, disjoint partitions of that master and are
checked by the catalogue validator.

### Unresolved ordering-code rows

The following 30 rows remain blank because no sufficiently exact code has
been established:

`f529`, `p16rsp4`, `p16rsp6`, `p16rsp8`, `p16sp8`,
`p1020p8`, `p20rsp4`, `p20rsp6`, `p20rsp8`, `f30k12`,
`f22v8z`, `f22v8zd`, `f22v8zs`, `pc508`, `f501`,
`f502`, `ep1200`, `p64r32`, `ra5p16`, `ra6p16`,
`p1020p8lcc`, `p20rsp4lcc`, `p20rsp6lcc`, `p20rsp8lcc`,
`p20sp8lcc`, `p22rx8lcc`, `p29ma16lcc`, `p20rs4mlcc`,
`p20rs10mlcc`, `p20rs8mlcc`.

Blank means unresolved, not unsupported. Do not fill a blank merely to make
the catalogue look complete.

### Research workflow reset — group questions, not individual rows

The 30 blank rows represent **14 research work packages**, not 29
independent device hunts. Package variants and closely related CUPL
mnemonics must be investigated together, and a package-only row must not
trigger a fresh search for the already-reviewed base architecture.

| Work package | CUPL rows | Shared question / next decisive evidence |
|---|---|---|
| PAL16SP/RSP | `p16sp8`, `p16rsp4/6/8` | Exact manufacturer architecture and JEDEC fuse layout for 2168–2184 fuses; keep SP, RP and RS naming distinct. |
| PAL20RSP | `p20rsp4/6/8`, corresponding `lcc` rows | One 24-pin family-level identity and QF/fuse-map comparison first; only then assess 28-pin LCC variants. |
| PAL10H20P8 / P1020P8 | `p1020p8`, `p1020p8lcc` | The known 24-pin ECL PAL lead still lacks the 1352-fuse CUPL map; do not infer a 28-pin LCC version. |
| PAL20SP8 LCC | `p20sp8lcc` | Resolve ceramic LCC ordering and package-specific fuse mapping; the known JT codes do not establish LCC. |
| PAL20RS military LCC | `p20rs4mlcc`, `p20rs8mlcc`, `p20rs10mlcc` | Find valid manufacturer military LCC ordering combinations and exact per-device fuse maps; generic family package legends are insufficient. |
| PAL22RX8 LCC | `p22rx8lcc` | Establish a 28-pin LCC implementation and 3616-fuse map; the documented 24-pin part is not enough. |
| PALCE29MA16 LCC | `p29ma16lcc` | Resolve the 178-versus-188 product-term discrepancy and package construction before any mapping. |
| F22V8Z family | `f22v8z`, `f22v8zd`, `f22v8zs` | Identify the exact 22V8Z silicon family and distinguish the three target variants by fuse layout, not name similarity. |
| F501/F502 | `f501`, `f502` | Identify the exact historical FPLA family and match the 52-/64-pin CUPL target arrays and fuse counts. |
| F529 | `f529` | Find a physical device identity, not another software-target or unrelated modern package-name hit. |
| F30K12 | `f30k12` | Find a manufacturer device and a 7424-fuse JEDEC map; ABEL/Link support lists alone are not sufficient. |
| PC508 | `pc508` | Compare the Intel 85C508 candidate against the 256-fuse CUPL target using an actual JEDEC declaration or complete map. |
| EP1200 | `ep1200` | Resolve the 42 additional fuse bits beyond the known 15104 array cells with a manufacturer programming specification or exact JEDEC map. |
| RA5P16 / RA6P16 | `ra5p16`, `ra6p16` | Identify the device family and exact 32×16 / 64×16 bipolar PROM programming organization. |

#### Evidence gates and stop rules

1. **Identity gate:** a manufacturer source must identify the actual device and
   relevant package/orderable variant. A software support list is a lead only.
2. **Architecture gate:** pin count, logical architecture, product-term
   organization and polarity/register behavior must agree. Similar names
   or a shared Pterm count are not sufficient.
3. **Programming gate:** require an explicit matching JEDEC `QF` value and,
   where the format does not fully specify the map, a complete manufacturer
   fuse-coordinate/programming map or a byte-for-byte validated JEDEC
   comparison. Matching only the total fuse count is not enough.
4. **Ordering gate:** add only manufacturer-valid orderable codes whose
   package and speed/temperature/military suffixes are actually documented.
5. **Stop rule:** once the available primary sources have been checked for
   the specific missing gate, record the bounded result once and park that
   work package. Do not append another negative README note merely because
   another general databook or programmer list also omits the part.
6. **Reopen rule:** revisit a parked package only when a genuinely new
   primary source, JEDEC file, programming algorithm, or exact physical
   specimen becomes available. A repeated search result or another generic
   support list is not new evidence.

The next work item should be selected by the strongest new evidence lead
across a whole package, not by cycling mechanically through the blank rows.
A README-only investigation is not automatically progress: prefer a
verified CSV correction or a newly closed evidence gate; otherwise leave
the catalogue untouched and report the package as parked.

### Ricoh EPL16 Group-II devices: four 2072-fuse matches

The four 20-pin CUPL targets `p16p8v`, `p16rp4v`, `p16rp6v` and
`p16rp8v` each specify 64 product terms and 2,072 fuses in the bundled
CUPL 3.2 device list. These are not the ordinary MMI PAL16P8 / PAL16RPx
parts: those standard PAL targets use a different 2,056-fuse map.

Ricoh's 1988 *Electronic Devices Data Book* documents the matching CMOS
EPL 20B Group-II family: `EPL16P8B`, `EPL16RP8B`, `EPL16RP6B` and
`EPL16RP4B`. It specifies 20-pin packages, 64 product-term lines, the
combinational EPL16P8 configuration, and the 8-, 6- and 4-register
configurations of the RP variants. The RP6 design example exposes the
device's additional feature/control fuse positions numbered 2048 through
2071, consistent with the 2,072-fuse CUPL target. Independently, the
MAME JEDEC utility identifies `EPL16P8` as `QP20 QF2072`. Together,
the manufacturer architecture and the fuse-count evidence distinguish
these Ricoh parts from the 2,056-fuse MMI PAL16 family.

Ricoh's part-number key defines `B` as the programming-voltage code and
the final package letter as `D` for a ceramic DIP with quartz window
(reprogrammable) or `P` for a plastic DIP (one-shot). Accordingly, the
CSV records both documented package variants for each of the four
matching device models:
- `p16p8v`: `EPL16P8BD`, `EPL16P8BP`;
- `p16rp4v`: `EPL16RP4BD`, `EPL16RP4BP`;
- `p16rp6v`: `EPL16RP6BD`, `EPL16RP6BP`;
- `p16rp8v`: `EPL16RP8BD`, `EPL16RP8BP`.

The manufacturer documents these models and package suffixes; the
programming-map cross-check is strongest for EPL16P8 (explicit QF2072)
and the RP family (fuse positions through 2071 in the manufacturer's
JEDEC/fuse documentation). This is a family-specific match, not a
general equivalence between Ricoh EPLs and MMI PAL16 parts.

This distinction also corrects four earlier catalogue assignments. The same
Ricoh EPL16P8 and EPL16RPx order codes had previously been attached to
`p16sp8` (2,168 fuses) and `p16rsp4/6/8` (2,176 / 2,180 / 2,184 fuses).
Those are not the 2,072-fuse Ricoh models: the fuse-count mismatch is
decisive, so those four rows have been cleared and remain unresolved.
The similarly named CUPL mnemonics without the final `v` are distinct
targets and must not inherit the Ricoh codes by name similarity.

Sources: [Ricoh, 1988 *Electronic Devices Data Book*, CMOS EPL 20B Series,
pp. 3-3–3-9 and EPL16RP6 JEDEC example, pp. 3-44–3-46](https://ftpmirror.your.org/pub/misc/bitsavers/components/ricoh/1988_Ricoh_Electronic_Devices_Data_Book.pdf),
[MAME JEDEC utility: EPL16P8 = QP20 QF2072](https://github.com/mamedev/mame/blob/master/src/tools/jedutil.cpp),
[documented EPL16P8BP Ricoh order code](https://www.veswin.com/product-epl16p8bp.html),
[documented EPL16RP4BD and RP package variants](https://www.netcomponents.com/sitemap/EPL16RP4BD.html).

### CUPL mnemonic semantics and bipolar PROM dimensions

The CUPL Programmer's Reference Guide explains that device mnemonics use a
family prefix plus an industry-standard part-number suffix. It defines RA
as bipolar PROM and gives RA10P8 as the example for a 1024 x 8 array (10
address inputs, 8 data outputs). Applying that documented naming convention
to the two remaining RA rows, RA5P16 denotes a 32 x 16 array and RA6P16 a
64 x 16 array; their CUPL fuse counts (512 and 1,024) equal the respective
array capacities. This confirms the logical memory dimensions, not any
manufacturer's commercial ordering code or programming algorithm. The rows
therefore remain blank pending exact manufacturer part and JEDEC-format
mapping evidence. The same guide defines EP as EPLD, F as the prefix for
FPLA/FPGA/FPLS/FPSG subfamilies, P as PAL/PLD/PEEL subfamilies, and PLD as
a pseudo logical device; these prefixes are architecture classifications,
not manufacturer identifiers.

Source: [Logical Devices, Inc., CUPL Programmers Reference Guide, Simulator
Reference §2.1, p. 74](https://www.scribd.com/document/264879735/CUPL-Reference).

### ABEL device-list leads and CUPL metadata cross-check

The Xilinx ABEL-6 Version 6.2 device support list (January 1996) includes
F30K12, F529, P22RX8A, RA5P16 and RA6P16. This establishes recognition by
that ABEL release only; it is not evidence of CUPL 3.2 support, a commercial
manufacturer ordering code, or a JEDEC fusemap match.

The CUPL 3.2 0.LST records are:
- f529: 8 product terms / 128 fuses;
- f30k12: 72 product terms / 7,424 fuses;
- ra5p16: 32 product terms / 512 fuses;
- ra6p16: 64 product terms / 1,024 fuses.

A second, independent-looking historical device-support compilation, Appendix E
of *The Art of PCB Reverse Engineering*, also lists F30K12 and F529 among the
PLD targets supported by the referenced Link programmer. This corroborates
that the names circulated as programmer targets, but the list supplies no
manufacturer attribution, package, architecture, QF value or fuse coordinates;
it therefore does not advance either target to an orderable-device match.

No primary manufacturer data sheet or ordering table was found in this
review that ties those exact CUPL fuse totals and architectures to orderable
part numbers. Therefore no codes are assigned. The RA mnemonics are also
listed in ABEL, but a PROM family name and matching storage capacity alone
do not identify the manufacturer or prove the CUPL JEDEC layout.

A search collision worth explicitly excluding: Efinix uses `F529` as a
529-ball FBGA package designation for modern Titanium-series FPGAs, not as
the historical standalone PLD target name `F529` in the ABEL device list.
The official Ti180 product page lists orderable parts such as
`Ti180G529C3L`, `Ti180G529C4` and `Ti180G529I4L`; the package guide
identifies 529-ball FBGA as a package option. Thus `F529` is a package
designation embedded in a modern FPGA package family, not a standalone
PLD ordering code. It is unrelated to the CUPL `f529` target
(8 product terms / 128 fuses) and must not be used as manufacturer or
ordering-code evidence for that target.

Sources: [Efinix Ti180 product page and orderable part numbers](https://www.efinixinc.com/shop/ti180.php),
[Ti180 datasheet, package-dependent resources and 529-ball package](https://www.efinixinc.com/docs/titanium180-ds-v2.7.pdf),
[ Efinix Titanium Packaging User Guide, package options](https://www.efinixinc.com/docs/titanium-packaging-ug-v5.4.pdf),
[*The Art of PCB Reverse Engineering*, Appendix E, Link programmer device list](https://www.scribd.com/document/838078373/The-Art-of-PCB-Reverse-Engineering-Keng-Tiong-Ng-Z-Library-1).

The ABEL list names P22RX8A, whereas the CUPL row is p22rx8lcc
(82 product terms / 3,616 fuses); the A suffix and LCC target cannot be
treated as interchangeable without an exact fusemap/package cross-reference.
The ABEL list does not contain evidence for CUPL f22v8z, f22v8zd or f22v8zs.
Their CUPL metadata is 72 product terms / 3,281, 3,281 and 3,287 fuses,
respectively. They remain unresolved, as does pc508.


A separate exact-string check for `PC508` did not identify a historical PLD
manufacturer or a fuse-map source. Search results instead prominently return
Texas Instruments' `MPC508`, an 8-channel analog multiplexer, and unrelated
uses of the string PC508. The CUPL library's `pc508` target is a 28-pin,
8-pterm / 256-fuse entry; neither the similar multiplexer name nor generic
string matches establish an identity or JEDEC correspondence. Its ordering
code remains blank.

Sources: [Datasheet Archive PC508 search results and MPC508 description](https://www.datasheetarchive.com/?q=pc508),
[CUPL 3.2 device library, 0.LST](../../apps_extracted/CUPL/0.LST).

Source: [Xilinx ABEL-6 Version 6.2 device support list, January 1996](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php).

### P29MA16 and EP1200 architecture cross-check

The Lattice PALCE29MA16H-25 manufacturer datasheet documents 178 total
product terms (112 logic terms plus architectural terms), 29 array inputs,
and commercial ordering configurations PALCE29MA16H-25PC/4 and
PALCE29MA16H-25JC/4. The CUPL 3.2 row p29ma16, however, is 188 product
terms / 10,460 fuses. The 10-product-term discrepancy means that the
PALCE29MA16 ordering codes cannot safely be assigned to this CUPL row on
the available evidence, despite the matching family name and CUPL language
reference to a P29MA16 target. The LCC mnemonic p29ma16lcc also has a
separate 188 / 10,460 map and remains unresolved.

The Altera EP1200 is a close architectural lead: the 1986 Altera patent
specifies 236 product terms in total, 28 sum terms, 28 flip-flops, and 56
feedback lines, matching the CUPL ep1200 row's 236 product terms. The patent
further describes two mirrored AND-array groups, each with 64 inputs and
118 product terms, and states that the programmable AND arrays are made of
EPROM transistors. A first-order crosspoint count is therefore
2 × 64 × 118 = 15,104 programmable array cells. CUPL 0.LST lists 15,146
"Fuses" for ep1200, only 42 above that crosspoint count. This is a
promising quantitative clue, but the reviewed patent does not enumerate
those additional 42 architecture/programming bits or provide a complete
CUPL-to-silicon bit map; the arithmetic is a hypothesis, not proof of an
exact fusemap match.

The patent does establish that the architecture-selection bits are separate
EPROM transistors: its abstract says that individual EPROM transistors
control data sources and destinations, and the detailed description gives
examples for the feedback mux and output-polarity/invert-control circuit.
It also specifies six shared output-enable product terms (one for each
group of four output drivers) and six asynchronous-reset product terms.
These are architectural details, not a count of the extra 42 map bits:
the patent does not give a complete inventory or address map for the
architectural feature-select transistors. In particular, the six OE and
six reset terms are already among the 236 product terms and must not be
added a second time to the 15,104 crosspoint estimate.

A contemporaneous 1985 article by Altera's director of applications also
describes the EP1200 as a CMOS EPROM-based EPLD, with local and global
feedback, buried registers, and programmable clocks. This is an important
terminology distinction: the CUPL 0.LST field called "Fuses" is a compiler
map-size count here, not evidence that the physical EP1200 array uses
fusible links. A commercial EP1200-ES code is documented by a secondary
surplus listing, and third-party programmer lists also recognize EP1200.
However, the reviewed sources do not provide an EP1200 manufacturer
ordering table or the complete 15,146-bit mapping. Therefore no EP1200
ordering code is entered until the exact map and ordering suffix are
verified.

Sources: [Lattice PALCE29MA16H-25 datasheet, pp. 2-349–2-351](https://www.latticesemi.com/-/media/LatticeSemi/Documents/DataSheets/PAL/PALCE29MA16DataSheet.ashx?la=en),
[Altera EP1200 patent US4609986A](https://patents.google.com/patent/US4609986A/en),
[Altera applications article, "Erasable Programmable Logic Devices Simplify Logic Design", Digital Design, August 1985, pp. 45–50](https://bitsavers.trailing-edge.com/magazines/Digital_Design/Digital_Design_V15_N08_198508.pdf),
[EP1200-ES commercial listing](https://www.electronicsurplus.com/altera-ep1200-es-programmable-logic-device-pulls-clean).

### PAL16P8A / PAL16RPxA programmable-polarity family review

The MMI 1985/1988 PAL data books identify the 20-pin PAL16P8A,
PAL16RP8A, PAL16RP6A, and PAL16RP4A as programmable-polarity devices.
The 1988 MMI data sheet gives the order-code format and lists the available
packages: N (plastic DIP), J (ceramic DIP), NL (plastic leaded chip carrier),
and SG (small-outline gull-wing). Its worked ordering example is
PAL16RP8ACN; the package table explicitly includes NL, and distributor
records list exact orderable examples such as PAL16RP8ACNL and
PAL16RP6ACNL.

The manufacturer logic diagrams show a 32-column by 64-row programmable
matrix. This is consistent with the 64 product terms in the CUPL 3.2 rows
p16p8v, p16rp4v, p16rp6v, and p16rp8v, each of which has 2,072 fuses.
However, the matrix dimensions alone do not establish the total fuse count
or fuse-coordinate layout. The 1987 MMI PALASM 2 User Documentation provides a concrete JEDEC
example for the un-suffixed PAL16RP4. Its final data record begins at
address 2048 and contains eight fuse bits, establishing a 2,056-position
JEDEC stream for that particular PAL16RP4 example. This agrees with the
independent MAME jedutil QF2056 entry for un-suffixed PAL16RP4. Crucially,
the PALASM example is named PAL16RP4, not PAL16RP4A, and is not the CUPL
p16rp4v target. It therefore demonstrates the exact danger of transferring
a fuse count across similar device names; it does not resolve the A-family
map.

The same PALASM 2 Design Examples Disk index also lists a Memory Handshake
Logic design for PAL16RP6 and Basic Flip Flops plus a Traffic Signal
Controller for PAL16RP8 (manual Appendix D, pp. D-2 to D-3). Together with
the PAL16RP4 counter example, this is direct evidence that PALASM 2's
published example library exercised all three un-suffixed RP4/RP6/RP8
variants. Only the PAL16RP4 example is accompanied by a JEDEC listing in
the manual section reviewed here; the RP6/RP8 entries are design-library
references, not independent fuse-count or fuse-coordinate evidence. None
of these examples establishes identity with the programmable-polarity
PAL16RPxA devices or CUPL's p16rp*v targets.

The independent MAME jedutil reference lists
the un-suffixed PAL16P8 and PAL16RP4/RP6/RP8 devices as QF2056, while it
lists the distinct EPL16P8 as QF2072. This 16-fuse difference is material:
the known 2,056-fuse PAL entries cannot be treated as proof for the CUPL
2,072-fuse targets, and the 2,072-fuse EPL entry cannot be transferred to
MMI's PAL16P8A/RPxA parts by name similarity.

A separate National Semiconductor part-number search also surfaces a
manufacturer-attributed 14-page data sheet for `PAL16P8AV`, classified as
PAL Series 24. This is a genuine commercial part-number lead for the
`p16p8v` spelling, but it is not the MMI `PAL16P8A` data sheet discussed
above. The indexed listing alone does not expose a QF total or fuse-coordinate
map, and the extra `A` in the National part number must not be discarded as
though it were a package/speed suffix without consulting the complete
manufacturer ordering nomenclature. No code is assigned to `p16p8v` on this
basis. The separate PAL16RPxV targets remain without a matching manufacturer
part-number family in the sources reviewed here.

Source: [National Semiconductor PAL16P8AV, PAL Series 24 data-sheet listing](https://www.alldatasheet.com/datasheet-pdf/pdf/109491/NSC/PAL16P8AV.html).

A separate National Semiconductor primary data sheet for the High-Speed
PAL Series 20AP (January 1986) documents the PAL16P8A, PAL16RP8A,
PAL16RP6A, and PAL16RP4A family. Its package drawing identifies a
20-lead DIP, consistent with the 20-pin field for CUPL's p16p8v and
p16rp*v rows. The sheet describes programmable output polarity and its
programming procedure; it also has a distinct security-fuse procedure
that programs two security fuses, at pins 1 and 11. This is stronger
manufacturer evidence for the 20-pin A-family candidate than the separate
PAL16P8AV Series-24 listing, which must not be conflated with the 20-pin
Series-20AP parts.

The 1986 programming description gives a more detailed address-selection
procedure: it selects 32 input-line addresses and 64 product lines arranged
as paired banks (0–31 and 32–63). It then treats array programming,
output-polarity programming, and the two security fuses (programmed
separately at pins 1 and 11) as distinct programming phases. This is useful
architectural evidence, but it is not a JEDEC fuse-coordinate table and does
not state the QF total or whether the separately programmed security and
polarity elements are included in that total. It therefore does not prove
that the CUPL 2,072-fuse targets use these exact National/AMD parts. The
complete map accounting and coordinates remain unverified. No ordering
code is assigned on this evidence alone.

The January 1988 manufacturer sheet is more explicit about the added
programmability than the abbreviated logic diagram: it states that the
input buffers provide complementary outputs for user-programmable input
signal polarity, that each output has programmable polarity, and that each
output has a programmable three-state control. It also explicitly calls out
a polarity fuse and a security fuse. For combinatorial outputs, a product
term controls the three-state buffer. These statements confirm that the A
family contains programmable functions beyond the bare 32 × 64 matrix, but
they still do not enumerate the corresponding JEDEC fuse positions or
establish whether the security fuse is counted in QF.

The MMI data sheet provides a plausible architectural explanation for
why the A-family may have a larger fuse count: it documents a 32 × 64
(2,048-crosspoint) matrix, user-programmable input polarity through
complementary input-buffer outputs, and programmable polarity on each
output. However, the data sheet does not enumerate the fuse locations or
state how many independent input-polarity controls are included in the
JEDEC stream. It also lists a security fuse without specifying whether
that fuse is included in a published total. Consequently, the tempting
2,048 + 16 + 8 = 2,072 accounting is only a hypothesis; it does not
independently establish QF2072 or the exact fuse-coordinate map. The
2,072-fuse CUPL value remains plausible, but must not be presented as
manufacturer-verified from this architecture diagram alone.


An independent October 1990 Super-EX programmer device list identifies
AMD as the maker and lists PAL16P8A, PAL16RP8A, PAL16RP6A, and PAL16RP4A
with programmer type codes 720014 through 720017. This independently
corroborates the commercial device identities and period programmer support.
Those four-digit type codes are programmer identifiers, not JEDEC fuse
counts, so they do not resolve the 2,072-versus-2,056 fuse-map discrepancy.

A later CUPL Programmer's Reference Guide contains a sample design using
device mnemonic p16rp4 and lists PAL16RP4 as an allowable target, but that
guide is a conversion of WinCUPL 5.0 documentation, not proof of CUPL 3.2
support for the distinct p16rp4v mnemonic. The plain PAL16RP4 and the
programmable-polarity PAL16RP4A must not be conflated. Therefore no
PAL16P8A/PAL16RPxA ordering code is assigned to the four 2,072-fuse CUPL
rows yet. The missing direct evidence is a manufacturer fuse-coordinate
map (or an independently verified total-fuse specification) establishing
the exact correspondence to the CUPL 3.2 maps.

Sources: [MMI 1988 PAL16RP8A Series data sheet, pp. 5-17–5-25](https://resources.ampheo.com/static/datasheets/advanced-micro-lites/pal16p8acnl.pdf), [MMI 1985 LSI Data Book, PAL/HAL selection chart, p. 5-18](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf),
[MMI 1988 PAL16RP8A Series data sheet, pp. 5-17–5-25](https://resources.ampheo.com/static/datasheets/advanced-micro-lites/pal16p8acnl.pdf),
[MMI PALASM 2 User Documentation, July 1987, PAL16RP4 fuseplot and JEDEC example, pp. 4-12–4-22](https://www.scribd.com/document/521300944/PALASM-2-Software-Jul87), [CUPL Programmer's Reference Guide, COUNT10 example](https://ece-classes.usc.edu/ee459/library/documents/CUPL_Reference.pdf),
[MAME JEDEC utility known fuse counts](https://github.com/mamedev/mame/blob/master/src/tools/jedutil.cpp),
[National Semiconductor High-Speed PAL Series 20AP data sheet, January 1986, TL/L/8504](https://www.ndr-nkc.de/download/datenbl/pal16p8.pdf),
and and [Super-EX programmer device list, 15 October 1990, AMD PAL16P8A/PAL16RPxA entries](https://www.oldcomputers.es/wp-content/uploads/Super-EX-Programmer-Programming-device-list-0ct-15-1990p.pdf).

### PAL20RS family ordering-code review

The AMD/MMI 1988 PAL Device Data Book documents PAL20RS10, PAL20RS8, and
PAL20RS4 as registered devices with product-term steering (Data Book
pp. 5-103; product overview pp. 1-13 to 1-14).
The manufacturer PAL20RS10-series data sheet separately describes the
20S10/20RS10/20RS8/20RS4 family, states that product-term steering allows
up to 16 product terms per output, and identifies programmable polarity as
a feature. Its family table distinguishes the combinatorial and registered
output counts (10/0, 0/10, 2/8, and 6/4 respectively) while retaining 20
array inputs and 10 total outputs. This confirms the functional reason the
RS parts cannot be treated as ordinary PAL20R8 devices. It still does not
publish a JEDEC QF total or the complete fuse-coordinate numbering, so it
cannot validate CUPL's 2,688/2,696/2,692-fuse totals by itself.
The 1986 MMI data-sheet scan indexed by Datasheet Archive independently
repeats the 20S10/20RS10/20RS8/20RS4 output split and specifies 0–16 terms
per output. CUPL's library, however, reports 64 pterms for each of p20rsp4,
p20rsp6, and p20rsp8. The fact that all three CUPL targets retain 64 while
the registered-output counts differ means that the handbook's per-output
maximum cannot simply be multiplied by the number of outputs to infer the
CUPL pterm field. The 1985 MMI handbook's pairwise steering description
also needs to be reconciled with this total-64 CUPL representation. This is
an additional architecture-to-library question, not evidence that the CUPL
metadata is wrong; it reinforces the decision not to assign codes without
a matching fuse-coordinate map. The original MMI 20/24-pin
PAL/HAL data book independently lists all three as 24 (28)-pin devices,
with package options N, J, W, (L), and (NL). Its ordering-information legend
defines L as Leadless Chip Carrier and NL as Plastic Leadless Chip Carrier.
Thus native 28-pin LCC/PLCC package variants did exist for this family.

The MMI ordering examples and later distributor records include
PAL20RS4CNS, PAL20RS4CNL, PAL20RS4MJS/883B, PAL20RS8CNS, and
PAL20RS10CNL. The package designations are independently identified in
distributor listings: CNS is 24-pin PDIP, while CNL is 28-pin LCC/PQCC.
This confirms concrete CNL ordering codes for the RS4 and RS10 devices,
rather than merely inferring that the family had a leadless package option.
No comparably reliable exact CNL code for PAL20RS8 was established in this
review. A separate distributor cross-reference also surfaces
PAL20RS8CJS as an MMI ceramic-DIP ordering-code lead. This is a concrete
exact-part-number record, but it is not a manufacturer-issued valid-
combinations table and does not establish a PAL20RS8 CNL variant.
A separate Datasheet Archive index identifies a four-page 1986 MMI LSI Data
Book scan for PAL20RS10 and currently indexes distributor records for
PAL20RS10CNL; its PAL20RS8 page, by contrast, surfaces PAL20RS8CNS records
but no corresponding CNL record. These are useful discovery and corroboration
leads, not a manufacturer-issued valid-combinations table: the indexed stock
records cannot establish that every package suffix was an officially valid
combination, and the absence of an indexed RS8CNL record is not proof that
such a code never existed. These order-code/package records still do not prove that the CUPL
LCC targets have the same JEDEC fusemap as the 24-pin targets; no code is
therefore assigned to the unresolved CUPL rows. The package
legend establishes what the L/NL suffixes mean, but it does not by itself
supply a complete valid-combinations table for every speed/temperature
variant. The July 1987 MMI PALASM 2 User Documentation independently lists
PAL20RS4, PAL20RS8, and PAL20RS10 in its supported-products table. Its
Data I/O programmer appendix assigns family/pin codes 2246 to PAL20RS4
and 2244 to PAL20RS8 and PAL20RS10. These are programmer interface
identifiers, not fuse counts or JEDEC QF values. This establishes
PALASM 2-era assembler/programmer support for the named devices, but
does not establish CUPL 3.2 support or a matching CUPL fusemap.

The 1988 AMD/MMI handbook also preserves a concrete MMI application
dated 12 March 1987: the HDB3 decoder design "HDB3DE" targets PAL20RS4.
It includes the complete 24-pin assignment, logic equations, and
simulation vectors (handbook pp. 2399-2402). This is direct evidence that
MMI used PAL20RS4 as a real design target, beyond product-table and
programmer-support listings. The example is a logic design, not a printed
fuse plot or JEDEC file, so it does not establish the 2,688-fuse total or
the exact fuse-coordinate map.

The July 1987 MMI PALASM 2 User Documentation provides a further, distinct
kind of evidence: its Design Examples Disk index lists `V32_2.PDS` as a
Trellis Encoder for PAL20RS8, a 10-Bit Counter for PAL20RS10, and an
8-Bit Successive Approximation Register for PAL20RS10 (manual pp. D-2 to
D-4). The manual also describes the two product-term-sharing fuse columns
for PAL20RS4/8/10. These entries establish concrete PALASM 2 design examples
for the RS family, but the published manual does not print the corresponding
RS fuse plots or JEDEC records. The PAL16RP4 JEDEC example elsewhere in the
same manual cannot stand in for these different architectures. Therefore
this additional PALASM evidence still does not determine the RS QF totals or
fuse-coordinate maps needed to match CUPL's p20rsp* rows.

The 1991 Lattice GAL Data Book cross-reference maps PAL20RS4, PAL20RS8,
and PAL20RS10 to GAL22V10/B with footnote 1. The same book defines this
footnote as a possible conversion that is not 100% compatible. Its separate
pattern-copying discussion says that unsupported GAL emulation features are
reported as incompatibilities rather than silently converted. This is
therefore evidence of a qualified conversion path to a GAL22V10/B, not a
direct replacement, not a proof of native PAL20RS fusemap identity, and not
CUPL 3.2 device support. It must not be used to fill the CUPL catalogue.

The 1988 AMD/MMI book lists PAL20RS10, PAL20RS8, and PAL20RS4
explicitly in programmer-reference tables from multiple vendors. Examples
include Adam's MacDonald Enterprises (software 3.0, pp. 3-91 to 3-92),
Kontron UPM-B revision 1.44 (p. 3-91), Logical Devices software revision
1.44CR2 (p. 3-93), Digelec FAM52/Adapter System 860 (p. 3-92), Micropross
software 3.5 (p. 3-94), Stag ZL30/ZM2200 (p. 3-95), and Structured Design
SD20/24 (p. 3-95). This is broad, explicit contemporary support across
independent programmer vendors, not merely generic compatibility. These
tables give programmer/software support information, not JEDEC QF totals
or fuse coordinates. Do not transfer fuse counts or package combinations from the similarly named
standard PAL20R family to PAL20RS. For example, the AMD/MMI PAL20R8 data
sheet gives a separate valid-combinations table for PAL20R8 (including
CNS/CFN/CJS variants), while the PALASM 2 documentation explicitly treats
PAL20RS4/8/10 as product-term-sharing devices with two additional sharing
fuse columns. MAME's known-device table lists standard PAL20R8 as QF2560
but has no PAL20RS entry; that QF2560 value is therefore not evidence for
any PAL20RS variant.

The MAME `jedutil` reference's known-device
list includes several related PAL families but no PAL20RS entry. That
omission is only a limit of this secondary reference, not proof that no
PAL20RS fusemap exists. In the reviewed primary material, no JEDEC QF total
or complete fuse-coordinate map has been found that can be compared directly
with the CUPL 3.2 records. The family-level evidence therefore does not yet
prove exact CUPL fusemap identity.

The unresolved CUPL rows are p20rsp4 (64 product terms / 2688 fuses),
p20rsp8 (64 / 2696), p20rsp4lcc and p20rsp8lcc (28-pin targets), and
p20rs10mlcc / p20rs8mlcc (80 / 3338). The documented standard family has
no PAL20RS6 member, so p20rsp6 (64 / 2692) must not be assigned a code by
name similarity. The PALASM 2 July 1987 documentation adds an important architectural
detail: its fuse-plot checklist explicitly says that PAL20RS4, PAL20RS8,
and PAL20RS10 have two unlabeled columns of product-term-sharing fuses at
the right of the plot. These fuses let two outputs exclusively share a
changeable fraction of the product terms in their bank. Thus a comparison
must account for the sharing-control fields as well as the main AND-array
crosspoints; a matching product-term count alone is especially weak
evidence.
The CUPL totals admit a useful, but still inferential, structural
accounting for the two small targets: a 20-input true/complement array has
40 columns, so 64 product rows contain 40 × 64 = 2,560 crosspoints. The
two documented sharing-fuse columns add 2 × 64 = 128 controls, giving
2,688, exactly the CUPL p20rsp4 total. The p20rsp8 total is 2,696, eight
more fuses, plausibly one additional output-related control per output.
This arithmetic is consistent with the PALASM sharing architecture and
CUPL totals, but no manufacturer fuse plot or QF declaration has been
found to verify the assumed 40-column array, the exact control allocation,
or the output-control interpretation. It is not sufficient by itself to
assign ordering codes or declare a fusemap match.

The sixth-edition MMI LSI Data Book (1985, pp. 5-16 to 5-17)
describes the sharing mechanism in more detail. Its basic configuration
is sixteen product terms shared between a pair of output cells. Sharing
is exclusive: each term can be routed to either member of the pair, but
not both. The device's two steering fuses select that destination; blowing
both disables the term. The manual explicitly describes product-term
editing by reprogramming an unused term after disabling an existing one.
The same data book lists PAL20RS10, PAL20RS8, and PAL20RS4 as 24 (28)-pin
registered devices with product-term sharing (pp. 5-36 and 5-76 to 5-78).
This primary source makes the pairwise, exclusive steering behavior and
the existence of the three variants clear. It still does not publish the
complete fuse-coordinate map or a QF total, and the sixteen-term
pair-configuration statement must not be conflated with CUPL's reported
64-product-term field without a full logic/fuse-map reconciliation.

The PALASM programmer-reference table also gives PAL20RS4 and
PAL20RS8 separate programmer pin codes (2246 and 2244 respectively);
these are programmer identifiers, not JEDEC fuse counts or proof of
identical fuse layouts. No ordering codes were added from this review.

Sources: [MMI 1986 PAL20RS10 Series data-sheet scan, indexed OCR and 4-page scan listing](https://www.datasheetarchive.com/?q=pal20rs10), [AMD/MMI 1988 PAL Device Data Book, PAL20RS10 Series, p. 5-103](https://bitsavers.computerhistory.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf), [MMI PAL20RS10 Series data-sheet scan and indexed text](https://www.datasheetarchive.com/?q=PAL20RS10), [MMI 1985 LSI Data Book, PAL/HAL selection chart, p. 5-18](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf), and [MMI PALASM 2 User Documentation, July 1987, sharing-fuse description](https://www.scribd.com/document/521300944/PALASM-2-Software-Jul87).

The CUPL 3.2 library also has the distinct targets `p20rsp4`, `p20rsp6`, and `p20rsp8` (64 product terms / 2,688, 2,692, and 2,696 fuses respectively), plus corresponding LCC targets. A nomenclature trap is worth recording: the AMD/MMI 1988 product-overview table enumerates PAL20RS10, PAL20RS8, and PAL20RS4, but no PAL20RS6; the July 1987 PALASM 2 supported-device documentation likewise names PAL20RS4/8/10, not RS6. The 1986 MMI family table also lists the registered-output splits as 4, 8, and 10. This does not prove that no RS6-branded device ever existed, but it means the CUPL mnemonic `p20rsp6` must not be silently expanded into a commercial `PAL20RS6` identity. The 2,692-fuse target remains unresolved, and neither its package counterpart nor any order code is assigned.

Sources: [AMD/MMI 1988 PAL Device Handbook, product overview](https://xdevs.com/doc/HP_Agilent_Keysight/3458A/pdf/1988_AMD_PAL_Device_Handbook.pdf), [MMI PALASM 2 supported-device and sharing-fuse documentation, July 1987](https://www.scribd.com/document/521300944/PALASM-2-Software-Jul87), [MMI 1986 PAL20RS family datasheet index](https://www.datasheetarchive.com/?q=PAL20RS10).
### PALASM 2 archival disk-image check

The Bitsavers MMI archive contains a PALASM 2.23 software directory with
three PALASM disk images (DISK1–DISK3) and a fourth, separately labelled
PLPL disk. The disk labels identify DISK1 as the main program set (MENU,
PARSE, EXPAND, MINIMIZE, JEDMAN and TREPL2), DISK2 as the XPLOT/SIM/PROASM/
PROSIM set, and DISK3 as supplementary software. These are useful historical
software artifacts, but the labels do not identify a PAL Design Examples
Disk. The July 1987 PALASM 2 manual explicitly distinguishes the Examples
Disk, where the .PDS design files are located, from the executable disks,
where the .PDF program files are located (Appendix A, p. A-5). Thus the
currently indexed PALASM 2.23 disks do not, on the evidence available from
their labels and directory listing, supply the missing PDS examples or
their generated JEDEC/fuse plots. The manual's PAL16RP4 example and its
PAL16RP6/RP8 and PAL20RS examples remain useful research leads, but the
archived program disks alone do not close any of the unresolved fusemap
questions. No ordering codes are added on this basis.

Sources: [Bitsavers mirror, MMI PALASM/PLEASM archive directory](https://ftpmirror.your.org/pub/misc/bitsavers/components/mmi/palasm_pleasm/),
[PALASM 2.23 disk-image directory and disk labels](https://ftpmirror.your.org/pub/misc/bitsavers/components/mmi/palasm_pleasm/program/palasm2_2.23/),
[MMI PALASM 2 User Documentation, July 1987, Appendix A p. A-5 and Appendix D](https://www.bitsavers.org/components/mmi/palasm_pleasm/PALASM_2_Software_Jul87.pdf).

### 28-pin LCC/PLCC ordering-code cross-check

The 28-pin package rows were checked against manufacturer ordering conventions
and later programmer cross-reference lists. These sources provide useful leads,
but none establishes an exact CUPL 3.2 fusemap match for the blank LCC rows.

AMD's 1984 PAL Handbook defines the Chip-Pak LCC package code as `L`, but
the documented Chip-Pak mechanical drawing in the relevant 20-pin PAL section
is specifically the 20-contact L-20-1 package. The handbook's 28-pin Chip-Pak
reference appears under the AmPAL22V10 section, where the package drawing is
marked "to be announced"; this does not prove a 28-pin LCC ordering variant
for PAL22RX8A or the smaller P-series devices. The PAL22RX8A family is
documented as a registered XOR architecture with 22 array inputs and eight
outputs, which is a useful architectural lead for CUPL p22rx8lcc (82 product
terms / 3,616 fuses), but no manufacturer fuse count or 28-pin LCC ordering
table has been matched to that CUPL map.

The Lattice GAL20V8D programmer cross-reference lists aliases such as
PAL16P6, PAL18P4 and PAL20P2 in 28-pin PLCC form. This is not sufficient
evidence for the CUPL rows p16p6lcc (20 / 646), p18p4lcc (20 / 724), or
p20p2lcc (16 / 642): GAL20V8D is a different programmable architecture and
its full GAL fusemap must not be equated with the legacy bipolar PAL maps.
Similarly, the AMD PAL12L10 and PAL14L8 PLCC28 entries are active-low
combinatorial devices; they are not evidence for the distinct active-high
P-type CUPL rows p12p10lcc or p14p8lcc. The remaining P-series LCC rows
(p16p6lcc, p18p4lcc, p20p2lcc) also remain blank until a manufacturer
ordering table and matching fusemap are found.

No ordering codes were added from this cross-check.

Sources: [AMD 1984 Programmable Array Logic Handbook, ordering/package
information and AmPAL22V10 package section](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1984_AMD_Programmable_Array_Logic_Handbook.pdf),
[AMD/MMI 1988 PAL Device Handbook](https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf),
[Elnec Lattice GAL20V8D as PAL18P4](https://www.elnec.com/en/device/Lattice/GAL20V8D%20as%20PAL18P4/),
[Elnec Lattice GAL20V8D as PAL20P2 PLCC28](https://www.elnec.com/en/device/Lattice/GAL20V8D%20as%20PAL20P2%5BPLCC28%5D/),
and [Minato AMD/MMI programmer device list](https://www.minatoat.co.jp/dpexralist/2024/1121/M1883dev/dev_html/M1883dev/amd_mmi_dev.htm).

### Generic PLD9000 target exclusion

The `pld9000` entry in `0.LST` is a generic software target, not a physical
programmable-logic part with a manufacturer ordering code. A 1997 historical
CUPL discussion describes PLD9000 as the name used by an early CUPL version
for its generic virtual target, later called `VIRTUAL`. It is therefore
excluded from this physical-device catalogue alongside `VIRTUAL`. Source:
[comp.arch.fpga, 27 March 1997](https://www.fpga-faq.org/archives/05925.html).

### TI IMPACT polarity-select PAL ordering codes

The Texas Instruments 1985 *TTL Data Book, Volume 3* identifies the polarity-select devices TIBPAL14P8, TIBPAL16P6, TIBPAL18P4, and TIBPAL20P2. Their documented array dimensions and polarity-fuse arrangement correspond to the CUPL rows' metadata: 20 product terms / 568 fuses, 20 / 646, 20 / 724, and 16 / 642 respectively. The base manufacturer device identifiers are therefore recorded on p14p8, p16p6, p18p4, and p20p2. This evidence does not establish package-specific suffixes, so no additional package variants are inferred. Source: [Texas Instruments, 1985 TTL Data Book, Volume 3, pp. 3-33, 3-35, 3-51, 3-53](https://electronicsandbooks.com/edt/manual/Electronic%20Component%20Databook%20Datasheet/Brand/Texas%20Instruments/Data%20Book/1985%20Texas%20Instruments%20The%20TTL%20Data%20Book%20for%20Design%20Engineers%20Volume%203%20European%20Edition%203880780579%20%5B350%5D.pdf).

### Lattice ispGAL16Z8 ordering codes

The Lattice 1991 GAL Data Book gives four commercial ordering codes for
ispGAL16Z8: ispGAL16Z8-20LP, ispGAL16Z8-20LJ, ispGAL16Z8-25LP, and
ispGAL16Z8-25LJ. Its fusemap diagrams enumerate 2195 fuses, matching
CUPL mnemonic g16z8 (64 product terms / 2195 fuses). The same manual lists
CUPL V2.15 among supported development tools. The 1991 data book also maps the ispGAL16Z8 architecture to the four
CUPL device modes: G16V8 (automatic), G16V8S (simple), G16V8MA (complex),
and G16V8MS (registered). It explicitly states that GAL16V8 JEDEC files
program ispGAL16Z8 devices. The CUPL 3.2 mnemonics g16z8, g16z8s,
g16z8ma, and g16z8ms are therefore four compiler modes for this same
manufacturer device family, not four unrelated silicon variants. The four
exact ordering codes are recorded on all four matching CUPL rows.

### AMD AmPAL20RP8 A/B variant separation

The 1988 AMD PAL Device Data Book lists distinct AmPAL20RP8A and
AmPAL20RP8B device variants in its AmPAL20RP10 family section and index.
The ordering-code suffixes in the catalogue distinguish these variants:
AmPAL20RP8APC belongs to the A variant, while AmPAL20RP8BPC belongs to the
B variant. Accordingly, the A code is retained only on CUPL mnemonic
p20rp8a (82 product terms / 3290 fuses), and the B code only on p20rp8
(64 product terms / 2568 fuses). This removes the cross-architecture
metadata collision; it does not imply that the two JEDEC fuse maps are
interchangeable.

### Ricoh EPL code reassignment

The Ricoh 1988 data book identifies EPL16P8B as the combinational Group II
device and EPL16RP4B/RP6B/RP8B as the registered Group II devices. The CUPL
library assigns these architectures different fuse counts: 2168 for
p16sp8, and 2176/2180/2184 for p16rsp4/6/8. The earlier p16p8v and
p16rp4v/rp6v/rp8v rows have 2072 fuses and are not the matching Ricoh
feature-cell maps. The Ricoh codes have therefore been removed from those
four 2072-fuse rows and retained only on the matching 2168/2176/2180/2184
rows. The four now-empty rows are deliberately left blank pending exact
ordering-code evidence for their own fuse maps.

Blank means unresolved, not unsupported. Do not fill a blank merely to make
the catalogue look complete.


### F22V8Z, F22V8ZD, F22V8ZS and PC508 unresolved targets

The CUPL 3.2 device list identifies f22v8z and f22v8zd as 24-pin,
72-product-term / 3,281-fuse targets, and f22v8zs as 24-pin,
72-product-term / 3,287-fuse. Searches for these exact mnemonics and
fuse totals did not establish a manufacturer part family or an exact
JEDEC fusemap. Similar-looking zero-power GAL names (for example
GAL20V8Z/GAL20V8ZD) are not interchangeable: their architecture and
fuse-map identity have not been shown to match these 22V8 CUPL targets.
The ABEL device list's P16V8Z/P20V8Z names are also different device
mnemonics and do not establish a match.

The CUPL pc508 target is a 28-pin, 8-product-term / 256-fuse device.
No reliable manufacturer datasheet, order-code table or matching fusemap
was found for this target. It remains blank rather than being assigned a
part from a similar-looking identifier.

Sources: [ABEL-6 Version 6.2 device support list](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php),
[NEC GAL20V8Z/GAL20V8ZD datasheet index](https://www.datasheetarchive.com/?q=gal20v8z+),
[CUPL 3.2 device list, 0.LST](../../apps_extracted/CUPL/0.LST).

### F501 and F502 complementary-array capability

The CUPL User's Guide documents a device-specific `.CA` extension for
complementary array nodes and explicitly identifies F501 and F502 as devices
with this capability (User's Guide, §6, p. 85). The CUPL 3.2 device list gives
F501 as 52 pins / 112 product terms / 15,780 fuses, F502 as 64 pins /
144 product terms / 23,464 fuses, and F502LCC as 68 pins with the same
144 / 23,464 logic-map dimensions. The LCC target's matching fuse count
establishes only that CUPL uses the same logical map dimensions for the two
F502 package targets; it does not establish a manufacturer's package
ordering code or commercial part identity.

A manufacturer-level near-match was found in the 1987 Signetics PLD Data
Manual: it documents PLHS501 as a 52-pin PML device with a 32 × 72 × 24
NAND-foldback architecture and 72 internal NAND terms, and PLHS502 as a
52-pin device with a 32 × 64 × 24 architecture and 64 internal NAND terms.
These are not direct matches for the CUPL 3.2 targets: CUPL F501 has 112
product terms, while CUPL F502 has 144 product terms and is listed as 64-pin
(or 68-pin for F502LCC). The Signetics PLHS502's 52-pin package and 64 NAND
terms therefore do not match either CUPL F502 package/map entry. A 1991
Data I/O wall chart also associates the Signetics PLHS501/PLHS502 names with
programmer device identifiers, but programmer support codes do not establish
CUPL target equivalence. In particular, matching the F501/F502 strings or a
package count is insufficient when the architecture and term counts disagree.
These Signetics parts are documented as useful comparison candidates, not as
ordering-code assignments for the CUPL rows.

Sources: [Signetics 1987 PLD Data Manual, PLHS501, pp. 3-9–3-13, and PLHS502,
pp. 3-19–3-21](https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1987_Signetics_pldData.pdf),
[1991 Data I/O wall chart](https://ftpmirror.your.org/pub/misc/bitsavers/test_equipment/dataIO/wall_chart/1991_DIO_Wall_Chart.pdf).

The CUPL Reference's mnemonic-prefix table makes the identification problem
more explicit: the prefix F is shared by four distinct device families
(FPLA, FPGA, FPLS, and FPSG). The F501/F502 names and the documented
complementary-array feature therefore do not, by themselves, distinguish
which family implementation or manufacturer part is meant. Exact-part and
fusemap evidence remains absent, so all three ordering-code fields stay blank.

Sources: [CUPL User's Guide, §6, p. 85](https://www.qsl.net/bh1phl/a/cupl_for_gal16v8/CUPL_USERS_GUIDE.pdf),
[CUPL Reference, §2.1, p. 74](https://www.scribd.com/document/432728307/CUPL-Reference-pdf).

### PC508 / Intel 85C508 candidate: device identity strengthened, fuse map unresolved

The CUPL 3.2 mnemonic `pc508` is listed as an 8-product-term / 256-fuse,
28-pin target. The Intel 1989 *Microcomputer Programmable Logic Handbook*
contains a primary Intel data-sheet entry titled “85C508, Fast 1-Micron
CHMOS EPLD” (section 3-38), establishing that 85C508 is a real Intel
programmable-logic product rather than an unrelated analog part. The same
handbook places it in the advanced-architecture EPLD chapter. A contemporary
Data I/O wall chart independently identifies Intel 85C508 as an MPLD in
both 28-pin DIP and PLCC packages and lists the device file P508 with
ABEL 3.2 support. These sources make Intel 85C508 the strongest identified
candidate behind the CUPL `pc508` mnemonic.

A datasheet-index transcription describes the 85C508 as a programmable
address decoder/latch with 16 dedicated inputs, eight latched outputs and
one global latch-enable input. The same index's OCR text exposes the
28-pin 300-mil speed-grade marking `85C508-7`; this is a useful exact-part
lead, but the available extract is not a manufacturer ordering table and
does not establish every suffix/package combination.

A new architectural cross-check makes the CUPL target's array size
substantially less arbitrary. The technical handout *A Tour of PLDs*
describes the Intel 85C508 as an AND-array architecture in which the AND
gates directly drive its latched outputs, without the conventional OR
stage. Combined with the 16 dedicated inputs and eight latched outputs
reported for the device, the conventional true/complement input rails give
a plausible 32 × 8 programmable AND matrix: 256 crosspoints. This exactly
matches CUPL 3.2's `pc508` metadata of eight Pterms and 256 fuses. It is
strong structural corroboration for Intel 85C508 as the likely target
identity, rather than a mere pin-count coincidence.

This arithmetic is still an architectural inference, not a manufacturer
programming specification: the handout does not publish the 85C508's
JEDEC `QF256` declaration, the fuse-coordinate order, or a validated
CUPL-to-Intel programming-map comparison. It therefore does not meet the
catalogue's programming-evidence gate. The matching device identity is now
a strong candidate, but no Intel ordering code is assigned until that final
programming correspondence is established. The bare
identifier PC508 also collides with the unrelated Burr-Brown/Texas
Instruments MPC508 analog multiplexer; that part is excluded. The Xilinx
ABEL-6 V6.2 support list's distinct `P508` entry, without the leading C,
is consistent with the Data I/O P508 device-file name but is not independent
proof of CUPL JEDEC compatibility.

Sources: [Intel 1989 Microcomputer Programmable Logic Handbook, 85C508 data-sheet entry](https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1989_Microcomputer_Programmable_Logic_Handbook.pdf),
[1991 Data I/O wall chart, Intel 85C508 / P508 programmer support](https://ftpmirror.your.org/pub/misc/bitsavers/test_equipment/dataIO/wall_chart/1991_DIO_Wall_Chart.pdf),
[85C508 datasheet index and architectural summary](https://www.datasheetarchive.com/?q=intel+85c508),
[*A Tour of PLDs*, Intel 85C508 AND-array / latched-output architecture](https://mirrors.apple2.org.za/ftp.apple.asimov.net/documentation/hardware/misc/A%20Tour%20of%20PLDs.pdf),
[Xilinx ABEL-6 V6.2 device support list](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php),
[PC508 search results showing the unrelated MPC508 analog multiplexer](https://www.datasheetarchive.com/?q=pc508).

### PAL22RX8 and PALCE29MA16 LCC cross-check

The AMD/MMI 1988 PAL Device Handbook identifies PAL22RX8 as a 24-pin
registered XOR device with eight J-K flip-flops. The CUPL 3.2 target
p22rx8lcc is instead a 28-pin row (82 product terms / 3,616 fuses). The
ABEL-6 P22RX8A lead therefore does not justify assigning a PAL22RX8 code to
the CUPL LCC row: the documented standard PAL22RX8 pin count is different,
and no manufacturer 28-pin LCC variant with a matching 82 / 3,616 map was
found. The 24-pin CUPL p22rx8 row has the same 82 / 3,616 metadata, but its
exact fusemap correspondence also remains unproven.

The 1988 AMD/MMI PAL Device Handbook separately lists the earlier
AmPALC29MA16 as a 24-pin EE-CMOS asynchronous-macrocell device, with
4–12 product terms per output and product-term steering. This supports
keeping the existing 24-pin `AmPALC29MA16-45PC` entry distinct from
the later PALCE29MA16H data-sheet revision; it does not establish a 28-pin
LCC ordering code or a matching 188-term/10,460-fuse map for that package.

A further near-name trap is PALCE29M16H (without the A). Its AMD data sheet
does specify 188 product terms (176 logic plus 12 architectural/control
terms), but it describes the Advanced Macrocell architecture, not the
Advanced Asynchronous Macrocell (MA) architecture of PALCE29MA16. The shared
188-term total therefore cannot be used to substitute PALCE29M16 ordering
codes for either CUPL p29ma16 row. The MA and M variants must remain
separate.

Sources: [AMD/MMI 1988 PAL Device Handbook, asynchronous PAL overview and
AmPALC29MA16 entry](https://xdevs.com/doc/HP_Agilent_Keysight/3458A/pdf/1988_AMD_PAL_Device_Handbook.pdf),
[AMD PALCE29M16H data sheet](https://dtsheet.com/doc/390070/amd-palce29m16h-25),
[Lattice PALCE29MA16H data sheet](https://www.latticesemi.com/-/media/LatticeSemi/Documents/DataSheets/PAL/PALCE29MA16DataSheet.ashx?la=en).

A separate programmer-device listing explicitly includes PALCE29MA16 LCC-28,
so the package variant itself is real. This does not resolve the CUPL
p29ma16lcc row: CUPL lists 188 product terms / 10,460 fuses, whereas the
reviewed Lattice PALCE29MA16H datasheet specifies 178 total product terms
(112 logic terms plus architectural terms). The ten-term discrepancy
prevents assigning the commercial PALCE29MA16 ordering codes to either CUPL
row. Package-name and family-name agreement alone are insufficient.

Sources: [AMD/MMI 1988 PAL Device Handbook, product overview and PAL22RX8
architecture tables](https://xdevs.com/doc/HP_Agilent_Keysight/3458A/pdf/1988_AMD_PAL_Device_Handbook.pdf),
[Lattice PALCE29MA16H datasheet](https://www.latticesemi.com/-/media/LatticeSemi/Documents/DataSheets/PAL/PALCE29MA16DataSheet.ashx?la=en),
[programmer-device listing showing PALCE29MA16 LCC-28](https://static.chipdip.ru/lib/030/DOC001030204.pdf).

### P1020P8 and PAL18L4M LCC leads

The CUPL 3.2 targets p1020p8 (24 pins, 32 product terms / 1,352 fuses)
and p1020p8lcc (28 pins, the same product-term and fuse counts) remain
unassigned. The name is not enough to equate them with the standard MMI
PAL10P8: the MAME jedutil device reference lists PAL10P8 as QP20 / QF328,
which is far from the CUPL target's 1,352 fuses. MMI's 1980 Bipolar LSI
Data Book documents the early PAL10H8 architecture as 10 inputs, 8 outputs,
with 64 product-term rows; its ordering format and logic diagram do not
match the CUPL 24-pin, 32-product-term target either.

A National Semiconductor 1990 data book documents a 24-pin PAL20P8
polarity device and shows a 28-lead PLCC pin-conversion drawing for its
24-pin PAL family. However, the PAL20P8 functional description provides
seven logic product terms plus a tri-state term per combinatorial output,
which does not match the CUPL target's 32 total product terms.

The 1988 AMD/MMI PAL Device Data Book identifies the ECL combinatorial
PAL10H20P8 as a 20-logic-input, eight-output device with programmable
output polarity and 32 product terms with term sharing. The PALASM 2
supported-device table also lists PAL10H20P8, and a programmer device list
identifies the MMI/AMD PAL10H20P8 as a 24-pin DIP. This is a substantially
closer architectural match for CUPL p1020p8 (24 pins, 32 product terms /
1,352 fuses) than the previously reviewed PAL10/10016P8 family. The
corresponding 28-pin CUPL p1020p8lcc row may be a package variant, but no
manufacturer LCC ordering code or package conversion was established.

The AMD/MMI 1988 PAL Device Data Book identifies PAL10H20P8 as the
combinatorial ECL PAL architecture (20 logic inputs: 12 external and eight
feedback, eight outputs, programmable output polarity) and specifies 32
product terms with term sharing. Its ordering-information field gives
`PAL10H20P8 NS STD`; the programmer reference guide lists PAL10H20P8 for
supported programmers. The 1988 manufacturer datasheet context and the
1986 MMI databook both identify this as a 24-pin device, matching the
24-pin CUPL `p1020p8` target's pin count and product-term count.

The package suffix must be read from the manufacturer's ordering legend:
the AMD/MMI 1990 PAL Device Data Book defines `NS` as a 24-pin 300-mil
plastic SKINNYDIP, while `FN` and `NL` denote 28-pin PLCC packages
(JEDEC and non-JEDEC pinouts, respectively). Thus `PAL10H20P8NSSTD`
is a concrete 24-pin commercial ordering string, not a 28-pin LCC code.
A Datasheet Archive result labels this record "28PLASTIC SKINNY DIP", but
that conflicts with the manufacturer's package nomenclature and the
manufacturer's 24-pin datasheet context; the third-party package label is
not adopted. No manufacturer-valid PAL10H20P8 FN/NL ordering combination
or 28-pin LCC version has been established.
The 1988 AMD/MMI handbook's package legend distinguishes MMI `NL`
(PLCC converted from a 24-pin DIP), AMD `FN` (PLCC), and `L` (LCC);
it does not make these interchangeable with the `NS` skinny-DIP code.
The same handbook's ECL architecture table and programmer reference
identify PAL10H20P8, while the 1990 AMD device menu lists the ECL
PAL10H20EG8 and PAL10H20EV8 variants but not PAL10H20P8. This later
catalog omission is not proof of discontinuation or nonexistence, but it
provides no support for a 28-pin package variant. The 28-pin
`p1020p8lcc` target therefore remains without a substantiated physical
part candidate.

This substantially strengthens the identification of `p1020p8` as a
PAL10H20P8 candidate, and `PAL10H20P8NSSTD` is the exact 24-pin ordering
string. However, no independent QF total or complete JEDEC fuse-coordinate
map for PAL10H20P8 was found. The CUPL target has 1,352 fuses, so the
ordering string is not added to the CSV until that fusemap correspondence
is established. The 28-pin `p1020p8lcc` row remains unresolved separately.
The National 1993 ECL PAL10/10016P8 remains a distinct, non-matching
architecture: its logic description specifies 16 complementary input
pairs and 64 product terms.

A targeted ordering-record cross-check surfaces the exact AMD string
`PAL10H20P8NSSTD`. The manufacturer ordering field is printed as
`PAL10H20P8 NS STD`; a Datasheet Archive index classifies that record as
a 28-pin plastic skinny DIP. This is not an LCC/PLCC package code. The same
index's package metadata for related ECL PAL records is inconsistent
(`PAL10H20GBNSSTD` is described there as a 24-pin plastic skinny DIP),
so the third-party pin-count label should not override the manufacturer's
ordering string or package nomenclature. No PAL10H20P8 LCC/PLCC ordering
variant, QF declaration, or complete fuse-coordinate map was established.
Thus this adds a concrete skinny-DIP ordering lead for the physical PAL10H20P8
family, but does not resolve `p1020p8lcc` or justify copying the code into
either CUPL row.

Sources: [AMD/MMI 1988 PAL Device Handbook, ECL PAL architecture and
ordering reference](https://bitsavers.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf),
[Datasheet Archive PAL10H20P8 ordering-record index](https://www.datasheetarchive.com/?q=pal10h).

The National Semiconductor 1990 data book documents PAL18L4 as a
24-pin small PAL and supplies its 28-lead PLCC pin conversion, while its
ordering nomenclature defines V as plastic leaded chip carrier and M as
military temperature range. The National datasheet index explicitly lists
PAL18L4VM and PAL18L4AVM. The CUPL p18l4mlcc target is the corresponding
28-pin PLCC/LCC variant (20 product terms / 720 fuses); the PAL18L4 fuse
count is independently listed as QF720 in the MAME jedutil device reference.
The two National ordering codes are therefore assigned to p18l4mlcc. The
Cypress PLDC20G10-40M entry is retained only as a later cross-reference,
not as an order code for this CUPL row.

The same 1988 AMD/MMI handbook confirms PAL20RS10/8/4 as 24-pin registered
product-term-steering devices and lists programmer support for all three.
This supports the family identification but does not establish that the
CUPL 28-pin LCC targets or the 80-product-term / 3,338-fuse mlcc targets use
the same commercial fuse maps. Programmer device codes are not fuse counts;
all these CUPL order-code fields remain blank pending direct fusemap evidence.

Sources: [National Semiconductor 1990 Programmable Logic Devices Data Book,
[National Semiconductor 1993 Programmable Logic Devices Databook, ECL PAL10/10016P8 logic array and PAL10/10016P4A description, pp. 2-116 and 2-132](https://bitsavers.trailing-edge.com/components/national/_dataBooks/1993_National_Programmable_Logic_Devices_Databook_and_Design_Guide.pdf)
and Design Guide, pp. 1-16, 2-95–2-101 and ECL PAL data sheets](https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf),
[AMD/MMI 1988 PAL Device Data Book, PAL20RS family, pp. 5-103 and programmer
reference tables](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf),
[Cypress 1997 Programmable Logic Data Book, MMI/AMD to Cypress cross-reference,
p. 1-49](https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1997_Cypress_Programmable_Logic_Data_Book.pdf).

### PAL18L4 military PLCC ordering codes

The p18l4mlcc row (20 product terms / 720 fuses, 28 pins) is now assigned
National Semiconductor ordering codes PAL18L4VM and PAL18L4AVM. The 1990
National PLD data book documents PAL18L4 in the 24-pin small PAL family,
shows the 28-lead PLCC pin conversion and identifies V as plastic leaded
chip carrier and M as military temperature range. The National datasheet
index lists both exact ordering-code strings. The independent MAME jedutil
reference lists PAL18L4 as QF720, matching the CUPL fuse count. The
commercial PAL18L4VC/PAL18L4AVC codes remain on the separate p18l4lcc row.

Sources: [National Semiconductor 1990 PLD Data Book, ordering nomenclature
and PAL18L4 PLCC pin conversion, pp. 1-7 and 2-53](https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf),
[National Semiconductor PAL18L4VM datasheet index, listing PAL18L4VM and
PAL18L4AVM](https://www.alldatasheet.com/view.jsp?Searchword=PAL18L4VM&sField=4),
[MAME jedutil device fuse-count reference](https://github.com/mamedev/mame/blob/master/src/tools/jedutil.cpp).

### P-type PAL LCC targets: TI family and fusemap correspondence

The CUPL mnemonics p12p10lcc, p14p8lcc, p16p6lcc, p18p4lcc and p20p2lcc
are P-type PAL targets: the P denotes programmable output polarity. They
must not be confused with the superficially similar L-type parts. The
earlier comparison against L-type QF values was an invalid cross-family
comparison and is withdrawn.

The 1985 Texas Instruments TTL Data Book, Volume 3, documents the native
IMPACT devices TIBPAL12P10, TIBPAL14P8, TIBPAL16P6, TIBPAL18P4 and
TIBPAL20P2. Their output configuration is explicitly identified as
polarity-select, implemented with a polarity fuse on each output. The book
also documents 28-pin chip-carrier package options for these device families;
for the 12-, 14-, 16- and 18-input parts it identifies commercial C-suffix
FN packages and military M-suffix FH/FK packages. The 20P2 section documents
chip-carrier options as well.

The TI array diagrams and CUPL 3.2 records agree on the relevant product-term
dimensions and fuse totals:
- p12p10lcc: 28 pins, 20 product terms / 490 fuses; TI array 24 × 20;
- p14p8lcc: 28 pins, 20 product terms / 568 fuses; TI array 28 × 20;
- p16p6lcc: 28 pins, 20 product terms / 646 fuses; TI array 32 × 20;
- p18p4lcc: 28 pins, 20 product terms / 724 fuses; TI array 36 × 20;
- p20p2lcc: 28 pins, 16 product terms / 642 fuses; TI array 40 × 16.

Accordingly, the TI base part identifiers are recorded for these five CUPL
LCC targets. No speed, temperature, or package suffix has been inferred:
the source is a January 1985 product-preview data book and does not provide
a complete orderable suffix matrix for these P-type parts. The identifiers
therefore remain at the documented device-family level, consistent with
the base identifiers already used for the corresponding non-LCC CUPL rows.
The earlier GAL20V8 emulation aliases are not used as native PAL order codes.

Sources: [1985 TI TTL Data Book, Volume 3, TIBPAL12P10 and TIBPAL14P8](https://electronicsandbooks.com/edt/manual/Electronic%20Component%20Databook%20Datasheet/Brand/Texas%20Instruments/Data%20Book/1985%20Texas%20Instruments%20The%20TTL%20Data%20Book%20for%20Design%20Engineers%20Volume%203%20European%20Edition%203880780579%20%5B350%5D.pdf),
[1985 TI TTL Data Book, Volume 3, TIBPAL16P6, TIBPAL18P4 and TIBPAL20P2](https://electronicsandbooks.com/edt/manual/Electronic%20Component%20Databook%20Datasheet/Brand/Texas%20Instruments/Data%20Book/1985%20Texas%20Instruments%20The%20TTL%20Data%20Book%20for%20Design%20Engineers%20Volume%203%20European%20Edition%203880780579%20%5B350%5D.pdf),
[CUPL Reference Guide, device mnemonic conventions](https://www.scribd.com/document/432728307/CUPL-Reference-pdf).


### RA5P16 and RA6P16 bipolar PROM targets

The CUPL 3.2 library lists ra5p16 as a 24-pin, 32-product-term / 512-fuse
bipolar PROM target and ra6p16 as a 24-pin, 64-product-term / 1,024-fuse
target. The capacity pattern is consistent with 32 × 16 and 64 × 16
organizations, respectively, but that interpretation alone does not identify
a manufacturer or an orderable device.

The reviewed contemporary bipolar PROM catalogs do not provide a matching
16-bit-wide family. The 1980 MMI generic PROM family covers 32 × 8 and
larger 4-/8-bit organizations; the 1984 TI TTL data-book PROM index likewise
lists standard bipolar PROMs in 4- and 8-bit widths, not 16-bit-wide 32- or
64-word parts. A search result for a 32 × 16 / 512-bit device, GI ER2050,
identifies it as electrically alterable ROM (EAROM), not a bipolar fusible-link
PROM, and therefore not a valid match. Similarly, 64 × 16 serial EEPROM
references are unrelated to the CUPL bipolar PROM targets.

No exact manufacturer part number, QF declaration, or fuse-coordinate map
matching either CUPL target was established. Both ordering-code fields remain
blank; neither EAROM nor EEPROM part numbers are used as substitutes.

Sources: [1980 MMI Bipolar LSI Data Book, Generic PROM family](https://manuals.plus/m/5288bc1b490fb26a252120bb5801c4908f23d5e172035b8544d4f4670865e3a2),
[1984 TI TTL Data Book, Volume 1, PROM functional index](https://ftpmirror.your.org/pub/misc/bitsavers/pdf/ti/_dataBooks/1984_TI_The_TTL_Data_Book_Vol_1.pdf),
[1977 General Instrument Data Catalog, ER2050/ER2051 electrically alterable ROM](https://www.bitsavers.org/components/gi/_dataBooks/1977_GI_Data_Catalog.pdf),
[1985 NCR Microelectronics Data Book, NCR 59308 serial EEPROM](https://bitsavers.trailing-edge.com/components/ncr_symbios/1985_NCR_Microlectronics_Data_Book.pdf).


### F22V8Z family: Philips PLC22V8Z candidate, not yet fusemap-verified

The CUPL 3.2 library contains f22v8z and f22v8zd at 24 pins, 72 product
terms and 3,281 fuses; f22v8zs has the same pin and product-term counts but
3,287 fuses. A Philips Semiconductors device-list source identifies
PLC22V8Z as a 24-pin DIP device, and a programmer-software readme places
Philips PLC22V8Z in its PALP4 support group. Independent programmer lists
also name PLC22V8Z. This makes PLC22V8Z a credible family-level research
lead for the 24-pin CUPL F22V8Z target, rather than a random 22V8-family
analogy.

The programmer software readme is unusually explicit: its PALP4.EXE
description names Philips PLC22V8Z alongside PLC18V8Z, PLC20V8 and PLC16V8.
A separate ALL-07 device list also names PLC22V8Z, and a programmer database
classifies it as a 24-pin DIP supported by ten programmers. These references
confirm a specifically named Philips device and external programming
support; they do not prove that CUPL 3.2 can generate the correct JEDEC data
for it. The readme's notes about later JEDEC-format and programming-algorithm
revisions concern that programmer software, not the CUPL target's fuse map.

The available Philips references still do not supply a QF value, a
fuse-coordinate map, or enough detail to distinguish the CUPL f22v8z,
f22v8zd and f22v8zs variants. A direct check of the May 1993 Philips Master
Product Catalog also found no PLC22V8Z or 22V8 entry; the catalog's generic
PLD ordering-code legend is not a substitute for a device-specific listing.
The same catalog does spotlight the distinct PLC18V8Z family and describes
that 20-pin device as having 10 inputs, 74 AND gates (product terms), and
eight output macrocells. This is not a match for the CUPL 24-pin
f22v8z/f22v8zd/f22v8zs records (72 product terms), and the similar
zero-power suffix must not be used to transfer the PLC18V8Z ordering codes
or fusemap to the unresolved 22V8 target.
Accordingly, no PLC22V8Z ordering code has been entered in any of the three
CSV rows. The candidate remains a lead pending a primary Philips
PLC22V8Z datasheet or a JEDEC/fusemap comparison.

Sources: [Philips Semiconductors May 1993 Master Product Catalog, PLC18V8Z product spotlight](https://bitsavers.trailing-edge.com/components/philips/_dataBooks/1993_Philips_Master_Product_Catalog.pdf),
[Philips PLC18V8Z product specification](https://pdf.dzsc.com/PLC/PLC18V8Z.pdf),
[1991 Signetics/Philips Master Product Catalog, PLD ordering
nomenclature](https://deramp.com/downloads/mfe_archive/050-Component%20Specifications/Signetics-Philips/1991_Signetics_Master_Product_Catalog.pdf),
[programmer software readme, PALP4 support list](https://studylib.net/doc/8999394/tup4001-readme01),
[Philips device-search listing, PLC22V8Z DIP(24)](https://device-search.up.railway.app/ms?mfr=Philips+Semiconductors),
[HILO ALL-07 device list, Philips PLC22V8Z](https://atari.myftp.org/narzedzia/all_07/devlist_dip32-40-48-v9-23.pdf).


### PAL22RX8A / p22rx8lcc: manufacturer device confirmed, LCC mapping unresolved

The 1988 AMD/MMI PAL Device Handbook identifies PAL22RX8A as a 24-pin
registered PAL with eight configurable I/O macrocells, register bypass,
dedicated asynchronous reset and preset product terms, and a
product-term-controlled XOR gate. Its device overview specifies 22 inputs,
eight outputs, eight flip-flops, and one to eight product terms per output.
This is a strong architectural match for the CUPL `p22rx8` family name and
its 82-product-term target, but the handbook's PAL22RX8A datasheet is for a
24-pin device, whereas CUPL `p22rx8lcc` is a distinct 28-pin target.

The 1988 handbook does not establish a 28-pin PLCC ordering configuration
or provide a QF/fuse-coordinate declaration that can be compared with the
CUPL 3.2 target (82 product terms / 3,616 fuses). Distributor-style part
listings show PAL22RX8ACNS and PAL22RX8ACJS, but that alone does not establish
which package each suffix denotes or a compatible 28-pin LCC fuse map.
Therefore no code has been assigned to `p22rx8lcc`; the ABEL P22RX8A lead
remains a lead only, not CUPL 3.2 compatibility proof.

Sources: [AMD/MMI, 1988 PAL Device Handbook, product overview and PAL22RX8A
architecture](https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf),
[PAL22RX8ACNS / PAL22RX8ACJS part-number listing](https://www.nacelle.co.jp/mitsukaru/partslist8857.html).


### PAL20RS10MLCC / PAL20RS8MLCC: 28-pin ordering leads, CUPL fuse maps still unverified

The CUPL 3.2 library has two later 28-pin targets, `p20rs10mlcc` and
`p20rs8mlcc`, both Rev. 20 with 80 product terms and 3,338 fuses. The
older 28-pin targets `p20rs10lcc` and `p20rs8lcc` have the same respective
80 / 3,338 metadata (Rev. 19). The corresponding 24-pin `p20rs10` and
`p20rs8` entries also report 80 / 3,338. These matching totals are useful
cross-checks, but do not prove identical JEDEC fuse coordinates or that the
later MLCC targets are interchangeable with the older LCC targets.

A concrete commercial 28-pin carrier code, `PAL20RS10CNL`, is
independently listed as an AMD part. Distributor databases classify it as
28-LCC (J-lead) / PQCC28. The manufacturer package-designator table in the
1988 AMD/MMI handbook, however, defines MMI `NL` as a 28-pin PLCC converted
from a 24-pin DIP with non-JEDEC pinout; `FN` is the JEDEC PLCC option,
while `L` is the LCC package designator. Thus `CNL` is a plastic-carrier /
PLCC lead, not proof of a ceramic LCC package. At most it is a package lead
for the molded-carrier `p20rs10mlcc` target, not for ceramic
`p20rs10lcc`.

The MMI family data sheet and catalog identify PAL20RS10 as a product-term-
steering registered PAL, distinct from the ordinary PAL20R8 family. The
1988 AMD/MMI handbook's registered-device overview explicitly lists
PAL20RS10, PAL20RS8, and PAL20RS4 as 24-pin devices. The distributor
listing of `PAL20RS10CNL` therefore does not, by itself, establish a
manufacturer-valid ordering combination for the CUPL 28-pin target. No
manufacturer valid-combinations table for the RS family was found, and
there is no QF total or complete fuse-coordinate map to compare with
CUPL's 3,338 fuses. Consequently `PAL20RS10CNL` remains a candidate only;
it is not added to either `p20rs10lcc` or `p20rs10mlcc`.

For the 8-output part, the manufacturer documentation confirms PAL20RS8
and the 1985 MMI catalog lists the RS8 family in 24(28)-pin packages, but
the searches did not establish a reliable exact `PAL20RS8CNL` ordering
record or a manufacturer valid-combinations entry for that package. The
ordinary `PAL20R8` 28-pin PLCC/LCC ordering variants are a different
architecture and must not be copied to PAL20RS8. Neither MLCC row receives
an ordering code until both the exact package ordering configuration and
the JEDEC fuse-map correspondence are established.

The 1988 AMD/MMI handbook also explicitly lists PAL20RS10/8/4 in its
24-pin registered-device table and defines the `NL`, `FN`, and `L`
package designators separately:
[1988 AMD/MMI PAL Device Handbook](https://www.scribd.com/document/227303181/1988-AMD-PAL-Device-Handbook).
Sources: [AMD/MMI PAL20RS10 family data-sheet scan and ordering information](https://www.datasheetarchive.com/?q=PAL20RS10),
[1985 MMI LSI Data Book, 20RS family/package table](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf),
[PAL20RS10CNL 28-LCC product listing](https://www.enrgtech.co.uk/product/plds-programmable-logic-device/ET22704092/PAL20RS10CNL),
[PAL20RS10CNL PQCC28 classification](https://sxapi.dasenic.com/manufacturers/xilinx-inc/embedded-plds-programmable-logic-device),
[AMD PAL20R8 family data sheet, showing that ordinary PAL20R8 is a separate family](https://ardent-tool.com/datasheets/AMD_PAL20R8_Family.pdf).

### P20RSP4 / P20RSP6 / P20RSP8: National 24-pin polarity-PAL candidate family

The CUPL 3.2 device list contains `p20rsp4`, `p20rsp6`, and
`p20rsp8`, each with 64 product terms and respectively 2,688, 2,692,
and 2,696 fuses (24 pins). The corresponding 28-pin targets
`p20rsp4lcc`, `p20rsp6lcc`, and `p20rsp8lcc` have the same respective
metadata.

A strong manufacturer-family candidate is National Semiconductor's
24-pin Polarity PAL Series 8: `PAL20RP4B`, `PAL20RP6B`, and
`PAL20RP8B`. The 1990 National data book identifies the family as
registered polarity PALs, with 12 dedicated inputs, four/six/eight
registered outputs and the remaining outputs combinatorial. It documents
programmable output polarity, registered-output preload, and the JEDEC
fuse-address diagrams for all three variants. This is architecturally
consistent with the CUPL `p20rsp*` mnemonic family and 64 product terms.
The manufacturer ordering nomenclature defines `P` as programmable
polarity, `B` as the Series-8 speed/power grade, and package choices
including 24-pin DIP and 28-pin PLCC.

Exact 24-pin commercial order-code leads `PAL20RP4BNC`,
`PAL20RP6BNC`, and `PAL20RP8BNC` appear in a semiconductor part-number
index; the National ordering diagram's `N` package is a 24-pin plastic
DIP and `C` denotes commercial temperature. However, a concrete OrCAD/PLD
JEDEC example for `PAL20RP4B` declares `QP24` and `QF2568`, not CUPL
`p20rsp4`'s 2,688 fuses. The National 1990 fuse-address diagram likewise
shows the product-line array ending in the 2,560-range, consistent with
the 2,568-fuse JEDEC file. This is a direct negative fuse-count result,
not merely an absence of evidence: National `PAL20RP4B` must not be mapped
to CUPL `p20rsp4` (2,688 fuses). The 6- and 8-output National parts belong
to the same 24-pin family and should not be assigned to `p20rsp6/8`
without an exact JEDEC comparison; their CUPL totals are 2,692 and 2,696,
while the National family candidate remains unproven.

The 28-pin CUPL LCC targets are not assigned the `V` / `XV` PLCC
ordering leads merely from the generic ordering legend: an exact valid
combination and the relevant package-specific fuse-map identity still need
to be demonstrated. National's `PAL20RP*` devices must also remain
distinct from AMD's `AmPAL20RP*` devices, which are already represented
by separate CUPL `p20rp*` targets with different fuse totals (2,568).

No CSV ordering code has been added. The next proof needed is an explicit
manufacturer QF declaration or a direct comparison of a known JEDEC
pattern / complete fuse-coordinate map against the CUPL target.

A further primary/near-primary cross-check resolves the main uncertainty
negatively for the 4-output part: the MicroSim application-note example
contains an actual OrCAD/PLD-generated `PAL20RP4B` JEDEC file with header
`QP24* QF2568*`. That is incompatible with CUPL `p20rsp4`'s 2,688-fuse
target. The National Series-B family is therefore not a valid match for
this CUPL target on the available evidence, despite the architectural
similarity and 64 product terms. The 28-pin CUPL LCC targets are likewise
not mapped to National PLCC variants.

Sources: [MicroSim Application Notes, Figure 39: PAL20RP4B JEDEC example](https://hotstreamer.deanostoybox.com/TeslaCoils/Programs/MicroSimAppNotes/appnts.pdf),
[National Semiconductor 1990 PLD Data Book, PAL20RP4B fuse-address diagram](https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf).

Sources: [National Semiconductor 1990 Programmable Logic Devices Data Book, 24-pin Polarity PAL family and fuse-address diagrams](https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf),
[National PAL20RP8 Series-8 data-sheet listing and order-code variants](https://www.datasheetarchive.com/?q=pal20rp8),
[National PAL20RP4BNC / PAL20RP6BNC / PAL20RP8BNC part-number index](https://www.nacelle.co.jp/mitsukaru/partslist8857.html),
[National order-number/package designator summary](https://www.vyrian.com/p/national-semiconductor/pal20rp4bnc-a/100135067).


### RA5P16 / RA6P16: expanded MMI cross-reference check

A further check against the primary 1982 MMI *Bipolar LSI Databook* (Fourth Edition, ©1981) does not identify a 32 × 16 or 64 × 16 bipolar PROM family. Its PROM cross-reference guide and contents enumerate the standard bipolar organizations offered across the listed manufacturers: 32 × 8, 256 × 4/8, 512 × 4/8, 1,024 × 4/8, and larger 4-/8-bit organizations. The book's own MMI product index similarly lists 32 × 8, 256 × 4/8, 512 × 4/8 and 1,024 × 4/8 devices, with no 16-bit-wide 32- or 64-word PROM.

This strengthens the earlier negative catalog result but is not proof that no such device was ever made by any manufacturer. It does mean that the obvious MMI cross-reference path offers no exact commercial match for CUPL ra5p16 (32 × 16 / 512 fuses) or ra6p16 (64 × 16 / 1,024 fuses). No QF declaration, manufacturer part number or fuse-coordinate map was found for either target, so both CSV fields remain blank and the CSV is unchanged.

Source: [Monolithic Memories, 1982 Bipolar LSI Databook, Fourth Edition, PROM cross-reference guide and product index, pp. 3-2–3-4](https://bitsavers.trailing-edge.com/components/mmi/_dataBooks/1981_MMI_Biploar_LSI_Databook_4ed.pdf).


### F30K12: historical tool-list identity remains unresolved

The CUPL 3.2 device library identifies `f30k12` as a 28-pin target with 72 product terms and 7,424 fuses. The name is independently present in the January 1996 Xilinx ABEL-6 Version 6.2 device-support list and in Appendix E's Link programmer support list in *The Art of PCB Reverse Engineering*. These are evidence that F30K12 was recognized as a PLD tool target, but neither source attributes it to a semiconductor manufacturer or supplies a package drawing, device architecture, QF declaration, JEDEC example, or fuse-coordinate map.

Exact-string searches for `F30K12` combined with programmable-logic, semiconductor, datasheet and 7,424-fuse terms returned no manufacturer datasheet or orderable part. The unrelated modern product-code collision is not treated as evidence. In particular, the ABEL/Link entries cannot establish that their device model is identical to CUPL 3.2's 28-pin, 72-term / 7,424-fuse map. No ordering code is assigned and the CSV remains unchanged. A manufacturer-attributed datasheet or an actual JEDEC file with a matching fuse count and compatible architecture is still required.

Sources: [Xilinx ABEL-6 Version 6.2 PLD and CPLD device-support list, January 1996](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php), [*The Art of PCB Reverse Engineering*, Appendix E, Link programmer device list](https://www.scribd.com/document/838078373/The-Art-of-PCB-Reverse-Engineering-Keng-Tiong-Ng-Z-Library-1), [CUPL 3.2 device library, 0.LST](../../apps_extracted/CUPL/0.LST).



### F529: historical tool target, silicon identity unresolved

The CUPL 3.2 device library identifies `f529` as a 20-pin target with 8 product terms and 128 fuses. The name appears in the January 1996 Xilinx ABEL-6 Version 6.2 device-support list and in the Link programmer support list reproduced in Appendix E of *The Art of PCB Reverse Engineering*. The Xilinx ABEL User Guide's supported-device table additionally associates the F529 model with implied clock pins 19 and 1 and buffer/inverter output types. This is useful behavioral/tool metadata, but it does not identify a semiconductor manufacturer, physical part number, package drawing, QF declaration, JEDEC example, or fuse-coordinate map.

Exact-name and targeted searches for an F529 programmable-logic IC, including 20-pin and 128-fuse variants, did not locate a manufacturer datasheet or an orderable PLD. Search results for the modern Efinix Titanium F529 designation refer to a 529-ball FBGA package option, not a standalone legacy PLD; this unrelated package-name collision is excluded. Likewise, ABEL and programmer-list entries establish historical software/programmer recognition only, not equivalence to CUPL's 20-pin / 8-term / 128-fuse target.

No manufacturer-attributed device or exact fuse-map match is established. No ordering code is assigned and the CSV remains unchanged. A manufacturer datasheet or a JEDEC file whose QP/QF values and architecture match the CUPL target is still required.

Sources: [Xilinx ABEL-6 Version 6.2 PLD and CPLD device-support list, January 1996](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php), [Xilinx ABEL User Guide, supported-device table](https://manualzilla.com/doc/6865783/xilinx-abel-user-guide), [*The Art of PCB Reverse Engineering*, Appendix E, Link programmer device list](https://www.scribd.com/document/838078373/The-Art-of-PCB-Reverse-Engineering-Keng-Tiong-Ng-Z-Library-1), [Efinix Titanium package listing (F529 is a package designation)](https://www.efinixinc.com/shop/ti120.php), [CUPL 3.2 device library, 0.LST](../../apps_extracted/CUPL/0.LST).


### PAL10H20P8: strong architectural lead, package and fuse map unresolved

CUPL 3.2 lists `p1020p8` as a 24-pin target with 32 product terms and
1,352 fuses. The 1988 AMD/MMI *PAL Device Handbook* documents
`PAL10H20P8` as a combinatorial ECL PAL with programmable output
polarity: 20 logic inputs (12 external plus 8 feedback), 8 outputs, no
flip-flops, product-term steering, and up to 8 product terms per output.
The handbook explicitly distinguishes it from `PAL10H20G8`, whose
outputs are latched. This is a strong architectural match for the CUPL
mnemonic's P-versus-G distinction, and the 32-product-term organization
is independently stated in the device-datasheet OCR record.

The manufacturer's ordering-information string is
`PAL10H20P8 NS STD`, conventionally concatenated as
`PAL10H20P8NSSTD`. However, the available package evidence is
inconsistent: secondary catalogue OCR describes the exact NSSTD code as
a 28-pin plastic skinny DIP, while programmer/device listings describe
PAL10H20P8 as a 24-pin DIP and the handbook's ECL section lists the
family without resolving this suffix/package discrepancy. CUPL's
`p1020p8` target is 24-pin, whereas `p1020p8lcc` is 28-pin; a 28-pin
skinny DIP is not a 28-pin LCC.

Most importantly, none of the located manufacturer material establishes
that PAL10H20P8 has the CUPL target's exact 1,352-fuse JEDEC map. No
manufacturer QF declaration or complete fuse-coordinate map was found.
The candidate is therefore recorded here as an architectural lead only:
neither `p1020p8` nor `p1020p8lcc` receives an ordering-code assignment.
A primary package drawing and a JEDEC example or fuse-map documentation
matching QF1352 are still needed.

Sources: [AMD/MMI, 1988 *PAL Device Handbook*, ECL PAL architecture tables and PAL10H20P8 data-sheet entry, pp. 1-19 and 5-386](https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf),
[Datasheet Archive OCR: PAL10H20P8, 32 product terms and ordering string](https://www.datasheetarchive.com/?q=pal10h),
[Datasheet Archive OCR: PAL10H20P8NSSTD package listing](https://www.datasheetarchive.com/?q=PAL10H20P8NSSTD),
[programmer/device listing identifying PAL10H20P8 as DIP24](https://device-search.up.railway.app/sa?adapter=SM48DE),
[CUPL 3.2 device library, 0.LST](../../apps_extracted/CUPL/0.LST).


A nomenclature cross-check against MMI's 1985 *LSI Databook* is important
here. The book's part-number key defines P as programmable polarity,
R as registered, and S as product-term sharing. Its product table
separately lists PAL20RS4, PAL20RS8, and PAL20RS10 as registered
devices with product-term sharing, in 24(28)-pin packages. It does not list
a PAL20RSP4 part. The same book's 20RS4 logic-diagram section and sharing
description therefore support the existence and architecture of the
ordinary PAL20RS4, but must not be used to fill the distinct CUPL
p20rsp4 row. In this repository, p20rs4 is a separate CUPL target
(80 product terms / 3,330 fuses) already associated with the ordinary
PAL20RS4 family; p20rsp4 is 64 / 2,688. This is another reason not to
reuse PAL20RS4 ordering codes on p20rsp4 by name similarity.

The MMI book's package legend also identifies L as ceramic leadless chip
carrier and NL as molded/plastic leadless chip carrier; the generic
20RS4/8/10 family table lists 24(28)-pin package choices N, J, W,
(L), and (NL). This confirms that package options existed for the
ordinary MMI 20RS family, but does not establish a matching 2,688-fuse
p20rsp4 variant or a PAL20RSP4 orderable device. The CSV remains
unchanged.

Source: [Monolithic Memories, 1985 *LSI Databook*, Sixth Edition, ordering
key pp. 1-3–1-4; product-term-sharing description pp. 5-16–5-17; 20RS
family table p. 5-18; 20RS4 logic diagram p. 5-76](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf).


### P20RSP6: National PAL20RP6B is not an established match

CUPL 3.2 defines p20rsp6 as a 24-pin, 64-product-term target with
2,692 fuses; its 28-pin p20rsp6lcc counterpart has the same array
metadata. The closest readily identifiable commercial family is
National Semiconductor's 24-pin Polarity PAL Series-B: PAL20RP4B,
PAL20RP6B, and PAL20RP8B. The National 1986 and 1990 selection guides
confirm that PAL20RP6B is a real 6-register, 2-combinatorial-output
member of this family. Programmer listings also show DIP24 and PLCC28
support for the exact part number.

This name similarity is not enough to assign PAL20RP6B. National's
PAL20RP family uses the RP designation for its registered polarity
architecture; the CUPL target is RSP, and the extra S must not be
silently discarded. The National part's architecture and complete
JEDEC fuse map have not been shown to match CUPL's 2,692-fuse target.
The 24-pin Series-B family also offers a 28-pin PLCC option, not proof
of the 28-pin LCC package required by p20rsp6lcc. In particular, the
known PAL20RP4B JEDEC example is QF2568, incompatible with p20rsp4's
QF2688; this warns against assuming that similarly named National
variants share the CUPL RSP maps.

MMI's 1985 product table separately documents PAL20RS4, PAL20RS8, and
PAL20RS10 as product-term-sharing registered parts, but does not list
PAL20RS6 or PAL20RSP6. That source therefore provides no exact
manufacturer ordering code for p20rsp6. The ordinary PAL20RS family
must remain distinct from the CUPL RSP targets. No ordering code is
assigned to p20rsp6 or p20rsp6lcc; the CSV remains unchanged pending a
manufacturer QF2692 declaration or a matching JEDEC/fuse-coordinate map.

Sources: [National Semiconductor, 1986 Programmable Logic Design Guide,
24-pin Polarity PAL Series-B selection table](https://www.bitsavers.org/components/national/_dataBooks/1986_National_Programmable_Logic_Design_Guide.pdf),
[National Semiconductor, 1990 Programmable Logic Devices Data Book,
24-pin Polarity PAL Series-B table](https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf),
[programmer device listing for National PAL20RP6B](https://device-search.up.railway.app/ms?mfr=National+Semiconductor),
[MicroSim Application Notes, Figure 39: PAL20RP4B JEDEC example](https://hotstreamer.deanostoybox.com/TeslaCoils/Programs/MicroSimAppNotes/appnts.pdf),
[MMI, 1985 LSI Databook, Sixth Edition, 20RS family table, p. 5-18](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf),
[CUPL 3.2 device library, 0.LST](../../apps_extracted/CUPL/0.LST).


### P20RSP8: National PAL20RP8B is not a fuse-map match

CUPL 3.2 defines p20rsp8 as a 24-pin, 64-product-term target with
2,696 fuses; p20rsp8lcc is the corresponding 28-pin target with the
same array metadata. National Semiconductor's 1990 *Programmable Logic
Devices Data Book and Design Guide* documents a superficially close
24-pin Polarity PAL Series-8 family: PAL20RP4B, PAL20RP6B, and
PAL20RP8B. The PAL20RP8B has 12 dedicated inputs and 8 registered
outputs, with the RP designation meaning registered plus programmable
output polarity. Its manufacturer logic diagram is on pp. 2-106–2-107;
the ordering diagram on p. 2-103 lists 24-pin plastic DIP, 24-pin ceramic
DIP, and 28-lead PLCC package forms (the PLCC is not an LCC package).

The National Series-8 family is a real architectural lead, but it is not
safe to assign to p20rsp8. The detailed array diagram describes a
40-input-line by 64-product-line fuse array, with its product-line fuse
addresses reaching the 2,5xx range; the related PAL20RP4B JEDEC example
is explicitly QF2568. This is materially different from CUPL's 2,696
fuses. No PAL20RP8B JEDEC file declaring QF2696, nor a complete fuse-map
comparison establishing equivalence, was found. The National ordering
suffixes also identify a 28-pin PLCC, not the 28-pin LCC required by
p20rsp8lcc. Thus even the package variants cannot be transferred to the
LCC target by name alone.

MMI's 1985 *LSI Databook* separately lists the ordinary PAL20RS8 as a
product-term-sharing registered PAL in 24(28)-pin packages. That is a
different family and CUPL target: this repository's p20rs8 is 80
product terms / 3,338 fuses, whereas p20rsp8 is 64 / 2,696. The MMI
PAL20RS8 ordering codes must therefore not be copied to p20rsp8. No
ordering code is assigned to p20rsp8 or p20rsp8lcc; the CSV remains
unchanged pending an exact QF2696 JEDEC/fuse-coordinate match.

Sources: [National Semiconductor, 1990 *Programmable Logic Devices Data
Book and Design Guide*, Series-8 PAL20RP8B architecture and fuse diagrams,
pp. 2-95–2-107](https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf),
[MicroSim Application Notes, Figure 39: PAL20RP4B JEDEC example, QF2568](https://hotstreamer.deanostoybox.com/TeslaCoils/Programs/MicroSimAppNotes/appnts.pdf),
[MMI, 1985 *LSI Databook*, Sixth Edition, 20RS family table, p. 5-18](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf),
[CUPL 3.2 device library, 0.LST](../../apps_extracted/CUPL/0.LST).




#### PAL20RS8MLCC follow-up: primary-source package and architecture evidence

A second pass against the complete 1988 AMD/MMI *PAL Device Data Book*
confirms that PAL20RS8 is a real 24-pin registered TTL PAL in the
manufacturer's product overview (registered-device table, printed p. 5-103),
and provides a dedicated PAL/HAL logic diagram for 20RS8 (printed p. 5-76).
The same 1988 volume groups PAL20RS10, PAL20RS8, and PAL20RS4 as
product-term-steering devices. The earlier 1985 MMI catalog's generic
20RS family entry explicitly allows 24(28)-pin packages N, J, W, (L), and
(NL), so a 28-pin carrier option for the family is credible; it does not,
however, specify an orderable PAL20RS8 military MLCC suffix.

The package distinction remains material. MMI's ordering legend uses L for
a leadless chip carrier and NL for a plastic leadless chip carrier; the
1988 AMD/MMI package key separately describes NL as the non-JEDEC 28-pin
PLCC and FN as the JEDEC PLCC. A generic family package option or a
commercial RS10 CNL listing cannot be transferred to the `p20rs8mlcc`
row. The CUPL target is 28-pin Rev. 20 / 80 product terms / 3,338 fuses,
while the manufacturer material located here does not state QF3338 or
publish a complete JEDEC fuse-coordinate map for the 28-pin RS8 variant.
No exact PAL20RS8 military MLCC ordering code or matching JEDEC was found.
Therefore `p20rs8mlcc` remains unresolved and the CSV is unchanged.

Sources: [AMD/MMI, 1988 *PAL Device Data Book*, registered-device overview
and PAL20RS8 logic diagram, printed pp. 5-103 and 5-76](https://archive.decromancer.ca/bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf),
[MMI, 1985 *LSI Databook*, Sixth Edition, 20RS family table and ordering
legend, pp. 5-18 and 1-3–1-4](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf),
[CUPL 3.2 device library, `0.LST`](../../apps_extracted/CUPL/0.LST).


#### PAL20RS10MLCC follow-up: military LCC suffix cannot be inferred from the family

The 1985 MMI *LSI Databook* identifies PAL20RS10 as a 24(28)-pin
registered product-term-sharing array and lists N, J, W, (L), and (NL)
package options for the family. This establishes that an LCC/PLCC family
option existed, but the parentheses and family-level table do not provide
a complete orderable part-number matrix for every device and grade.

The 1990 AMD *PAL Device Data Book* makes the suffix distinction explicit
for other MMI 20-input PAL families: in the commercial PAL20R8 family,
NL is a 28-pin plastic leaded chip carrier, while in the military PAL20R8
ordering scheme, L is a 28-pin ceramic leadless chip carrier (CL 028).
The corresponding valid-combinations table is specifically for PAL20R8,
not PAL20RS10. Its military suffix pattern therefore cannot be copied to
the RS10 device. Distributor records show PAL20RS10CNL and
PAL20RS10MJS/883B, but the former is a commercial plastic-carrier lead
and the latter is a 24-pin ceramic skinny-DIP lead; neither establishes
a military 28-pin LCC order code for PAL20RS10.

CUPL's `p20rs10mlcc` is Rev. 20, 28 pins, 80 product terms, and 3,338
fuses. The 1988/1990 manufacturer sources confirm the PAL20RS10 product
identity and family architecture, but no PAL20RS10-specific military
valid-combinations entry, QF3338 JEDEC file, or complete 28-pin fuse
coordinate map was found. Consequently no code is assigned to
`p20rs10mlcc`; the CSV remains unchanged. This is deliberately stricter
than transferring the PAL20R8 `/B L A` pattern or the commercial RS10 CNL
code across distinct device families.

Sources: [MMI, 1985 *LSI Databook*, Sixth Edition, PAL/HAL family table,
p. 5-18](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf),
[AMD, 1990 *PAL Device Data Book*, PAL20R8 commercial and military
ordering information, pp. 2-112–2-113](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf),
[AMD/MMI, 1988 *PAL Device Data Book*, registered PAL product overview,
p. 5-103](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf),
[PAL20RS10 distributor cross-reference](https://www.datasheetarchive.com/?q=PAL20RS10),
[CUPL 3.2 device library, `0.LST`](../../apps_extracted/CUPL/0.LST).


#### PAL20RS4MLCC follow-up: PAL20R4 military ML package is not transferable

The CUPL 3.2 target `p20rs4mlcc` is Rev. 22, 28 pins, 80 product
terms, and 3,330 fuses. MMI's 1985 *LSI Databook* lists the ordinary
PAL20RS4 as a registered product-term-sharing array and gives the
20RS family 24(28)-pin package choices N, J, W, (L), and (NL). This
supports the existence of a 28-pin carrier form at family level, but
does not identify a military MLCC orderable code for PAL20RS4.

The AMD 1990 *PAL Device Data Book* contains an explicit military
ordering scheme in which ML is a 28-pin ceramic leadless chip carrier,
and its valid-combinations table includes PAL20R4 with ML/883B.
Crucially, that table is for the ordinary PAL20R4 family, not the
distinct PAL20RS4 product-term-sharing family. The extra S in RS is
architecturally significant and cannot be dropped when transferring
a package suffix or a valid-combination entry. The 1990 PAL20R4
ordering evidence therefore does not establish PAL20RS4ML/883B.

The existing commercial PAL20RS4 codes and the family-level 24(28)
package table likewise do not prove a specific military 28-pin
PAL20RS4 configuration. No PAL20RS4-specific military
valid-combinations entry, QF3330 JEDEC file, or complete 28-pin
fuse-coordinate map was found. Consequently no code is assigned to
`p20rs4mlcc`; the CSV remains unchanged pending exact device-specific
ordering and fuse-map evidence.

Sources: [AMD, 1990 *PAL Device Data Book*, military ordering structure
and PAL20R4 valid-combinations table, pp. 2-114–2-115](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf),
[MMI, 1985 *LSI Databook*, Sixth Edition, 20RS family table and ordering
legend, pp. 5-18 and 1-3–1-4](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf),
[Datasheet Archive PAL20RS4 cross-reference](https://www.datasheetarchive.com/?q=pal20rs4),
[CUPL 3.2 device library, `0.LST`](../../apps_extracted/CUPL/0.LST).


### P16RSP family: AMD PAL16RS is an architectural lead, not a fuse-map match

CUPL 3.2 defines the 20-pin targets p16rsp4, p16rsp6, and p16rsp8
with 64 product terms and respectively 2,176, 2,180, and 2,184
fuses. The 28-pin LCC-suffixed targets are not present for this family.
The exact RSP spelling must be retained when searching for a manufacturer
part; it is not safe to silently shorten it to RS or RP.

AMD's 1993 *PAL Device Data Book and Design Guide* confirms that AMD
offered a high-speed 20-pin PAL16RS family, with a 4.5 ns version using
a 28-pin PLCC pinout. The overview lists 16RS alongside registered
16R4/16R6 and 20RS families. However, the book's detailed 20-pin
PAL16R8 family material is a separate architecture: its block diagrams
show a 32 x 64 AND array, and its ordering tables list PAL16R8/R6/R4,
not a device-specific PAL16RSP4/6/8 orderable series. The 28-pin
high-speed package is explicitly PLCC, not evidence for a 28-pin LCC
variant (and these CUPL targets themselves are 20-pin).

No manufacturer document located in this pass identifies a PAL16RSP4,
PAL16RSP6, or PAL16RSP8 with matching QF2176/QF2180/QF2184 JEDEC
declarations or a complete fuse-coordinate map. The AMD PAL16RS family
name alone is therefore insufficient to assign an order code to any
of the three CUPL RSP targets. Existing Ricoh EPL16 Group-II candidates
remain excluded: their documented 2,072-fuse maps do not match these
targets' fuse counts. CSV remains unchanged.

Sources: [AMD, 1993 *PAL Device Data Book and Design Guide*, high-speed
PAL family overview, pp. 1-3 and 2-3–2-10](https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/programmable_logic/1993_AMD_PAL_Device_Handbook.pdf),
[AMD, 1993 *PAL Device Data Book and Design Guide*, PAL16R8 family
block diagrams and ordering information, pp. 2-4–2-10](https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/programmable_logic/1993_AMD_PAL_Device_Handbook.pdf),
[CUPL 3.2 device library, `0.LST`](../../apps_extracted/CUPL/0.LST).


### P16SP8: product-term-steering architecture identified, exact device and fuse map unresolved

The CUPL 3.2 target `p16sp8` is a 20-pin device with 64 product
terms and 2,168 fuses. The architecture mnemonic is consistent with
the historical PAL naming convention in which S denotes product-term
steering. AMD's 1988 *PAL Device Handbook* explicitly defines S as
product-term steering and gives PAL20S10 as an example. A separate
historical architecture table identifies a 16SP8 device and describes
product-term steering as allowing product terms to be distributed
between adjacent OR gates. This is useful architectural corroboration,
but neither source supplies an exact manufacturer orderable part tied
to CUPL's 2,168-fuse target.

The AMD 1990 and 1993 PAL data books inspected in this pass document
PAL16L8 and PAL16R4/R6/R8 families and their order/package systems,
but do not provide a PAL16SP8-specific valid-combinations entry,
QF2168 JEDEC declaration, or complete fuse-coordinate map. The
well-documented PAL16R8 and PAL16RP8 devices are not substitutes:
their published/known fuse totals are 2,048 and 2,056 respectively,
and their architectures differ. Likewise, the 2,072-fuse Ricoh
EPL16 Group-II family is not a match.

No order code is assigned to `p16sp8`. CSV remains unchanged until
a manufacturer datasheet or JEDEC/fusemap evidence ties a specific
part to the CUPL target's 2,168 fuses.

Sources: [AMD, 1988 *PAL Device Handbook*, architecture code table
(defining S as product-term steering), Table 2](https://www.scribd.com/document/227303181/1988-AMD-PAL-Device-Handbook),
[historical PAL architecture table listing 16SP8 and its steering
configuration](https://tesiunamdocumentos.dgb.unam.mx/pd2005/0602277/0602277.pdf),
[AMD, 1990 *PAL Device Data Book*, PAL16 family ordering and
valid-combinations tables](https://www.bitsavers.org/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf),
[MAME `jedutil.cpp`, known PAL16 fuse totals](https://github.com/mamedev/mame/blob/master/src/tools/jedutil.cpp),
[CUPL 3.2 device library, `0.LST`](../../apps_extracted/CUPL/0.LST).


#### PAL10H20P8 follow-up: programmer references do not establish the CUPL fuse map

A further check of the original 1988 AMD *PAL Device Data Book* confirms
that PAL10H20P8 appears in the ECL combinatorial/latch device section
and in the programmer-reference table. The Data I/O reference assigns
the ECL family adapter 303A-ECL and device code 22-42; the book's
ordering field is PAL10H20P8 NS STD. This independently reinforces the
existence of the 24-pin commercial device and its exact ordering string.
PALASM 2's device table also lists PAL10H20P8, but that is software
support evidence only.

None of these programmer/software references publishes a QF1352 JEDEC
declaration or the complete fuse-coordinate mapping required to equate
the part with CUPL 3.2's 24-pin `p1020p8` target (32 product terms,
1,352 fuses). The 28-pin `p1020p8lcc` target remains a separate,
unsubstantiated package question; the manufacturer's `NS` suffix
denotes skinny DIP and must not be reinterpreted as LCC. No CSV change.

Sources: [AMD, 1988 *PAL Device Data Book*, ECL device and programmer
reference tables, pp. 3-83 and 3-86](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf),
[MMI, 1987 *PALASM 2 Software*, supported-device table](https://www.scribd.com/document/521300944/PALASM-2-Software-Jul87),
[CUPL 3.2 device library, `0.LST`](../../apps_extracted/CUPL/0.LST).


#### PC508 follow-up: Intel primary datasheet confirmed, no 256-fuse correspondence

The Intel 1989 *Microcomputer Programmable Logic Handbook* is a stronger
primary-source confirmation than the previously used datasheet-index
transcription: its table of contents and alphanumeric index explicitly list
“85C508, Fast 1-Micron CHMOS EPLD” as section 3-38. This confirms the
manufacturer device identity and product class, but the accessible handbook
text does not expose a QF256 JEDEC declaration or a complete fuse-coordinate
map. The 1989 handbook therefore does not close the essential compatibility
gap with CUPL 3.2's 28-pin, 8-product-term / 256-fuse `pc508` target.
The 85C508-7 marking remains a secondary-source speed-grade lead, not a
verified complete orderable code. No code is assigned and CSV remains
unchanged.

Sources: [Intel, 1989 *Microcomputer Programmable Logic Handbook*,
contents and alphanumeric index, section 3-38](https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1989_Microcomputer_Programmable_Logic_Handbook.pdf),
[Datasheet Archive Intel 85C508 index transcription](https://www.datasheetarchive.com/?q=intel+85c508),
[CUPL 3.2 device library, `0.LST`](../../apps_extracted/CUPL/0.LST).


#### F529 follow-up: ABEL User Guide exposes implied clocks and output types, not silicon identity

A direct cross-check of the Xilinx ABEL User Guide's supported-device
appendix confirms that F529 is not merely a name in the 1996 device kit:
the language reference assigns it implied clock pins 19 and 1 and lists
BUF and INV as supported output ISTYPEs. This is additional evidence that
F529 was a defined ABEL device model with pin-sensitive sequential/output
semantics. It still supplies no manufacturer attribution, package/pinout
drawing, QP/QF JEDEC declaration, or fuse-coordinate map. In particular,
the two implied clock pins cannot by themselves be used to infer the
physical package or equate the model to CUPL's 20-pin / 8-product-term /
128-fuse `f529` target. No order code is assigned; CSV remains unchanged.

Sources: [Xilinx, *ABEL User Guide*, supported-device types appendix,
F529 row (implied clock pins 19 and 1; BUF/INV output types)](https://manualzilla.com/doc/6865783/xilinx-abel-user-guide),
[Xilinx ABEL-6 Version 6.2 device support list, January 1996](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php),
[CUPL 3.2 device library, `0.LST`](../../apps_extracted/CUPL/0.LST).


#### F22V8Z family follow-up: similarly named 18V8Z and 22V10Z parts do not match

The unresolved CUPL targets `f22v8z`, `f22v8zd`, and `f22v8zs` are 24-pin models with 72 product terms; the first two have 3,281
fuses and the last has 3,287. A targeted search for the exact `22V8Z`
identifier did not locate a manufacturer datasheet, orderable part
number, JEDEC QF declaration, or fuse-coordinate map for that name.

Two tempting near-name matches are demonstrably different devices.
Philips' primary PLC18V8Z product specification describes a 20-pin
universal PAL with 74 AND gates/product terms, not a 24-pin, 72-term
part. AMD's PALCE22V10Z family datasheet describes a 24-pin device with
22 array inputs and 10 outputs; its device designation and architecture
are not evidence for a hypothetical 22V8Z. The suffix-like `Z` alone
cannot establish equivalence, and neither candidate supplies the
3,281/3,287-fuse mapping required by CUPL.

No order code is assigned to the three F22V8Z CUPL targets. CSV remains
unchanged; a manufacturer document or exact JEDEC/fusemap match is still
required.

Sources: [Philips, *PLC18V8Z Zero standby power CMOS versatile PAL
devices*, product specification (20-pin, 74 product terms)](https://www.alldatasheetde.com/html-pdf/18661/PHILIPS/PLC18V8ZIA/503/2/PLC18V8ZIA.html),
[AMD, *PALCE22V10Z Family* datasheet (24-pin, 22-input/10-output
family)](https://datasheet.ciiva.com/26786/palce22v10z-25jc-26786150.pdf),
[CUPL 3.2 device library, `0.LST`](../../apps_extracted/CUPL/0.LST).


#### F30K12 follow-up: ABEL and Link support names, but no silicon or fuse-map identification

CUPL 3.2 defines `f30k12` as a 28-pin target with 72 product terms
and 7,424 fuses. The January 1996 ABEL-6 Standard PLD Device Kit list
includes the name F30K12. A separately published Link programmer
support list also includes F30K12; the same list places F30K12 among
many unrelated manufacturer-style and generic device mnemonics. These
are useful independent indications that the identifier circulated as
a programmable-logic device model, but neither list names a silicon
manufacturer, orderable part number, package drawing, JEDEC QF value,
or fuse-coordinate map.

The nearby F30S16 entry is not interchangeable: CUPL defines it as
28-pin / 71 product terms / 7,236 fuses, while F30K12 is 28-pin /
72 product terms / 7,424 fuses. Similar family-style names and shared
software support do not establish a common architecture or fuse map.
No manufacturer part can therefore be assigned to `f30k12`; CSV
remains unchanged pending a primary datasheet or exact JEDEC/fusemap
equivalence.

Sources: [ABEL-6 Version 6.2, Standard PLD Device Kit support list
(January 1996), F30K12 entry](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php),
[Data I/O Link programmer supported-device list, reproduced in *The
Art of PCB Reverse Engineering*, Appendix E](https://www.scribd.com/document/838078373/The-Art-of-PCB-Reverse-Engineering-Keng-Tiong-Ng-Z-Library-1),
[CUPL 3.2 device library, `0.LST`](../../apps_extracted/CUPL/0.LST).


#### RA5P16 / RA6P16 follow-up: 1978 MMI PROM guide does not contain 16-bit-wide matches

The 1978 first-edition MMI *Bipolar LSI Data Book* provides an earlier,
manufacturer-authored cross-reference and selection guide than the
previously checked 1982 MMI databook. Its PROM selection table explicitly
covers 32x8, 256x4, 256x8, 512x4, 512x8, 1024x4/8, and larger
organizations. It does not list either 32x16 (512 bits) or 64x16
(1,024 bits), the organizations implied by the CUPL ra5p16 and
ra6p16 target names and fuse totals. This is additional negative
evidence against assigning an MMI bipolar PROM order code to either
target; it is not proof that no other manufacturer ever offered such
an organization.

The same MMI guide uses RA as the output-mode designation
Registered Asynchronous for certain larger PROM entries (for example,
24-pin 512x8 and 24S-pin 1024x8/2048x4 variants). That terminology alone
does not identify the CUPL ra5p16/ra6p16 architecture, nor does it
supply matching 32x16 or 64x16 fuse maps. The mnemonic prefix must
therefore not be treated as evidence of a direct MMI RA-PROM match.
No order code is assigned; CSV remains unchanged.

Sources: [MMI, 1978 *Bipolar LSI Data Book*, PROM Selection Guide,
pp. 2-2 to 2-3](https://bitsavers.trailing-edge.com/components/mmi/_dataBooks/1978_MMI_Bipolar_LSI_Databook_1ed.pdf),
[CUPL 3.2 device library, 0.LST](../../apps_extracted/CUPL/0.LST).


#### P1020P8 follow-up: manufacturer ECL PAL and programmer identity confirmed, fuse map still absent

The 1988 AMD *PAL Device Data Book* independently places PAL10H20P8 in its ECL combinatorial device group and lists it in the Data I/O programmer reference with adapter 303A-ECL and device code 22-42. The corresponding PAL10H20G8 appears in the same programmer family but is a distinct latched device and must not be substituted for the P8 combinatorial target. The MMI PALASM 2 documentation also names PAL10H20P8 as a supported device and uses it in an example design. These sources strengthen the identification of the manufacturer device and the historical software/programmer support, not CUPL 3.2 JEDEC compatibility.

The available PAL10H20P8 datasheet excerpts describe 20 logic inputs (12 external and 8 feedback), eight outputs with programmable polarity, ECL operation, and 32 product terms with term sharing. This is consistent with the functional dimensions behind the CUPL p1020p8 target, but the reviewed manufacturer material does not provide a QF1352 declaration or a complete fuse-coordinate map that can be compared bit-for-bit with CUPL's 1,352-fuse target. MAME's current JEDEC utility known-device table also contains no PAL10H20P8 entry; that absence is only a cross-check, not proof that no JEDEC implementation exists.

Package evidence requires care: the manufacturer ordering string is transcribed as PAL10H20P8 NS STD, and the 1988 AMD programmer table places the part in its ECL group. Secondary OCR/search records inconsistently label this device as 24-pin or 28-pin; the earlier 24-pin manufacturer documentation and the separate 28-pin OCR label cannot be reconciled into a reliable package-specific orderable code from the material reviewed here. The NS package suffix should not be expanded into a pin count without a verified manufacturer package table. No code is assigned to p1020p8 pending a primary pinout/package confirmation and exact JEDEC QF/fuse-map match; CSV remains unchanged.

Sources: [AMD, 1988 *PAL Device Data Book*, Data I/O Programmer Reference Guide, ECL combinatorial device row](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf), [MMI, *PALASM 2 Software User Documentation*, supported-device list and example design](https://www.bitsavers.org/components/mmi/palasm_pleasm/PALASM_2_Software_Jul87.pdf), [PAL10H20P8 datasheet index excerpts](https://www.datasheetarchive.com/?q=pal10h), [MAME JEDEC utility known-device table](https://github.com/mamedev/mame/blob/master/src/tools/jedutil.cpp), [CUPL 3.2 device library, `0.LST`](../../apps_extracted/CUPL/0.LST).


#### P20RSP follow-up: JEDEC known-device cross-check remains inconclusive

A further cross-check against MAME's JEDEC utility known-device table finds entries for conventional PAL20R4/R6/R8, PAL20RA10, PAL20X devices and other established architectures, but no PAL20RSP4/6/8 identifiers. This is a limited software-table absence, not evidence that the RSP devices never existed or that their fuse maps are incompatible. It adds no QF2688/QF2692/QF2696 declaration or coordinate map for the CUPL targets. Earlier National PAL20RP4B documentation remains a nearby but different candidate (its published JEDEC example has QF2568), and cannot be substituted. No order codes are added to p20rsp* or their LCC variants.

Source: [MAME, JEDEC utility known-device table](https://github.com/mamedev/mame/blob/master/src/tools/jedutil.cpp); [National Semiconductor, 1990 Programmable Logic Devices Data Book and Design Guide](https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf); CUPL 3.2 device library, 0.LST.


#### P20SP8 follow-up: TI primary datasheet architecture and package evidence

Texas Instruments' December 1987 device data-book entry for TIBPAL20SP8 documents the 20SP8 high-performance product-term-sharing PAL: 14 dedicated inputs, six I/O pins, eight combinatorial outputs, 56 product terms arranged in shared groups and output polarity selection. The data-book page lists the JT package for DIP suffixes and FK/FN chip-carrier options for M/C suffixes; however, the reviewed extract does not conclusively reconcile the CUPL target's 2,680 fuse total with a complete QF declaration and fuse-coordinate map for every package variant. This strengthens the device-family identification but does not, by itself, prove exact CUPL JEDEC compatibility or an LCC package match. Existing CSV assignments are left unchanged pending that fuse-map confirmation.

Sources: [TI, 1988 Programmable Logic Data Book, TIBPAL20SP8 device entry (D3088, December 1987)](https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf); [TI datasheet extract](https://device.report/m/58f94626777034986ddfb15e213ec154fcaef06b6657a2ceea9b949709dbe61e).


#### PAL20X4 / PAL20X8 / PAL20X10 follow-up: TI device and fuse-array evidence

TI's 1988 Programmable Logic Data Book (D3095, January 1988) documents the PAL20X4, PAL20X8 and PAL20X10 as the high-performance exclusive-OR IMPACT PAL family, functionally equivalent to MMI Series 24XA. The device-characteristics table gives 10 inputs and 4, 8 or 10 registered outputs respectively, and the diagrams describe the XOR registered-output architecture. The documented array/fuse numbering and device family are consistent with CUPL p20x4/p20x8/p20x10 (40 product terms and 1600 fuses); MAME's JEDEC known-device list independently identifies all three as QP24 QF1600. This supports a family-level fuse-count and architecture match for the base 24-pin targets. Package-specific order-code suffices and full independent coordinate-map equivalence are not all established by the reviewed evidence, so this follow-up records the evidence rather than adding new ordering codes.

Sources: [TI, 1988 Programmable Logic Data Book, D3095](https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf); [MAME JEDEC utility known-device table](https://github.com/mamedev/mame/blob/master/src/tools/jedutil.cpp); [PAL20X4 fuse-map diagram](https://datasheets.pl/elementy_czynne/IC/PAL/PAL20X8.pdf).


#### P20XRP family follow-up: AMD XOR/polarity architecture and programmer support, exact CUPL fuse maps unresolved

The AMD 1988 PAL Device Data Book identifies AmPAL20XRP4, AmPAL20XRP6, AmPAL20XRP8 and AmPAL20XRP10 as a 24-pin family with an AND-OR-XOR architecture and individually programmable output polarity. The family overview and architecture tables distinguish XRP (XOR plus polarity) from ordinary X and registered RX architectures. The programmer reference also lists all four AmPAL20XRP parts with Data I/O device codes (97-08, 97-0C, 97-0D, 97-0E respectively), which is historical programmer support, not CUPL 3.2 compatibility evidence.

These are relevant candidates for CUPL p20xrp4/6/8/10 (which have 86/84/82/80 Pterms and 3450/3370/3290/3210 fuses respectively), but the reviewed source material does not supply the exact QF declarations and full fuse-coordinate map for the matching CUPL targets. The AMD family entry therefore remains an architectural/programmer lead only; no order codes are added.

Sources: [AMD, 1988 PAL Device Data Book, AmPAL20XRP family and programmer reference](https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf); [AMD, 1988 PAL Device Data Book, product overview](https://xdevs.com/doc/HP_Agilent_Keysight/3458A/pdf/1988_AMD_PAL_Device_Handbook.pdf); CUPL 3.2 device library, 0.LST.


#### F501 / F502 follow-up: generic FPLA references do not identify CUPL targets

The National Semiconductor 1985 and 1986 Programmable Logic Design Guides explain the general dual programmable AND/OR-array architecture of FPLAs and its distinction from PAL and PROM structures. These guides are useful background, but the reviewed passages do not identify a manufacturer device corresponding to CUPL target f501 (112 Pterms / 15780 fuses) or f502 (144 Pterms / 23464 fuses), nor do they establish a JEDEC QF declaration or matching fuse-coordinate map. The target mnemonic's leading F therefore remains ambiguous among historical FPLA/FPLS/FPSG/F-related device classes. No CSV assignment is made.

Sources: [National Semiconductor, 1985 Programmable Logic Design Guide](https://www.bitsavers.org/components/national/_dataBooks/1985_National_Programmable_Logic_Design_Guide.pdf); [National Semiconductor, 1986 Programmable Logic Design Guide](https://www.bitsavers.org/components/national/_dataBooks/1986_National_Programmable_Logic_Design_Guide.pdf); CUPL 3.2 device library, 0.LST.


#### PC508 follow-up: Intel primary handbook confirms the device, but not CUPL fuse-map identity

The 1989 Intel *Microcomputer Programmable Logic Handbook* is a primary manufacturer source and includes a dedicated 85C508 data-sheet entry, titled “Fast 1-Micron CHMOS EPLD,” at section 3-38. The handbook contents and index therefore independently confirm that 85C508 is a real Intel PLD, rather than merely a programmer-list alias. Intel's 1989 product announcement identifies it as a 7.5 ns CMOS programmable logic device; the available device-description extracts identify 16 dedicated inputs, eight latched outputs and a global latch enable. This is consistent with the previously noted 28-pin device context, but does not establish that CUPL target pc508 (8 Pterms / 256 fuses) uses the same programmable representation. The reviewed handbook text did not yield an explicit JEDEC QF256 declaration or complete fuse-coordinate map for the 85C508. The device remains a candidate only; no CSV assignment is made.

Sources: [Intel, 1989 Microcomputer Programmable Logic Handbook, section 3-38](https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1989_Microcomputer_Programmable_Logic_Handbook.pdf); [Intel 1989 product timeline](https://deramp.com/downloads/mfe_archive/050-Component%20Specifications/Intel/TimelineDateSort7_05.pdf.xls); CUPL 3.2 device library, 0.LST.


#### PAL22RX8A follow-up: manufacturer ordering string confirms the 24-pin part, not the 28-pin CUPL LCC target

The AMD 1988 PAL Device Data Book's ordering-information table identifies the registered-XOR device as PAL22RX8A and gives the ordering form PAL22RX8A C NS STD. The handbook's state-machine table describes eight macrocells and an XOR function, consistent with the previously identified PAL22RX8A architecture. The NS package designation is the standard 24-pin narrow plastic DIP option in the manufacturer's package nomenclature; this does not establish a 28-pin LCC version. The CUPL target p22rx8lcc is 28-pin / 82 Pterms / 3616 fuses. No manufacturer 28-pin LCC ordering code, JEDEC QF3616 declaration or matching fuse-coordinate map was found in the reviewed primary source. The 24-pin commercial codes remain confined to p22rx8; no code is transferred to p22rx8lcc.

Sources: [AMD, 1988 PAL Device Data Book, PAL22RX8A ordering and state-machine tables](https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf); [AMD, 1988 PAL Device Data Book mirror](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf); CUPL 3.2 device library, 0.LST.


#### PALCE29MA16H follow-up: primary datasheet confirms 178 terms and distinguishes PLCC from the CUPL LCC target

The Lattice/AMD PALCE29MA16H-25 primary datasheet explicitly specifies 178 product terms in a 58-input by 178-row programmable AND array: 112 logic terms plus architectural terms. It documents both a 24-pin 300-mil skinny-DIP and a 28-pin plastic leaded chip carrier (PLCC) package. This sharpens the earlier comparison: the CUPL 3.2 p29ma16 and p29ma16lcc entries both report 188 product terms / 10,460 fuses, so the ten-product-term difference is explicit in the manufacturer's own description. In addition, the manufacturer's 28-pin package is PLCC, not proof of a ceramic LCC ordering variant. Programmer listings that mention “LCC-28” or generic PLCC support cannot override either mismatch. The manufacturer datasheet's package and array evidence therefore still does not justify transferring PALCE29MA16H order codes to either CUPL target. No CSV assignment is made.

A separate programmer database warns that PALCE29MA16 and PALCE29MA16/4 use different programming algorithms, reinforcing that even suffix/revision variants cannot be conflated. That is programming-algorithm evidence, not a JEDEC fuse-map equivalence.

Sources: [Lattice/AMD PALCE29MA16H-25 datasheet, publication 08811G, pp. 2-349–2-351](https://www.latticesemi.com/-/media/LatticeSemi/Documents/DataSheets/PAL/PALCE29MA16DataSheet.ashx?la=en); [BPM Microsystems PALCE29MA16H-25/4 device entry](https://device-search.up.railway.app/ds?device=Lattice%2FVantis+PALCE29MA16H-25%2F4+DIP%2824%29); [Xeltek Lattice programming support list](https://www.xeltek.com/resources/technical-articles/ic-manufacturers/programming-lattice-devices-on-xeltek-programmers/); CUPL 3.2 device library, 0.LST.


#### EP1200 follow-up: 1985 Altera application article corroborates EPLD architecture, not the 42 extra fuse bits

Altera's August 1985 *Digital Design* article, “Erasable Programmable Logic Devices Simplify Logic Design,” is contemporary manufacturer-authored material describing the EP1200-class erasable programmable logic approach and its programmable logic array/register organization. Read alongside Altera patent US4609986A, it supports the broad architectural identification of the CUPL ep1200 target as an early Altera EPLD candidate. It does not publish a JEDEC QF15146 declaration or the complete fuse-coordinate assignment for the 15,146-position CUPL target. The patent-derived two 64-by-118 arrays account for 15,104 array cells; the remaining 42 positions are still not mapped to verified configuration bits. The application article does not close that gap, so no commercial ordering code is assigned.

Sources: [Altera, “Erasable Programmable Logic Devices Simplify Logic Design,” *Digital Design*, August 1985, pp. 45–50](https://bitsavers.trailing-edge.com/magazines/Digital_Design/Digital_Design_V15_N08_198508.pdf); [Altera patent US4609986A](https://patents.google.com/patent/US4609986A/en); CUPL 3.2 device library, 0.LST.


A later Altera portfolio cross-check adds a useful date boundary but does not resolve the programming map. The September 1991 Altera *Data Book* describes itself as covering the company's complete Classic, MAX, STG, SAM and Micro Channel EPLD product lines; its product index and contents list the then-current Classic devices (EP330, EP610-family, EP630, EP910-family, EP1810-family and EP1830), but do not list EP1200. A text search of the full book likewise returns no EP1200 entry. This is consistent with EP1200 being an earlier-generation device outside that 1991 catalogue, but the omission alone does not establish a formal end-of-life date or negate its earlier existence. The same 1991 book's generic EPLD programming-cycle description is not an EP1200-specific programming specification and cannot be used to assign its 15,146 CUPL fuse positions. The 42 positions beyond the two 64 × 118 arrays therefore remain unmapped; no ordering code is assigned.

Source: [Altera, September 1991 *Data Book*, About this Data Book, product index and contents, printed pp. iii–viii](https://bitsavers.trailing-edge.com/components/altera/_dataBooks/1991_Altera_Data_Book.pdf); CUPL 3.2 device library, 0.LST.


#### PAL20RS8MLCC follow-up: military LCC suffix is documented generically, but not as a valid PAL20RS8 combination

The 1985 MMI *LSI Data Book* identifies PAL20RS8 as an eight-register, 20-input registered product-term-sharing device in the 20RS family. Its family/package overview lists 24(28)-pin variants and shows L (leadless chip carrier) among the optional package codes for the 20RS family. This supports the architectural and broad package-family lead behind CUPL's p20rs8mlcc target (80 product terms / 3,338 fuses), but it does not establish a military ML ordering combination for this exact device.

The 1990 AMD PAL data book's APL ordering table is explicit that valid combinations are device-specific: its PAL20R8/R6/R4 entries permit ML/883B, while the table does not list PAL20RS8. PAL20R8 is not interchangeable with PAL20RS8: the latter has product-term sharing and is separately documented as the 20RS architecture. A generic package legend or the neighboring PAL20R8 military ordering options therefore cannot be transferred to PAL20RS8ML/883B. No exact manufacturer-valid PAL20RS8 ML/883B code, QF3338 declaration, or complete fuse-coordinate map was found. The p20rs8mlcc row remains unassigned; CSV unchanged.

A later primary-source cross-check in AMD's 1993 *PAL Device Data Book and
Design Guide* describes the PAL20RS family as a volume-production family
with a standard 24-pin DIP and a 28-pin PLCC pinout. Its PAL20R8-family
datasheet also identifies PAL20RS as a supported 24-pin architecture. This
is a useful date- and package-specific qualification: the 1985 MMI chart's
family-level L package option cannot automatically be carried forward to
every later PAL20RS ordering variant, and the 1993 datasheet's 28-pin package
is explicitly PLCC, not ceramic LCC. The 1993 book's APL ordering material
does not add a PAL20RS8-specific ML/883B valid combination. This does not
erase the earlier MMI family-level LCC evidence, but it leaves the exact
military LCC order code and the CUPL 3,338-fuse map unverified.

Sources: [MMI, 1985 *LSI Data Book*, 6th ed., “20/24-Pin PAL/HAL” selection chart and 20RS8 logic diagram](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf); [AMD, 1990 *PAL Device Data Book*, APL ordering information](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf); [AMD, 1993 *PAL Device Data Book and Design Guide*, PAL20R8 family description and package options, pp. 2-165–2-166](https://www.bitsavers.org/components/amd/programmable_logic/1993_AMD_PAL_Device_Handbook.pdf); [AMD, 1988 *PAL Device Data Book*, programmer reference guide](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf); CUPL 3.2 device library, 0.LST.


#### P1020P8 follow-up: PALASM 2 independently places PAL10H20P8 in the 24-pin device set

The July 1987 MMI *PALASM 2 Software* manual independently lists PAL10H20P8 in the 24-pin device column (alongside PAL20-series devices), and its design-file library includes an “Octal Latch” example implemented with PAL10H20P8. This is useful corroboration that the ECL part was a concrete, supported 24-pin PAL device, rather than a name inferred only from the later AMD handbook. It supports the existing architectural/pin-count lead for CUPL p1020p8 (24 pins / 32 product terms / 1,352 fuses), but it does not identify a 28-pin LCC package for p1020p8lcc.

The PALASM manual documents source-level device support and example design use, not the physical fuse-coordinate encoding. It supplies neither an explicit JEDEC QF1352 declaration nor a complete fuse map. Accordingly, PAL10H20P8NSSTD remains a candidate for p1020p8 only; it is not added to the CSV, and no package variant is inferred for p1020p8lcc.

Sources: [MMI, *PALASM 2 Software*, July 1987, Table 1-1 and PAL Design File Library, Appendix D](https://www.scribd.com/document/521300944/PALASM-2-Software-Jul87); [AMD/MMI, 1988 *PAL Device Data Book*, PAL10H20P8 architecture and ordering information](https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf); CUPL 3.2 device library, 0.LST.


#### F30K12 / F529 follow-up: MAME JEDEC known-type table has no matching entries

A cross-check of MAME's `src/tools/jedutil.cpp` known JEDEC device table finds no entries named F30K12 or F529. The table does include a range of historical PAL, EPL and PROM types, so this is a useful independent software-reference check, but its scope is explicitly a list of types that this utility knows how to decode. It is not a comprehensive PLD catalogue and does not establish that either device did not exist, nor that its fuse map is incompatible with CUPL.

This negative result adds no manufacturer, package, JEDEC QF declaration or fuse-coordinate evidence to the existing ABEL/programmer-list leads. The CUPL targets remain unresolved: f30k12 is 28-pin / 72 product terms / 7,424 fuses; f529 is 20-pin / 8 product terms / 128 fuses. No ordering codes are assigned and the CSV remains unchanged.

Source: [MAME, `src/tools/jedutil.cpp`, “Known types” table](https://github.com/mamedev/mame/blob/master/src/tools/jedutil.cpp); [Xilinx ABEL-6 Version 6.2 device support list](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php); CUPL 3.2 device library, 0.LST.


#### P16SP8 follow-up: National's later comprehensive PLD databook does not identify a matching device

A further check of National Semiconductor's 1993 *Programmable Logic Devices Databook and Design Guide* finds no entry for PAL16SP8 in its alphanumeric index, product-selection tables, device datasheets or the documented low-density GAL/ECL PAL product line. The databook describes its scope as National's PLD products and development tools, and its ECL PAL section covers the 10/10016P8 and P4 variants; it does not provide a PAL16SP8 ordering code, JEDEC QF2168 declaration or fuse-coordinate map.

This is a useful manufacturer-catalogue cross-check, but it is not proof that no PAL16SP8 was ever produced by another manufacturer or under an earlier product line. The earlier AMD handbook evidence for a 16SP8 product-term-steering architecture remains only an architectural lead. The CUPL target p16sp8 (20 pins / 64 product terms / 2,168 fuses) therefore remains unassigned; no CSV change is justified.

Source: [National Semiconductor, 1993 *Programmable Logic Devices Databook and Design Guide*, contents, product-selection guide and device index](https://bitsavers.trailing-edge.com/components/national/_dataBooks/1993_National_Programmable_Logic_Devices_Databook_and_Design_Guide.pdf); CUPL 3.2 device library, 0.LST.


#### P20RS4MLCC follow-up: MMI confirms the family LCC option, but not a validated military order code or CUPL fuse map

The 1985 MMI *LSI Data Book* (6th edition) provides a more specific package cross-check for PAL20RS4 than the earlier neighboring-device comparison. Its 20/24-pin PAL/HAL selection table lists PAL20RS4 as a 24(28)-pin registered product-term-sharing device and gives package options N, J, W and (L), (NL); the table's note defines parentheses as “Military Product Standard.” The same book's ordering legend defines L as a leadless-ceramic chip carrier. This is direct manufacturer evidence that the PAL20RS4 family had a military-standard ceramic LCC package option, and it makes the CUPL p20rs4mlcc target (28 pins / 80 product terms / 3,330 fuses) a materially stronger package-family candidate than the generic PAL20R4 comparison alone.

However, the 1990 AMD/ MMI *PAL Device Data Book* APL valid-combinations table for PAL20R4/R6/R8 lists military MJS and MW package combinations, not PAL20RS4 or an explicit PAL20RS4ML/883B combination. The 1985 generic family/package chart is not a specific valid-ordering-combination table. No manufacturer JEDEC QF3330 declaration or complete fuse-coordinate map for PAL20RS4 was established in this review. Therefore the family-level LCC lead is recorded, but no exact order code is assigned to p20rs4mlcc and the CSV remains unchanged.

Sources: [MMI, 1985 *LSI Data Book*, 6th ed., ordering legend and 20/24-pin PAL/HAL selection chart, pp. 1-3 and 5-18](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf); [AMD, 1990 *PAL Device Data Book*, APL valid-combinations tables](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf); CUPL 3.2 device library, 0.LST.


#### P20RS10MLCC follow-up: military LCC family option is documented, but exact APL ordering and fuse map remain unverified

The 1985 MMI *LSI Data Book* (6th edition), in its 20/24-pin PAL/HAL selection chart, lists PAL20RS10 as a 24(28)-pin registered product-term-sharing device and gives package options N, J, W and (L), (NL). The chart note identifies parenthesized options as Military Product Standard, while the ordering legend defines L as a leadless-ceramic chip carrier. This is manufacturer evidence for a military LCC package option at the PAL20RS10 family level and is relevant to the CUPL p20rs10mlcc target (28 pins / 80 product terms / 3,338 fuses).

That family/package chart is not an exact valid-ordering-combinations table. The 1990 AMD/MMI *PAL Device Data Book* APL ordering section documents its military order-number fields and package designators, but the reviewed valid-combinations entries do not establish PAL20RS10ML/883B (or another exact PAL20RS10 military LCC order code). Nor was a manufacturer JEDEC QF3338 declaration or complete fuse-coordinate map for PAL20RS10 found. The family-level LCC lead is therefore recorded without assigning an order code; the CSV remains unchanged.

Sources: [MMI, 1985 *LSI Data Book*, 6th ed., ordering legend and 20/24-pin PAL/HAL selection chart, pp. 1-3 and 5-18](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf); [AMD, 1990 *PAL Device Data Book*, APL ordering information and valid-combinations tables](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf); CUPL 3.2 device library, 0.LST.


#### P20SP8LCC follow-up: the existing FN code is a plastic carrier, not the CUPL LCC package

The 1987/1988 Texas Instruments *Programmable Logic Data Book* identifies the TIBPAL20SP8 family as a product-term-sharing PAL with 56 shared logic product terms plus eight output-enable terms, matching the 64-term architecture of the CUPL target. Its 28-pin chip-carrier pinout distinguishes the military-temperature M suffix in the FK package from the commercial C suffix in the FN package. TI's package nomenclature identifies FK as a leadless ceramic chip carrier (LCCC), whereas FN is a plastic chip carrier (PLCC). Thus the CSV's former p20sp8lcc assignment, TIBPAL20SP8-20CFN, was a package mismatch: it is the C/FN plastic carrier, not the LCC target.

A secondary part listing identifies TIBPAL20SP8-30MFK as the 28-terminal ceramic leadless carrier variant. This is a plausible exact device/package candidate, and the TI datasheet independently supports the M/FK family-package combination. However, the reviewed primary datasheet is a product-preview document and does not provide an explicit JEDEC QF2680 declaration, a complete fuse-coordinate map, or a full valid-ordering-combinations entry for the exact -30MFK suffix. Consequently, the incorrect -20CFN assignment is removed from p20sp8lcc; -30MFK is documented as a candidate only, not promoted to the CSV. The ordinary 24-pin p20sp8 assignments are unaffected.

Sources: [Texas Instruments, 1988 *Programmable Logic Data Book*, TIBPAL20SP8 datasheet, pp. 2-139–2-143](https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf); [TI package nomenclature / ceramic package definitions](https://www.ti.com/jp/lit/an/sboa142a/sboa142a.pdf); [TI package-family description for LCCC and PLCC](https://www.ti.com/packaging/docs/searchtipackages.tsp?packageName=LCC); [secondary TIBPAL20SP8-30MFK listing](https://partstack.com/p/texas-instruments/tibpal20sp8-30mfk/1439673685); CUPL 3.2 device library, 0.LST.

#### P20SP8LCC follow-up: TI's later ordering legend independently confirms FK as ceramic chip carrier

A further primary-source cross-check sharpens, but does not complete, the package identification for the unresolved CUPL target `p20sp8lcc` (28 pins, 64 product terms, 2,680 fuses). The TI 1988 *Programmable Logic Data Book* device sheet for TIBPAL20SP8 explicitly labels the M-suffix variant in the FK package and the C-suffix variant in the FN package. It documents the TIBPAL20SP8-30M military-temperature part and the TIBPAL20SP8-20C commercial part, and describes 56 shared logic terms plus eight output-enable terms. The same sheet is marked PRODUCT PREVIEW, and it does not supply a JEDEC QF declaration or complete fuse-coordinate map.

TI's 1990 *Programmable Logic Data Book* ordering legend independently defines FK as Ceramic Chip Carrier and FN as Plastic Chip Carrier. This confirms that FK is the ceramic carrier designation and FN is not an interchangeable LCC package code. It supports the earlier conclusion that a TIBPAL20SP8-30MFK-style suffix is a plausible LCC-family candidate, but the reviewed manufacturer material still does not establish that exact full ordering combination in a valid-combinations table, nor does it establish QF2680 or the CUPL fuse-coordinate identity. The secondary exact-part listing remains only a lead. No order code is assigned to `p20sp8lcc`; the CSV remains unchanged.

Sources: [Texas Instruments, 1988 *Programmable Logic Data Book*, TIBPAL20SP8 datasheet, pp. 2-139–2-143](https://electronicsandbooks.com/edt/manual/Electronic%20Component%20Databook%20Datasheet/Brand/Texas%20Instruments/Data%20Book/1988%20Programmable%20Logic%20Data%20Book.pdf); [Texas Instruments, 1990 *Programmable Logic Data Book*, Ordering Information, p. 1-11](https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1990_TI_Programmable_Logic_Data_Book.pdf); [secondary TIBPAL20SP8-30MFK listing](https://partstack.com/p/texas-instruments/tibpal20sp8-30mfk/1439673685); CUPL 3.2 device library, `0.LST`.

#### P1020P8 follow-up: AMD's PAL18P8 application cross-reference is not a device-equivalence statement

A close reading of the 1988 AMD/MMI *PAL Device Handbook* adds one useful caution to the unresolved PAL10H20P8 mapping. In the product-overview architecture section, the manufacturer identifies PAL10H20P8 as a combinatorial, programmable-polarity ECL PAL with product-term steering; the device table lists 20 logical inputs (including feedback), eight outputs, and 0–8 product terms per output. The table of contents places its detailed device sheet at page 5-386. Separately, the handbook's application index routes PAL10H20P8 examples to the PAL18P8 application section ("See PAL18P8"). That index is an application-example cross-reference, not a statement that the two silicon devices, pinouts, fuse maps, or programming algorithms are equivalent. It must not be used to map the CUPL `p18p8` target to PAL10H20P8.

This primary source therefore strengthens identification of PAL10H20P8 as a real ECL PAL and clarifies the meaning of the PAL18P8 index reference, but it does not supply a JEDEC QF1352 declaration or the complete fuse-coordinate map required for the CUPL `p1020p8` target. It also does not establish a 28-pin ceramic LCC ordering variant matching `p1020p8lcc`. No new order code is assigned; CSV remains unchanged.

Source: [AMD/MMI, 1988 *PAL Device Handbook*, Product Overview, pp. 1-19–1-20; application index, pp. 2-viii–2-ix; device sheet index, p. 5-386](https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf); CUPL 3.2 device library, `0.LST`.

#### P20RSP family follow-up: AMD's architecture-code legend keeps RP and RS distinct

A further primary-source check of the unresolved CUPL targets `p20rsp4`, `p20rsp6`, and `p20rsp8` (24-pin, 64 product terms; 2,688 / 2,692 / 2,696 fuses) was made against the 1988 AMD *PAL Device Handbook*. In its architecture-code legend, AMD defines `RP` as registered outputs with programmable polarity and `RS` as registered outputs with product-term steering. The handbook's registered-device architecture table identifies the 20-output family as PAL20RS10, PAL20RS8, and PAL20RS4; it does not list a PAL20RSP architecture name. Its programmer-reference table also names PAL20RS10/8/4 as the shared-product-terms family.

This is a useful manufacturer naming/architecture cross-check, but the absence of the combined `RSP` spelling in these tables is not proof that no device with that name existed from any vendor or in another period. It does mean that AMD's documented PAL20RP and PAL20RS families cannot be combined by name to infer a PAL20RSP device. The previously investigated National PAL20RP4B/6B/8B candidates remain distinct: the available PAL20RP4B JEDEC example has QF2568, not the CUPL `p20rsp4` QF2688, and no exact QF/fuse-coordinate match has been established for the 6- or 8-output variants or the 28-pin LCC targets. No order code is assigned; CSV remains unchanged.

Sources: [AMD, 1988 *PAL Device Handbook*, architecture-code legend and registered architecture table, pp. 1-13–1-14](https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf); [AMD, 1988 *PAL Device Data Book*, Programmer Reference Guide, p. 3-103](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf); previously documented National PAL20RP4B JEDEC cross-check.


#### P1020P8LCC follow-up: AMD's device summary identifies PAL10H20P8 as a 24-pin part, not the 28-pin CUPL LCC target

The 1988 AMD/MMI *PAL Device Handbook* provides a useful package-level cross-check for the unresolved CUPL target `p1020p8lcc` (28 pins, 32 product terms, 1,352 fuses). Its ECL PAL product summary explicitly lists PAL10H20P8 as a 24-pin ECL10KH combinatorial device with eight outputs and a 6 ns propagation delay (data sheet 5-386). The same handbook's package-designator table defines `L` as LCC, while its 24-pin DIP-derived carrier options are separately identified as PLCC. The handbook's separate 24-pin device summary is consistent with the earlier `p1020p8` lead, but it does not identify a 28-pin PAL10H20P8 LCC orderable variant.

This closes an important package distinction: a 24-pin PAL10H20P8 identification cannot be extended to the CUPL `p1020p8lcc` target merely because the latter has the same 32-term / 1,352-fuse metadata. The reviewed source still does not provide a JEDEC QF1352 declaration or the complete fuse-coordinate map for the 24-pin target either. No order code is assigned to `p1020p8lcc`; the CSV remains unchanged.

Source: [AMD/MMI, 1988 *PAL Device Handbook*, ECL PAL device summary, package-designator table, and data-sheet index, pp. 1-17, 1-19, 1-20 and 5-386](https://www.scribd.com/document/227303181/1988-AMD-PAL-Device-Handbook); CUPL 3.2 device library, `0.LST`.


#### PAL20RS4 MJS ordering-code follow-up: distinguish the 24-pin ceramic DIP from the unverified LCC code

A targeted check of the PAL20RS4 military ordering suffix found evidence for the exact string `PAL20RS4MJS/883B` (also written without the slash as `PAL20RS4MJS883B`) in distributor catalogues and in the NSN/CAGE cross-reference for NSN 5962-21-912-3105. The 1988 AMD *PAL Device Data Book* ordering-number legend defines `M` as military operating conditions, `JS` as a 24-pin 300-mil ceramic skinny DIP, and `/883B` as MIL-STD-883 Class B processing. This is a different package from the 28-pin ceramic LCC code `ML`; therefore the existence of PAL20RS4MJS/883B does not validate the previously considered `PAL20RS4ML/883B` for CUPL `p20rs4mlcc`.

The same 1990 AMD/MMI APL valid-combinations table lists PAL20R4, PAL20R6 and PAL20R8 (with MJS/883B, MW/883B and ML/883B options), but does not list the distinct shared-product-term PAL20RS4 family. The 1988 programmer reference does identify PAL20RS4 as a supported device for the Data I/O 303A programmer; that is programmer support evidence, not a CUPL 3.2 JEDEC fuse-map identity. No manufacturer QF3330 declaration or complete fuse-coordinate map for PAL20RS4 was found in this check. Thus the exact MJS part/package identity is documented, but it does not independently establish CUPL compatibility; the CSV is not changed by this follow-up.

Sources: [AMD, 1990 *PAL Device Data Book*, PAL20R8-family ordering information and APL valid-combinations table, p. 2-115](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf); [AMD, 1988 *PAL Device Data Book*, Programmer Reference Guide, PAL20RS4 entry](https://archive.decromancer.ca/bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf); [NSN/CAGE cross-reference for NSN 5962-21-912-3105](https://www.nsnlookup.com/cage/34335); [PAL20RS4 distributor catalogue cross-check](https://www.datasheetarchive.com/?q=pal20rs4).


#### P20SP8LCC follow-up: TI's own datasheet explicitly shows the FK ceramic-carrier package

The 1988 TI *Programmable Logic Data Book* contains the primary TIBPAL20SP8 datasheet (document 03088, December 1987). In addition to the JT DIP pinout, it explicitly prints a separate 28-pin FK package pinout and labels the package variants: M suffix = JT or FK, C suffix = JT or NT. The datasheet identifies the device as a high-performance product-term-sharing PAL, gives 14 dedicated inputs, six I/O pins and eight outputs, and documents 56 shared product terms plus eight output-enable terms. The 1990 TI *Programmable Logic Data Book* ordering legend independently defines FK as Ceramic Chip Carrier and FN as Plastic Chip Carrier. This confirms that the military FK variant is a ceramic chip-carrier/LCC package candidate; it also confirms that FN must not be used as an LCC code.

The full manufacturer-style designation implied by the documented speed and suffix fields is TIBPAL20SP8-30MFK. A secondary exact-part catalogue independently lists that string, but the reviewed TI primary datasheet is still marked PRODUCT PREVIEW and does not provide a complete valid-combinations list for that exact full order code. More importantly, neither source establishes JEDEC QF2680 or the complete fuse-coordinate map required to identify the CUPL `p20sp8lcc` target (28 pins, 64 product terms, 2,680 fuses). The evidence strengthens the package/device identification but does not yet justify a CSV assignment; no code is added.

Sources: [Texas Instruments, 1988 *Programmable Logic Data Book*, TIBPAL20SP8 datasheet, document 03088, pp. 2-139–2-143](https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf); [Texas Instruments, 1990 *Programmable Logic Data Book*, ordering information, p. 1-11](https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1990_TI_Programmable_Logic_Data_Book.pdf); [secondary TIBPAL20SP8-30MFK catalogue listing](https://partstack.com/p/texas-instruments/tibpal20sp8-30mfk/1439673685).


#### F22V8Z / PLC22V8Z follow-up: Philips' documented zero-power Z device is PLC18V8Z, not PLC22V8Z

A renewed check against Philips' own 1993 *Master Product Catalog* and the later PLC18V8Z product specification sharpens the distinction behind the unresolved CUPL targets `f22v8z`, `f22v8zd`, and `f22v8zs` (24 pins, 72 product terms, 3,281 / 3,281 / 3,287 fuses). The 1993 catalogue's Programmable Logic product spotlights identify the Philips zero-standby-power Z-family device as **PLC18V8Z**, not PLC22V8Z. Its stated architecture is a 20-pin device with 10 inputs, 74 AND/product-term gates and eight output macrocells; the 1997 Philips product specification repeats the 20-pin / 74-term architecture and describes the output macrocell, power-up reset and register-preload features. That 1997 specification explicitly says the PLC18V8Z architecture is supported by Philips SNAP, ABEL and CUPL design software. This is direct manufacturer evidence of a CUPL-supported Philips Z-family part, but its 20-pin / 74-term architecture does not match the CUPL 24-pin / 72-term F22V8Z targets.

The 1993 Philips catalogue's alphanumeric product listing and programmable-logic product section were checked for the exact string `PLC22V8Z`; no entry was found. This is a bounded negative result for that catalogue edition, not proof that no PLC22V8Z part or other vendor's 22V8Z ever existed. The PLC22V8Z name does appear in later programmer support lists (for example the PALP4 software list), but programmer recognition alone does not provide a Philips datasheet, exact ordering code, JEDEC QF3281/QF3287 declaration, or complete fuse-coordinate map. Therefore no code is assigned to `f22v8z`, `f22v8zd`, or `f22v8zs`; CSV remains unchanged.

Sources: [Philips Semiconductors, May 1993 *Master Product Catalog*, Programmable Logic product spotlights and alphanumeric listing](https://bitsavers.trailing-edge.com/components/philips/_dataBooks/1993_Philips_Master_Product_Catalog.pdf); [Philips Semiconductors, 1997-08-08 PLC18V8Z product specification](https://dtsheet.com/doc/207071/philips-plc18v8z35a); [PALP4 programmer software device list](https://studylib.net/doc/8999394/tup4001-readme01); [Philips device programmer listing](https://device-search.up.railway.app/ms?mfr=Philips+Semiconductors).


#### F502LCC follow-up: Philips confirms the 68-pin, 144-term PLHS502 family architecture

The 1991 Philips Components-Signetics *Programmable Logic Devices Data Handbook* provides stronger primary-source evidence for the unresolved fuse-map question around CUPL `f502` / `f502lcc`. Its selection guide lists PLHS502 as a Programmable Macro Logic (PML) device with a 32-input × 144-term × 24-output architecture, 16 internal state registers, and 68-pin package availability (the PLHS501/502 family is listed in the 52-/68-pin package group). The handbook's contents identify a dedicated PLHS502 product-specification data sheet at printed page 423. This is a close architecture and package match for the CUPL `f502lcc` target (68 pins, 144 product terms, 23,464 fuses); it is materially stronger than the generic FPLA references previously checked.

A secondary exact-part catalogue lists `PLHS502A-T` as a 68-terminal J-bend chip-carrier part. This supports the concrete order-code/package association already recorded for `f502lcc`, but it is not a manufacturer ordering table. The reviewed primary handbook extract does not state JEDEC QF23464 or publish the complete fuse-coordinate map, so the exact CUPL 3.2 programming-format equivalence remains unproven. The evidence does not justify extending the 68-pin code to the separate `f502` target. CSV is unchanged.

Sources: [Philips Components-Signetics, 1991 *Programmable Logic Devices Data Handbook*, contents, alphanumeric index and PLD selection guide, especially printed pp. viii–10](https://www.bitsavers.org/components/signetics/_dataBooks/1991_Signetics_IC13_PLD.pdf); [Signetics, 1989 *PLD Data Manual*, product-family table, p. 1-5 and PLHS502 entry](https://bitsavers.computerhistory.org/components/signetics/_dataBooks/1989_Signetics_PLD.pdf); [secondary PLHS502A-T catalogue listing](https://partstack.com/p/philips-components/plhs502a-t/1438187399).


#### PC220LCC follow-up: Intel explicitly lists CUPL support and 20-pin PLCC order codes

Intel's October 1993 *85C220/85C224* datasheet (order no. 290224-005) is direct manufacturer evidence for the `pc220lcc` candidate. The opening device description says the 85C220/85C224 family is supported by third-party logic compilers including **CUPL**. The device ordering table distinguishes the 20-pin 85C220 from the 24-pin 85C224, and explicitly lists the 20-pin `N85C220-100`, `N85C220-80` and `N85C220-66` variants as PLCC. The same datasheet describes eight programmable I/O macrocells; each has eight logic product terms plus one output-buffer control term, giving 72 terms across the eight macrocells. This agrees with the CUPL `pc220lcc` target's 20-pin / 72-Pterm metadata and supports the existing N85C220 PLCC ordering-code entries. The separate D85C220 CerDIP and P85C220 PDIP variants belong to the non-LCC `pc220` row, not this PLCC target.

This is unusually strong evidence: manufacturer-documented CUPL support, package-specific order codes and term architecture all align. However, the datasheet does not explicitly declare JEDEC `QF2918` or provide the complete fuse-coordinate map for the CUPL 3.2 target. Therefore this follow-up records a strong supported-device/package match, not a fully proven programming-array identity; the existing CSV codes are retained without expansion.

Sources: [Intel, October 1993 *85C220/85C224-100, -80 and -66*, order no. 290224-005, especially pp. 2-74–2-80](https://www.cpu-galaxy.at/CPU/Ram%20Rom/Eprom/Other_Intel_chips/other_intel-Dateien/D85C220-66.pdf); [Intel 85C220/85C224 datasheet mirror, product and ordering information](https://www.cpu-galaxy.at/CPU/Ram%20Rom/Eprom/Other_Intel_chips/other_intel-Dateien/D85C224-66.pdf).


#### PC508 follow-up: the 85C508/85C509 datasheet family is a 28-pin decoder/latch, not a generic PAL

A further cross-check of Intel document identifiers clarifies the candidate's actual product family. Intel's 1989 *Microcomputer Programmable Logic Handbook* (order no. 296083-004) places the 85C508 datasheet in Chapter 3, section 3-38, under “Fast 1-Micron CHMOS EPLD.” A separate indexed copy of Intel datasheet 290175 identifies the paired 85C508/85C509 as a 28-pin, 300-mil decoder/latch family: the 85C508 has active-low outputs and the 85C509 active-high outputs; the listing describes 16 dedicated inputs, eight latched outputs and a global latch enable. This makes the 85C508 a concrete architectural candidate for the CUPL `pc508` entry, rather than a name-only lead. The latter listing is OCR-derived secondary evidence, so it is used only as corroboration of the Intel handbook entry.

Neither source establishes a JEDEC `QF256` declaration or publishes a complete fuse-coordinate map for the 85C508. The apparent pin-count and latch-function similarity is not sufficient to equate its programming representation with CUPL 3.2's 28-pin / 8-Pterm / 256-fuse `pc508` target. No order code is added; CSV remains unchanged.

Sources: [Intel, 1989 *Microcomputer Programmable Logic Handbook*, order no. 296083-004, contents pp. vii–ix and 85C508 datasheet section 3-38](https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1989_Microcomputer_Programmable_Logic_Handbook.pdf); [Datasheet Archive index for Intel datasheet 290175, 85C508/85C509](https://www.datasheetarchive.com/?q=intel+85c508).


#### F529 follow-up: a modern FPGA package-name collision is unrelated to the ABEL target

A fresh exact-string search for the unresolved ABEL 6.2 target `F529` returns a potentially misleading modern hit: Efinix uses `F529` as the name of a 529-ball FBGA package option for its Titanium FPGA families (including Ti90 and Ti120). Efinix's own datasheets and product pages make clear that `F529` is a package designation in a modern FPGA package table, not a standalone device type. It has no demonstrated relationship to the legacy ABEL `F529` target (CUPL catalogue row: 20-pin / 8 product terms / 128 fuses).

This is recorded as a search-result disambiguation only. It does not identify the historical F529 silicon, provide an orderable part number, or establish a JEDEC QF128/fuse-coordinate map. The ABEL device-kit entry remains a software-target lead, and no CSV code is assigned.

Sources: [Efinix, Titanium Ti120 datasheet, package-dependent resource table and available package options](https://www.efinixinc.com/docs/titanium120-ds-v2.3.pdf); [Efinix, Titanium Ti90 product page, F529 package option](https://www.efinixinc.com/shop/ti90.php); [ABEL 6.2 January 1996 device support list, including F529](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php); CUPL 3.2 device library, `0.LST`.


#### F30K12 follow-up: an independent Data I/O Link list confirms the software target, not a physical part

Keng-Tiong Ng's *The Art of PCB Reverse Engineering* reproduces a Data I/O `[Link]` supported-device appendix (Appendix E-1) that includes `F30K12`. This is independent corroboration of the older ABEL 6.2 device-kit entry: the name was used by more than one historical PLD software environment and is not merely a transcription error in the ABEL list. The appendix is a programmer/software supported-device list, however; it does not identify a semiconductor manufacturer, orderable device number, package, logic architecture, JEDEC `QF7424`, or fuse-coordinate map.

The CUPL 3.2 target remains `f30k12` (28 pins / 72 product terms / 7,424 fuses). The Link and ABEL references are useful search leads only and do not meet the catalogue's CUPL 3.2 JEDEC-evidence threshold. No physical part or ordering code is assigned; CSV remains unchanged.

Sources: [Keng-Tiong Ng, *The Art of PCB Reverse Engineering*, Appendix E, “Devices Supported by [Link]”, pp. E-1–E-2](https://www.scribd.com/document/838078373/The-Art-of-PCB-Reverse-Engineering-Keng-Tiong-Ng-Z-Library-1); [ABEL 6.2 January 1996 Standard PLD Device Kit list](https://www.scritub.com/limba/engleza/software/ABEL-Version-PLD-and-CPLD1222141810.php); CUPL 3.2 device library, `0.LST`.


#### P16RSP follow-up: AMD's RP and RS architectures do not identify a PAL16RSP match

A manufacturer-document cross-check helps separate two easily conflated PAL naming families. AMD's 1988 *PAL Device Handbook* explicitly defines **RP** as registered outputs with programmable polarity and **RS** as registered outputs with product-term steering. Its product overview lists PAL16RP4A/6A/8A as programmable-polarity devices, while the registered product-term-steering family it lists is PAL20RS4/8/10. The handbook does not identify a PAL16RSP4, PAL16RSP6 or PAL16RSP8 device. The combined CUPL mnemonic p16rsp* therefore cannot safely be expanded into either AMD's PAL16RP or PAL16R family based on similar letters alone.

The TI PAL16R4/R6/R8 manufacturer datasheet documents a conventional 20-pin registered PAL with a 32 × 64 programmable AND array and a 2,048-fuse array. That is distinct from the CUPL 3.2 p16rsp4/6/8 targets, whose 0.LST entries specify 2,176 / 2,180 / 2,184 fuses respectively. The TI datasheet is useful as a concrete exclusion: its device family and fuse count do not match these targets. Neither the handbook's family overview nor the TI datasheet establishes a physical device with the CUPL target's exact fuse count and coordinate map.

No order code is assigned to p16rsp4, p16rsp6 or p16rsp8; the CSV remains unchanged. This is a bounded manufacturer-document cross-check, not proof that no other manufacturer ever used a similar name.

Sources: [AMD, 1988 *PAL Device Handbook*, product overview and registered-architecture nomenclature](https://www.scribd.com/document/227303181/1988-AMD-PAL-Device-Handbook); [Texas Instruments, *Standard High-Speed PAL Circuits*, datasheet SRPS016/D2705, especially the PAL16R4/R6/R8 fuse-array and functional diagrams](https://www.ti.com/lit/ds/symlink/pal16r6am.pdf); CUPL 3.2 device library, `0.LST`.


#### P16SP8 follow-up: AMD's indexed AmPAL16RS8 is a different named architecture lead

The 1988 AMD *PAL Device Handbook* alphanumeric product index includes **AmPAL16RS8** (datasheet section 5-197), while its architecture summary defines **RS** as registered outputs with product-term steering. The same handbook's registered-device overview lists the AmPAL16RS family, but does not identify a device named PAL16SP8 or AmPAL16SP8. This is a useful naming disambiguation for the unresolved CUPL 3.2 `p16sp8` target: the indexed AmPAL16RS8 must not be silently treated as a match merely because its letters can be rearranged or confused with `SP8`.

The CUPL target is 20-pin / 64 Pterms / 2,168 fuses. The handbook index entry and family-level architecture description do not provide a matching JEDEC `QF2168` declaration or complete fuse-coordinate map for `p16sp8`; no physical order code is assigned. This is a bounded cross-check of one major manufacturer's handbook, not proof that no other vendor used a PAL16SP8 name.

Source: [AMD, 1988 *PAL Device Handbook*, alphanumeric product index and registered-architecture overview](https://www.scribd.com/document/227303181/1988-AMD-PAL-Device-Handbook); [AMD programmable-logic handbook archive index](https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/programmable_logic/); CUPL 3.2 device library, `0.LST`.


#### F501 / F502 follow-up: Signetics PML revisions separate an early draft from the later 68-pin PLHS502

A manufacturer-source comparison adds an important chronology check to the FPLA/PML search. Signetics' 1987 *PLD Data Manual* labels the PLHS501 entry a **Preliminary Specification** and the PLHS502 entry an **Objective Specification**. In that early proposal, PLHS501 is shown as a 32 × 72 × 24 device in a 52-pin package, while PLHS502 is 32 × 64 × 24, also 52-pin. These early figures must not be mixed with the later production-era family description.

The 1989 and 1990 Signetics handbooks describe the later configurations: PLHS501 is 32 × 116 × 24 in a 52-pin package, and PLHS502 is 32 × 144 × 24 in a 68-pin package. The 1990 selection guide gives 116 and 144 logic terms respectively, and identifies the PLHS502's 16 internal state registers and 16 combinatorial-or-registered outputs plus eight I/O-or-registered-I/O outputs. This explains why the later 68-pin PLHS502 is a meaningful architecture/package lead for CUPL f502lcc (68 pins / 144 Pterms), whereas the 1987 objective-specification draft is not.

The same later source does **not** close the programming-format gate: it supplies no verified JEDEC QF23464 plus complete CUPL-compatible fuse-coordinate map. The secondary PLHS502A-T listing remains an ordering lead, not a manufacturer-valid ordering table. It also cannot be transferred to f502 (64 pins). For CUPL f501 (52 pins / 112 Pterms / 15,780 fuses), the later PLHS501 is close in package and function but specifies 116 logic terms, not 112; no exact fuse-map equivalence is established. No CSV assignment is made.

Sources: [Signetics, 1987 *PLD Data Manual*, contents and PLHS501/PLHS502 early specifications, pp. 3-9 and 3-19](https://www.bitsavers.org/components/signetics/_dataBooks/1987_Signetics_pldData.pdf); [Signetics, 1989 *PLD Data Manual*, PML selection table, p. 1-5](https://bitsavers.computerhistory.org/components/signetics/_dataBooks/1989_Signetics_PLD.pdf); [Signetics, January 1990 *Programmable Logic Devices Data Handbook*, PML selection guide, p. 5](https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf); CUPL 3.2 device library, 0.LST.


#### PAL32R16 / MegaPAL follow-up: the 44-pin LCC option is a package lead, not a fuse-map match

The 1985 MMI *LSI Data Book* (6th edition) identifies the **PAL32R16** as a registered AND-OR MegaPAL with 32 inputs and 16 outputs, and lists its package family as **40(44) pins, N, J, (L), (NL)**. In the same handbook's package legend, **L** denotes a leadless ceramic chip carrier; the parenthesized package choices are marked as military-product-standard options. This is direct manufacturer-era evidence that a 44-pin LCC package option existed at the family level. It makes the package designation of CUPL 3.2 p32r16lcc (44 pins) a plausible lead, but it does not establish a specific orderable 44-pin LCC ordering code or a device-specific programming format.

The 1988 AMD/MMI *PAL Device Data Book* independently lists PAL32R16 as a **40-pin TTL MegaPAL** and describes product-term steering: the 16 outputs can be configured combinatorial or registered in banks of eight, with up to 16 product terms per output. Its programmer-reference table lists PAL32R16 in the MegaPAL family with Data I/O adapter **303A/008-V02** and generic code **22-47**. These entries corroborate the physical device, architecture and third-party programmer support; they do not imply that CUPL 3.2 uses the same programming algorithm or fuse numbering.

The MMI logic diagram describes an **8K-fuse** AND array, while CUPL 0.LST gives p32r16 as 40 pins / 128 Pterms / **8,466 fuses**, and p32r16lcc as 44 pins / 128 Pterms / **8,466 fuses**. The rounded 8K description is not an exact JEDEC QF8466 declaration, and neither handbook excerpt supplies a complete fuse-coordinate map that can be compared with CUPL's output. Therefore the family-level LCC package evidence is retained as a research lead only: no new order code is assigned to p32r16lcc, and neither target is newly certified as fuse-map-equivalent by this follow-up.

Sources: [MMI, 1985 *LSI Data Book*, 6th edition, PAL part-number/package table and PAL32R16 MegaPAL description](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf); [AMD/MMI, 1988 *PAL Device Data Book*, product overview and Programmer Reference Guide](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf); CUPL 3.2 device library, apps_extracted/CUPL/0.LST.

#### PAL64R32 package split: PAL64R32CP belongs to the 88-pin PGA target, not the 84-pin LCC target

The 1985 MMI *LSI Data Book* (6th edition) lists the PAL64R32 package family as **84(88) pins, L,(P)**. Its PAL/HAL logic diagram labels the device **84 PIN LCC (88 PGA)** and shows a **32K-fuse** AND array. This distinguishes two physical package variants: the 84-pin leadless chip carrier and the 88-pin pin-grid array.

The 1987 *PALASM 2 Software* manual independently says that the PAL64R32 pinout is specified for an **84-pin package**. It lists PAL64R32 among the MegaPAL devices supported by PALASM 2, gives the Data I/O programmer family pin code **2284**, and describes the Varix OMNI programming flow for PAL64R32, including the 256-product-term buffer operation. These are useful device and programming-support corroborations, but they are not a CUPL 3.2 fuse-map compatibility declaration.

CUPL 3.2 `0.LST` distinguishes the targets explicitly: `p64r32` is **84 pins / 256 Pterms / 33,316 fuses**, while `p64r32pga` is **88 pins / 256 Pterms / 33,316 fuses**. The secondary exact-part listing identifies **PAL64R32CP** as an 88-pin ceramic PGA. Accordingly, the CSV assignment has been corrected: `PAL64R32CP` remains only on `p64r32pga` and has been removed from the 84-pin `p64r32` row. No 84-pin LCC order code is inferred from the family-level `L` package option.

The manufacturer's rounded **32K-fuse** description is not an exact JEDEC `QF33316` statement, and the sources checked do not provide a complete manufacturer fuse-coordinate map for comparison with CUPL's output. Therefore the package correction does not certify either target's programming-format equivalence.

Sources: [MMI, 1985 *LSI Data Book*, 6th edition, PAL64R32 package table and 84-pin LCC / 88-pin PGA logic diagram](https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf); [MMI, 1987 *PALASM 2 Software* manual, PALASM device list, PAL64R32 pinout note and programmer notes](https://www.scribd.com/document/521300944/PALASM-2-Software-Jul87); [Data I/O, July 1988 Programmer Price List, separate PAL64R32 84-pin LCC and 88-pin PGA programming/test pak entries](https://manuals.plus/m/1deb13801c33a7b3a0b1a131880512ac3ac48421b9929218ab8c7d18f756b597); [secondary exact-part package listing for PAL64R32CP](https://www.datasheetarchive.com/?q=pal64r32); CUPL 3.2 device library, `apps_extracted/CUPL/0.LST`.


#### P1016ET6 follow-up: TI's 1990 manufacturer index confirms the exact ECL-to-TTL order code

Texas Instruments' 1990 *Programmable Logic Data Book* independently lists the exact ordering designation **TIEPAL10016ET6C** in its alphanumeric index, with a datasheet reference at page 2-469. A separate datasheet-archive OCR transcription identifies the same designation as the **ECL-to-TTL IMPACT-X PAL translator circuit** (TI document D3352, October 1989). This is useful corroboration that the existing CSV code is a real TI product designation, rather than a code inferred from a related PAL family. The 1990 index also contains an apparent second OCR occurrence at page 2-481; because that entry may be a transcription confusion with the oppositely directed TIEPAL10016TE6C, it is not treated as a second variant or additional order code.

CUPL 3.2 lists `p1016et6` as **24 pins / 48 product terms / 1,542 fuses**; `0.LST` contains the mnemonic twice with identical metadata, and the CSV correctly keeps one row. The sources checked here establish the manufacturer identity and exact order-code spelling, but do not expose a manufacturer JEDEC `QF1542` declaration or the complete fuse-coordinate map needed to certify that TI's translator device is programmed in the same format as CUPL's target. Therefore the existing code is corroborated, but no programming-format equivalence claim or CSV change is made.

Sources: [Texas Instruments, 1990 *Programmable Logic Data Book*, alphanumeric index, page 1-4, entry TIEPAL10016ET6C → page 2-469](https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1990_TI_Programmable_Logic_Data_Book.pdf); [Datasheet Archive OCR search result for TI document D3352, October 1989, identifying TIEPAL10016ET6C as an ECL-to-TTL IMPACT-X PAL translator](https://www.datasheetarchive.com/?q=ecl+pal); CUPL 3.2 device library, `apps_extracted/CUPL/0.LST`.


#### PAL22IP6 / IPAC follow-up: AMD confirms the 24-pin asynchronous device, but not CUPL's fuse map

AMD's 1990 *PAL Device Data Book* identifies **PAL22IP6-25** as its Interface Protocol Asynchronous Cell (IPAC). The manufacturer's product overview describes a **24-pin TTL** device with **16 inputs**, **six output macrocells**, **nine product terms per output**, edge-activated flip-flops, 48–64 mA output drive, and a 25 ns speed grade. The overview's package menu lists **24P, 24D and 28J** options; the package legend identifies AMD **P** as plastic DIP and **D** as ceramic DIP. The 28-pin J option is a separate package variant and must not be conflated with CUPL's 24-pin target.

A contemporary August 1988 *Computer Design* article independently describes the unusual IPAC architecture: three edge-activated S-R flip-flops and three edge-activated two-input T flip-flops, with product-term steering inside each macrocell. This is not an ordinary clocked registered PAL, so similarly sized PAL22 devices are not substitutes merely because their pin count or term count looks familiar.

CUPL 3.2 `0.LST` identifies `p22ip6` as **24 pins / 72 Pterms / 3,294 fuses**. The manufacturer overview's nine terms per output across six macrocells describes the IPAC logic resources, but the available sources do not reconcile that figure with CUPL's 72-Pterm target, and they do not provide a manufacturer JEDEC `QF3294` declaration or complete fuse-coordinate map. Therefore this is a confirmed device-identity and architecture lead, **not** proof of CUPL programming-format equivalence. The manufacturer's package menu and general package legend also do not replace a device-specific valid-combinations table; the secondary listing checked independently identifies `PAL22IP6-25DC` as a 24-pin ceramic DIP, but does not independently validate every suffix already present in the CSV. No CSV change is made in this follow-up.

Sources: [AMD, 1990 *PAL Device Data Book*, product overview and IPAC menu, pp. 1-17 and 2-6 onward](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf); [*Computer Design*, 1 August 1988, “AMD uses a clockless macrocell to add stability to PLDs”](https://bitsavers.org/magazines/Computer_Design/Computer_Design_V27_N14_19880801.pdf); [secondary PAL22IP6-25DC part listing](https://www.oemsemi.com/products/7027.html); CUPL 3.2 device library, `apps_extracted/CUPL/0.LST`.

#### AmPAL23S8 follow-up: AMD's sequencer datasheet confirms the 135-term architecture and valid DIP order codes

AMD's January 1988 *PAL Device Data Book* contains a device-specific datasheet for **AmPAL23S8**, identifying it as a 20-pin IMOX PAL-based sequencer. The datasheet specifies up to **23 array inputs**, eight outputs, four output logic macrocells that can each be configured as combinatorial or registered, four additional registered outputs, and six observable buried-state registers. It explicitly describes a programmable AND array containing **135 product terms**, of which 124 are logical terms and 11 are control terms. That is a direct match to CUPL 3.2's `p23s8` metadata of **20 pins / 135 Pterms**; unlike a loose family resemblance, both the package pin count and total product-term count agree, and the manufacturer describes the same distinctive sequencer architecture.

The AMD datasheet's standard-product valid-combinations table explicitly lists **AmPAL23S8-20 PC** and **AmPAL23S8-25 PC** (along with additional ceramic-DIP and temperature/processing variants). Its package legend defines **P** as a 20-pin plastic DIP. This independently validates the two plastic-DIP ordering codes already present in the CSV; it does not justify adding unlisted suffix combinations. The datasheet also lists 20-pin ceramic DIP options, but those are not added because this follow-up is validating the existing exact codes rather than expanding the order-code set without a corresponding fuse-map basis.

The manufacturer datasheet describes the 135-term logic array and programming technology, but the material checked does not state an exact JEDEC **QF6234** value or provide a complete fuse-coordinate map that can be compared with CUPL's 6,234-fuse target. Therefore this is strong device/architecture and valid-order-code corroboration, **not** a complete proof of fuse-map equivalence. The CSV remains unchanged.

Sources: [AMD, January 1988 *PAL Device Data Book*, AmPAL23S8 datasheet, pp. 5-169–5-181](https://manuals.plus/m/4aac0fca854549d518272dbd99f87a89dc713fed947bc0ee563448a9c5fda7e6); [AMD, 1990 *PAL Device Data Book*, product overview](https://www.bitsavers.org/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf); CUPL 3.2 device library, `apps_extracted/CUPL/0.LST`.


#### F9800 follow-up: Toshiba's TC9800/TC9801 datasheet family confirms the 20-pin EEPROM-FPLA identity

A Toshiba TC9800-series product-outline document identifies the **TC9800 series** as CMOS PLDs built from EEPROM cells and explicitly classifies the architecture as **FPLA**, with both the AND and OR arrays programmable. The device-specific document headed **TC9800P, TC9800FW** identifies TC9800 as a CMOS PLD and lists its 2 V to 6 V operating range. The same Toshiba document set includes the **TC9800/01** reliability group and a package drawing that explicitly assigns **TC9800/01P** to the 20-pin DIP; the series ordering information distinguishes **P** (DIP) from **FW** (small-outline package). A separate programmer-support listing independently names Toshiba **TC9800P** and **TC9801P** as 20-pin DIP PLDs.

This is consistent with the CUPL 3.2 `f9800` target's **20-pin** package and supports the existing CSV candidate codes `TC9800P` and `TC9801P`. It also resolves the broad F-family ambiguity for this candidate: Toshiba describes the underlying devices as EEPROM-based FPLAs, not bipolar fusible-link PALs. However, the accessible manufacturer material reviewed here does not provide an exact 45-product-term / JEDEC `QF1830` declaration or a complete fuse-coordinate map, and it does not demonstrate that both TC9800 and TC9801 share the exact programming representation expected by CUPL. The current codes are retained as a device-identity lead; no CSV change or fuse-map-equivalence claim is made.

Sources: [Toshiba, TC9800 Series product outline and TC9800P/TC9800FW datasheet extracts](https://www.datasheetarchive.com/?q=tc9800); [Toshiba TC9800/01 package and series ordering information, same document set](https://www.datasheetarchive.com/?q=tc9800); [BPM Microsystems, Toshiba TC9800P and TC9801P device support listing](https://device-search.up.railway.app/ms?mfr=Toshiba); CUPL 3.2 device library, `apps_extracted/CUPL/0.LST`.

#### P14R21 follow-up: AMD/MMI identifies the PROSE sequencer, but its hybrid array is not a CUPL fuse-map match

The existing CSV code **PMS14R21ACNSSTD** is corroborated by a manufacturer-document index: the *Datasheet Archive* entry identifies a 16-page Advanced Micro Devices document under that exact part designation and describes it as a 24-pin plastic skinny-DIP device. AMD/MMI's 1988 *PAL Device Data Book* separately lists **PMS14R21/A** as the PROSE device in its programmer-reference table, with a Data I/O 303A-011 A/B-V02 adapter and generic device code **22-58**. This confirms that PMS14R21 is a real, distinct programmable sequencer family and that the exact CSV designation has a corresponding AMD datasheet record; the programmer entry is not evidence of CUPL 3.2 support.

The 1988 AMD/MMI handbook describes the PROSE architecture as a **14-input, 8-output** state machine combining a **128 × 21 PROM array** with a preceding **14H2 PAL array**. The PAL section has 14 complementary inputs and two active-high outputs, each formed from eight product terms; the PROM stores 128 21-bit state words, including eight output bits and thirteen feedback/control bits. The July 1987 MMI PALASM 2 manual likewise describes this hybrid architecture, explicitly lists PMS14R21 among PALASM 2-supported devices, and gives a concrete state-machine design example. These details distinguish PROSE from an ordinary registered PAL and from the separate PLS sequencer family.

CUPL 3.2 `0.LST` identifies `p14r21` as **24 pins / 86 Pterms / 3,137 fuses**. The available manufacturer sources confirm the 24-pin product identity and its PROM-plus-PAL architecture, but do not reconcile the 86 CUPL Pterms with the manufacturer's 14H2-plus-128×21 structure, and do not provide an exact JEDEC **QF3137** declaration or a complete fuse-coordinate map. Therefore the exact order-code identity is corroborated, but **CUPL 3.2 programming-format equivalence is not established**. The CSV remains unchanged.

Sources: [AMD/MMI, 1988 *PAL Device Data Book*, PROSE/PMS14R21 programmer-reference entry](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf); [AMD/MMI, 1988 *PAL Device Handbook*, “PROSE Sequencer (PMS14R21),” pp. 2-120 onward](https://xdevs.com/doc/HP_Agilent_Keysight/3458A/pdf/1988_AMD_PAL_Device_Handbook.pdf); [MMI, July 1987 *PALASM 2 Software* manual, PROSE description and supported-device table](https://www.bitsavers.org/components/mmi/palasm_pleasm/PALASM_2_Software_Jul87.pdf); [AMD datasheet record for PMS14R21ACNSSTD](https://www.datasheetarchive.com/?q=pms14r21%2Fa); CUPL 3.2 device library, `apps_extracted/CUPL/0.LST`.

#### F151 follow-up: Signetics' PLS151 datasheet matches the 15-term structure and confirms the DIP order code

Signetics' May 1988 **PLS151** product specification identifies the part as a 20-pin Series 20 field-programmable gate array. Its architecture is a single-level structure of **15 AND gates**, explicitly divided into **12 logic terms and 3 control terms**. The manufacturer further describes six dedicated inputs, twelve bidirectional I/O lines, programmable I/O direction, output polarity and output-enable control. This is a much closer architectural correspondence to CUPL 3.2 `f151` than a generic family-name resemblance: the CUPL `0.LST` entry is **20 pins / 15 Pterms / 564 fuses**, and the manufacturer's total of 15 AND terms agrees with the CUPL Pterm count.

The same device-specific datasheet explicitly lists **PLS151N** as the 20-pin, 300-mil plastic DIP order code, and **PLS151A** as the 20-pin plastic leaded chip-carrier option. The CSV's existing `PLS151N` entry is therefore directly corroborated as a real manufacturer order code and package variant. The PLS151A package option is noted here but is not added as an additional order code: the current CSV entry is being verified, not expanded to a separate package suffix without a corresponding CUPL pinout/programming-format check.

The manufacturer datasheet documents Ni-Cr fusible links and a program-table format, and says that JEDEC-standard PLD design software packages can generate PLS151 designs. However, the available datasheet text does not state an exact JEDEC **QF564** declaration or provide a complete fuse-coordinate map that can be compared with CUPL's 564-fuse target. Thus the 20-pin device identity, 15-term architecture and `PLS151N` order code are strongly corroborated, but **CUPL 3.2 fuse-map equivalence remains unproven**. No CSV change is made.

Sources: [Signetics, May 11, 1988 *PLS151 Field-Programmable Gate Array (18 × 15 × 12)* product specification, pp. 4-3–4-7](https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf); [Signetics, 1987 *PLD Data Manual*, PLS151 product specification](https://archive.decromancer.ca/bitsavers.org/components/signetics/_dataBooks/1987_Signetics_pldData.pdf); CUPL 3.2 device library, `apps_extracted/CUPL/0.LST`.