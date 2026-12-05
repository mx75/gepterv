# ABEL5 targetkutatási státusz

**Repo:** `mx75/gepterv`, branch: `main`  
**Forráskörnyezet:** `apps_extracted/ABEL/`  
**Frissítve:** 2026-12-04 – 8412906 teljes rajz elérhetőségi ellenőrzés  
**Cél:** ez a fájl a kutatási munkanapló rövid, kanonikus állapotjelzője. A részletes rendelési kódokat és bizonyítékokat a [CATALOG.md](CATALOG.md), a belső ABEL5-fájlok elemzését az [EVIDENCE_HANDOFF.md](EVIDENCE_HANDOFF.md) tartalmazza.

## Státuszjelölések

- **Feldolgozva:** a targetet már kutattuk; újra csak új, konkrét bizonyíték vagy ellentmondás miatt nyissuk meg.
- **Részben lezárt:** a fizikai család azonosított, de legalább egy lényeges rendelésikód- vagy gyártói megfeleltetés nyitott.
- **Nyitott:** érdemi kutatási feladat maradt.
- **Runtime nincs igazolva:** egyik statikus státusz sem jelenti önmagában a futtatott ABEL5 JEDEC-generálás bizonyítását.

## A tíz ABEL5 EDU target állapota

| ABEL5 target | Fizikai család / gyártói megfeleltetés | Kutatási státusz | Következő lépés |
|---|---|---|---|
| `P16L8` | AMD PAL16L8; MMI PAL16L8; Philips/Signetics PLUS16L8 | **Feldolgozva** – AMD és MMI rendelési kombinációk, valamint Philips DN/DA változatok kutatva | Csak új gyártói bizonyíték esetén újranyitni |
| `P16H8` | Harris HPL-77215/16H8; AMD AmPAL16H8; MMI PAL16H8 | **Feldolgozva** – Harris változatok és AMD/MMI családszintű rendelési struktúra vizsgálva; a közvetlen Data I/O–Harris mapping korlátozott | Ne kezdjük újra; csak konkrét új mapping vagy valid OPN esetén |
| `P16P8` | MMI PAL16P8A; Harris HPL-77216/16P8 külön kezelendő | **Feldolgozva** – MMI csomagolási/rendelési forma és Harris családmegfeleltetés kutatva; a két család nem vonható össze | Ne kezdjük újra; csak új, közvetlen Data I/O vagy gyártói fusemap-bizonyíték esetén |
| `P16R4` | AMD PAL16R4; MMI PAL16R4; Philips/Signetics PLUS16R4 | **Feldolgozva** – AMD saját jelölésű és MMI-marked valid kombinációk, Philips DN/DA OPN-ek kutatva | Csak új bizonyíték esetén újranyitni |
| `P16R6` | AMD PAL16R6; MMI PAL16R6; Philips/Signetics PLUS16R6 | **Feldolgozva** – AMD/MMI valid kombinációk és Philips DN/DA OPN-ek; a PALC16R6 külön családként kezelendő | Csak új bizonyíték esetén újranyitni |
| `P16R8` | AMD PAL16R8; MMI PAL16R8; Philips/Signetics PLUS16R8 | **Feldolgozva** – AMD/MMI valid kombinációk és Philips DN/DA OPN-ek kutatva | Csak új bizonyíték esetén újranyitni |
| `P20X8` | Sprague 20XC8 Data I/O mapping; MMI PAL20X8; AMD PAL20X8A külön család | **Részben lezárt / nyitott** – MMI gyártói ordering-példa: `PAL20X8CJ 883B`; AMD PAL20X8A típus és Data I/O családtámogatás bizonyított, de konkrét OPN nincs validálva; Sprague `20XC8` mapping igazolt, suffix nem található | Sprague ág elsődleges ordering bizonyíték hiányában lezárva; AMD `PAL20X8AMJS/883B` csak hiányos/advisory nyom; a 8412906 rajz OCR-archívuma két Original indexrekordban is előkerült, de mindkét PDF-link Supplyframe tracking hibára fut; domain-szűkített DLA/ASSIST/Bitsavers/Internet Archive keresés sem adott teljes scan-t; a Table I és Approved Sources olvasható tartalma továbbra sincs meg |
| `P18CV8` | Hyundai HY18CV8; ICT PEEL18CV8 | **Feldolgozva** – történeti HY18CV8 megfeleltetés és gyártói rendelési változatok, valamint ICT PEEL alternatíva dokumentálva | Csak új, közvetlen ABEL5-specifikus bizonyíték esetén újranyitni |
| `E0320` | Intel 85C220; Altera EP320 családmegfeleltetés | **Feldolgozva** – Data I/O/Synario E0320 említés és a 20-lábú EP320 fizikai családadatok dokumentálva; az Intel és Altera OPN-ek külön kezelendők | Csak új, közvetlen gyártói cross-reference esetén újranyitni |
| `MACH215A` | Data I/O target MACH215A; fizikai AMD/Lattice MACH215 | **Feldolgozva, rendelési rész részben lezárt** – AMD 1995 valid combinations megerősíti a hat MACH215-12/15/20JC és -14/18/24JI kódot; az „A” utótag csak Data I/O targetnévben szerepel, gyártói rendelési suffixként nem igazolt | Az „A” utótagra új keresés negatív; csak új, közvetlen gyártói forrás esetén újranyitni. Más MACH családtagok nem ABEL5 EDU targetek. |

