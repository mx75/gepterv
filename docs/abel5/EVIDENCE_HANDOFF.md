# ABEL5 bizonyítékjegyzék és handoff

Állapotdátum: **2026-12-04**  
Repo: `mx75/gepterv`, branch: `main`  
Vizsgálati könyvtár: `apps_extracted/ABEL/`

## 1. ABEL5 telepítési bizonyíték

### Saját target adatbázis

- `LIB5/ABEL5EDU.DEV` – tíz indexelt rekord:
  `P16L8.DEV`, `P16H8.DEV`, `P16P8.DEV`, `P16R4.DEV`, `P16R6.DEV`, `P16R8.DEV`, `P20X8.DEV`, `P18CV8.DEV`, `E0320.DEV`, `MACH215A.DEV`.
- `ABELCHIP.MNU` – ugyanaz a tíz target, pin-számokkal.
- A két forrás egyezése a legerősebb ABEL5 EDU targetlista-bizonyíték.
- A `.DEV` rekordok bináris/opaque formátumúak; belső struktúrájuk nincs teljesen dekódolva.

A `.DEV` rekordok indexadatai:

| Rekord | Offset | Hossz |
|---|---:|---:|
| P16L8.DEV | 10 | 359 |
| P16H8.DEV | 371 | 359 |
| P16P8.DEV | 732 | 414 |
| P16R4.DEV | 1149 | 527 |
| P16R6.DEV | 1681 | 465 |
| P16R8.DEV | 2150 | 430 |
| P20X8.DEV | 2585 | 573 |
| P18CV8.DEV | 3164 | 776 |
| E0320.DEV | 3945 | 729 |
| MACH215A.DEV | 4684 | 15139 |

A fájl végén lévő `51 573 ""` indexbejegyzés nem tekintendő targetnek.

### ABEL5 environment setup

`tmp/PATH/ABEL.BAT`:

```bat
@echo off
SET PATH=%PATH%;d:\apps\abel
Break On
SET ABEL5DEV=D:\APPS\ABEL\LIB5
```

### Fordítási/kimeneti lánc

`ABEL5BAT.BAT`:

```bat
ahdl2pla %1 -list -batch %2 %3 %4
if errorlevel == 1 goto end
command /c %1.bat %2 %3 %4
del %1.bat
```

`ABELBAT2.BAT`:

```bat
plaopt %1.tt1 %3 %4 %5 %6 %7 %8 %9
if errorlevel == 1 goto end
fuseasm %1.tt2 %3 %4 %5 %6 %7 %8 %9
if errorlevel == 1 goto end
jedsim %2.jed %3 %4 %5 %6 %7 %8 %9
```

Lánc: **AHDL2PLA → PLAOPT → FUSEASM → JEDSIM**. A JEDSIM a lánc utolsó eleme, de futtatott teszt nélkül nem állítható, hogy az adott telepítésben minden targetre sikeres JEDEC output készül.

### Fitter és MACH

- `LIB5/MACH.215` közvetlen MACH215 architecture leírás.
- `FITMACHA.EXE` stringjei: `MACH 215 Fitter`, `FITMACHA`, `-device mach215a`, device-file kezelés.
- A MACH.215 + MACH215A.DEV + ABELCHIP.MNU együtt konkrét MACH215A támogatást mutat.
- A MACH211/210/215 kompatibilitási állítások fizikai/pin szintű rokonságot jelenthetnek, nem automatikus ABEL5 fitter-támogatást.

## 2. FUSEASM és JEDSIM stringlisták – óvatosság

A FUSEASM.EXE-ben három elkülöníthető device-name blokk látható:

1. Széles legacy/device setup lista (pl. E0310, E0320, E224, E1800, P22IP6, P22VP10, P750, P2500, P5000, P16SV8, P20SV8, MACH215, MACH210, P16RA8, P20RA10, P20XV).
2. A tízes ABEL5 EDU targetlista pontos megfelelője (P16L8, P16H8, P16P8, P16R8, P16R6, P16R4, P20X8, P18CV8, E0320, MACH215A), `.dev`, `abel5edu`, `ABEL5DEV` környezettel.
3. Széles PAL-szerű lista (pl. P16V8, P20V8, P24V10, P20XV10, P16VP8, P3081, P16LV8), `.dev` és `Device %s not supported by this ABEL version/module` stringekkel.

Csak a második blokk egyezik az ABEL5 EDU saját targetlistájával. A széles listák nem bizonyítanak telepített `.DEV` rekordot vagy sikeres JEDEC generálást.

A JEDSIM saját, széles eszközlistája a szimulátor ismertségét mutatja, nem a JEDEC gyártási támogatást.

## 3. Példafájlok

Az `EXAMPLES/` 45 ABL fájlja áttekintve:

- `CNT111A.ABL`: `P22V10`
- `CNT111B.ABL`: `P20V8`
- `CNT111C.ABL`: `P20R8`
- `MACH215/`: 10 példa MACH215A-val
- `VFG/`: 6 példa P18CV8-cal
- 42 általános példa nem tartalmaz explicit DEVICE sort.

A példák nem írják felül a saját EDU targetlistát, és önmagukban nem bizonyítják a JEDEC kimenetet.

## 4. SmartPart / külső adatbázis

- `ABEL5MNU.MNU` SmartPart/device-list és external database directory beállításokat kezel.
- Bináris stringek: `ABEL5DEV`, `ABEL4DEV`, `ABEL5DB`, `.dev`, `diolic.dat`.
- A repo install fáiban nincs `ABEL5DB`, `diolic.dat`, extra `.DEV` vagy `.SEL` adatbázis.
- `DEVSEL.EXE`: SmartPart Device Selector; a program stringje szerint `WARNING: Query Database unsupported in this release.`
- Az általános SmartPart feature léte nem bizonyítja, hogy ebben a telepítésben további targetadatbázis használható.

## 5. Főbb külső dokumentumok

Az alábbi linkek a kutatás során használt vagy azonosított források. A dokumentumok verzióját és a konkrét állítást a katalógus megfelelő fejezete rögzíti.

### ABEL / Data I/O / gyártói cross-reference

