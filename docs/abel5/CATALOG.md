# ABEL5 targetkatalógus

**Vizsgálati alap:** `apps_extracted/ABEL/` az `mx75/gepterv` repóban.  
**Állapotdátum:** 2026-12-04.  
**Státusz:** statikus forrásvizsgálat; futtatott JEDEC-kimenet nincs igazolva.

## 1. Megerősített ABEL5 EDU targetlista

Az `LIB5/ABEL5EDU.DEV` indexe és az `ABELCHIP.MNU` targetmenüje ugyanazt a tíz eszköznevet tartalmazza. A menü pin-számai:

| ABEL5 target | Pin | Architecture / típusmegjegyzés |
|---|---:|---|
| `P16L8` | 20 | PAL, kombinációs |
| `P16H8` | 20 | PAL, aktív magas kimeneti család |
| `P16P8` | 20 | PAL, programozható polaritású család |
| `P16R4` | 20 | PAL, regiszteres |
| `P16R6` | 20 | PAL, regiszteres |
| `P16R8` | 20 | PAL, regiszteres |
| `P20X8` | 24 | PAL/XOR jellegű, 24 lábú |
| `P18CV8` | 20 | 18CV8 univerzális PLD család |
| `E0320` | 20 | Intel 85C220 megfeleltetés |
| `MACH215A` | 44 | AMD MACH215A, aszinkron MACH architektúra |

A lista nem teljes gyártói termékportfólió, hanem a repo ABEL5 EDU telepítésének saját targetlistája.

## 2. Gyártói megfeleltetések és rendelési kódok

A kódoknál különbséget teszünk a gyártói valid kombinációs táblázattal igazolt, a gyártói adatlap által támogatott család-/tokozási információ, valamint a másodlagos alkatrészlistákon talált jelölések között.

### P16L8

**Megfeleltetés:** AMD AmPAL16L8 / MMI PAL16L8 család.

AMD 1996-os PAL adatlap valid kombinációs táblázata alapján:

| Rendelési kód | Tokozás |
|---|---|
| `PAL16L8-5PC` | műanyag DIP20 |
| `PAL16L8-5JC` | PLCC20 |
| `PAL16L8-4JC` | PLCC28 – különleges kivétel |
| `PAL16L8-7PC` | műanyag DIP20 |
| `PAL16L8-7JC` | PLCC20 |
| `PAL16L8-7DC` | kerámia DIP20 |
| `PAL16L8D/2PC` | műanyag DIP20 |
| `PAL16L8D/2JC` | PLCC20 |

MMI 1990-es PAL16 táblázat külön gyártói változatokat és `CN`, `CNL`, `CJ` tokozási kódokat sorol fel. Az AMD és MMI jelöléseket nem szabad összemosni.

### P16H8

**Megfeleltetés:** MMI PAL16H8 család; erős Harris keresztmegfeleltetés: `HPL-77215/16H8`.

A Harris 1984-es Bipolar Data Book a HPL-77215-öt 16H8-ként azonosítja, és 20 lábú Slimline DIP fizikai családként írja le. A dokumentált Harris változatok:

- `HPL-77215` – 35 ns
- `HPL-77215A` – 25 ns
- `HPL-77215B` – 15 ns

A `-2`, `-5`, `-8` kiegészítések eltérő hőmérsékleti/tápfeszültségi feltételekhez kapcsolódhatnak; ezeket nem kezeljük egyszerű sebességváltozatként validált teljes rendelési kódok nélkül.

**Fontos korrekció:** a National 20-Pin Medium PAL adatlap nem tartalmazza a H8 eszközt a Device Types táblázatban. Az archívumokban a PAL16H8-hoz társított National suffixes kódok ezért nem tekinthetők igazolt rendelési kombinációknak.

### P16P8

**Megfeleltetés:** MMI PAL16P8A család; ettől külön kezelendő a Harris HPL-77216/16P8 és a Data I/O falitáblázat egyéb gyártói megfeleltetései.

A National 20AP adatlap (TL/L/8504, 1986) közvetlenül mutatja a PAL16P8A logikai diagramját és N20A 20-lábú DIP tokozását. Ez a National 20AP család bizonyítéka, nem azonos az MMI PAL16P8A családdal.

Az MMI 1988-as PAL16RP8A Series adatlap a PAL16P8A-t is felsorolja, 20 lábú, 16 bemenetű, 8 kombinációs kimenetű eszközként. A sorozat adatlapján szereplő tokozáskódok:

- `N` – műanyag DIP20
- `J` – kerámia DIP20
- `NL` – műanyag leadless chip carrier 20
- `SG` – kis méretű gull-wing tok

Másodlagos alkatrészlistákon előfordul: `PAL16P8ACN`, `PAL16P8ACNL`. Ezeket nem jelöljük gyártói valid-combination táblával igazoltnak. A `PAL16RP8A C N STD` rendelésikód-példa az RP8A-ra vonatkozik; nem bizonyítja automatikusan a P8A teljes OPN-jét.

### P16R4

Gyártói családmegfeleltetések:

- AMD PAL16R4 – AMD 1996 valid combinations:
  `PAL16R4-5PC`, `PAL16R4-5JC`, `PAL16R4-4JC`, `PAL16R4-7PC`, `PAL16R4-7JC`, `PAL16R4-7DC`, `PAL16R4D/2PC`, `PAL16R4D/2JC`.
- MMI PAL16R4 – 1990-es MMI valid combinations: B, B-2, A, B-4 változatok; `CN`, `CNL`, `CJ` tokozások.
- Signetics PLUS16R4 – `PLUS16R4DN`, `PLUS16R4-7N` (DIP20), `PLUS16R4DA`, `PLUS16R4-7A` (PLCC20). A Signetics 1990 PLD Data Handbook ABEL-kompatibilitást jelez a PLUS16XX családra.
- TI TIBPAL16R4 – többek között `TIBPAL16R4-15CN`, `TIBPAL16R4-20MJB`, `TIBPAL16R4-20MFKB` adatlap-/ordering-forrásokkal.

### P16R6

- AMD PAL16R6 – valid kombinációk:
  `PAL16R6-5PC`, `PAL16R6-5JC`, `PAL16R6-4JC`, `PAL16R6-7PC`, `PAL16R6-7JC`, `PAL16R6-7DC`, `PAL16R6D/2PC`, `PAL16R6D/2JC`.
- MMI PAL16R6 – B, B-2, A, B-4 változatok; `CN`, `CNL`, `CJ` tokozások.
- Signetics PLUS16R6 – `PLUS16R6DN`, `PLUS16R6-7N` (DIP20), `PLUS16R6DA`, `PLUS16R6-7A` (PLCC20).
- Cypress PALC16R6 – az 1989-es Cypress ABEL encoder/decoder példa a `P16R6` targetből készített `P16R6.JED` fájlt és a Data I/O 29B programozást dokumentálja; a ténylegesen megnevezett fizikai eszköz `PALC16R6L-25PC`. Ez a konkrét kód közvetlenül bizonyított példa, nem általános felhatalmazás minden PALC16R6 variáns felvételére.

**Ne keverd:** Harris 16RC6/16RC6L és VLSI P16RP6 a Data I/O táblázatban P16RP6-ként jelenik meg, nem P16R6-ként.

### P16R8

A Data I/O 1991 Wall Chart közvetlen ABEL Device File P16R8 megfeleltetéseket sorol fel többek között:

- Cypress `16RC8`, SOJ20
- Sprague `16RC8`, DIP20
- TI `C16R8`, DIP20
- AMD/MMI `C16R8Q`, DIP20 és PLCC20
- AMD/MMI `C16R8Z`, DIP20

AMD PAL16R8 valid kombinációk:
`PAL16R8-5PC`, `PAL16R8-5JC`, `PAL16R8-4JC`, `PAL16R8-7PC`, `PAL16R8-7JC`, `PAL16R8-7DC`, `PAL16R8D/2PC`, `PAL16R8D/2JC`.

MMI PAL16R8 változatok: B, B-2, A, B-4; `CN`, `CNL`, `CJ` tokozások. TI TIBPAL16R8 katonai/kereskedelmi változatai külön gyártói családként kezelendők.

### P20X8

**ABEL5 target:** 24 láb.

A Data I/O 1991 Wall Chart közvetlen sora: Sprague `20XC8`, SPL, DIP24 → Device File `P20X8`, ABEL 1.1. Ez a fizikai targetmegfeleltetés erős bizonyítéka; a konkrét Sprague kereskedelmi OPN-t még nem sikerült gyártói ordering táblázattal igazolni.

AMD 1988/1990 PAL Data Book a PAL20X8A-t a PAL20X10A Series család részeként mutatja, 24NS, JS és 28NL tokozáscsoportokkal. Teljes valid OPN kombinációs tábla nem áll rendelkezésre. A `PAL20X10A C NS STD` példa nem bizonyítja a PAL20X8A azonos rendelési kódját.

Másodlagos alkatrészlistákon szereplő, de nem gyártói valid táblával igazolt jelölések: `PAL20X8ACN`, `PAL20X8ACNS`, `PAL20X8AML883B`, `PAL20X8ANC`. Ezeket bizonytalan jelölésként kell kezelni, nem megerősített rendelési kombinációként.

A National PAL20X8A külön család; nem vonható össze automatikusan az AMD/MMI PAL20X8A-val.

### P18CV8

**ABEL5 target:** 20 láb. A VFG könyvtár hat példája P18CV8-at deklarál.

ICT APEEL dokumentáció közvetlenül megfelelteti a `PEEL18CV8` eszközt a `P18CV8` logikai targetnek. ICT 1994 adatlap szerinti rendelési példák:

- `PEEL18CV8J-5` – PLCC20, commercial, 5 ns
- `PEEL18CV8P-7` – DIP20, commercial, 7,5 ns
- `PEEL18CV8J-7` – PLCC20, commercial, 7,5 ns
- `PEEL18CV8S-7` – SOIC20, commercial, 7,5 ns

További 10, 15 és 25 ns változatok P/PI/J/JI/S/SI/T/TI tokozáskódokkal. `P` = DIP, `J` = PLCC, `S` = SOIC, `T` = TSSOP, `I` = industrial.

### E0320

**ABEL5 target:** 20 láb. Közvetlen történeti ABEL forrásban `device 'E0320'` szerepel az Intel 85C220 PLD megnevezése mellett. Az Intel 85C220 adatlap ABEL-t támogatott compilerként, Data I/O-t programozóként sorolja.