## Rendelési kódok és bizonyítékok – fontos elkülönítések

1. A targetnév nem feltétlenül azonos a fizikai gyártói rendelési kód első részével.
2. A hasonló családnevek nem automatikusan kompatibilisek: például `PAL16R6`, `PALC16R6`, `PAL16RP6`; illetve a Harris HPL-77216 és az MMI PAL16P8A külön kezelendő.
3. A gyártói valid-combinations táblázat erősebb bizonyíték, mint egy disztribútori adatbázis vagy általános rendelésikód-formátum.
4. A P20X8-hoz talált `PAL20X8ACN`, `PAL20X8ACNS` és `PAL20X8AML883B` jelölések jelenleg **nem megerősített** rendelési kombinációk.
5. A MACH215A belső ABEL5 targetnév; az AMD fitter dokumentáció MACH215 eszköznevet használ. Az „A” utótag pontos történeti jelentése nincs bizonyítva.
6. A statikus ABEL5 targetlista, a gyártói fizikai megfeleltetés, a valid rendelési kód és a futtatott JEDEC-kimenet négy külön bizonyítékréteg.

## Kutatási sorrend

1. **P20X8:** a Sprague 20XC8 rendelési suffix keresését elsődleges bizonyíték hiányában lezártuk. AMD PAL20X8A esetén a 8412906 rajz OCR-archív nyoma ismert, de a teljes PDF és Table I/Approved Sources lap még hiányzik. Az ismert Datasheet Archive/Supplyframe és keresőindex útvonalakat ne ismételjük. Csak új, független archív példány vagy vendor CAGE 01295 Table I/Approved Sources scan indokolja a folytatást; a `PAL20X8AMJS/883B` nem megerősített.
2. **További targetek:** jelenleg nincs másik nyitott EDU target. A feldolgozott targeteket csak új, konkrét gyártói vagy ABEL5-specifikus bizonyíték esetén nyissuk újra. A DOS 6.22 runtime-próba nem előfeltétele a statikus katalógusnak, és nem aktív kutatási feladat.
3. **Egyéb targetek:** a már feldolgozott targeteket ne nyissuk újra pusztán azért, mert több gyártói változat lehetséges; csak új, célzott bizonyíték indokolja.

## Módosítási szabály

Minden új kutatási kör végén ezt a fájlt frissítsük, ha a státusz változott vagy új gyártói rendelési kód igazolódott. A már feldolgozott targeteket ne kutassuk újra változatlan kérdéssel. A részletes kódlistákat a `CATALOG.md` fájlban kell karbantartani; ez a fájl elsősorban az ismétlések elkerülésére szolgál.


## 2026-12-04 – 8412906 alternatív archívumkeresés és runtime státusz