- [Data I/O 1991 Wall Chart – PLD device-file mapping](https://bitsavers.org/pdf/dataIO/1991_Data_IO_Programmer_Wall_Chart.pdf)
- [Harris 1984 Bipolar Data Book](https://ftpmirror.your.org/pub/misc/bitsavers/pdf/harris/_dataBooks/1984_Harris_Bipolar.pdf)
- [AMD 1996 PAL Device Data Book](https://bitsavers.org/components/amd/programmable_logic/)
- [MMI 1988 PAL16RP8A Series / PAL16P8A datasheet](https://resources.ampheo.com/static/datasheets/advanced-micro-lites/pal16p8acnl.pdf)
- [National PAL16P8A 20AP datasheet, TL/L/8504](https://www.ndr-nkc.de/download/datenbl/pal16p8.pdf)

### P20X8 / AMD PAL20X8A

- [AMD 1990 PAL Device Data Book](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf)
- A PAL20X8A a PAL20X10A Series családjában szerepel; 24NS, JS, 28NL tokozáscsoportokkal. A teljes valid rendelési kombinációs tábla nem került elő.
- DLA generic PAL20X8A SMD/PIN azonosítók nem AMD kereskedelmi OPN-ek.

### Intel E0320 / 85C220

- [Intel 85C220/85C224 datasheet (1993)](https://www.cpu-galaxy.at/CPU/Ram%20Rom%20Eprom/Other_Intel_chips/other_intel-Dateien/D85C224-66.pdf)
- [Intel hardware documentation containing ABEL E0320 declaration](https://manuals.plus/m/f23e990a3fc592e0f2a1a4753d2f73e9529f18b657f1993dca33041985889f8f)

### MACH211 / MACH215

- [Lattice MACH 1 and 2 CPLD Family Data Sheet](https://www.latticesemi.com/-/media/LatticeSemi/Documents/DataSheets/MACH/MACH12CPLDFamilyDataSheet.ashx?document_id=842)
- A gyártói kettős jelölési konvenció kereskedelmi és ipari speed/temperature osztályokat jelezhet ugyanazon fizikai eszközön. Példa: `MACH211-7JC-10JI`.
- `MACH211` nem ABEL5 EDU target; az ABEL5 saját listájában `MACH215A` szerepel.

## 6. Nyitott feladatok

1. **Runtime JEDEC próba:** ABEL5 DOS környezetben, eredeti ABEL.BAT PATH/ABEL5DEV beállításokkal, legalább egy PAL targeten és a MACH215A-n. Külön rögzíteni kell a parancsot, exit code-ot, keletkezett JED fájlt, QF/QP értékeket és a fitter üzeneteit.
2. **P16H8:** Harris HPL-77215 család és Data I/O P16H8 device-file közötti közvetlen, elsődleges mapping keresése; teljes gyártói ordering kombinációs tábla.
3. **P16P8:** MMI PAL16P8A eredeti valid-combination tábla; National 20AP, MMI PAL16P8A és Series 24 változatok külön tartása.
4. **P20X8:** Sprague 20XC8 teljes gyártói rendelési kódja; AMD PAL20X8A teljes valid combination tábla.
5. **MACH215A:** MACH215A pontos kereskedelmi ordering változatai és package/speed valid combinations.
6. A tíz EDU target bináris `.DEV` rekordjainak dekódolása, ha a rekordformátum további bizonyítékot ad.

## 7. Módszertani szabályok

- Ne emeljünk át CUPL/ABEL4 targetet az ABEL5 katalógusba.
- Ne tekintsük a példában szereplő DEVICE sort a sikeres JEDEC kimenet bizonyítékának.
- Ne tekintsük a FUSEASM/JEDSIM legacy stringlistát telepített ABEL5 EDU targetlistának.
- Ne mossuk össze a hasonló nevű fizikai családokat: PAL16R6, PALC16R6, PAL16RP6, P16R6 stb.
- A rendelési kódoknál a gyártói valid combinations táblázat az elsődleges; archív index és alkatrészlista csak jelölt.
- A statikus támogatás, a történeti ABEL mapping, a gyártói fizikai OPN és a futtatott JEDEC teszt négy külön bizonyítékréteg.


## 8. 2026-12-04 kiegészítés – Harris P16H8/P16P8

A Harris 1984 Bipolar Data Book keresztmegfeleltetési és terméklistái alapján:
- `PAL16H8` ↔ `HPL-77215/16H8`.
- `PAL16P8` ↔ `HPL-77216/16P8`.

A Harris családlistában szereplő rendelési jelölések:
- HPL-77215 / -77215A / -77215B: 16H8 család, 35 / 25 / 15 ns jelölésekkel.
- HPL-77216 / -77216A / -77216B: 16P8 család; a -77216A a 16P8A névvel is szerepel.

A Harris P8 leírás 20-pin Slimline DIP eszközt és kimeneti polaritás programozhatóságot dokumentál. Ezek Harris gyártói jelölések; nem szabad őket MMI PAL16P8A OPN-ként átírni.

**Bizonyítéki státusz:** erős gyártói családmegfeleltetés. Nem azonos az ABEL5 konkrét targetprogramozási algoritmusának vagy JEDEC fusemap-egyezésének bizonyításával. A Data I/O gyártó–Device File sor és a tényleges ABEL5 JED teszt még hiányzik.

Forrás: [Harris 1984 Bipolar Data Book](https://ftpmirror.your.org/pub/misc/bitsavers/pdf/harris/_dataBooks/1984_Harris_Bipolar.pdf).

### Következő ellenőrzés
A Harris HPL-77215/HPL-77216 programozási/fusemap leírását kell összevetni a Data I/O device file mappinggel. A P16P8, PAL16P8A és Harris HPL-77216 családneveket külön rekordként kell megtartani mindaddig, amíg azonos JEDEC/fusemap struktúra nincs bizonyítva.


## 9. Data I/O Wall Chart és Harris HPL – ellenőrzés (2026-12-04)

A Data I/O 1991 Wall Chart Bipolar PLD táblájában:
- Harris `16RC8L` → `P16P8`, HPL, DIP20, ABEL 1.0.
- Harris `16RC6` / `16RC6L` → `P16RP6`.
- Harris `16RC8` → `P16RP8`.
- Harris `16RC4L` → `P16RP4`.

Nem találtam közvetlen Harris `16H8` → `P16H8` sort, és a `16RC8L` sor sem azonosítja külön a Harris `HPL-77216` rendelési típust. A Harris saját 1984 adatkönyve szerint a HPL-77216 egy saját architektúrájú, 8 kimeneti XOR/polaritásfuse megoldást tartalmazó eszköz; a HPL-77215/16H8 család 20-pin Slimline DIP.

**Státusz:**
- P16P8: történeti Data I/O mapping megerősítve Harris 16RC8L-re, ABEL 1.0-val; konkrét HPL-77216 azonosság nyitott.
- P16H8: Harris gyártói családmegfeleltetés megvan, de közvetlen Data I/O P16H8 sor nincs igazolva.
- ABEL 1.0 Wall Chart támogatás nem bizonyít ABEL5 runtime/JED generálást.

Források: Data I/O 1991 Wall Chart, Bipolar PLDs; Harris 1984 Bipolar Data Book, HPL-77215/16H8 és HPL-77216/16P8.


## 10. Korrekció és fusemap-kutatási eredmény – HPL-77216 (2026-12-04)

**Korrekció a Data I/O forrás besorolásához:** a korábban használt Data I/O 1991 Wall Chart Harris `16LC8L` és `16RC8L` sorai a CMOS PLD szekcióban vannak, nem a bipolar PLD szekcióban. A chart mindkettőt `P16P8` Device File-hoz és ABEL 1.0-hoz rendeli, DIP20 tokozással; a family/pinout code 24/17, illetve 24/30. Ezek Harris CMOS HPL típusok, nem a bipoláris HPL-77216/16P8 közvetlen bizonyítékai. A Harris 1986 Products Guide külön dokumentálja a HPL-16LC8 és HPL-16RC8 CMOS családokat. A chart bipolar folytató oldalán nem találtam HPL-77216/77215 sort.

**A Harris HPL-77216 programozási mátrixa gyártói elsődleges forrásból:**
- 8 output group × (8 3-state terms + 1 invert row).
- 2 dedicated output (F0/F1), 6 bidirectional pins (B0–B5).
- 1–7 product term per output plus a separate high-impedance control term.
- 32 logical variable rows, plus row 32 used as EX-OR/polarity select.
- Columns 64–71 are reserved for HPL-77216-only invert/polarity fuses.
- Each of 8 outputs has an independent polarity fuse; intact = non-inverting, blown = inverting.
- Programming spec: VCCP typical 8.5 V, forced output voltage typical 16.5 V, programming pulse typical 100 µs, with verify after each fuse operation.

A fenti gyártói mátrix erős referencia az összevetéshez. Ugyanakkor az ABEL5 `P16P8.DEV` rekord bináris tartalma továbbra sincs dekódolva, és a Data I/O Wall Chart nem bizonyítja, hogy az ABEL P16P8 Device File a bipoláris HPL-77216-hoz készült. A bináris rekord hossza önmagában nem használható fuse-count következtetésre.

Források: Data I/O 1991 Wall Chart CMOS PLDs és Bipolar PLDs folytatás; Harris 1986 Products Guide; Harris 1984 Bipolar Data Book, pp. 5-19–5-22.


## 11. P20X8 MMI ordering-eredmény (2026-12-04)

Az MMI 1981/1982 Bipolar LSI Databook PAL Series 24 része közvetlenül felsorolja a PAL20X8-at, 20 array input / 8 registered XOR output architektúrával és J/N package opcióval. A gyártói ordering-ábra konkrét példája: `PAL20X8CJ 883B` (commercial, ceramic DIP, MIL-STD-883 Class B screening). Az MMI 1983 PAL Handbook a 20X8 architektúrát 10 input, 8 output, 2 programmable I/O, 8 feedback register formában részletezi, és a 24-pin family package opciókat NS/JS/F/L kódokkal sorolja fel.

Az AMD PAL20X8A külön típus marad. A 1988 AMD programmer guide PAL20X8A és PAL20X8 családot külön listázza; a PAL20X8A valid ordering kombinációs táblája nem került elő. A Sprague 20XC8 → Data I/O P20X8 mapping a 1991 Wall Chartban szerepel, de a Sprague saját rendelési suffix nem ismert.

Részletes kódstátusz és források: [CATALOG.md – P20X8](CATALOG.md#9-p20x8--mmi-pal20x8-gyártói-ordering-bizonyíték-2026-12-04).


## 12. P20X8 – AMD military/SMD és Sprague negatív keresés (2026-12-04)

Az AMD 1988 PAL Device Handbook a PAL20X8A-t a PAL20X10A Series tagjaként sorolja fel; a programmer guide külön Data I/O family kódot ad (adapter 303A-002-V08, generic adapter 303A-011A/B-V01, code 22-36). A DLA MIL-HDBK-983 és a TI 1990 cross-reference a PAL20X8A típust a 8412906 drawing numberhez köti. Ez a rajzszám/type cross-reference nem azonos a gyártói rendelési kóddal.

A PAL20X8AMJS/883B alak megjelent egy 1993-as NSN/MCRL rekordban, de csak PRGD-PAL20X8AMJS/883B formában, C advisory reference és RNVC 1 incomplete part number minősítéssel, MMI/AMD CAGE 50364 mellett. Ezt nem szabad confirmed OPN-ként kezelni. Elsődleges AMD ordering/Approved Sources táblázat még hiányzik.

A Sprague 20XC8 → Data I/O P20X8, SPL, DIP24 mapping a Data I/O 1991 Wall Chartban közvetlen. Új keresési körben nem került elő Sprague saját datasheet vagy suffix/ordering tábla; ezért a Sprague ordering-ágat elsődleges bizonyíték hiányában lezártnak jelöljük, és nem gyártunk belőle hipotetikus kódot.

Részletek: [CATALOG.md – P20X8](CATALOG.md#9-p20x8--mmi-pal20x8-gyártói-ordering-bizonyíték-2026-12-04).


## 13. MACH215A – AMD ordering és target suffix ellenőrzés (2026-12-04)

Az AMD 1995 MACH 1/2/3/4 Family Data Book MACH215 ordering táblája megerősíti a következő valid kombinációkat: commercial `MACH215-12JC`, `MACH215-15JC`, `MACH215-20JC`; industrial `MACH215-14JI`, `MACH215-18JI`, `MACH215-24JI`. A 215 device number 32 asynchronous output macrocells / 44 pins. A J package 44-pin PLCC; C commercial, I industrial.

A Data I/O ABEL5 targetnév `MACH215A`, de a fizikai modell és a gyártói ordering dokumentumok `MACH215`-öt használnak. Az új pontos névkeresés nem talált gyártói `MACH215A` ordering változatot vagy az A suffix történeti magyarázatát. Az A-t nem szabad a rendelési kódhoz hozzáfűzni. Más MACH családtagok nem szerepelnek az ABEL5 EDU saját targetlistájában.

Forrás: [AMD 1995 MACH family data book](https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/programmable_logic/1995_AMD_MACH_1_2_3_4_Family_Data_Book_and_Design_Guide.pdf#page=173); [Lattice MACH215 Data Sheet](https://www.latticesemi.com/-/media/LatticeSemi/Documents/DataSheets/MACH/MACH215DataSheet.ashx?la=en#page=4).

A következő, statikus vizsgálaton túli feladat a DOS/ABEL5 runtime-próba: PAL targeten és MACH215A-n Compile → Optimize → SmartPart Fit → PartMap/PLDmap → JEDEC. Ez a próbafutás továbbra sincs dokumentáltan elvégezve.


## 14. 8412906 PAL20X8A rajz – OCR-archív és DLA státusz (2026-12-04)

Új forrásútvonal: Datasheet Archive PAL20X8A / PAL20X8AMJS keresőoldalak. Az „Original” OCR rekordok revíziószövege a 8412906 katonai rajzra utal: katonai rajzformátumra alakítás; vendor CAGE 01295 hozzáadása; Table I módosítása; subgroup 9 törlése a végső elektromos tesztből; X case outline hozzáadása; devices 09–12 hozzáadása; 1987-07-06 dátummal a CAGE 01295 part numbers frissítése. OCR tokenek közt szerepel `PAL20X8AMJS`, `8412906LA`, `8412906KA`, `TIBPAL20X8-25MJTB`.

A Supplyframe tracking PDF-linkjei a jelenlegi hozzáférésből hibáznak, ezért a teljes rajzlapok, Table I oszlopkapcsolatai és Approved Sources oldala nem olvasható. A OCR index nem elegendő a PAL20X8AMJS/883B confirmed státuszához.

DLA MIL-HDBK-103H Appendix: `84129063A`, `8412906KA`, `8412906LA`, `8412906XA` PAL20X8A (GEN) rajz-PIN variánsok, approved source = NONE. A MIL-HDBK-103AA 4.4 pontja szerint a későbbi handbook approved-source listája felülírja az egyedi rajzok korábbi listáját. A MIL-HDBK-103AJ keresési OCR is NONE státuszt jelez a 8412906 variánsoknál. Ezek a 8412906 PIN-ek nem AMD kereskedelmi OPN-ek.

Következő keresés: a 8412906 eredeti drawing PDF/scan teljes példánya vagy az OCR-ből azonosított 1987.07.06 revízió olvasható másolata, különösen Table I és Approved Sources. Ne ismételd a MIL-HDBK-983 és TI cross-reference kereséseket; `PAL20X8AMJS/883B` maradjon nem megerősített.

Részletes források és értékelés: [CATALOG.md – 8412906 rajzarchívum](CATALOG.md#11-8412906-pal20x8a-katonai-rajz--új-archívocr-nyom-2026-12-04).


## 15. 8412906 scan-hozzáférés – alternatív útvonalak negatív eredménye (2026-12-04)

A Datasheet Archive PAL20X8A és PAL20L10AMJS oldalain két külön Original OCR rekord látható, azonos 1987-07-06 revíziószöveggel. A második OCR tokenlistában a PAL20X8AMJS, 8412906LA és 8412906KA is szerepel. Mindkét rekord PDF-hivatkozása Supplyframe tracking URL; a webes megnyitás mindkét esetben hozzáférési hibával zárult.

DLA Quicksearch/landandmaritimeapps, ASSIST, Bitsavers és Internet Archive irányú új keresések nem adtak önálló, teljes 8412906 rajz-PDF példányt. A már ismert MIL-HDBK/TI kereszthivatkozások ismételt találatait nem számítjuk új bizonyítéknak.

Állapot: a 1987-07-06 revízió OCR-nyoma bizonyított, a Table I módosításának ténye ismert, de a teljes Table I, ordering sorok és Approved Sources oldal olvasható scanje továbbra sincs meg. PAL20X8AMJS/883B nem megerősített. A Datasheet Archive/Supplyframe és általános keresőindex útvonalakat ne ismételjük; csak új, független archív példány esetén nyissuk újra.


## 16. 8412906 új, független archívumkeresés + ABEL5 runtime checklist (2026-12-04)

Új keresés történt DTIC, HathiTrust/WorldCat/Google Books katalógusnyomok, Navy/DLA domainre szűkített keresések, valamint `8412906`, `CAGE 01295`, `PAL20X8A` és `PAL20X8AMJS` kombinációkkal. Nem került elő független, teljes rajzpéldány. A találatok között ismétlődő kereszthivatkozások és irreleváns szám-egyezések nem számítanak bizonyítéknak. A Datasheet Archive/Supplyframe, MIL-HDBK-983, TI, ASSIST, Bitsavers és Internet Archive korábban vizsgált útvonalait ebben a körben nem ismételtük meg.

A `PAL20X8AMJS/883B` státusza változatlanul nem megerősített; az OCR szövegtoken nem bizonyít Table I sor/oszlop kapcsolatot és approved source státuszt.

A `CATALOG.md` új DOS 6.22 runtime ellenőrzőlistát tartalmaz a környezet rögzítéséről, tiszta tesztkönyvtárról, PAL kontrolltesztről, MACH215A SmartPart/Fitter láncról, JEDEC hitelesítésről és reprodukálhatóságról. Fontos különbség: a MACH215A teszt útvonala Compile → Optimize → SmartPart Fit → PartMap/PLDmap → JEDEC; a sima `ABEL5BAT.BAT` batch-láncból nem következik a MACH Fit automatikus meghívása. A jelen kutatási körben runtime futtatás nem történt.


## 17. NSNLookup 8412906KA keresőindex-nyom (2026-12-04)

Új, a korábbi archívumoktól különálló másodlagos indexforrásként az NSNLookup FSG 59/44 keresőtalálata `8412906KA` karakterláncot mutat a `5962-01-228-8087` digitális mikroáramkör-NSN rekordnál, 1986-03-21 dátummal. A rekordoldal megnyitása a webes lekérőn keresztül nem sikerült, ezért a táblázat oszlopai és a forrásadatok nem ellenőrizhetők. Ezt nem kezeljük a rajz teljes példányaként, Table I-bizonyítékként, Approved Sources-adatként vagy gyártói rendelési kódként.

NARA/Library of Congress/WorldCat irányú célzott keresések sem adtak önálló 8412906 scan-t. A `PAL20X8AMJS/883B` továbbra is nem megerősített. A runtime-próba előző körben rögzített checklistje változatlan; futtatás nem történt.

## 2026-12-04 – 8412906KA NSN/MCRL nyom

Új, másodlagos FLIS/MCRL adatbázisrekord: NSN 5962-01-228-8087 alatt 8412906KA szerepel RNCC 5 / RNVC 9 értékekkel (replaced/discontinued; no longer used), CAGE 67268 DLA Land and Maritime. Ez nem azonos a rajz OCR-revízióban említett CAGE 01295-ös gyártói adattal, és nem bizonyít Table I-t vagy Approved Sources oldalt. A PAL20X8AMJS/883B OPN nem megerősített marad.

## 2026-12-04 – PAL20X8A ordering és DOS runtime előkészítés

Újraellenőrizve: AMD 1988 PAL Device Handbook PAL20X8A típus-/architektúra-bizonyítékot ad, de nem rendelési táblát. A PAL20R8 Family (AMD Publication 16490D, 1996) Valid Combinations táblája nem tartalmaz PAL20X8A-t, ezért suffixei nem alkalmazhatók. PAL20X8AMJS/883B nem megerősített.

DOS 6.22 runtime ellenőrzőlista pontosítva:
1. Indításkor rögzíteni: DOS verzió, szabad conventional memory, SET, PATH, aktuális meghajtó/könyvtár; az ABEL.BAT után ellenőrizni a PATH és ABEL5DEV=D:\APPS\ABEL\LIB5 értéket.
2. Tesztkönyvtárban rögzíteni a forrásfájlok hash-ét; előtte törölni az azonos nevű korábbi .TT1, .TT2, .TT3, .SEL, .FIT, .DOC, .JED fájlokat.
3. P16L8 kontroll: compile/optimize/FUSEASM/JEDSIM útvonal; minden program üzenetét és ERRORLEVEL értékét külön rögzíteni, a .JED létét és méretét ellenőrizni.
4. MACH215A: menüből Compile → Optimize → SmartPart Fit → PartMap/PLDmap → Simulate JEDEC; ellenőrizni, hogy a MACH Fitter ténylegesen betöltődött és .FIT, .TT3, .DOC, .JED kimenetek keletkeztek.
5. Mindkét JED-nél megőrizni a teljes fejlécet, QF/QP/QV mezőket, checksumot és fájlhash-t; az értékeket nem szabad előre feltételezni.
6. Negatív teszt esetén megőrizni a képernyőkimenetet, hibaüzenetet, hiányzó fájllistát és a futtatási parancssort.

Ez előkészítés, nem futtatási eredmény.

## 2026-12-04 – Runtime próba végrehajtási kontrollok és új PAL20X8A forrás

Új, külön 1988 AMD PAL Device Data Book-példány ellenőrizve. A PAL20X8A a PAL20X10A Series alatt szerepel (5-113); Data I/O programozói adapter 303A-002-V08, generic adapter 303A-011A/B-V01, kód 22-36. Ez a programozói kompatibilitás bizonyítéka, nem rendelési kód és nem valid-combinations lista. PAL20X8AMJS/883B továbbra sem megerősített.

DOS 6.22 teszt végrehajtási kontrollok:
- A VM indítás után külön rögzíteni a DOS verziót, szabad conventional memory-t, PATH/SET kimenetet és az ABEL.BAT utáni ABEL5DEV változót.
- Minden teszt külön, tiszta munkakönyvtárban fusson; a forrásfájlok változatlan példányát és hash-ét meg kell őrizni.
- P16L8 kontrollnál a batch-lánc egyes komponenseit (AHDL2PLA, PLAOPT, FUSEASM, JEDSIM) külön-külön is naplózni kell; a köztes TT1/TT2 és a JED csak a megfelelő lépés után fogadható el.
- MACH215A-nál ne a sima PAL batch-utat tekintsük bizonyítéknak: a SmartPart Fit és PartMap/PLDmap menüpontokat külön futtatási eseményként dokumentáljuk. A FITMACHA/MACH Fitter betöltését a képernyőüzenetből vagy létrejövő fitter-specifikus kimenetből kell igazolni.
- A végén ellenőrizni a JED fejlécet, QF/QP/QV értékeket, checksumot, fájlméretet és hash-t; hiba esetén a teljes képernyőszöveget és a megmaradt fájllistát meg kell őrizni.

Ez kizárólag tesztterv; DOS-futtatás és sikeres JEDEC-kimenet ebben a körben nem történt.

## 2026-12-04 – Data I/O programmer-reference kontroll

A külön ftpmirror.your.org archív példányban a PAL20X8A explicit Data I/O programmer-reference sora olvasható: P/T adapter 303A-002-V08, generic adapter 303A-011A/B-V01, code 22-36. A tesztjegyzőkönyvben ezt a PAL20X8A programozói kompatibilitás statikus előfeltételeként lehet feltüntetni, de nem szabad összekeverni a gyártói rendelési kombinációval vagy a tényleges ABEL5 runtime/JED bizonyítékkal.

A következő DOS 6.22 futtatásnál a PAL teszt esetén a Data I/O eszközbeállításoknál rögzíteni kell a kiválasztott device family/programmer code mezőket, ha az adott programmer menü megjeleníti ezeket. MACH215A tesztnél külön kell naplózni a SmartPart Fit eredményét és a PartMap/PLDmap külön lépését; a PAL20X8A adapterkód nem használható MACH215A-hoz.

A 8412906 keresési körben nem került elő új, teljes elsődleges rajzscan. A PAL20X8A valid ordering kombinációja továbbra sincs meg. PAL20X8AMJS/883B nem megerősített. DOS 6.22 runtime futtatás ebben a körben nem történt.

## 2026-12-04 – új TI katonai obsolescence forrás és runtime felkészítés

A TI Military Obsolete Devices Newsbrief 36. oldalán 8412906 = LA/KA/XA PIN variánsok, „20X8-25”, AMD/MMI possible alternate, 900601. Ezt külön kell kezelni a teljes rajz bizonyítékától: nem Table I, nem Approved Sources, és nem teljes gyártói OPN.

DOS 6.22 runtime-előkészítés – végrehajtáskor rögzítendő:
- Boot után VER, MEM /C, SET, PATH, aktuális meghajtó/könyvtár és DIR D:\\APPS\\ABEL\\LIB5 kimenet.
- ABEL.BAT futtatása után külön SET ABEL5DEV és PATH ellenőrzés.
- P16L8 és MACH215A teszthez külön munkakönyvtár; az input források másolata és hash-e maradjon érintetlen.
- Teszt előtt a korábbi TT1/TT2/TT3/SEL/FIT/DOC/JED artefaktumokat külön listázni, majd tiszta tesztkönyvtárból futtatni, hogy régi JED ne tűnhessen friss eredménynek.
- P16L8: AHDL2PLA, PLAOPT, FUSEASM, JEDSIM lépésenkénti naplózása; minden lépés után a létrejött fájlok neve/mérete/időbélyege.
- MACH215A: menüből SmartPart Fit, majd PartMap/PLDmap és Simulate JEDEC; külön rögzíteni a fitter betöltését és az egyes kimeneteket. A sima PAL batch futás nem helyettesíti ezt.
- JED esetén teljes fejléc, QF/QP/QV, checksum, méret és hash archiválása. Sikertelen esetben képernyőkimenet és hibalista megőrzése.

Tényleges DOS 6.22 futtatás ebben a körben nem történt. PAL20X8AMJS/883B továbbra sem megerősített.


## 2026-12-04 – MACH215 két AMD kiadás szerinti valid OPN megerősítés

Az AMD 1994-es MACH 1/2 adatkönyv és az 1995-ös MACH 1/2/3/4 adatkönyv külön kiadásként is ellenőrizve. Mindkettő külön ordering táblában sorolja fel a MACH215 commercial és industrial valid kombinációit; a hat kód változatlan: `MACH215-12JC`, `MACH215-15JC`, `MACH215-20JC`, `MACH215-14JI`, `MACH215-18JI`, `MACH215-24JI`.

A 1994-es kiadás a commercial hőmérsékleti tartományt 0…+75 °C-ra, az 1995-ös 0…+70 °C-ra adja meg; industrial mindkettőben −40…+85 °C. A J package mindkét dokumentumban 44-pin PLCC. A 215 device number 32 asynchronous output macrocells / 44 pins.

Katalógusszabály: a kereskedői adatbázisokban látható kombinált címkéket (pl. `MACH215-12JC-14JI`) nem szabad új valid OPN-ként felvenni; a gyártói ordering táblák külön commercial és industrial kódokat adnak. A `MACH215A` kizárólag az ABEL5 targetnévben szerepel; a fizikai gyártói OPN-ekből az A suffix hiányzik. Más MACH családtag továbbra sem EDU target.

Források: [AMD 1994 MACH 1 and 2 Family Data Book](https://www.bitsavers.org/components/amd/programmable_logic/1994_AMD_MACH_1_and_2_Family_Data_Book.pdf#page=162); [AMD 1995 MACH 1/2/3/4 Family Data Book](https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/programmable_logic/1995_AMD_MACH_1_2_3_4_Family_Data_Book_and_Design_Guide.pdf#page=172).


## 2026-12-04 – PAL20X8A: AMD 1990 termékválasztó és ordering státusz

Az AMD 1990 PAL Device Data Book termékválasztója (printed p. 2-7) a PAL20X8A-t a PAL20X10A Series tagjaként sorolja fel. A közös sorozatoszlop 24NS, JS és 28NL tokozásokat jelez; a PAL20X8A sor 10 array inputot, 2 combinatorial I/O-t, 8 registered XOR outputot, 3/4 pterm/output értéket, 30 ns tPD-t, 22.2 MHz fMAX-ot és 180 mA ICC-t ad meg. A tartalomjegyzék a PAL20X8A külön adatlapját a 2-188 oldalra helyezi.

A 1990-es könyv PAL20R8 commercial és APL ordering táblái nem tartalmazzák a PAL20X8A-t; ezeket a suffixeket nem szabad átemelni. A `PAL20X10A C NS STD` sorozatpélda sem bizonyítja a PAL20X8A rendelési kombinációját. A konkrét AMD PAL20X8A valid OPN továbbra sincs igazolva; `PAL20X8AMJS/883B` nem megerősített.

A tíz EDU targetből jelenleg csak P20X8 részben lezárt. A többi target feldolgozott; új, konkrét bizonyíték nélkül nem nyitjuk újra. Nincs másik nyitott target, amelyre érdemi bizonyíték nélkül át lehetne lépni. A DOS 6.22 futtatás nem feltétele a statikus katalógusmunkának, ezért nem része az aktív kutatási sorrendnek.

Forrás: [AMD 1990 PAL Device Data Book, pp. 2-7 and 2-188](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf#page=42).


## 2026-12-04 – P20X8: új keresési kör negatív eredménye

Új keresőindex-lekérdezések a `8412906LA/KA/XA`, `Table I`, `Approved Sources`, `PAL20X8A` és `Valid Combinations` kifejezésekre nem hoztak elő új, független, teljes elsődleges rajzpéldányt vagy PAL20X8A-specifikus AMD/MMI ordering táblát. Az MMI 1986 LSI Data Book PAL20X8A bejegyzése új indexelt archív találatként látszik, de a dokumentum nem nyitható/ellenőrizhető; ne hivatkozzunk rá tartalmi bizonyítékként.

Változatlan döntés: `PAL20X8AMJS/883B` nem confirmed OPN; a 8412906 Table I és Approved Sources oldala hiányzik. Ne ismételd a már vizsgált archívumokat és kereszthivatkozásokat. Nincs másik nyitott ABEL5 EDU target; a kilenc lezárt targetet új bizonyíték nélkül ne nyisd újra. DOS 6.22/runtime nincs az aktív feladatok között.

## 2026-12-04 23:16 – P20X8: MMI 1986 archív indexrekord, tartalmi bizonyíték nélkül

2026-12-04 23:16 CET – A PAL20X8A keresés újra megerősítette, hogy az MMI 1986 LSI Data Book külön, 3 oldalas (134.27 KB) PAL20X8A-szkennelésként szerepel az archív keresőindexben. A dokumentum maga továbbra sem hozzáférhető/ellenőrizhető; a találat nem ad kiolvasható ordering sort vagy valid kombinációt. Új, független 8412906 teljes rajz, Table I/Approved Sources, illetve PAL20X8A-specifikus AMD/MMI valid ordering tábla nem került elő. A korábban ismert 1981 MMI PAL20X8 / PAL20X8CJ 883B adat nem PAL20X8A-bizonyíték. Státusz változatlan: PAL20X8A OPN nincs igazolva, PAL20X8AMJS/883B nem megerősített; a kilenc lezárt EDU targetet nem nyitjuk újra.


## 2026-12-04 – P20X8 új dokumentumtárak: nincs hozzáférhető elsődleges bizonyíték

2026-12-04 23:16 CET – Újabb, korábban nem használt elsődleges dokumentumtárakra és exact-string keresésekre kiterjesztett P20X8 kör: nem került elő hozzáférhető, hiteles MMI 1986 LSI Data Book PAL20X8A-példány, 8412906 teljes rajz, Table I/Approved Sources oldal vagy PAL20X8A-specifikus AMD/MMI valid ordering tábla. A találati indexben megjelenő MMI 1986 PAL20X8A scan továbbra is csak indexrekord; a tartalom nem vizsgálható, így rendelési kód nem vezethető le belőle. A régi PAL20X8-ra vonatkozó MMI példa nem vihető át az A-változatra. P20X8 státusza változatlan; a kilenc lezárt ABEL5 EDU target nem került újranyitásra.


## 2026-12-04 – P20X8: új archívumkeresés, új elsődleges forrás nélkül

2026-12-04 – P20X8 új dokumentumtár-ellenőrzés: az újonnan próbált gyártói/technikai archívumokra célzott keresések nem adtak olyan elsődleges dokumentumot, amely olvasható 8412906 teljes rajzot, Table I/Approved Sources oldalt, hozzáférhető MMI 1986 LSI Data Book PAL20X8A-adatlapot vagy PAL20X8A-specifikus AMD/MMI valid ordering táblát szolgáltatna. A kereső által visszaadott DLA handbook-, TI-kereszthivatkozás- és Datasheet Archive-találatok korábban ismert anyagok, ezért nem számítanak új bizonyítéknak, és a jelen körben nem használtam őket új következtetésre. A PAL20X8A konkrét gyártói OPN-je továbbra sincs igazolva; a PAL20X8AMJS/883B nem megerősített. A kilenc lezárt ABEL5 EDU target változatlanul lezárt.


2026-12-04 – P20X8: új, konkrét dokumentumlelőhelyek vizsgálata

A jelen körben végzett új, célzott keresések nem adtak olyan új, hozzáférhető elsődleges dokumentumot, amely a 8412906 teljes rajzát, Table I/Approved Sources oldalát, az MMI 1986 LSI Data Book PAL20X8A-szkennelésének olvasható tartalmát vagy PAL20X8A-specifikus AMD/MMI valid ordering táblát szolgáltatna. A keresési találatok között ismét megjelentek korábban ismert DLA/TI/Datasheet Archive rekordok; ezeket nem tekintjük új bizonyítéknak. Egy 1986-os National Semiconductor PLD Selection Guide PAL20X8A típust sorol fel a National saját 24-pin XOR PAL Series-A családjában, de ez más gyártó terméke, ezért nem bizonyít AMD/MMI rendelési kódot és nem oldja fel az ABEL5 P20X8 fizikai rendelési kérdését.

Következtetés változatlan: PAL20X8A AMD/MMI valid OPN nincs igazolva; PAL20X8AMJS/883B nem megerősített; 8412906 teljes rajz/Table I/Approved Sources továbbra is hiányzik. A kilenc lezárt ABEL5 EDU targetet nem nyitjuk újra.


2026-12-04 – Új TI elsődleges forrás: 1990 Master Selection Guide és CAGE 01295

A Texas Instruments 1990 Semiconductor Products Master Selection Guide alfanumerikus indexe (nyomtatott 1-76. oldal; PDF: https://electronicsandbooks.com/edt/manual/Electronic%20Component%20Databook%20Datasheet/Brand/Texas%20Instruments/Data%20Book/1990%20Texas%20Instruments%20Semiconductor%20Products%20Master%20Selection%20Guide.pdf#page=82) a TIBPAL20X8 termékcsaládhoz konkrét TI rendelési alakokat sorol: TIBPAL20X8-20C, TIBPAL20X8-25MFKB és TIBPAL20X8-25MJTB. A táblázat ugyanebben a termékcsoportban a 8412906XA és 8412906LA katonai rajzreferenciákat is felsorolja (a kivonatból az egyes csomagváltozatok pontos, oszloponkénti rajz-PIN hozzárendelése nem minden elemnél olvasható biztosan; ezért nem rögzítünk bizonytalan egyedi suffix-mappinget). Ez új, TI által kiadott elsődleges katalógusbizonyíték arra, hogy a 8412906 nem csak MMI/AMD név alatt fordul elő: a TI saját TIBPAL20X8 rendelési alakjai is kapcsolódnak a rajzcsaládhoz.

A CAGE 01295 azonosítását a DLA hivatalos vendor item drawingok támasztják alá: 01295 = Texas Instruments, Inc. (példák: https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Vid/V6204646.pdf#page=14 és https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Vid/V6212614.pdf#page=12). Ez összhangban van a 8412906 revízió-OCR „Add vendor CAGE 01295” és „Update part numbers for vendor CAGE number 01295” megjegyzéseivel.

Katalógus-státusz: a TIBPAL20X8-20C, TIBPAL20X8-25MFKB és TIBPAL20X8-25MJTB TI saját rendelési alakokként elsődleges 1990 TI indexben szerepelnek és a 8412906 referenciacsoporthoz kötődnek. Ezek TI termékkódok, nem AMD/MMI PAL20X8A kódok; nem bizonyítják a PAL20X8AMJS/883B érvényességét. A 8412906 teljes rajz, Table I és Approved Sources továbbra sincs meg, az egyedi suffix→rajz-PIN oszlopkapcsolatot a nyomtatott táblázat képe nélkül nem szabad kikövetkeztetni. A kilenc lezárt ABEL5 EDU target nem nyílt újra.

Forrás: https://electronicsandbooks.com/edt/manual/Electronic%20Component%20Databook%20Datasheet/Brand/Texas%20Instruments/Data%20Book/1990%20Texas%20Instruments%20Semiconductor%20Products%20Master%20Selection%20Guide.pdf#page=82 (TI, 1990, alfanumerikus index, pp. 1-76; webes szövegkinyerés: turn634433view0 lines 1067-1069).


2026-12-04 – TI 1990 Master Selection Guide: független archív példány és rajzreferencia-korlát

Új, a korábban használt electronicsandbooks példánytól független archív példányban ellenőrizhető a TI 1990 Master Selection Guide (ftpmirror.your.org, bitsavers mirror): https://ftpmirror.your.org/pub/misc/bitsavers/components/ti/_dataBooks/1990_TI_Semiconductor_Products_Master_Selection_Guide.pdf#page=82. A TI index azonos táblacsoportjában felsorolja a TIBPAL20X8-20C, TIBPAL20X8-25MFKB és TIBPAL20X8-25MJTB rendelési alakokat; a kapcsolódó referencia-oszlopban a 8412906XA és 8412906LA rajz-PIN-ek jelennek meg (parsed lines 14737–14745; https://ftpmirror.your.org/pub/misc/bitsavers/components/ti/_dataBooks/1990_TI_Semiconductor_Products_Master_Selection_Guide.pdf). A következő táblacsoportban a 8412906KA már a TIBPAL20XS sorcsoportnál jelenik meg (lines 14746–14753), ezért a 8412906KA-t nem szabad bizonyíték nélkül a TIBPAL20X8-hoz hozzárendelni. A 1990-es alfanumerikus index sorcsoportos OCR-je nem őrzi meg elég pontosan az oszlopok és az egyes part number sorok függőleges igazítását; ezért az XA/LA és a -25MFKB/-25MJTB közötti egyedi párosítást egyelőre nem tekintjük képként ellenőrzöttnek. A -20C commercial alakhoz nem állítunk katonai rajz-PIN hozzárendelést.

A TI hivatalos obsolete devices newsbrief külön 8412906 tételként felsorolja a TIBPAL20X8-25M változatot JT, FK és W csomagokkal, AMD/MMI alternatív megjegyzéssel (https://www.ti.com/pdfs/hirel/mltry/obsolete.pdf#page=25). Ez megerősíti a katonai csomagcsaládot, de nem helyettesíti a 8412906 Table I teljes képolvasását. A TIBPAL20X8-30CNL D3095 és a D2920 datasheet OCR találatok nem elsődleges TI-hostolt példányból származnak; azokat ebben a körben nem emeljük megerősített új ordering-bizonyítékká.

Státusz: a három TI rendelési alak a TI 1990 elsődleges katalógusában szerepel; 8412906LA/XA a TIBPAL20X8 indexcsoportjához kapcsolódik, de az egyedi OPN→PIN oszlop-hozzárendelés további olvasható táblaképet igényel. A 8412906KA jelenleg nem rendelhető biztosan a TIBPAL20X8-hoz, mert az index következő TIBPAL20XS sorcsoportjában jelenik meg. A teljes 8412906 rajz, Table I és Approved Sources továbbra sincs meg. PAL20X8A AMD/MMI valid ordering továbbra sincs igazolva; PAL20X8AMJS/883B nem megerősített. A kilenc lezárt ABEL5 EDU target nem nyílt újra.


2026-12-04 – Kiegészítő csomagmegfeleltetés a TI 8412906 indexcsoporthoz

A TI 1990 Master Selection Guide indexében a 8412906XA és 8412906LA a TIBPAL20X8 military rendelési alakok csoportja mellett szerepel; a következő sorban OCR-rel TIBPAL20XS-25MWB-ként olvasható alak nagy valószínűséggel TIBPAL20X8-25MWB (8/S karaktertévesztés), mellette 8412906KA referenciával. A TI hivatalos obsolete devices newsbrief 8412906 sorában a TIBPAL20X8-25M csomagokat JT, FK és W alakban sorolja fel. A két TI forrás együtt erősen támogatja a csomagcsalád megfeleltetést: FK ↔ 8412906XA, JT ↔ 8412906LA, W ↔ 8412906KA. Az első két kapcsolat a Guide közvetlen indexcsoportjával, a harmadik az OCR-ben X8/XS karakterbizonytalanságot hordozó sorral és a newsbrief W-csomag felsorolásával támasztható alá. Ezt package-level mappingként rögzítjük, de a teljes Table I képi ellenőrzése nélkül a pontos vendor part-number cellák/valid-source státusz továbbra sem véglegesíthető. A -20C commercial rendelési alakhoz nem rendelünk katonai rajz-PIN-t.

Források: TI 1990 Master Selection Guide (független archív példány) https://ftpmirror.your.org/pub/misc/bitsavers/components/ti/_dataBooks/1990_TI_Semiconductor_Products_Master_Selection_Guide.pdf#page=82; TI Obsolete Military Devices Newsbrief https://www.ti.com/pdfs/hirel/mltry/obsolete.pdf#page=25. Ez a kiegészítés nem igazol AMD/MMI PAL20X8A OPN-t és nem teszi confirmed státuszúvá a PAL20X8AMJS/883B-t.


## 2026-12-04 – Új TI elsődleges D2920 és közvetlen 8412906 rendelési sorok

### TI 1988 Programmable Logic Data Book – D2920

A Bitsavers/Computer History archívum különálló TI-kiadványként őrzi a *1988 Programmable Logic Data Book*-ot (copyright 1988, Texas Instruments). A D2920 adatlap a 2-115–2-125. oldalakon található; a fejlécek explicit módon tartalmazzák a TIBPAL20X8-25M és TIBPAL20X8-20C rendelési alakokat. A dokumentum dátuma: D2920, October 1985 – revised December 1987. A 2-117. oldalon a típuscsalád, 2-120. oldalon a logikai rajz/pin assignment, 2-123–2-124. oldalakon a switching adatok és programming information olvasható. Forrás: https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf#page=136

### TI 1990 Master Selection Guide – teljesen olvasható táblázatsorok

A független ftpmirror.your.org archív példányban a nyomtatott 1-75. oldal táblázata közvetlenül soronként olvasható:
- parsed line 13431: TIBPAL20X8-20C – commercial; reference üres.
- parsed line 13432: TIBPAL20X8-25MFKB – 8412906XA.
- parsed line 13433: TIBPAL20X8-25MJTB – 8412906LA.
- parsed line 13434: TIBPAL20X8-25MWB – 8412906KA.
- parsed line 13435: TIBPAL20X8-30C – commercial; reference üres.

Forrás: https://ftpmirror.your.org/pub/misc/bitsavers/components/ti/_dataBooks/1990_TI_Semiconductor_Products_Master_Selection_Guide.pdf#page=82

**Korrekció a korábbi handoffhoz:** a korábbi OCR-sorcsoport-értelmezés a 8412906KA → TIBPAL20X8-25MWB kapcsolatot még csak valószínűnek tekintette, mert az OCR TIBPAL20XS alakot mutatott. A most ellenőrzött teljes HTML-táblázat közvetlen sora egyértelműen TIBPAL20X8-25MWB-t mutat, így mindhárom package/PIN kapcsolat megerősített TI katalógusadat.

### Nyitott bizonyítékok

- A teljes 8412906 katonai rajz Table I és Approved Sources oldala nem került elő.
- Az AMD/MMI PAL20X8A saját valid ordering táblája nem került elő. A régi MMI PAL20X8 rendelési példa és a PAL20X8A típus nem vonható össze.
- PAL20X8AMJS/883B nem confirmed OPN; a korábbi NSN/MCRL és OCR tokenek nem valid ordering bizonyítékok.
- A 1990-es TI Guide dokumentumazonosítója SRPD001, és az 1990 TI Programmable Logic Data Book 714 oldalas kiadványként szerepel a TI szakirodalmi jegyzékben. Ebben a körben a teljes 1990 SRPD001 PDF közvetlen megnyitása nem sikerült; a D2920 teljes adatlapját az 1988-as TI Programmable Logic Data Bookból ellenőriztük.


## 2026-12-04 – P20X8: hivatalos DLA Quick Search kiadások és AMD ordering-határ

### DLA HB103D / HB103E

Két további hivatalos DLA ASSIST/Quick Search kiadásban ellenőrizve a 8412906:
- HB103D, DLA Quick Search PDF: https://quicksearch.dla.mil/Transient/ED7C3CF1451F4FF9B095187A8809EF5A.pdf#page=63
- HB103E, DLA Quick Search PDF: https://quicksearch.dla.mil/Transient/BBB6CD603B1E4188A8F35FF130F92334.pdf#page=104

Mindkettőben a 84129063A, 8412906KA, 8412906LA, 8412906XA PIN-ek PAL20X8A (GEN) megnevezéssel és (NONE) Approved Source mezővel szerepelnek. Ezek hivatalos DLA indexek, nem az eredeti 8412906 rajz; nem tartalmazzák annak teljes Table I-jét és nem helyettesítik az Approved Sources eredeti rajzoldalát.

A DLA Quick Search nyilvános felülete: https://quicksearch.dla.mil/qsSearch.aspx . A DLA MilSpec index a MIL-HDBK-103 dokumentumcsalád letöltéseit listázza: https://landandmaritimeapps.dla.mil/programs/MilSpec/ListDocs.aspx?BasicDoc=MIL-HDBK-103 . A jelen körben az eredeti 8412906 teljes rajz-PDF-jét nem sikerült a nyilvános DLA indexből előhívni.

### AMD/MMI PAL20X8A ordering-kontroll

Az AMD 1990 PAL Device Data Book tartalomjegyzéke a PAL20X8A-t a PAL20X10A Series alá teszi (nyomtatott p. 2-188), a termékválasztó pedig 10 array inputot, 2 combinatorial I/O-t, 8 registered XOR outputot, 3/4 pterm/output értéket és 24NS/JS, 28NL sorozat-tokozásokat mutat. Ez nem valid-combinations tábla.

A könyv MMI APL ordering szakasza a nyomtatott 2-114–2-115. oldalon PAL20R8 Family-ként van címkézve, és PAL20L8/R8/R6/R4 sorokat tartalmaz. Ezt nem lehet PAL20X8A-ra alkalmazni. A PAL20X8A saját valid kombinációs táblája vagy konkrét AMD/MMI OPN sora ebben a könyvben nem igazolt. A PAL20X8AMJS/883B továbbra sem confirmed.

A korábbi MMI 1986 LSI Data Book keresőindexrekordja továbbra sem hozzáférhető tartalmú elsődleges dokumentum; nem emeljük bizonyítékká. A 8412906 teljes rajz/Table I és a PAL20X8A-specifikus valid ordering továbbra is nyitott.


## 2026-12-04 – P20X8: új keresési kör, tartalmi bizonyíték nélkül

Új, külön exact-string keresési útvonalak vizsgálták a 8412906 teljes rajzát (különösen Table I és Approved Sources), valamint a PAL20X8A saját AMD/MMI valid ordering tábláját. Nem került elő új, hozzáférhető elsődleges rajzpéldány vagy PAL20X8A-specifikus ordering oldal. Az MMI 1986 LSI Data Book PAL20X8A rekordja ismét csak indexbejegyzésként jelent meg; a dokumentum tartalma nem hozzáférhető, ezért abból rendelési kód nem vezethető le. A korábban ismert AMD PAL20X10A Series termékadat és PAL20R8 Family ordering tábla nem oldja fel a PAL20X8A ordering kérdését. PAL20X8AMJS/883B továbbra sem confirmed; a kilenc lezárt target változatlan.

## 2026-12-04 – P20X8: új archívumkeresés, hozzáférhető elsődleges dokumentum nélkül

A mostani körben új, archívum-orientált keresésekkel próbáltam megtalálni a 8412906 teljes eredeti rajzát (különösen Table I és Approved Sources), valamint az MMI 1986 LSI Data Book PAL20X8A-adatlapját. Nem került elő a már vizsgált DLA/TI/Datasheet Archive útvonalaktól független, hozzáférhető teljes rajz vagy MMI ordering oldal. A keresőindexben szereplő MMI 1986 rekord tartalma nem volt megnyitható, ezért abból rendelési kód nem vezethető le. Új OPN nem került confirmed státuszba; PAL20X8AMJS/883B továbbra sem confirmed. A kilenc lezárt ABEL5 EDU target változatlan.

## 2026-12-05 – P20X8: alternatív könyvtári katalógusok ellenőrzése

Új körben külön könyvtári/gyűjteményi metaadat-keresések történtek a Monolithic Memories *1986 LSI Data Book* PAL20X8A-oldalához és a 8412906 katonai rajzhoz (WorldCat, HathiTrust, Internet Archive, Google Books, WorldRadioHistory és további exact-title/rajzszám kombinációk). Ezekből nem került elő ellenőrizhető katalógusrekordhoz kötött teljes példány, letölthető scan vagy független rajzpéldány. A keresési találatok ismét a korábban ismert Datasheet Archive rekordokra terelődtek; ezeket kizártuk, és nem tekintjük új bizonyítéknak. Nem került elő 8412906 Table I/Approved Sources oldal, és nem került elő olvasható MMI 1986 PAL20X8A ordering adatlap. Új OPN-t nem vettünk fel; PAL20X8AMJS/883B továbbra sem confirmed. A kilenc lezárt ABEL5 EDU target változatlanul lezárt. DOS/runtime vizsgálat nem történt és nem része ennek a kutatási körnek.


## 2026-12-05 – Stanford University Libraries: új fizikai példány-nyom az MMI 1986 adatkönyvhöz

Új, korábban nem azonosított egyetemi gyűjteményi rekord került elő: Stanford University Libraries, Department of Special Collections, Steven E. Barryte Semiconductor and Computer Industries collection, **M1139**, Box 11, Folder 17. A hivatalos finding aid a doboz/mappa tartalmában név szerint felsorolja a „Monolithic Memories: LSI Data Book, 7th Edition 1986” kiadványt (a kapcsolódó mappában a Monolithic Memories Bipolar LSI Data Book 1980 és egy 1985-ös adatlap is szerepel). Forrás: https://cdn.calisphere.org/data/13030/j6/tf587004j6/files/tf587004j6.pdf#page=5 ; leírás: https://oac.cdlib.org/findaid/ark:/13030/tf587004j6 . A finding aid szerint a gyűjtemény a Stanford Green Library Special Collections részlegén található, a hozzáférés korlátozott, legalább 24 órás előzetes bejelentkezést igényel; online digitális tétel nincs feltüntetve. Kapcsolatként a finding aid a Special Collections telefonszámát (+1 650 725-1022) és a speccollref@stanford.edu címet adja meg. Ez **új és konkrét levéltári lelőhely**, amelyből az 1986-os kötet fizikai megtekintése vagy külön reprodukciós kérés kezdeményezhető; azonban a PAL20X8A oldal tartalma, oldalszáma, ordering mezői jelenleg nincsenek ellenőrizve, mert a finding aid csak a kötet meglétét igazolja.

A 8412906 katonai rajzhoz ebben a körben nem került elő új egyetemi/technikai archívumi leltári rekord vagy letölthető teljes példány. A korábban ismert DLA/TI/Datasheet Archive útvonalakat nem használtuk új bizonyítékként. Új gyártói OPN nem került fel; PAL20X8AMJS/883B továbbra sem confirmed. A P20X8 fizikai rendelésikód-kérdés nyitva marad, és a kilenc lezárt ABEL5 EDU target változatlan.


## 2026-12-05 – Stanford M1139: célzott reprodukciós útvonal igazolva

A Stanford University Libraries hivatalos Special Collections másolatkérési szabályzata alapján a M1139 gyűjtemény Box 11, Folder 17 alatt leltározott *Monolithic Memories: LSI Data Book, 7th Edition* (1986) példányához célzott digitális másolat kérhető. A Special Collections PDF-szkennelést és nagy felbontású TIFF-et is kínál; dokumentumokból egy kérésben legfeljebb 100 oldal szkennelhető, a törékeny anyagokat visszautasíthatják, teljes könyv vagy annak jelentős része nem másolható automatikusan. Kérelem/érdeklődés: specialcollections@stanford.edu. Hivatalos szabályzat: https://library.stanford.edu/special-collections-request-copies ; kezelési és reprodukciós korlátok: https://library.stanford.edu/special-collections-policies . A fizikai példány leltári bizonyítéka: Stanford M1139 finding aid, Box 11 Folder 17, https://cdn.calisphere.org/data/13030/j6/tf587004j6/files/tf587004j6.pdf#page=5 . A PAL20X8A-adatlap pontos oldalszáma még nincs megállapítva; ezért célzott kérésben a könyvcímet, kiadást és a PAL20X8A/PAL20X8A Series 24 adatlapot kell megadni, és a könyvtár segítségét kérni a lapok azonosításához. Ez hozzáférési/reprodukciós útvonal, nem a PAL20X8A ordering tartalmának bizonyítéka.

Kiegészítő bibliográfiai nyomként egy Curtiss-Wright/DY-4 SVME-122 technikai kézikönyv referencialistája is felsorolja az MMI 1986 LSI Data Book 7. kiadását és az 1986-os MMI Programmable Logic Handbook 5. kiadását (https://www.artisantg.com/info/dy_4_svme_122_manual.pdf#page=17). Ez a kiadvány korabeli műszaki felhasználását igazolja, de nem bizonyít könyvtári példányt vagy hozzáférhető PAL20X8A-adatlapot.

A 8412906 rajzhoz ebben a körben nem került elő új, független egyetemi, katonai vagy vállalati archívumi leltári rekord, teljes rajzpéldány, Table I vagy Approved Sources oldal. Az új keresési találatok közt felbukkanó, korábban ismert DLA/TI és Datasheet Archive rekordokat nem használtuk új bizonyítékként. Új gyártói OPN nem került fel; PAL20X8AMJS/883B továbbra sem confirmed. A kilenc lezárt ABEL5 EDU target változatlan.


## 2026-12-05 – P16P8: MMI 1985 PAL16P8A és Altera EP320 PAL-cross-reference

### MMI 1985 LSI Databook, Sixth Edition
- A 20/24-pin PAL/HAL chart a `*16P8` generikus típust 20-pin, programmable-polarity And-Or array-ként sorolja fel.
- Gyártói nevek: PAL16P8A és HAL16P8A.
- Package család: N, J, L, NL.
- A Fast PAL/HAL Series 20A adatlap a PAL16P8A-t is tartalmazza; input-to-output tPD max. 30 ns military / 25 ns commercial.
- A PAL16P8A kombinációs; PAL16RP8A külön regiszteres típus. Ne keverd a két jelölést.
- A kiadvány nem adott a jelenleg ellenőrzött oldalakon PAL16P8A-specifikus valid-combinations táblát. A PAL16P8ACN/ACNL továbbra sem confirmed.
- Forrás: https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf (nyomtatott pp. 5-18, 5-30).

### Altera 1988 EP320–PAL Cross Reference
- A gyártói táblázat a 16P8-at explicit módon felsorolja az EP320 által helyettesíthető 20-pin PAL konfigurációk között.
- Ez funkcionális helyettesítési bizonyíték; nem bizonyítja, hogy az ABEL5 E0320 device-file az EP320 közvetlen aliasa.
- A közvetlen Data I/O E0320 ↔ Altera EP320 device-file sor továbbra is hiányzik.
- Forrás: https://bitsavers.org/components/altera/_dataBooks/1988_Altera_Data_Book.pdf#page=75 (printed p. 69, EP320-PAL Cross Reference).

**Kutatási következmény:** P16P8 családazonosítása és package-családja erős; konkrét valid ordering kód nincs. E0320 EP320-kapcsolata funkcionális szinten támogatott, közvetlen ABEL target alias nem igazolt.


## 2026-12-05 – MACH215A: AMD MACH215 ordering/valid-combinations bizonyíték

Az AMD 1994 MACH 1/2 Family Data Book „Asynchronous MACH Devices” fejezete MACH215-12/15/20 adatlapot ad. A gyártó a 215 típusszámot 32 aszinkron kimeneti makrocellaként és 44 pin-ként definiálja. A commercial valid combinations táblázat:
- `MACH215-12JC`
- `MACH215-15JC`
- `MACH215-20JC`
Mindhárom `JC` suffixű: J = 44-pin PLCC, C = commercial (0…+75 °C); sebesség: 12/15/20 ns.

Az AMD 1994/1995 industrial ordering táblázat:
- `MACH215-14JI`
- `MACH215-18JI`
- `MACH215-24JI`
J = 44-pin PLCC; I = industrial (−40…+85 °C); sebesség: 14,5/18/24 ns.

A gyártói terméknév MACH215. Az ABEL5 belső target MACH215A; a gyártói A suffix nem igazolt, nem része a fenti OPN-eknek. A gyártói 32 aszinkron kimeneti makrocella/44-pin leírás jól illeszkedik az ABEL5 target architektúrájához, de a teljes ABEL5 fusemap és a fizikai MACH215 fusemap azonosságát ez önmagában nem bizonyítja.

Források:
- https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/programmable_logic/1994_AMD_MACH_1_and_2_Family_Data_Book.pdf#page=162
- https://bitsavers.computerhistory.org/components/amd/programmable_logic/1995_AMD_MACH_1_2_3_4_Family_Data_Book_and_Design_Guide.pdf#page=172


### Kiegészítő elsődleges MMI forrás – 1988 PAL16RP8A Series (0257526)

A 1988 januári MMI adatlap a PAL16P8A-t és a PAL16RP8A-t ugyanazon sorozat külön eszközeként listázza. A PAL16P8A 16 array input / 8 kombinációs kimenet / 0 regiszteres kimenet; 20-pin DIP és PLCC pinoutot mutat. A gyártói ordering meződefiníció szerint P = combinatorial programmable polarity, RP = registered programmable polarity; package N/J/NL/SG; C = commercial; STD = standard processing. A PAL16P8A tPD 25 ns aktív alacsony és 30 ns aktív magas kimenetnél; ICC max. 180 mA. A dokumentum ordering példája PAL16RP8A C N STD, nem PAL16P8A, és nem találtunk PAL16P8A-specifikus valid-combinations táblát. Ezért teljes PAL16P8A OPN-t nem emelünk confirmed státuszba.
Forrás: https://resources.ampheo.com/static/datasheets/advanced-micro-lites/pal16p8acnl.pdf (MMI 0257526, January 1988, pp. 5-17–5-20).


## 2026-12-05 – P20X8 lezárása és újranyitási feltétel

A P20X8 kutatási szál a jelenlegi bizonyítékszinten lezárva. A TI TIBPAL20X8-20C, TIBPAL20X8-25MFKB, TIBPAL20X8-25MJTB és TIBPAL20X8-25MWB gyártói rendelési alakok confirmed státuszban maradnak. Az AMD/MMI PAL20X8A típus- és package-családadat megvan, de a saját valid ordering kombinációs tábla nem; a PAL20X8AMJS/883B és PAL20X8ACN/ACNS nem confirmed. A 8412906 teljes rajz, Table I és Approved Sources oldal nem került elő.

Ne ismételd az eddig vizsgált általános archívumkereséseket. P20X8 csak akkor nyitható újra, ha hozzáférhetővé válik az eredeti 8412906 teljes rajz, az MMI 1986 LSI Data Book releváns PAL20X8A oldala, vagy más új, elsődleges AMD/MMI ordering dokumentum.