Intel 85C220 konkrét ordering kódok:

| Rendelési kód | Tokozás | Késleltetés |
|---|---|---:|
| `D85C220-80` | windowed CerDIP20 | 10 ns |
| `P85C220-80` | plastic DIP20 | 10 ns |
| `N85C220-80` | PLCC20 | 10 ns |
| `D85C220-66` | windowed CerDIP20 | 12 ns |
| `P85C220-66` | plastic DIP20 | 12 ns |
| `N85C220-66` | PLCC20 | 12 ns |
| `N85C220-100` | PLCC20 | 7,5 ns |

Az Intel 85C220 az Altera EP320 nagysebességű továbbfejlesztéseként van leírva; ez nem jelenti azt, hogy az Altera `EP320D`/`EP320P` és az Intel 85C220 rendelési kódok felcserélhetők.

### MACH215A

**ABEL5 target:** 44 láb. Az `ABELCHIP.MNU` MACH215A-ként nevezi meg, és a `LIB5/MACH.215` architecture leírás közvetlenül kapcsolódik hozzá. A `MACH215A.DEV` rekord, a menü és a MACH.215 együtt erős belső ABEL5 bizonyíték.

A menü szerint: asynchronous MACH; 44 pin; 32 I/O; 32 regiszter; 4 product-term/macrocell; legfeljebb 12 steering term; a fitter nagyobb egyenleteket bonthat.

**Fontos:** a MACH215 architecture string nem egyenlő minden MACH eszköz ABEL5 targettámogatásával. A `MACH211` nem szerepel az ABEL5 EDU tízes targetlistában.

## 3. Külön megjegyzés: MACH211

A felhasználó 25 darab `MACH211-7JC-10JI` jelölésű eszközt rendelt. A Lattice MACH 1/2 adatlap kettős kereskedelmi/ipari jelölési konvenciót dokumentál: egy eszközön mindkét sebesség-/hőmérsékleti osztály feltüntethető. A `-7JC` kereskedelmi, 7,5 ns-os, PLCC44; a `-10JI` ipari, 10 ns-os, PLCC44 jelölés. Ez a kettős felirat nem két külön chip OPN-jének véletlen összefűzése.

A MACH211 44 lábú és 64 makrocellás MACH családtag, több MACH eszközzel pin-kompatibilis. Ez azonban **nem bizonyítja** a MACH215A fitter/JEDEC fájlok MACH211-en való használhatóságát. A MACH211 ezért a beszerzési/rokonsági megjegyzés része, nem ABEL5 EDU target.

## 4. Nem felvett targetnevek

A következő nevek példákban vagy történeti ABEL dokumentumokban előfordulnak, de az ABEL5 EDU `.DEV` indexében és ABELCHIP.MNU menüjében nincsenek jelen:

- `P20V8`
- `P20R8`
- `P22V10`

Ezek nem kerülnek a megerősített ABEL5 targetkatalógusba pusztán a példafájlok vagy korábbi ABEL verziók támogatása alapján.

## 5. Bizonyítékerősség jelölése

- **A – közvetlen:** gyártói adatlap/ordering table vagy Data I/O ABEL Device File mapping konkrét eszközre.
- **B – erős megfeleltetés:** gyártói cross-reference, architektúra-/családleírás, történeti ABEL példa vagy több egymást támogató forrás, de nincs teljes valid OPN tábla.
- **C – jelölt:** másodlagos alkatrészlista, archív index, általános családnév vagy még nem ellenőrzött rendelési forma.

A besorolás a konkrét állításra vonatkozik; egy családnév lehet A szinten azonosított, miközben a hozzá tartozó egyedi OPN-ek csak C szintűek.


## 6. 2026-12-04 kiegészítés – Harris P16H8/P16P8 keresztmegfeleltetés

A Harris 1984 Bipolar Data Book további, a korábbi katalógusverzióban nem részletezett gyártói megfeleltetéseket tartalmaz:

- MMI `PAL16H8` ↔ Harris `HPL-77215/16H8`.
- MMI `PAL16P8` ↔ Harris `HPL-77216/16P8`.

A Harris terméklistában a következő családjelölések szerepelnek:
- `HPL-77215` – 16H8, 35 ns; `HPL-77215A` – 25 ns; `HPL-77215B` – 15 ns.
- `HPL-77216` – 16P8, 35 ns; `HPL-77216A` – 16P8A, 25 ns; `HPL-77216B` – 15 ns-os változatként szerepel a családlistában.

A Harris 16P8 leírása 20 lábú Slimline DIP fizikai családot, nyolc kimenetet és kimenetenként hét product termet ír le; a P8 család programozható kimeneti polaritást biztosít. A Harris saját típusszámait külön kell tartani az MMI PAL16P8A konkrét rendelési kódjaitól.

**Bizonyítéki korlát:** ez a gyártói keresztmegfeleltetés a funkcionális/fizikai családazonosítást erősíti, de nem bizonyítja önmagában, hogy a Harris alkatrész az ABEL5 P16H8/P16P8 targetjével minden fusemap- és programozási részletben kompatibilis. A Data I/O konkrét Harris Device File mapping és a futtatott JED/próba továbbra is nyitott.