- DTIC, HathiTrust/WorldCat/Google Books katalógusnyomok, Navy/DLA domain-szűkített keresések és új 8412906/CAGE 01295/PAL20X8A keresések nem adtak független, teljes rajzpéldányt vagy olvasható Table I/Approved Sources oldalt.
- A korábbi OCR rekordokon és kereszthivatkozásokon túli új elsődleges bizonyíték nincs. A `PAL20X8AMJS/883B` továbbra is **nem megerősített**.
- ABEL5 runtime státusz: **nem tesztelt**. A `CATALOG.md` tartalmazza a DOS 6.22 ellenőrzőlistát; futtatási eredményt csak tényleges VM-próba után szabad rögzíteni.
- Következő érdemi lépés: új, független 8412906 rajzpéldány csak konkrét archív/könyvtári lelőhely alapján; egyébként a DOS-os PAL kontrollteszt és MACH215A SmartPart/Fitter útvonal végrehajtása, amint a VM elérhető.


## 2026-12-04 – új NSN-index nyom

- NSNLookup keresőindexe `8412906KA` elemet társít egy 1986-03-21 dátumú `5962-01-228-8087` NSN-rekord környezetéhez. Az oldal nem volt közvetlenül megnyitható, ezért a rekord eredete és mezőkapcsolatai nem ellenőrizhetők.
- Ez legfeljebb másodlagos rajz-PIN/index-nyom; nem elsődleges rajz, nem Table I, nem approved-source bizonyíték, és nem gyártói OPN.
- A 8412906 teljes scanje továbbra sincs meg. A `PAL20X8AMJS/883B` státusza változatlanul nem megerősített.

## 2026-12-04 – 8412906KA FLIS/MCRL pontosítás

A 8412906KA referenciát a 5962-01-228-8087 NSN MCRL rekordja RNCC 5 / RNVC 9 státusszal mutatja: lecserélt/megszüntetett hivatkozás, már nem használt. A rekordhoz tartozó CAGE 67268 a DLA Land and Maritime, nem a 8412906 OCR-ben szereplő 01295 vendor CAGE. Ez történeti rajz-PIN/logisztikai referencia, nem gyártói OPN vagy Table I bizonyíték. PAL20X8AMJS/883B továbbra is nem megerősített.

## 2026-12-04 – PAL20X8A gyártói bizonyíték / ordering státusz

Az AMD 1988 PAL Device Handbook a PAL20X8A-t külön, 24-pin XOR-regiszteres típusként dokumentálja (8 regiszter, 22,2 MHz fMAX, 180 mA standby). Ez nem rendelési kód bizonyíték. A vizsgált AMD PAL20R8 Family Valid Combinations táblázat PAL20L8/R8/R6/R4 típusokra szól, PAL20X8A-ra nem alkalmazható. PAL20X8A gyártói valid-combinations táblázat továbbra sincs; PAL20X8AMJS/883B nem megerősített. A 8412906 teljes rajzhoz ebben a körben nem találtunk új, független elsődleges scan.

## 2026-12-04 – 1988 AMD Data Book programmer-reference pontosítás

A külön 1988 AMD PAL Device Data Book a PAL20X8A-t a PAL20X10A Series tagjaként sorolja a 5-113. oldalon. Data I/O programmer-reference táblája: adapter 303A-002-V08, generic adapter 303A-011A/B-V01, code 22-36. Ez a programozói támogatást támasztja alá, nem gyártói ordering combinationt. A 1990-es PAL20R8 APL Valid Combinations táblázat továbbra sem alkalmazható a PAL20X8A-ra. PAL20X8AMJS/883B nem megerősített; 8412906 teljes rajzhoz új elsődleges scan nem került elő.

## 2026-12-04 – külön archív AMD Data Book példány

A ftpmirror.your.org külön archív példányában ellenőrizve a 1988 AMD PAL Device Data Book Programmer Reference Guide 24-pin PAL20X10A Exclusive OR táblázatát. PAL20X8A: 303A-002-V08 P/T adapter, 303A-011A/B-V01 generic adapter, Data I/O code 22-36. Ez a programozói támogatást igazolja, nem valid rendelési kombinációt. A 8412906 teljes rajzához új, ellenőrizhető elsődleges scan nem került elő. PAL20X8AMJS/883B nem megerősített.

## 2026-12-04 – 8412906 TI Military Obsolete Devices Newsbrief

A TI-hostolt Military Obsolete Devices Newsbrief 36. oldalán a 8412906 bejegyzés: LA, KA, XA PIN/package variánsok; „20X8-25”; AMD/MMI; 900601. Ez a korábbi TI Master Selection Guide-tól különálló TI-dokumentum. Három 8412906 rajz-PIN variánst és a lehetséges AMD/MMI forrásmegjelölést támasztja alá, de nem ad teljes gyártói OPN-t vagy Table I/Approved Sources tartalmat. PAL20X8A valid ordering továbbra sincs; PAL20X8AMJS/883B nem megerősített. A teljes 8412906 rajz továbbra sem került elő.


## 2026-12-04 – MACH215 ordering: független 1994-es AMD kiadás és 1995-ös összevetés

- Az AMD 1994 *MACH 1 and 2 Family Data Book* önálló MACH215 ordering oldalai külön commercial és industrial valid-combination táblát tartalmaznak.
- A 1994-es és 1995-ös AMD kiadás ugyanazt a hat valid kódot erősíti meg: `MACH215-12JC`, `-15JC`, `-20JC`, `-14JI`, `-18JI`, `-24JI`.
- A 1994-es commercial hőmérsékleti tartomány 0…+75 °C; az 1995-ös kiadásban 0…+70 °C. Industrial mindkettőben −40…+85 °C.
- `J` = PLCC44; `C` = commercial; `I` = industrial; a `215` = 32 asynchronous output macrocells / 44 pins.
- Kereskedői adatbázisokban látott összefűzött többosztályú stringek (pl. `MACH215-12JC-14JI`) nem gyártói valid-combination alakok, ezért nem katalógus-OPN-ek.
- A `MACH215A` továbbra is az ABEL5 target neve; a fizikai gyártói típus/OPN család `MACH215`, A suffix nélkül.
- A MACH110/111/130/131/210/211/220/221/230/231 típusok nem ABEL5 EDU targetek; a 1994-es családkönyvben való szereplésük nem jogosít fel felvételükre.