Forrás: [Harris 1984 Bipolar Data Book](https://ftpmirror.your.org/pub/misc/bitsavers/pdf/harris/_dataBooks/1984_Harris_Bipolar.pdf) (a 16H8/16P8 család- és kereszthivatkozási táblák).


## 7. Data I/O 1991 Wall Chart – Harris HPL programozói megfeleltetés (2026-12-04)

A Data I/O 1991 Wall Chart Bipolar PLD táblájában a Harris sorok a következők:
- Harris `16RC8L` → Device File `P16P8`, 20-pin DIP, HPL; az ABEL oszlopban 1.0 szerepel.
- Harris `16RC6` és `16RC6L` → `P16RP6`, nem `P16R6`.
- Harris `16RC8` → `P16RP8`.
- Harris `16RC4L` → `P16RP4`.

**Lényeges korlát:** a táblázat nem nevezi meg külön a `HPL-77216` vagy `HPL-77215` típust, és nem ad Harris `16H8` → `P16H8` sort. Ezért a `16RC8L` → `P16P8` közvetlen Data I/O megfeleltetés nem azonosítható automatikusan a Harris saját `HPL-77216/16P8` termékével. A gyártói Harris adatkönyv a HPL-77216-ot saját, Harris-architektúrájú enhanced PAL-ként írja le; nyolc kimeneti polaritásválasztó XOR-t és nyolc extra fuset említ. A HPL-77215/16H8 családot 20-pin Slimline DIP-ként dokumentálja.

**Következtetés:**
- `P16P8`: Data I/O által támogatott ABEL Device File, és van hozzá Harris `16RC8L` gyártó-/eszközsor (ABEL 1.0). Ez erős történeti Data I/O mapping, de a konkrét HPL-77216 típusazonosság még nincs bizonyítva.
- `P16H8`: a Harris `HPL-77215/16H8` gyártói családmegfeleltetés erős, de a vizsgált 1991-es Data I/O Wall Chart nem ad hozzá közvetlen `P16H8` Device File sort.
- A 1991-es Wall Chart ABEL 1.0 támogatási jelölése nem bizonyít ABEL5 EDU runtime/JEDEC kimenetet.

Források: [Data I/O 1991 Wall Chart, Bipolar PLDs](https://ftpmirror.your.org/pub/misc/bitsavers/test_equipment/dataIO/wall_chart/1991_DIO_Wall_Chart.pdf#page=25); [Harris 1984 Bipolar Data Book, HPL-77215/16H8 és HPL-77216/16P8](https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_Bipolar.pdf#page=134).


## 8. Fontos korrekció – a Data I/O Harris sorok nem a HPL-77216-et azonosítják (2026-12-04)

A korábban hivatkozott Data I/O 1991 Wall Chart Harris `16LC8L` és `16RC8L` sorai **a CMOS PLD fejezetben** vannak (a 18. oldal / CMOS PLDs), nem a Bipolar PLD fejezetben. Ezek Harris CMOS HPL családjelölések; a Harris 1986 Products Guide külön tárgyalja a HPL-16LC8 és HPL-16RC8 CMOS eszközöket. Ezért ezeket a sorokat nem szabad a bipoláris `HPL-77216/16P8` vagy `HPL-77215/16H8` eszközök közvetlen Data I/O programozói megfeleltetéseként idézni.

A Data I/O táblázat tényleges tartalma:
- Harris `16LC8L` (HPL, DIP20) → Device File `P16P8`, ABEL 1.0.
- Harris `16RC8L` (HPL, DIP20) → Device File `P16P8`, ABEL 1.0.
- A chart a CMOS PLD kategóriában szerepelteti ezeket, Family/Pinout Code: 24/17 és 24/30.
- A táblázat külön bipolar PLD folytató oldala nem ad Harris `HPL-77216` vagy `HPL-77215` Device File sort; `16H8` keresésre nincs ilyen közvetlen Harris mapping.

**Következmény:** a korábbi 2026-12-04 bejegyzésben szereplő megfogalmazás, amely a Harris `16RC8L` → `P16P8` sort a bipoláris HPL-77216 összehasonlításának közvetlen bizonyítékaként kezelte, túl erős volt. A CMOS sorok ABEL 1.0 Device File támogatást bizonyítanak a megnevezett CMOS HPL eszközökhöz, nem a bipoláris HPL-77216-hoz.

### HPL-77216 gyártói programozási struktúra

A Harris 1984 Bipolar Data Book saját programozási leírása a HPL-77215/216/209 közös programozási mátrixát dokumentálja:
- 8 kimeneti blokk; blokkonként 8 háromállapotú term + egy invert/polaritás sor.
- 2 dedikált kimenet (F0–F1) és 6 kétirányú kimenet (B0–B5).
- 1–7 logikai product term kimenetenként, plusz külön high-impedance vezérlőterm.
- 32 logikai bemeneti változósor (I0–I9 és B0–B5 valódi/komplementer alakjai), valamint a 32. sor az EX-OR/polaritás kiválasztására.
- A HPL-77216 számára külön 64–71 oszlopok vannak fenntartva a 8 kimeneti polaritásfuse számára; a 32. sor csak a HPL-77216 programozásakor használható.
- A polarity fuse ép állapotban nem invertáló kimenetet ad; a fuse kiolvasztása invertál.
- Programozás: 8.5 V tipikus VCCP, 16.5 V tipikus forced output voltage, 100 µs tipikus programming pulse; a gyártói eljárás fuse-onként verify lépést ír elő.

Ez egy jól definiált HPL-77216 programozási mátrix, de az ABEL5 `P16P8.DEV` rekord belső adatszerkezete jelenleg nincs dekódolva, és nincs olyan Data I/O bipolar Wall Chart sor, amely ezt a HPL-77216-tal közvetlenül összekötné. A .DEV fájl rekordhossza önmagában nem bizonyít fuse count-ot vagy kompatibilitást.

Források: [Data I/O 1991 Wall Chart, CMOS PLDs](https://ftpmirror.your.org/pub/misc/bitsavers/test_equipment/dataIO/wall_chart/1991_DIO_Wall_Chart.pdf#page=18); [Data I/O 1991 Wall Chart, Bipolar PLDs folytatás](https://ftpmirror.your.org/pub/misc/bitsavers/test_equipment/dataIO/wall_chart/1991_DIO_Wall_Chart.pdf#page=20); [Harris 1986 Products Guide, CMOS PLDs](https://ftpmirror.your.org/pub/misc/bitsavers/components/harris/1986_Harris_Products_Guide.pdf#page=20); [Harris 1984 Bipolar Data Book, HPL-77216 programozási táblák](https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_Bipolar.pdf#page=138).


## 9. P20X8 – MMI PAL20X8 gyártói ordering-bizonyíték (2026-12-04)

### MMI PAL20X8 – közvetlen gyártói adatkönyv

Az MMI 1981-es *Bipolar LSI Databook*, Fourth Edition (©1981; címlapon 1982 Databook) a PAL Series 24 táblázatában önálló típusként sorolja fel a **PAL20X8**-at:
- 20 array input;
- 8 registered XOR output;
- 24-pin Series 24 architektúra;
- a Part Number Selection táblázatban a PAL20X8-hoz **J, N** package kódok szerepelnek;
- a gyártói ordering példa kifejezetten **`PAL20X8CJ 883B`**.

A kód mezői a gyártói ábra szerint:
- `PAL20X8` – PAL, 20 array input, XOR-registered output, 8 output;
- `C` – commercial, 0…+75 °C;
- `J` – ceramic DIP;
- `883B` – MIL-STD-883 Method 5004/5005 Level B screening.

**Megerősített, konkrét MMI rendelési példa:** `PAL20X8CJ 883B` (normalizáltan `PAL20X8CJ/883B` csak akkor írható, ha a külön jelölési konvenciót forrás igazolja; a könyv ábrájának pontos alakja szóközös: `PAL20X8CJ 883B`).

A Part Number Selection táblázat a `PAL20X8` típust `J,N` csomagopcióval sorolja fel. A generikus ordering-formátum alapján a `C`/ `M` hőmérsékleti és `J`/`N` package mezők értelmezhetők, de a konkrét egyéb kódokat (pl. `PAL20X8CN`, `PAL20X8MJ 883B`) külön valid-combination példasor nélkül nem emeljük ugyanilyen bizonyosságra.

Forrás: [MMI 1981/1982 Bipolar LSI Databook, Fourth Edition, PAL Series 24, pp. 6-34–6-35](https://bitsavers.trailing-edge.com/components/mmi/_dataBooks/1981_MMI_Biploar_LSI_Databook_4ed.pdf#page=135).

### MMI 1983 PAL Handbook – architektúra és package család

Az MMI 1983 *PAL Handbook*, Third Edition, PAL Input/Output/Function/Performance Chart:
- 20X8: 10 inputs, 8 outputs, 2 programmable I/O, 8 feedback registers;
- AND-OR-XOR registered architecture;
- standard-speed class;
- 24-pin family package table: `NS, JS, F, L` (300-mil plastic SKINNYDIP, ceramic SKINNYDIP, flat pack, leadless carrier a korabeli kódrendszer szerint).

A Handbook ordering legendje megerősíti a kódmezőket: `A` high speed; `-2` half power; `-4` quarter power; `C/M` commercial/military; `N/J/F/L` package family; `883B` MIL-STD-883 Class B. A 20X8 táblázatsora azonban csak standard speed osztályt jelöl, nem igazol PAL20X8A vagy gyorsított PAL20X8 rendelési változatot.

**Következmény:** az MMI régi PAL20X8-hoz az `A` utótag nem vezethető le a gyártói táblázatból. A másodlagos adatbázisokban látott `PAL20X8ACN` és `PAL20X8ACNS` jelölések ezért nem tekinthetők igazolt MMI kombinációknak pusztán a kódolási legenda alapján.

Forrás: [MMI 1983 PAL Handbook, Third Edition, PAL Input/Output Chart és Part Numbering, pp. 1-7, 1-13, 3-3](https://bitsavers.trailing-edge.com/components/mmi/_dataBooks/1983_MMI_PAL_Handbook_3ed.pdf#page=29).

### AMD PAL20X8A – továbbra sincs validált ordering kombináció

Az AMD 1988 PAL Device Data Book a programmer reference guide-ban külön kezeli:
- `PAL20X8A` a PAL20X10A XOR családban;
- `PAL20X8` a régebbi, A nélküli XOR családban.

Ez alátámasztja, hogy a két típust nem szabad összevonni. Az 1988-as kézikönyv tartalomjegyzéke és termékáttekintése a régi `PAL20X8`-at külön listázza; a PAL20X8A családi támogatása a programmer táblázatban szerepel, de a hozzá tartozó konkrét gyártói valid-combinations ordering oldal továbbra sem került elő.

Az AMD 1990 product selector a `PAL20X8A` típust 24NS/JS és 28NL tokcsaládokkal sorolja fel, de ez **nem** valid combinations táblázat. Ezért a `PAL20X8ACNS`, `PAL20X8ACN`, `PAL20X8AML883B` kódok továbbra is csak másodlagos adatbázisban megfigyelt jelölések.

Források: [AMD 1988 PAL Device Data Book](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf#page=107); [AMD 1990 PAL Device Data Book, product selector](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf#page=42).

### Data I/O mapping – Sprague

A Data I/O 1991 Wall Chart CMOS PLD táblázatában Sprague `20XC8`, SPL, DIP24 sor → Data I/O Device File `P20X8`, ABEL 1.1. Ez közvetlen történeti Data I/O mapping, de a Sprague gyártói rendelési kódot vagy azonosítót tartalmazó saját datasheet/ordering page nem került elő. Ezért a `20XC8` gyártói eszközjelölésként szerepel, de további rendelési suffixet nem képezünk belőle.

Forrás: [Data I/O 1991 Wall Chart, CMOS PLDs, p. 18](https://ftpmirror.your.org/pub/misc/bitsavers/test_equipment/dataIO/wall_chart/1991_DIO_Wall_Chart.pdf#page=18).

### P20X8 rendelési kódok státusza

| Gyártó / típus | Kód | Minősítés |
|---|---|---|
| MMI PAL20X8 | `PAL20X8CJ 883B` | **Gyártói ordering-példa; megerősített konkrét kód** |
| MMI PAL20X8 | `PAL20X8`, package J/N | Gyártói part-selection opció; a külön kódok teljes kombinációja nincs egyenként felsorolva |
| MMI PAL20X8 | `PAL20X8CNS`, `PAL20X8CJS` | 1983 package-formátumból képzett jelöltek; külön valid order code példa nincs |
| MMI PAL20X8A | `PAL20X8ACN`, `PAL20X8ACNS` | Másodlagos adatbázis-jelölések; gyártói validáció nincs |
| AMD PAL20X8A | `PAL20X8ACNS`, `PAL20X8ACN`, `PAL20X8AML883B` | Másodlagos adatbázis-jelölések; gyártói validáció nincs |
| Sprague | `20XC8` | Data I/O Wall Chart mapping; konkrét gyártói order suffix nincs |

**P20X8 összegzés:** most már van egy konkrét, elsődleges MMI ordering-példa: `PAL20X8CJ 883B`. Ez a régi MMI PAL20X8, nem AMD PAL20X8A. Az AMD A-változat teljes valid rendelési kombinációja és a Sprague 20XC8 saját ordering suffixe továbbra is nyitott.


### Új keresési kör – AMD military ordering és Sprague 20XC8 (2026-12-04)

**AMD PAL20X8A – új katonai nyom, de nem teljes gyártói validáció**
- A 1988 AMD PAL Device Handbook a PAL20X8A-t a PAL20X10A Series külön tagjaként sorolja fel, külön adatlapoldallal (5-113); a programmer reference guide ugyanezt külön device family-ként kezeli. Ez erős gyártói bizonyíték a típus létezésére és a Data I/O programozói családazonosságra, de a kézikönyv online szövegkinyerése nem adott ki ellenőrizhető teljes ordering-combinations táblát. Forrás: [AMD 1988 PAL Device Handbook](https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf#page=34).
- A DLA MIL-HDBK-983 1996-os táblázata PAL20X8A generic típust kapcsol a 8412906 rajzszámhoz; a TI 1990 cross-reference ugyanezt a 8412906 drawing numbert PAL20X8A-hoz rendeli. Ez katonai szabványosítási kereszthivatkozás, nem AMD rendelési kód. Források: [MIL-HDBK-983, Table II](https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-HDBK-983/hb983.pdf#page=69); [TI 1990 Master Selection Guide](https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1990_TI_Semiconductor_Products_Master_Selection_Guide.pdf#page=344).
- A keresésekben előkerült a PAL20X8AMJS/883B alak. A hozzáférhető NSN/MCRL adatlap azonban a PRGD-PAL20X8AMJS/883B tételt C = Advisory Reference, RNVC 1 = Incomplete Part Number minősítéssel, MMI/AMD CAGE 50364 mellett mutatja. Ez nem igazolja a teljes, gyártó által jóváhagyott rendelési kódot, ezért csak megfigyelt, nem megerősített katonai jelöltként tartható nyilván. A PAL20X8AMJS/883B gyártói validálásához az eredeti AMD/MMI Military PAL Devices ordering táblázat vagy a 8412906 rajz Approved Sources/ordering oldala kell. Forrás: [NSN 5962-21-910-2228 MCRL rekord](https://www.nsndepot.com/NSN/5962-21-910-2228).
- A 1988-as AMD programmer guide PAL20X8A family adapter adatai: Data I/O device family PAL20X8A, adapter 303A-002-V08, generic adapter 303A-011A/B-V01, code 22-36. Ez a programozói támogatás fontos, de nem bizonyít konkrét AMD order code-ot. Forrás: [AMD 1988 PAL Device Data Book, Programmer Reference Guide](https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf#page=104).

**Sprague 20XC8 – negatív eredmény**
- A Data I/O 1991 Wall Chart a Sprague 20XC8, SPL, DIP24 eszközt közvetlenül a P20X8 device file-hoz rendeli, ABEL 1.1 támogatással.
- Több új kulcsszavas keresési útvonalon nem került elő Sprague saját datasheet, gyártói ordering table, CAGE-azonosító vagy a 20XC8-on túli rendelési suffix. A Data I/O Wall Chart maga is csak a 20XC8 típuskódot adja meg.
- Ezért a 20XC8 gyártói eszközjelölésként marad a katalógusban, suffix vagy speed/package variáns kitalálása nélkül. A Sprague ág jelen kutatási körben elsődleges rendelési bizonyíték hiányában lezárva; csak új, konkrét Sprague dokumentum esetén nyitható újra.

**P20X8 összegzés és státusz**
- MMI PAL20X8: PAL20X8CJ 883B továbbra is az egyetlen itt igazolt konkrét gyártói ordering-példa.
- AMD PAL20X8A: a típus és a Data I/O programozói családtámogatás bizonyított; a PAL20X8AMJS/883B katonai alak csak hiányos/advisory nyilvántartási hivatkozás, nem validált OPN.
- Sprague: 20XC8 mapping bizonyított, saját ordering suffix nem található.


## 10. MACH215A – AMD/Lattice order-code ellenőrzés és az „A” utótag (2026-12-04)

Az AMD 1995-ös MACH 1/2/3/4 Family Data Book MACH215 ordering oldalai megerősítik a fizikai eszköz és a rendelési mezők megfeleltetését:
- DEVICE NUMBER 215 = 32 asynchronous output macrocells, 44 pins;
- commercial: `MACH215-12JC`, `MACH215-15JC`, `MACH215-20JC` valid combinations;
- industrial: `MACH215-14JI`, `MACH215-18JI`, `MACH215-24JI` valid combinations;
- J = 44-pin plastic leaded chip carrier; C = commercial; I = industrial.

Forrás: [AMD 1995 MACH 1/2/3/4 Family Data Book, MACH215 industrial ordering](https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/programmable_logic/1995_AMD_MACH_1_2_3_4_Family_Data_Book_and_Design_Guide.pdf#page=173); [Lattice MACH215 Data Sheet, commercial ordering](https://www.latticesemi.com/-/media/LatticeSemi/Documents/DataSheets/MACH/MACH215DataSheet.ashx?la=en#page=4).

A Data I/O ABEL5 belső targetje `MACH215A`, a fizikai modell `MACH215`, a gyártói ordering dokumentumok pedig `MACH215`-öt használnak. Az új keresés a pontos `MACH215A` alakra nem talált AMD/Lattice gyártói rendelési változatot vagy dokumentált „A” suffix-magyarázatot. Ezért az „A” továbbra is **Data I/O targetnév része**, nem toldjuk hozzá a fizikai rendelési kódhoz. A hat fenti MACH215 order code megerősített gyártói valid-combination marad; `MACH215A-...` alakot nem képezünk.

A további MACH110/111/130/131/210/211/220/221/230/231 típusok a MACH család külső családi referenciái, de nem szerepelnek az ABEL5 saját tíz EDU targetje között, ezért nem kerülnek az ABEL5 targetkatalógusba.


## 11. 8412906 PAL20X8A katonai rajz – új archív/OCR nyom (2026-12-04)

### Az eredeti rajz archív rekordja

A Datasheet Archive PAL20X8A keresőoldalán két külön, „Original” OCR rekord található, amelyek a PAL20X8A-hoz tartozó katonai rajz revíziótörténetet indexelik. A kinyert szöveg alapján a rajz revíziói többek között a következőket tartalmazzák:
- „Convert to military drawing format”;
- „Add vendor CAGE 01295”;
- „Changes to Table I”;
- „Delete subgroup 9 from final electrical test parameters”;
- „Add case outline X”;
- „Added four devices 09 to 12”;
- 1987-07-06 dátummal: „Update part numbers for vendor CAGE number 01295”.

Az OCR index a PAL20X8A környezetében együtt említi a `PAL20X8AMJS`, `8412906LA`, `8412906KA`, `TIBPAL20X8-25MJTB` és más PAL20X8A-családbeli azonosítókat. Ez erős nyom arra, hogy a 8412906 rajz Table I-je tartalmazott vendor/device part-number és case-outline információkat. **A teljes PDF-et és az oldal képeit a Supplyframe/Datasheet Archive tracking átirányítási hibája miatt nem sikerült megnyitni**, így az OCR tokenek oszlopkapcsolata és az Approved Sources tábla tényleges tartalma nem ellenőrizhető. Emiatt a `PAL20X8AMJS/883B` továbbra sem kerül confirmed OPN státuszba.

Forrás: [Datasheet Archive – PAL20X8A dokumentumtalálatok és OCR-részletek](https://www.datasheetarchive.com/?q=pal20x8a); [Datasheet Archive – PAL20X8AMJS találatok](https://www.datasheetarchive.com/?q=pal20x8amjs).

### DLA MIL-HDBK-103 – SMD PIN és approved-source állapot

A DLA MIL-HDBK-103H Appendix Section 1 Part I-je három 8412906 variánst sorol fel `PAL20X8A (GEN)` megnevezéssel: `84129063A`, `8412906KA`, `8412906LA`, továbbá a package X változatot `8412906XA` alakban. A táblázat e soraihoz „(NONE)” approved source szerepel, nem TI/AMD vendor.

A 2007-es MIL-HDBK-103AA hivatalos leírása kimondja, hogy a handbook a korábbi SMD/drawing approved-source listát felülírja, és az approved sources list a dokumentum Appendix Section 1 Part I-ben található. A 2011-es MIL-HDBK-103AJ OCR keresési találataiban a 8412906 család továbbra is PAL20X8A (GEN) és „(NONE)” forrással jelenik meg. Ez azt jelenti, hogy a 8412906 variánsokhoz a későbbi DLA listában nem látszik jóváhagyott beszállító; ez **nem cáfolja**, hogy a korábbi rajz revízió Table I-je vendor part-number cross-reference-et tartalmazhatott, de nem bizonyít jelenlegi approved source-t.

Források: [MIL-HDBK-103H, Appendix, PAL20X8A PIN-ek](https://www.navsea.navy.mil/Portals/103/Documents/NSWC_Crane/SD-18/Test%20Methods/MILHDBK103.pdf#page=48); [MIL-HDBK-103AA, 4.4 Approved sources of supply](https://quicksearch.dla.mil/Transient/BBB6CD603B1E4188A8F35FF130F92334.pdf#page=104); [MIL-HDBK-103AJ OCR találat](https://www.datasheetarchive.com/?q=pal20x8a).

### Eredmény és korlát

- **Megtaláltuk a 8412906 eredeti katonai rajz OCR-archív nyomát és revíziótörténetének részleteit**, de a teljes eredeti rajzlapok továbbra sem hozzáférhetők.
- A Table I létezésére és változására közvetlen OCR-bizonyíték van; a teljes Table I sorai és az Approved Sources oldal tartalma nem olvasható ki megbízhatóan.
- A `PAL20X8AMJS` / `PAL20X8AMJS/883B` továbbra is **nem megerősített rendelési jelölt**: a korábban látott advisory/incomplete MCRL rekordot az OCR index önmagában nem emeli gyártói validációvá.
- A `8412906KA/LA/XA` rajz-PIN variánsok nem azonosak AMD kereskedelmi OPN-ekkel; ezeket rajz-PIN-ként kell kezelni.


### 8412906 – új elérési útvonalak ellenőrzése (2026-12-04, folytatás)

A Datasheet Archive PAL20X8A és PAL20L10AMJS találati oldalait külön is megnyitottuk. A két, külön indexelt „Original” OCR rekord azonos 1987-07-06 revíziószöveget tartalmaz, és a második rekordban a `PAL20X8AMJS`, `8412906LA`, `8412906KA` tokenek is láthatók. A rekord PDF-hivatkozása azonban mindkét oldalon Supplyframe tracking URL-re mutat; a közvetlen megnyitási kísérlet „not accessible” hibával végződik. A teljes scan letöltési útvonala tehát jelenleg nem hozzáférhető, nem pusztán az OCR-keresőoldal hiányzik.

Újabb domain-szűkített keresés a DLA Quicksearch/landandmaritimeapps, ASSIST, Bitsavers és Internet Archive irányában nem adott a 8412906 rajz teljes PDF-jére mutató új példányt. A keresési találatok közt ismét megjelentek a korábban ismert kereszthivatkozások, ezeket nem tekintjük új bizonyítéknak.

**Következtetés:** az 1987-07-06 revízió OCR-nyoma és a Table I módosításának ténye megerősített; az olvasható Table I sorok, a teljes ordering oszlopok és az Approved Sources lap továbbra sem áll rendelkezésre. A `PAL20X8AMJS/883B` státusza változatlanul nem megerősített. A 8412906 rajz keresése nyitva marad, de a jelenlegi Datasheet Archive/Supplyframe és keresőindex útvonalakat nem érdemes újra megismételni.


### 8412906 – független történeti tárak újabb ellenőrzése és runtime-próba előkészítése (2026-12-04)

Az új keresési körben a DTIC, HathiTrust/WorldCat/Google Books katalógusnyomok, Navy/DLA domainre szűkített keresések és általános, 8412906 + CAGE 01295 + PAL20X8A kombinációjú keresések nem adtak a korábban azonosított OCR rekordoktól független, teljes rajzpéldányt vagy olvasható Table I/Approved Sources lapot. A találatok közt ismét megjelentek a korábban ismert kereszthivatkozások, illetve irreleváns azonosítószám-egyezések; ezek nem új bizonyítékok.

A rajz teljes példánya továbbra sincs meg. A `PAL20X8AMJS/883B` nem megerősített, és nem emelhető confirmed OPN státuszba az OCR-tokenekből.

#### DOS-os ABEL5 runtime-próba – végrehajtás előtti ellenőrzőlista

1. **Környezet rögzítése:** DOS 6.22 VM; ABEL könyvtár és `D:\APPS\ABEL\LIB5` elérhetősége; `ABEL5DEV` és PATH ellenőrzése; ABEL5 verzió/build és szabad memória/disk rögzítése. A futtatási naplóba kerüljön a VM snapshot/konfiguráció azonosítója.
2. **Tiszta tesztkönyvtár:** külön munkamappa, benne egyszerű, saját ABEL források; minden korábbi `.TT1/.TT2/.TT3/.SEL/.FIT/.DOC/.JED` törlése; eredeti `LIB5` és programfájlok változatlanul hagyása.
3. **PAL útvonal kontrollteszt:** az ABEL5 menüből válassz egy saját `.DEV`-vel alátámasztott egyszerű PAL targetet (pl. P16L8); Compile → Optimize → Fit/PartMap a menü által támogatott módon; rögzítsd a kilépési kódokat, létrejött `.TT1`, `.TT2`, `.TT3`, `.SEL`, `.FIT`, `.DOC`, `.JED` fájlokat, fájlméreteket és képernyőüzeneteket. A `.JED` létezése önmagában még nem elég: ellenőrizd a JEDEC fejlécet, fuse-count és checksum mezőket, ha értelmezhetők.
4. **MACH215A útvonal:** külön másolatban, `MACH215A` targettel és a MACH215 SmartPart/Fitter telepítettségének előzetes ellenőrzésével; Compile → Optimize → SmartPart Fit → PartMap/PLDmap → JEDEC-szimuláció. Rögzítsd, hogy a `FITMACHA`/MACH Fitter ténylegesen betöltődik-e, milyen `.FIT`/`.TT3`/`.DOC`/`.JED` keletkezik, és a fitter hibáit. Ne feltételezd, hogy a sima `ABEL5BAT.BAT` batch-lánc meghívja a MACH Fit-et.
5. **Kimenet hitelesítése:** `.JED` nem üres; JEDEC STX/ETX és fuse-count/checksum ellenőrzés; ha rendelkezésre áll, JEDSIM visszaolvasási/szimulációs eredmény és a gyártói eszközmodellhez tartozó pin/fuse megfelelés rögzítése. Bináris/opaque állományt ne értelmezzünk találgatással.
6. **Reprodukálhatóság:** minden parancs, menüpont, fájlnév, méret, dátum/idő, képernyőüzenet és hash rögzítése; a sikertelen próbát is meg kell őrizni. Csak a ténylegesen sikeres target/output kombináció kapjon runtime-confirmed státuszt.

Ez ellenőrzőlista, nem végrehajtási eredmény: jelen körben DOS-os futtatás nem történt.


### 8412906 – új katalógus-adatbázis nyom, de nem rajzpéldány (2026-12-04)

Új, korábban nem használt indexforrásként az NSNLookup FSG 59/44 oldala keresőindexben `8412906KA` bejegyzést mutat egy 1986. március 21-i dátumú `5962-01-228-8087` digitális mikroáramkör-NSN környezetében. Az oldal közvetlen megnyitása nem sikerült, a rekord oszlopai és eredeti forrása ezért nem ellenőrizhetők. Ez másodlagos, indexelt kereszthivatkozás; nem azonosítja a 8412906 rajz Table I-jét, nem ad gyártói rendelési kódot, és nem bizonyít approved source-t. A 8412906 teljes scanjének keresésében nem tekinthető előrelépésnek.

A célzott új keresésekben NARA/Library of Congress/WorldCat jellegű katalóguslekérdezések sem adtak független rajzpéldányt. A `PAL20X8AMJS/883B` továbbra sem megerősített.

## 18. 8412906KA – FLIS/MCRL státusz pontosítása (2026-12-04)

Az NSN Depot részletes FLIS/MCRL rekordja a 5962-01-228-8087 NSN alatt felsorolja a 8412906KA referenciát. A rekordmezők szerint RNCC 5 = Replaced/Discontinued, RNVC 9 = No Longer Used; a CAGE 67268 DLA Land and Maritime, nem a 8412906 OCR-revízióban említett gyártói CAGE 01295. A NIIN létrehozási dátuma 1986-03-21. Az NSNLookup FSG 59/44 keresőindexe ugyanezt az NSN/8412906KA kapcsolatot mutatja.

Ez a rekord a rajz-PIN hivatkozás történeti logisztikai használatát támasztja alá, nem gyártói OPN-t, nem a Table I sorait és nem Approved Sources listát. Nem szabad összekeverni a DLA CAGE 67268-at az OCR-ben szereplő 01295 gyártói CAGE-dzsel. A PAL20X8AMJS/883B változatlanul nem megerősített.

Források: [NSN Depot – 5962-01-228-8087, MCRL/FLIS](https://www.nsndepot.com/NSN/5962-01-228-8087); [NSNLookup – FSG 59/44 index](https://www.nsnlookup.com/fsg-59/44).

## 19. PAL20X8A – AMD 1988 Handbook és ordering-korlát (2026-12-04)

Az AMD 1988 PAL Device Handbook Bitsavers-példányában a PAL20X10A Series tartalomjegyzéke a PAL20X8A-t külön adatlapként sorolja (5-113). A handbook architektúra-összefoglalója 24-pin TTL típusként, 8 regiszterrel, XOR kimeneti logikával, 22,2 MHz fMAX és 180 mA standby ICC értékkel mutatja. Ez gyártói típus-/architektúra-bizonyíték, nem rendelési kombináció.

Külön ellenőrzött AMD ordering adatlap (PAL20R8 Family, Publication 16490D, 1996-02) Valid Combinations táblája csak PAL20L8, PAL20R8, PAL20R6 és PAL20R4 típusokat tartalmaz. Ez a tábla nem alkalmazható a PAL20X8A-ra; a PAL20R8 család suffixei/package kombinációi nem vihetők át.

A PAL20X8A gyártói valid-combinations rendelési táblája továbbra sincs meg. A PAL20X8AMJS/883B nem megerősített marad. A 8412906 teljes rajz, Table I és Approved Sources oldal sem került elő ebben a körben.

Források: [AMD 1988 PAL Device Handbook, Bitsavers](https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf); [AMD PAL20R8 Family ordering data sheet, Publication 16490D](https://docs.rs-online.com/0824/0900766b80020d25.pdf).

## 20. PAL20X8A – 1988 AMD Data Book keresztellenőrzés (2026-12-04)

A Bitsavers külön 1988 AMD PAL Device Data Book-példánya (a Handbooktól külön kötet) megerősíti, hogy a PAL20X8A a PAL20X10A Series része, külön adatlapja a 5-113. oldalon van. A kötet programmer-reference táblái a PAL20X8A-hoz Data I/O 24-pin adaptert 303A-002-V08, generic adaptert 303A-011A/B-V01, programozói kódot 22-36 rendelnek. Ez programozói támogatási bizonyíték, nem rendelési kód/valid combination.

Az 1988 Data Book általános termékáttekintő táblázata a PAL20X8 (A nélküli) nevet is mutatja; a részletes 5-113 tartalomjegyzék viszont egyértelműen PAL20X8A-t sorol fel. A családnevet ezért a részletes datasheet index alapján kell kezelni, nem az összefoglaló rövidített listájából.

A 1990 AMD PAL Device Data Book PAL20R8 APL ordering táblája nem alkalmazható a PAL20X8A-ra. A PAL20X8A valid-combinations gyártói táblázatát ebben a körben sem találtuk. A PAL20X8AMJS/883B nem megerősített marad.

Források: [AMD 1988 PAL Device Data Book, Bitsavers](https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf); [AMD 1988 PAL Device Handbook](https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf); [AMD 1990 PAL Device Data Book](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf).

## 21. PAL20X8A – 1988 AMD Data Book független archív példány (2026-12-04)

A külön 1988 AMD PAL Device Data Book egy másik archív tárolási helyen is ellenőrizve: ftpmirror.your.org/pub/misc/bitsavers/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf. Ez nem új gyártói kiadás, hanem az AMD eredeti kötetének külön archív tükörpéldánya.

A Programmer Reference Guide 24-pin PAL20X10A Exclusive OR család táblázata a PAL20X8A sort is tartalmazza:
- P/T adapter: 303A-002-V08
- Generic adapter: 303A-011A/B-V01
- Data I/O code: 22-36

Ez erős, közvetlen programozói támogatási bizonyíték. Nem fizikai valid-combinations/ordering tábla, ezért nem alapoz meg új OPN-t. A PAL20X8A gyártói valid ordering kombinációi továbbra sincsenek igazolva; a PAL20R8 APL kombinációi nem alkalmazhatók. A PAL20X8AMJS/883B nem megerősített.

A 8412906 teljes rajzához a mostani keresési körben új, ellenőrizhető teljes elsődleges példány vagy új, független Table I/Approved Sources scan nem került elő.

Forrás: [AMD 1988 PAL Device Data Book – külön archív tükörpéldány, Programmer Reference Guide, 3-86](https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf).

## 22. 8412906 – TI military obsolete-device bulletin (2026-12-04)

Új, a korábban ellenőrzött 1990-es TI Master Selection Guide-tól különálló TI-hostolt dokumentum: a TI Military Obsolete Devices Newsbrief listája (ti.com.cn/pdfs/hirel/mltry/obsolete.pdf, PDF 36. oldal / kereshető szöveg 3449–3452. sor). A 8412906 sort így adja meg: package/PIN variánsok LA, KA, XA; eszközmegjelölés „20X8-25”; lehetséges beszállítók AMD/MMI; dátumkód 900601.

Ez hasznos, független TI-dokumentumbeli megerősítés arra, hogy a 8412906-hoz három rajz-PIN variáns (LA/KA/XA) és AMD/MMI beszerzési forrásmegjelölés társult. Nem közli a teljes gyártói ordering suffixet, nem helyettesíti a 8412906 Table I vagy Approved Sources oldalát, és nem bizonyít konkrét PAL20X8AMJS/883B OPN-t. A PAL20X8A valid gyártói ordering kombinációi továbbra sincsenek meg; PAL20X8AMJS/883B nem megerősített.

Forrás: [Texas Instruments – Military Obsolete Devices Newsbrief, 36. oldal](https://www.ti.com.cn/pdfs/hirel/mltry/obsolete.pdf#page=36).


## 23. MACH215 – 1994/1995 AMD ordering-táblák összevetése (2026-12-04)

Az AMD 1994-es *MACH 1 and 2 Family Data Book* és az AMD 1995-ös *MACH 1, 2, 3, and 4 Family Data Book* külön elsődleges gyártói kiadásként tartalmazza a MACH215 rendelési oldalait. Mindkettő ugyanazt a hat valid kombinációt adja meg:

| Üzemi osztály | Sebesség | Valid rendelési kód | Tokozás |
|---|---:|---|---|
| Commercial | 12 ns | `MACH215-12JC` | PLCC44 |
| Commercial | 15 ns | `MACH215-15JC` | PLCC44 |
| Commercial | 20 ns | `MACH215-20JC` | PLCC44 |
| Industrial | 14.5 ns | `MACH215-14JI` | PLCC44 |
| Industrial | 18 ns | `MACH215-18JI` | PLCC44 |
| Industrial | 24 ns | `MACH215-24JI` | PLCC44 |

A rendelési kódmezők mindkét kiadásban: `MACH` = Macro Array CMOS High-Speed; `215` = 32 asynchronous output macrocells, 44 pins; `J` = 44-pin plastic leaded chip carrier (PL 044); `C` = commercial; `I` = industrial; a kötőjel utáni szám a tPD sebességosztály.

**Új történeti pontosítás:** az 1994-es AMD kiadás a commercial tartományt 0…+75 °C-ként adja meg, az industrial tartományt −40…+85 °C-ként. Az 1995-ös AMD kiadás a commercial határt 0…+70 °C-ra módosítva közli, az industrial tartomány változatlanul −40…+85 °C. Ez kiadás/revízió szerinti adatlapkülönbség; a hat valid kód ettől nem változik.

A két AMD kiadás egyaránt kizárja, hogy a fizikai rendelési kódba `A` suffixet illesszünk: a `MACH215A` az ABEL5 targetnév, a gyártói fizikai típusnév és valid OPN `MACH215...`. A kereskedői listákon előforduló összefűzött alakok, például `MACH215-12JC-14JI`, nem szerepelnek a gyártói valid-combination táblában, ezért nem emelhetők önálló valid rendelési kódként a katalógusba.

A 1994-es kiadás termékválasztója a MACH215-öt aszinkron MACH eszközként, 44 pin / 64 macrocella / 1500 PLD gate / 38 bemenet / 32 kimenet / 64 flip-flop jellemzőkkel mutatja. Ez összhangban van az ABEL5 `MACH215A` modell fizikai MACH215 megfeleltetésével. Más MACH családtagok továbbra sem kerülnek az ABEL5 EDU targetlistába, mert az EDU saját targetindexe csak MACH215A-t tartalmaz.

Források: [AMD 1994 MACH 1 and 2 Family Data Book, MACH215 ordering, pp. 154–155](https://www.bitsavers.org/components/amd/programmable_logic/1994_AMD_MACH_1_and_2_Family_Data_Book.pdf#page=162); [AMD 1995 MACH 1/2/3/4 Family Data Book, MACH215 ordering, pp. 1-164–1-165](https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/programmable_logic/1995_AMD_MACH_1_2_3_4_Family_Data_Book_and_Design_Guide.pdf#page=172).


## 24. PAL20X8A – AMD 1990 termékválasztó és ordering-ellenőrzés (2026-12-04)

Az AMD 1990 *PAL Device Data Book* újraellenőrzött, teljes kötetében a PAL20X8A a `PAL20X10A Series` részeként szerepel. A termékválasztó (nyomtatott 2-7. oldal) külön sorban adja meg:
- típus: `PAL20X8A`;
- tokozási családcsoport: `24NS, JS, 28NL` (a sorozat közös oszlopa; önmagában nem bizonyítja, hogy minden csomag minden altípushoz elérhető);
- TTL, 10 array input, 2 combinatorial I/O, 8 registered XOR output;
- 3/4 product term/output;
- 30 ns tPD, 22.2 MHz fMAX, 180 mA ICC.

A kötet tartalomjegyzéke a PAL20X8A-t külön datasheet-tagként sorolja a 2-188 oldalon. Az AMD 1990-es PAL20R8 kereskedelmi és APL valid-combinations táblái azonban csak PAL20L8/R8/R6/R4 eszközökre vonatkoznak; a PAL20X8A-ra nem alkalmazhatók. A `PAL20X10A C NS STD` ordering-példa a sorozatcím alatt szereplő példa, nem PAL20X8A-ra szóló valid combination.

**Következtetés:** új elsődleges AMD-típus-/architektúra- és sorozatszintű tokozási bizonyíték van, de a PAL20X8A konkrét valid OPN-je továbbra sincs igazolva. A `PAL20X8AMJS/883B`, `PAL20X8ACNS` és más másodlagos adatbázis-stringek nem emelhetők confirmed státuszba. A National Semiconductor saját 24-pin XOR PAL adatlapja nem használható AMD/MMI rendelési kód bizonyítékaként.

Forrás: [AMD 1990 PAL Device Data Book, PAL Device/Sequencer/FPGA Menu, printed p. 2-7](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf#page=42); [AMD 1990 Data Book, contents, PAL20X10A Series / p. 2-188](https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf#page=38).


## 25. P20X8 – új független forráshelyek ellenőrzése (2026-12-04)

A mostani körben új, célzott keresések futottak a `8412906`, `8412906LA`, `PAL20X8A`, `PAL20X8ACN`, `PAL20X8AMJS`, `Table I`, `Approved Sources` és `Valid Combinations` kifejezésekkel. Nem került elő a korábbi Datasheet Archive/Supplyframe, DLA handbook, TI cross-reference, ASSIST, Bitsavers vagy Internet Archive útvonalaktól függetlenül hozzáférhető, teljes 8412906 rajz-PDF/scan, olvasható Table I/Approved Sources oldal, illetve PAL20X8A-specifikus AMD/MMI valid-combinations tábla.

A keresőindex újra felszínre hozta az MMI 1986 LSI Data Book PAL20X8A rekordját, de maga a dokumentum nem volt elérhető/ellenőrizhető; ez legfeljebb további archív lelőhelynyom, nem ordering-bizonyíték. A Datasheet Archive OCR-tokenek és a kereskedői/alkatrész-adatbázisokban látott `PAL20X8ACN`, `PAL20X8ACNS`, `PAL20X8AML883B` alakok változatlanul nem igazolnak gyártói valid kombinációt.

**Státusz változatlan:** a régi MMI `PAL20X8CJ 883B` példa igazolt a base PAL20X8-ra; AMD PAL20X8A konkrét valid OPN nincs igazolva; `PAL20X8AMJS/883B` nem megerősített. A 8412906 teljes rajza, Table I és Approved Sources továbbra is hiányzik. A kilenc lezárt ABEL5 EDU targetet nem nyitjuk újra; jelenleg nincs másik nyitott target.

Új keresési forrásindexek: [Datasheet Archive – PAL20X8A találatok](https://www.datasheetarchive.com/?q=pal20x8a); [Datasheet Archive tükörindex – PAL20X8 találatok](https://lb-pub.se.aws.datasheetarchive.com/?q=pal20x8). Ezek nem helyettesítik az elsődleges dokumentumot.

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


## 2026-12-04 – P20X8: teljes TI D2920 adatlap és közvetlen 8412906 ordering-index sorok

A Bitsavers/Computer History archívumban elérhető, TI által kiadott *1988 Programmable Logic Data Book* (copyright 1988, Texas Instruments) teljes D2920 adatlapcsaládja a 2-115–2-125. oldalakon szerepel. A fejléc kifejezetten felsorolja a TIBPAL20X8-25M és TIBPAL20X8-20C típusokat; a D2920 jelölés: October 1985 – revised December 1987. A 2-117. oldalon a TIBPAL20X8-25M / TIBPAL20X8-20C közös típusfejléce, a 2-120. oldalon a logikai rajz és a pin-azonosítás, a 2-123–2-124. oldalakon a kapcsolási jellemzők és programozási információk találhatók. Ez elsődleges TI adatkönyvi bizonyíték, nem pusztán másodlagos OCR-index.

A 1990 TI Master Selection Guide alfanumerikus indexének most már közvetlenül olvasható táblázatsorai (nyomtatott 1-75. oldal, PDF #page=82) egyértelműen megadják az egyedi megfeleltetéseket:
- TIBPAL20X8-25MFKB → 8412906XA (FK csomag)
- TIBPAL20X8-25MJTB → 8412906LA (JT csomag)
- TIBPAL20X8-25MWB → 8412906KA (W csomag)
- TIBPAL20X8-20C → nincs 8412906 rajz-PIN megadva; commercial kód.

Ez felülírja a korábbi óvatos megjegyzést, amely a 8412906KA-t az OCR-sorcsoport bizonytalansága miatt nem rendelte biztosan a TIBPAL20X8-hoz: a teljesen kinyert táblázat 13432–13434. sorai közvetlenül tartalmazzák mindhárom OPN→PIN kapcsolatot.

A TI 1988-as adatkönyv általános PAL ordering fejezete (1-12. oldal) megadja a package kódok értelmét: JT = 24-pin, 300-mil ceramic DIP; FK = ceramic chip carrier; W nem szerepel az itt látható általános példalistában, de a 1990 Guide és az ismert TI katonai newsbrief együtt a 8412906KA W-csomagú alakját közvetlenül azonosítja. A 20X8 tényleges pin assignment rajz megjegyzése JT/NT csomagokra vonatkozik; a military FK/W pinout külön ellenőrzését nem helyettesíti.

Források:
- TI, *1988 Programmable Logic Data Book*, D2920, pp. 2-115–2-125: https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf#page=136
- TI, *1990 Semiconductor Products Master Selection Guide*, alfanumerikus index, p. 1-75: https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1990_TI_Semiconductor_Products_Master_Selection_Guide.pdf#page=82

Korlát: ez a TI D2920 adatlap és a TI saját ordering-indexe megerősíti a három TIBPAL20X8 rendelési kódot és rajz-PIN kapcsolatot. Nem bizonyít AMD/MMI PAL20X8A rendelési kombinációt, és nem helyettesíti a 8412906 katonai rajz teljes Table I / Approved Sources oldalát.


## 2026-12-04 – P20X8: DLA Quick Search és AMD/MMI ordering-kontroll

### 8412906 – új, hivatalos DLA indexpéldányok

A DLA ASSIST/Quick Search nyilvános, hivatalos tárából két, a korábban vizsgált 103H/103AA kiadásoktól eltérő történeti MIL-HDBK-103 példányban ellenőrizhető a 8412906 PIN-család:
- MIL-HDBK-103D (2002 körüli kiadás): 84129063A, 8412906KA, 8412906LA, 8412906XA mindegyike PAL20X8A (GEN); Approved Source mező (NONE).
- MIL-HDBK-103E (2004-es kiadás): ugyanez a négy PIN PAL20X8A (GEN) megnevezéssel, Approved Source (NONE) értékkel.
Források: DLA ASSIST Quick Search, HB103D: https://quicksearch.dla.mil/Transient/ED7C3CF1451F4FF9B095187A8809EF5A.pdf#page=63 ; HB103E: https://quicksearch.dla.mil/Transient/BBB6CD603B1E4188A8F35FF130F92334.pdf#page=104

Ezek hivatalos DLA index-/approved-source listák, nem az eredeti 8412906 rajz. Megerősítik, hogy ezekben a kiadásokban nincs felsorolt approved source a PAL20X8A generic PIN-ekhez; nem adják meg a rajz Table I teljes tartalmát, a TI/AMD/MMI konkrét gyártói kereszthivatkozásait vagy a korábbi revíziók Table I változásait.

A DLA hivatalos MilSpec/ASSIST dokumentációja a szabványos mikroáramkör-rajzokhoz és az approved-source adatbázishoz vezet, de a jelen keresési körben a 8412906 eredeti, teljes rajz-PDF-je és Table I/Approved Sources lapja nem volt elérhető nyilvános találatként. A teljes rajz ezért továbbra is hiányzó bizonyíték.

### AMD/MMI PAL20X8A – ordering tábla pontos határa

A Bitsaversen elérhető AMD 1990 PAL Device Data Book TOC-ja a PAL20X8A-t a PAL20X10A Series alatt sorolja fel (nyomtatott p. 2-188). A termékválasztó táblázat külön sort ad neki: 10 bemenet, 2 kombinációs I/O, 8 regiszteres XOR kimenet, 3/4 product term/kimenet, 24NS/JS és 28NL közös sorozat-tokozási csoport. Ez termék-/architektúra- és package-családadat, nem valid rendelési kombináció.

A könyvben megnyitott MMI APL Valid Combinations táblázat a nyomtatott 2-114–2-115. oldal környezetében kifejezetten a PAL20R8 Family lábléc alatt áll; sorai PAL20L8, PAL20R8, PAL20R6 és PAL20R4. Ezt nem szabad PAL20X8A-ra átvinni. A PAL20X8A külön adatlapcsoportjához a jelen példányban nem találtunk saját, PAL20X8A-t megnevező valid-combinations táblát vagy konkrét rendelési sort.

A korábbi PAL20X8AMJS/883B jelölés ezért továbbra sem confirmed. A 1990-es AMD könyv általános APL ordering-formátuma és a PAL20R8 valid kombinációs táblája nem bizonyítja ezt a PAL20X8A-ra.

Források:
- AMD, 1990 PAL Device Data Book, PAL20X8A product selector/TOC: https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf#page=150
- A PAL20R8 Family MMI APL ordering/valid-combinations szakasz: ugyanott, nyomtatott pp. 2-114–2-115; parsed lines 12639–12730.
- DLA ASSIST/Quick Search hivatalos kereső: https://quicksearch.dla.mil/qsSearch.aspx ; DLA MilSpec lista és letöltési index: https://landandmaritimeapps.dla.mil/programs/MilSpec/ListDocs.aspx?BasicDoc=MIL-HDBK-103

Következtetés: új, független, hivatalos DLA indexkiadások megerősítik a 8412906 generic PIN-ek approved-source hiányát, de az eredeti rajz Table I-t nem pótolják. PAL20X8A AMD/MMI valid OPN továbbra sincs igazolva; a PAL20X8AMJS/883B nem megerősített.


## 2026-12-04 – P20X8: új keresési útvonalak, új elsődleges ordering-bizonyíték nélkül

A mostani, új keresési körben külön exact-string keresésekkel vizsgáltam a 8412906 teljes rajzát (Table I, Approved Sources), valamint a PAL20X8A-specifikus AMD/MMI valid ordering táblát. Nem került elő olyan új, függetlenül hozzáférhető elsődleges dokumentum, amely a teljes 8412906 rajzoldalt vagy PAL20X8A saját valid-combinations/ordering sorát olvashatóan tartalmazná. A keresőindex ismét felmutatja az MMI 1986 LSI Data Book háromoldalas PAL20X8A rekordját, de ez továbbra is csak katalógus-/keresőindex-rekord; a dokumentum tartalma és ordering táblája nem ellenőrizhető. Ezt nem kezeljük bizonyítékként.

A találatok között látható AMD 1990 PAL20X10A Series adatlap és a korábban ellenőrzött DLA/TI kereszthivatkozások nem jelentenek új PAL20X8A ordering bizonyítékot; a PAL20R8 family táblája továbbra sem alkalmazható a PAL20X8A-ra. Nem keletkezett új megerősített OPN, a PAL20X8AMJS/883B státusza változatlanul nem confirmed. A kilenc lezárt ABEL5 EDU target nem nyílt újra.

## 2026-12-04 – P20X8: új, független archívumkeresési kör

Új keresési körben a 8412906 + PAL20X8A + Table I/Approved Sources kifejezéseket, valamint a Monolithic Memories 1986 LSI Data Book / PAL20X8A kombinációkat új, általános webes és archívum-orientált keresési útvonalakon vizsgáltam. Nem került elő a DLA/TI/Datasheet Archive útvonalaktól független, hozzáférhető teljes 8412906 rajz vagy PAL20X8A-specifikus MMI ordering oldal. A találatokban megjelenő MMI 1986 LSI Data Book rekord továbbra is csak indexszintű adat; a teljes háromoldalas dokumentum nem volt elérhető ellenőrzésre. A 8412906-ra vonatkozó általános keresési találatok nem tartalmazták a teljes rajz Table I és Approved Sources lapját. Új OPN nem került fel, a PAL20X8AMJS/883B nem confirmed. A kilenc lezárt ABEL5 EDU target változatlan.

## 2026-12-05 – P20X8: alternatív könyvtári katalógusok ellenőrzése

Új körben külön könyvtári/gyűjteményi metaadat-keresések történtek a Monolithic Memories *1986 LSI Data Book* PAL20X8A-oldalához és a 8412906 katonai rajzhoz (WorldCat, HathiTrust, Internet Archive, Google Books, WorldRadioHistory és további exact-title/rajzszám kombinációk). Ezekből nem került elő ellenőrizhető katalógusrekordhoz kötött teljes példány, letölthető scan vagy független rajzpéldány. A keresési találatok ismét a korábban ismert Datasheet Archive rekordokra terelődtek; ezeket kizártuk, és nem tekintjük új bizonyítéknak. Nem került elő 8412906 Table I/Approved Sources oldal, és nem került elő olvasható MMI 1986 PAL20X8A ordering adatlap. Új OPN-t nem vettünk fel; PAL20X8AMJS/883B továbbra sem confirmed. A kilenc lezárt ABEL5 EDU target változatlanul lezárt. DOS/runtime vizsgálat nem történt és nem része ennek a kutatási körnek.


## 2026-12-05 – Stanford University Libraries: új fizikai példány-nyom az MMI 1986 adatkönyvhöz

Új, korábban nem azonosított egyetemi gyűjteményi rekord került elő: Stanford University Libraries, Department of Special Collections, Steven E. Barryte Semiconductor and Computer Industries collection, **M1139**, Box 11, Folder 17. A hivatalos finding aid a doboz/mappa tartalmában név szerint felsorolja a „Monolithic Memories: LSI Data Book, 7th Edition 1986” kiadványt (a kapcsolódó mappában a Monolithic Memories Bipolar LSI Data Book 1980 és egy 1985-ös adatlap is szerepel). Forrás: https://cdn.calisphere.org/data/13030/j6/tf587004j6/files/tf587004j6.pdf#page=5 ; leírás: https://oac.cdlib.org/findaid/ark:/13030/tf587004j6 . A finding aid szerint a gyűjtemény a Stanford Green Library Special Collections részlegén található, a hozzáférés korlátozott, legalább 24 órás előzetes bejelentkezést igényel; online digitális tétel nincs feltüntetve. Kapcsolatként a finding aid a Special Collections telefonszámát (+1 650 725-1022) és a speccollref@stanford.edu címet adja meg. Ez **új és konkrét levéltári lelőhely**, amelyből az 1986-os kötet fizikai megtekintése vagy külön reprodukciós kérés kezdeményezhető; azonban a PAL20X8A oldal tartalma, oldalszáma, ordering mezői jelenleg nincsenek ellenőrizve, mert a finding aid csak a kötet meglétét igazolja.

A 8412906 katonai rajzhoz ebben a körben nem került elő új egyetemi/technikai archívumi leltári rekord vagy letölthető teljes példány. A korábban ismert DLA/TI/Datasheet Archive útvonalakat nem használtuk új bizonyítékként. Új gyártói OPN nem került fel; PAL20X8AMJS/883B továbbra sem confirmed. A P20X8 fizikai rendelésikód-kérdés nyitva marad, és a kilenc lezárt ABEL5 EDU target változatlan.


## 2026-12-05 – Stanford M1139: célzott reprodukciós útvonal igazolva

A Stanford University Libraries hivatalos Special Collections másolatkérési szabályzata alapján a M1139 gyűjtemény Box 11, Folder 17 alatt leltározott *Monolithic Memories: LSI Data Book, 7th Edition* (1986) példányához célzott digitális másolat kérhető. A Special Collections PDF-szkennelést és nagy felbontású TIFF-et is kínál; dokumentumokból egy kérésben legfeljebb 100 oldal szkennelhető, a törékeny anyagokat visszautasíthatják, teljes könyv vagy annak jelentős része nem másolható automatikusan. Kérelem/érdeklődés: specialcollections@stanford.edu. Hivatalos szabályzat: https://library.stanford.edu/special-collections-request-copies ; kezelési és reprodukciós korlátok: https://library.stanford.edu/special-collections-policies . A fizikai példány leltári bizonyítéka: Stanford M1139 finding aid, Box 11 Folder 17, https://cdn.calisphere.org/data/13030/j6/tf587004j6/files/tf587004j6.pdf#page=5 . A PAL20X8A-adatlap pontos oldalszáma még nincs megállapítva; ezért célzott kérésben a könyvcímet, kiadást és a PAL20X8A/PAL20X8A Series 24 adatlapot kell megadni, és a könyvtár segítségét kérni a lapok azonosításához. Ez hozzáférési/reprodukciós útvonal, nem a PAL20X8A ordering tartalmának bizonyítéka.

Kiegészítő bibliográfiai nyomként egy Curtiss-Wright/DY-4 SVME-122 technikai kézikönyv referencialistája is felsorolja az MMI 1986 LSI Data Book 7. kiadását és az 1986-os MMI Programmable Logic Handbook 5. kiadását (https://www.artisantg.com/info/dy_4_svme_122_manual.pdf#page=17). Ez a kiadvány korabeli műszaki felhasználását igazolja, de nem bizonyít könyvtári példányt vagy hozzáférhető PAL20X8A-adatlapot.

A 8412906 rajzhoz ebben a körben nem került elő új, független egyetemi, katonai vagy vállalati archívumi leltári rekord, teljes rajzpéldány, Table I vagy Approved Sources oldal. Az új keresési találatok közt felbukkanó, korábban ismert DLA/TI és Datasheet Archive rekordokat nem használtuk új bizonyítékként. Új gyártói OPN nem került fel; PAL20X8AMJS/883B továbbra sem confirmed. A kilenc lezárt ABEL5 EDU target változatlan.


## 2026-12-05 – P16P8: MMI PAL16P8A adatlap és Altera EP320 kereszt-referencia

### MMI PAL16P8A – közvetlen gyártói család- és teljesítményadat

Az MMI *LSI Databook*, Sixth Edition (1985) 20/24-pin PAL/HAL táblázata a `*16P8` generikus típust 20 lábú eszközként sorolja fel, a **PAL16P8A** és HAL16P8A jelölésekkel, „And-Or Array with Programmable Polarity” leírással. A táblázat package mezője `N, J, L, NL`. A következő, Fast PAL/HAL Series 20A adatlap (nyomtatott p. 5-30) a PAL16P8A-t a 16L8A/16R8A/16R6A/16R4A és 16RP8A/16RP6A/16RP4A eszközökkel együtt tárgyalja. A PAL16P8A-ra közölt switching adatok: input-to-output tPD max. 30 ns katonai és 25 ns commercial; output enable/disable adatok külön táblázatban. Ez az adatlap közvetlenül alátámasztja a 20-pin PAL16P8A családazonosítást és a gyors változat teljesítményosztályát.

**Fontos típuselhatárolás:** a PAL16P8A kombinációs, programozható polaritású eszköz; a PAL16RP8A külön, regiszteres eszköz. Az RP8A adatlapját és rendelési példáját nem szabad a P16P8 targetre átvinni.

A gyártói kiadvány általános ordering-formátuma ismert, de a jelenleg elérhető 1985-ös táblázat nem ad PAL16P8A-specifikus, teljes valid-combinations sort. Ezért a `PAL16P8ACN`, `PAL16P8ACNL` jelölések továbbra is csak candidate/observed státuszúak; nem emeljük confirmed rendelési kóddá őket.

Forrás: MMI, *LSI Databook*, Sixth Edition (1985), nyomtatott pp. 5-18 és 5-30: https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf (a PAL16P8A táblázat és a Fast PAL/HAL Series 20A adatlap szövegkinyerése).

### Altera EP320 – funkcionális PAL16P8 helyettesítési konfiguráció

Az Altera *1988 Data Book* EP320–PAL Cross Reference táblázata a `16P8` PAL-típust kifejezetten felsorolja az EP320 konfigurációi között. A 16P8 konfiguráció az EP320 12., 13–18. és 19. lábát, illetve 8., 2–7. és 1. macrocelleit használja; a mód mindhárom csoportban kombinációs, a kimeneti polaritás választható, és a középső I/O-csoport visszacsatolást használ. Ez közvetlen Altera-gyártói bizonyíték arra, hogy az EP320 egy 16P8 funkciójú PAL-helyettesítési konfigurációt kínál.

**Korlát:** ez a cross-reference a PAL16P8 funkcionális helyettesítését igazolja, nem azt, hogy az ABEL5 `E0320` device-file neve közvetlenül az Altera EP320 aliasa. A Data I/O–E0320–EP320 szó szerinti device-file kereszthivatkozás továbbra sincs meg.

Forrás: Altera, *1988 Data Book*, „EP320-PAL Cross Reference”, nyomtatott p. 69: https://bitsavers.org/components/altera/_dataBooks/1988_Altera_Data_Book.pdf#page=75

**Státuszváltozás:** P16P8 családazonosítása és 20-pin package-családja gyártói forrással erősödött; konkrét valid OPN továbbra sincs. Az E0320–EP320 megfeleltetés funkcionális szinten erősebb lett, de a közvetlen Data I/O device-file alias nem igazolt.


## 2026-12-05 – MACH215A: AMD MACH215 valid gyártói rendelési kombinációk

Az AMD *MACH 1 and 2 Family Data Book* (1994) külön „Asynchronous MACH Devices” fejezetben tárgyalja a MACH215-öt. A termékválasztó a MACH215-öt 44 lábú eszközként sorolja fel; a rendelési információ kifejezetten így bontja fel: `215 = 32 Asynchronous Output Macrocells, 44 Pins`. Ez architekturálisan illeszkedik az ABEL5 `MACH215A` belső target nevéhez és aszinkron MACH leírásához.

**Gyártói valid kombinációk – AMD 1994:**

| Rendelési kód | Sebesség | Tokozás | Hőmérsékleti osztály |
|---|---:|---|---|
| `MACH215-12JC` | 12 ns | PLCC44 | commercial, 0…+75 °C |
| `MACH215-15JC` | 15 ns | PLCC44 | commercial, 0…+75 °C |
| `MACH215-20JC` | 20 ns | PLCC44 | commercial, 0…+75 °C |
| `MACH215-14JI` | 14,5 ns | PLCC44 | industrial, −40…+85 °C |
| `MACH215-18JI` | 18 ns | PLCC44 | industrial, −40…+85 °C |
| `MACH215-24JI` | 24 ns | PLCC44 | industrial, −40…+85 °C |

A commercial ordering táblázat a `MACH215-12`, `MACH215-15`, `MACH215-20` sebességváltozatokhoz `JC` kombinációt ad meg; az industrial táblázat a `MACH215-14`, `MACH215-18`, `MACH215-24` változatokhoz `JI` kombinációt. A 44-pin PLCC package kódja `J`; `C` commercial, `I` industrial.

**Névkonvenció:** a gyártói adatkönyv és a valid ordering táblázatok termékneve `MACH215`, nem `MACH215A`. Az `A` az ABEL5 EDU belső targetnevének része; nem szabad a gyártói rendelési kódhoz hozzáfűzni. A gyártói termékcsalád-adat és a 32 aszinkron kimeneti makrocella/44-pin leírás erős megfeleltetés, de az ABEL5 belső target és a gyártói MACH215 fusemap teljes azonosságát ez önmagában nem bizonyítja.

Források:
- AMD, *MACH 1 and 2 Family Data Book* (1994), MACH215-12/15/20, printed pp. 151–154; ordering information és valid combinations: https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/programmable_logic/1994_AMD_MACH_1_and_2_Family_Data_Book.pdf#page=162
- AMD, *MACH 1, 2, 3, and 4 Family Data Book* (1995), commercial/industrial ordering valid combinations, printed pp. 1-164–1-165: https://bitsavers.computerhistory.org/components/amd/programmable_logic/1995_AMD_MACH_1_2_3_4_Family_Data_Book_and_Design_Guide.pdf#page=172

**Státuszváltozás:** a MACH215A targethez most már hat konkrét, gyártói valid kombinációval rendelkező MACH215 OPN áll rendelkezésre (3 commercial + 3 industrial). A `MACH215A` gyártói suffixként nem igazolt.


### 1988 MMI gyártói PAL16P8A Series adatlap – pontosabb rendelési mezők

Az MMI 0257526 dokumentumszámú, 1988 januárjával jelölt *PAL16RP8A Series* adatlapja a 16P8A-t is a sorozat részeként kezeli (nyomtatott pp. 5-17–5-20). A 5-17. oldali rendelésikód-ábra a mezőket kifejezetten definiálja: a kimenettípus mezőben `P` = kombinációs, programozható polaritású; `RP` = regiszteres, programozható polaritású; a package mezők `N`, `J`, `NL`, `SG`; `C` = commercial; `STD` = standard processing. Az ábrán bemutatott konkrét példa `PAL16RP8A C N STD`, tehát ez a példa nem P16P8 OPN, de a kódmezők gyártói definíciója a PAL16P8A-ra is vonatkozik a sorozat részeként.

A sorozat táblázata a `PAL16P8A`-t 16 array input / 8 combinatorial output / 0 registered output konfigurációval sorolja fel. A tPD 25 ns aktív alacsony, 30 ns aktív magas kimeneti polaritás esetén; ICC max. 180 mA. A pinout oldalak a 16P8A-t DIP20 és PLCC20 rajzon is külön mutatják.

**Ordering-korlát:** a gyártói kódmezők és a PAL16P8A családtagsága közvetlenül igazolt, de a kiadványban a PAL16P8A-ra külön valid-combinations táblázat/sor nem látható. Ezért a teljes `PAL16P8A C N STD` / `PAL16P8ACNSTD` kombinációt nem minősítjük confirmed valid OPN-nek; a `PAL16P8ACN` és `PAL16P8ACNL` jelölések maradnak nem megerősített jelölések.

Forrás: MMI, *PAL16RP8A Series*, document 0257526, January 1988, printed pp. 5-17–5-20: https://resources.ampheo.com/static/datasheets/advanced-micro-lites/pal16p8acnl.pdf


## 2026-12-05 – P20X8 kutatási lezárás a jelenlegi bizonyítékszinten

A P20X8/PAL20X8(A) rendelési kód kutatását a jelenlegi forrásállapot mellett lezárjuk; további általános archívumkeresés nem indul. A megerősített TI rendelési alakok a katalógusban maradnak: `TIBPAL20X8-20C`, `TIBPAL20X8-25MFKB`, `TIBPAL20X8-25MJTB`, `TIBPAL20X8-25MWB`. Az AMD/MMI PAL20X8A típus- és package-családadat külön rögzített, de saját valid-combinations/ordering táblája nem került elő; a `PAL20X8ACN`, `PAL20X8ACNS`, `PAL20X8AMJS/883B` nem confirmed. A 8412906 teljes rajz, Table I és Approved Sources hiányzik. A PAL20X8AMJS/883B nem válik megerősített OPN-né.

**Lezárási szabály:** P20X8 csak új, hozzáférhető elsődleges gyártói ordering táblázat, a 8412906 teljes eredeti rajz vagy az MMI 1986 adatkönyv releváns, olvasható PAL20X8A oldala esetén nyitható újra. A Stanford M1139 reprodukciós útvonal önmagában hozzáférési lehetőség, nem új ordering bizonyíték.