Források: [AMD 1994 MACH 1 and 2 Family Data Book, pp. 154–155](https://www.bitsavers.org/components/amd/programmable_logic/1994_AMD_MACH_1_and_2_Family_Data_Book.pdf#page=162); [AMD 1995 MACH 1/2/3/4 Family Data Book, pp. 1-164–1-165](https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/programmable_logic/1995_AMD_MACH_1_2_3_4_Family_Data_Book_and_Design_Guide.pdf#page=172).


## 2026-12-04 – PAL20X8A AMD 1990 ordering-ellenőrzés és következő célpont

- Az AMD 1990 PAL Device Data Book termékválasztója külön PAL20X8A sort ad a PAL20X10A Series alatt: 24NS/JS/28NL közös tokozási oszlop, 10 array input, 2 combinatorial I/O, 8 registered XOR output, 3/4 pterms, 30 ns, 22.2 MHz, 180 mA.
- A kötet tartalomjegyzéke PAL20X8A külön adatlapot jelez a 2-188 oldalon. A vizsgált 1990-es valid-combinations táblák a PAL20R8 családra szólnak; nem alkalmazhatók a PAL20X8A-ra. A sorozatcím alatt szereplő `PAL20X10A C NS STD` példa nem PAL20X8A valid OPN.
- A `PAL20X8AMJS/883B` és egyéb másodlagos kódjelölések továbbra is nem megerősítettek.
- A National Semiconductor 24-pin XOR PAL dokumentuma külön gyártói forrás; nem igazolja az AMD/MMI PAL20X8A OPN-jeit.
- A Sprague 20XC8 rendelési suffix keresési ága továbbra is lezárt, mert nincs új elsődleges Sprague ordering-forrás.
- **Kutatási sorrend:** a tíz ABEL5 EDU target közül P20X8 az egyetlen részben lezárt target. P16L8/P16H8/P16P8/P16R4/R6/R8/P18CV8/E0320/MACH215A feldolgozott státuszú; új, konkrét bizonyíték nélkül nem nyitjuk újra őket. Ezért jelenleg nincs másik nyitott EDU target, amelyre egyszerűen át lehetne lépni; a következő releváns P20X8-alág a 8412906 teljes elsődleges rajzának új, független lelőhelye, vagy a PAL20X8A új, kifejezetten típushoz rendelt ordering-táblája.
- A DOS 6.22 runtime nem katalóguskutatási előfeltétel és nem aktív következő feladat; a statikus ABEL5 targettámogatás és gyártói ordering-bizonyíték alapján folytatjuk a katalógust.


## 2026-12-04 – P20X8 új forráshelyek: nincs új elsődleges ordering-bizonyíték

Új célzott keresések a `8412906` rajz/PIN változatokra, Table I, Approved Sources, valamint PAL20X8A valid ordering kombinációkra nem adtak függetlenül hozzáférhető teljes rajzscant vagy gyártói valid-combinations táblát. Az MMI 1986 LSI Data Book PAL20X8A archív indexrekordja új lelőhelynyom, de a dokumentumtartalom nem volt elérhető, ezért nem számít ellenőrzött bizonyítéknak.

P20X8 marad részben lezárt/nyitott: `PAL20X8CJ 883B` csak a régi MMI PAL20X8 base típusra igazolt; PAL20X8A OPN és a 8412906 Table I/Approved Sources hiányzik. `PAL20X8AMJS/883B` továbbra sem megerősített. A többi kilenc EDU target lezárt; nem nyitjuk újra őket. DOS/runtime nem része az aktív kutatásnak.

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


## 2026-12-04 – P20X8 státuszfrissítés: TI D2920 és 8412906 ordering sorok

**Új megerősített TI OPN-ek és rajz-PIN-ek:**
- TIBPAL20X8-25MFKB → 8412906XA (FK)
- TIBPAL20X8-25MJTB → 8412906LA (JT)
- TIBPAL20X8-25MWB → 8412906KA (W)
- TIBPAL20X8-20C → commercial; nincs katonai PIN hozzárendelve.

A közvetlen bizonyíték a TI 1990 Master Selection Guide index táblázata, nyomtatott p. 1-75, parsed lines 13431–13435. A korábbi kétség a 8412906KA sorcsoport-hozzárendelésével kapcsolatban feloldódott: a soronkénti táblázat egyértelműen a TIBPAL20X8-25MWB-hez rendeli.

A TI 1988 Programmable Logic Data Book D2920 adatlapja a 2-115–2-125. oldalakon elérhető, a TIBPAL20X8-25M és -20C típusokkal. Ez teljes gyártói műszaki adatlap-bizonyíték.

**Még nyitott:** a 8412906 eredeti katonai rajz teljes példánya, különösen a teljes Table I és Approved Sources; továbbá AMD/MMI PAL20X8A-specifikus valid ordering tábla. A PAL20X8AMJS/883B továbbra sem confirmed. A kilenc másik ABEL5 EDU target lezárt marad.


## 2026-12-04 – P20X8: DLA 103D/103E és AMD/MMI ordering kontroll

A DLA ASSIST/Quick Search hivatalos HB103D és HB103E kiadásaiban a négy 8412906 PIN (84129063A, 8412906KA, 8412906LA, 8412906XA) PAL20X8A (GEN) néven szerepel, mindegyiknél Approved Source (NONE). Ez két további történeti DLA indexkiadásban megerősíti az approved-source hiányt, de nem az eredeti 8412906 rajz Table I-je.

Az AMD 1990 adatkönyv PAL20X8A sora csak a PAL20X10A Series termékválasztó táblájában található meg; a látható MMI APL Valid Combinations táblázat a PAL20R8 Family-hez tartozik, nem PAL20X8A-hoz. A PAL20X8A saját valid ordering táblája ebben a kiadványban nem igazolt. PAL20X8AMJS/883B továbbra sem confirmed.

Nyitott marad: az eredeti 8412906 teljes rajz, különösen Table I és Approved Sources; PAL20X8A-specifikus AMD/MMI valid ordering táblázat. A kilenc lezárt ABEL5 EDU target változatlanul lezárt.


## 2026-12-04 – P20X8: új keresési kör státusza

Új, külön keresési útvonalak nem adtak hozzáférhető 8412906 teljes rajzot/Table I/Approved Sources oldalt, és nem adtak PAL20X8A-specifikus AMD/MMI valid ordering táblát. Az MMI 1986 LSI Data Book PAL20X8A rekordja csak indexszinten látszik, a dokumentum tartalma nem ellenőrizhető. Új OPN nem került confirmed státuszba; PAL20X8AMJS/883B továbbra sem confirmed. A kilenc másik ABEL5 EDU target lezárt marad.

## 2026-12-04 – P20X8: új archívumkeresés, nincs státuszváltozás

Új, korábban nem használt archívum-orientált keresési útvonalakon sem került elő ellenőrizhető teljes 8412906 rajz (Table I/Approved Sources), illetve az MMI 1986 LSI Data Book PAL20X8A-adatlapja. Az MMI dokumentum csak indexrekordként látszik; rendelési táblázat tartalma nem ellenőrizhető. Új confirmed OPN nincs. PAL20X8AMJS/883B továbbra sem confirmed; a kilenc másik ABEL5 EDU target lezárt.

## 2026-12-05 – P20X8: alternatív könyvtári katalógusok ellenőrzése

Új körben külön könyvtári/gyűjteményi metaadat-keresések történtek a Monolithic Memories *1986 LSI Data Book* PAL20X8A-oldalához és a 8412906 katonai rajzhoz (WorldCat, HathiTrust, Internet Archive, Google Books, WorldRadioHistory és további exact-title/rajzszám kombinációk). Ezekből nem került elő ellenőrizhető katalógusrekordhoz kötött teljes példány, letölthető scan vagy független rajzpéldány. A keresési találatok ismét a korábban ismert Datasheet Archive rekordokra terelődtek; ezeket kizártuk, és nem tekintjük új bizonyítéknak. Nem került elő 8412906 Table I/Approved Sources oldal, és nem került elő olvasható MMI 1986 PAL20X8A ordering adatlap. Új OPN-t nem vettünk fel; PAL20X8AMJS/883B továbbra sem confirmed. A kilenc lezárt ABEL5 EDU target változatlanul lezárt. DOS/runtime vizsgálat nem történt és nem része ennek a kutatási körnek.


## 2026-12-05 – Stanford University Libraries: új fizikai példány-nyom az MMI 1986 adatkönyvhöz

Új, korábban nem azonosított egyetemi gyűjteményi rekord került elő: Stanford University Libraries, Department of Special Collections, Steven E. Barryte Semiconductor and Computer Industries collection, **M1139**, Box 11, Folder 17. A hivatalos finding aid a doboz/mappa tartalmában név szerint felsorolja a „Monolithic Memories: LSI Data Book, 7th Edition 1986” kiadványt (a kapcsolódó mappában a Monolithic Memories Bipolar LSI Data Book 1980 és egy 1985-ös adatlap is szerepel). Forrás: https://cdn.calisphere.org/data/13030/j6/tf587004j6/files/tf587004j6.pdf#page=5 ; leírás: https://oac.cdlib.org/findaid/ark:/13030/tf587004j6 . A finding aid szerint a gyűjtemény a Stanford Green Library Special Collections részlegén található, a hozzáférés korlátozott, legalább 24 órás előzetes bejelentkezést igényel; online digitális tétel nincs feltüntetve. Kapcsolatként a finding aid a Special Collections telefonszámát (+1 650 725-1022) és a speccollref@stanford.edu címet adja meg. Ez **új és konkrét levéltári lelőhely**, amelyből az 1986-os kötet fizikai megtekintése vagy külön reprodukciós kérés kezdeményezhető; azonban a PAL20X8A oldal tartalma, oldalszáma, ordering mezői jelenleg nincsenek ellenőrizve, mert a finding aid csak a kötet meglétét igazolja.

A 8412906 katonai rajzhoz ebben a körben nem került elő új egyetemi/technikai archívumi leltári rekord vagy letölthető teljes példány. A korábban ismert DLA/TI/Datasheet Archive útvonalakat nem használtuk új bizonyítékként. Új gyártói OPN nem került fel; PAL20X8AMJS/883B továbbra sem confirmed. A P20X8 fizikai rendelésikód-kérdés nyitva marad, és a kilenc lezárt ABEL5 EDU target változatlan.


## 2026-12-05 – Stanford M1139: célzott reprodukciós útvonal igazolva

A Stanford University Libraries hivatalos Special Collections másolatkérési szabályzata alapján a M1139 gyűjtemény Box 11, Folder 17 alatt leltározott *Monolithic Memories: LSI Data Book, 7th Edition* (1986) példányához célzott digitális másolat kérhető. A Special Collections PDF-szkennelést és nagy felbontású TIFF-et is kínál; dokumentumokból egy kérésben legfeljebb 100 oldal szkennelhető, a törékeny anyagokat visszautasíthatják, teljes könyv vagy annak jelentős része nem másolható automatikusan. Kérelem/érdeklődés: specialcollections@stanford.edu. Hivatalos szabályzat: https://library.stanford.edu/special-collections-request-copies ; kezelési és reprodukciós korlátok: https://library.stanford.edu/special-collections-policies . A fizikai példány leltári bizonyítéka: Stanford M1139 finding aid, Box 11 Folder 17, https://cdn.calisphere.org/data/13030/j6/tf587004j6/files/tf587004j6.pdf#page=5 . A PAL20X8A-adatlap pontos oldalszáma még nincs megállapítva; ezért célzott kérésben a könyvcímet, kiadást és a PAL20X8A/PAL20X8A Series 24 adatlapot kell megadni, és a könyvtár segítségét kérni a lapok azonosításához. Ez hozzáférési/reprodukciós útvonal, nem a PAL20X8A ordering tartalmának bizonyítéka.

Kiegészítő bibliográfiai nyomként egy Curtiss-Wright/DY-4 SVME-122 technikai kézikönyv referencialistája is felsorolja az MMI 1986 LSI Data Book 7. kiadását és az 1986-os MMI Programmable Logic Handbook 5. kiadását (https://www.artisantg.com/info/dy_4_svme_122_manual.pdf#page=17). Ez a kiadvány korabeli műszaki felhasználását igazolja, de nem bizonyít könyvtári példányt vagy hozzáférhető PAL20X8A-adatlapot.

A 8412906 rajzhoz ebben a körben nem került elő új, független egyetemi, katonai vagy vállalati archívumi leltári rekord, teljes rajzpéldány, Table I vagy Approved Sources oldal. Az új keresési találatok közt felbukkanó, korábban ismert DLA/TI és Datasheet Archive rekordokat nem használtuk új bizonyítékként. Új gyártói OPN nem került fel; PAL20X8AMJS/883B továbbra sem confirmed. A kilenc lezárt ABEL5 EDU target változatlan.


## 2026-12-05 – P16P8 és E0320: új gyártói kereszthivatkozási bizonyíték

**P16P8 – részben lezárható családazonosítás**
- MMI 1985 LSI Databook 6th Edition: `*16P8` = 20-pin PAL/HAL, programmable-polarity And-Or array; PAL16P8A és HAL16P8A, N/J/L/NL package-család.
- Fast PAL/HAL Series 20A adatlap: PAL16P8A input-to-output tPD max. 30 ns military / 25 ns commercial.
- PAL16P8A kombinációs; PAL16RP8A regiszteres, külön eszköz. Az RP8A ordering példái nem alkalmazhatók P16P8-ra.
- A PAL16P8A saját, teljes gyártói valid-combinations táblája nem került elő. `PAL16P8ACN` és `PAL16P8ACNL` továbbra is nem megerősített jelölések.
- Forrás: https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf

**E0320 – EP320 funkcionális kapcsolat erősítve, alias nem igazolt**
- Altera 1988 Data Book EP320–PAL Cross Reference: a 16P8 konfigurációt kifejezetten EP320-helyettesítési konfigurációként sorolja fel; 20-pin EP320, konfigurálható kombinációs I/O és választható polaritás.
- Ez az EP320 PAL16P8-funkcionális helyettesítési képességét bizonyítja, de nem bizonyítja, hogy az ABEL5 `E0320` device-file közvetlen Altera EP320 alias.
- A Data I/O–E0320–EP320 szó szerinti device-file megfeleltetés továbbra is nyitott.
- Forrás: https://bitsavers.org/components/altera/_dataBooks/1988_Altera_Data_Book.pdf#page=75

A P16P8 target család-/package-megfeleltetése erősödött, de confirmed konkrét OPN nincs. E0320-nál funkcionális EP320-kapcsolat van, közvetlen ABEL device-file alias nincs.


## 2026-12-05 – MACH215A: gyártói rendelési kódok megerősítve

Az AMD 1994-es MACH 1/2 Data Book az aszinkron MACH215 terméket 44-pin eszközként és 32 aszinkron kimeneti makrocellával írja le. A gyártói valid-combinations táblák a következő rendelési kódokat igazolják:

- Commercial: `MACH215-12JC`, `MACH215-15JC`, `MACH215-20JC` (PLCC44; 12/15/20 ns).
- Industrial: `MACH215-14JI`, `MACH215-18JI`, `MACH215-24JI` (PLCC44; 14,5/18/24 ns).

A gyártói terméknév `MACH215`; az ABEL5 targetnév `MACH215A`. Gyártói `MACH215A` OPN nem igazolt, ezért az A betűt nem adjuk hozzá a rendelési kódokhoz. A target és a gyártói eszköz architekturális egyezése erős, de a teljes fusemap-azonosság nem bizonyított.

Források:
- AMD 1994 MACH 1/2 Family Data Book, MACH215 ordering/valid combinations: https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/programmable_logic/1994_AMD_MACH_1_and_2_Family_Data_Book.pdf#page=162
- AMD 1995 MACH 1/2/3/4 Family Data Book, MACH215 commercial/industrial ordering: https://bitsavers.computerhistory.org/components/amd/programmable_logic/1995_AMD_MACH_1_2_3_4_Family_Data_Book_and_Design_Guide.pdf#page=172


### P16P8 – 1988 MMI gyártói adatlap pontosítás

Az MMI 0257526 (January 1988) PAL16RP8A Series adatlapja a PAL16P8A-t is felsorolja: 16 array input, 8 combinatorial output, 0 registered output; 20-pin DIP és PLCC pinoutok; package-kódok N/J/NL/SG; C = commercial; STD = standard processing. A gyártói ordering mezőben P = combinatorial programmable polarity, RP = registered programmable polarity. A PAL16P8A tPD-je 25 ns aktív alacsony, 30 ns aktív magas kimenetnél; ICC max. 180 mA. A konkrét ordering-ábra példája PAL16RP8A-ra vonatkozik, ezért a P16P8-ra nem emelhető át valid OPN-ként. PAL16P8A-specifikus valid-combinations sor továbbra sincs igazolva.
Forrás: https://resources.ampheo.com/static/datasheets/advanced-micro-lites/pal16p8acnl.pdf


## 2026-12-05 – P20X8 kutatási státusz lezárva (bizonyítékszint fenntartásával)

A P20X8 további aktív keresését lezártuk, mert az ismert hiányzó elsődleges dokumentumokhoz nem került elő hozzáférhető új példány. A TI TIBPAL20X8 kereskedelmi és katonai kódok megerősített státusza változatlan. Az AMD/MMI PAL20X8A konkrét valid OPN-je továbbra sincs igazolva; a PAL20X8AMJS/883B és a PAL20X8ACN/ACNS candidate marad. A 8412906 teljes rajz/Table I/Approved Sources továbbra sincs meg.

P20X8 csak új, hozzáférhető elsődleges ordering vagy rajzforrás esetén nyitható újra. Ez kutatási lezárás, nem minden gyártói variáns teljes körű megoldása.
