# CUPL4 – folytatási állapotlap

**Állapot:** folyamatban – a forrásazonosítás, a teljes device-library leltár és a gyártói README-aliasok első feldolgozása lezárva; a 327 PLD-cél JED-támogatásának egyedi igazolása nyitott.

## Rögzített forrásazonosítás

| Elem | Érték |
|---|---|
| Repozitórium | `mx75/gepterv` |
| Ág | `main` |
| Eredeti archívum | `apps/CUPL4.zip` |
| Archívum mérete | 962 089 bájt |
| Kibontott gyökér | `apps_extracted/CUPL4/` |
| Archívum/kibontás egyezése | 106/106 fájlútvonal, teljes egyezés |
| Kibontott könyvtár Git-faazonosítója | `969196f110cf11e3ab2f5054db568ce9a9623082` |
| Verzió | CUPL 4.0a |
| Verziódátum | 1990-10-19 |
| Device library revízió | `CUPL.DL rev: DLIB-h` |

## Közvetlenül ellenőrzött CUPL4-fájlok

- `README` – verzió, kiadási megjegyzések, egyes gyártói típusnevek és belső mnemonic-példák.
- `CUPL.EXE` – parancssori meghajtóprogram; a `-j` opciót a `CUPL0.TXT` JEDEC-kimenetként dokumentálja.
- `CBLD.EXE` – CBLD 4.0a Device Library Management Program; `-l` hosszú könyvtárlista, `-t` könyvtárlista, `-b` build.
- `CUPLA.EXE`, `CUPLM.EXE` – további CUPL4 modulok; a binárisok ellenőrizve, de külön célazonosító-listát nem találtam bennük.
- `CUPLC.EXE` – fordító; JEDEC-map készítésre utaló üzenet, továbbá 45 párból álló, PDS2XNF-exporthoz kötődő PAL/PMS névtábla (`cuplc_pds2xnf_nevtabla.tsv`), amely nem általános JED-alias bizonyíték.
- `CUPLB.EXE` – fitter; tartalmazza a `0015cb device not yet fully supported` végzetes hibát.
- `CUPLX.EXE` – kiegészítő fordítómodul; új, külön célazonosító-listát nem találtam benne.
- `MCUPL.EXE` – menüprogram; Device Selection Guide és belső Device List, a külön kivonatok a katalógusban vannak.
- `PTOC.EXE` – 3.2a PALASM→CUPL fordító; típusnevei csak jelöltek, nem JED-támogatási bizonyíték.
- `WCSIM.EXE`, `CSIM.EXE`, `CSIMA.EXE` – szimulációs programok; új eszközcél-listát nem találtam bennük.
- `EZEDIT.EXE` – szerkesztő; `ARCE.COM` – archívumkezelő.
- `0DEV.LST` – CBLD 4.0a eszközkönyvtár-lista, belső azonosítók, revíziók, lábszámok.
- `CUPL.BLD` – az alap `CUPL.DL` felépítése a négy PLD-könyvtárból és a PROM-könyvtárból.
- `BUILDSMT.BAT` és `SMT.BLD` – külön bővítési útvonal a `PLD28SMT.DL` és `PLD44SMT.DL` könyvtárakkal.
- `BUILD.BAT` – a könyvtárépítő parancs.
- `CQRG.TXT` – parancssori fordítási alak, `.JED` kimenet leírása.
- `PLD20.DL`, `PLD24.DL`, `PLD28.DL`, `PLD40.DL`, `PLD28SMT.DL`, `PLD44SMT.DL`, `PROMS.DL` – a belső azonosítók bináris forráskönyvtárai; a 0DEV.LST összes sora ezekből egyeztethető.
- `MCUPL.CFG` – CUPL4 menü-konfiguráció; a `d:\apps\cupl4\examples\` munkakönyvtárat mutatja.
- `INFO.TXT` – a külön CUPL-386 termék és a nagyobb FPGA/CPLD-családok elkülönítésére figyelmeztető termékleírás.
- `EXAMPLES/*.PLD` – 35 saját példafájl Device fejlécének feldolgozása; eredménye `pelda_celazonositok.tsv`.
- `CUPL0.TXT` – a parancssori súgó, a `-j` opció kifejezetten JEDEC download formatként szerepel.
- `SMALL.BLD`, `TRANSFER.BAT`, `PALASM.OPR` – a csökkentett könyvtárépítés és a PALASM→CUPL segédfolyamat ellenőrzése.

## Jelenlegi leltár

- `0DEV.LST` összes eszközsora: 342 (a hét forráskönyvtár mindegyik azonosítója egyeztetve).
- Fizikai PLD-ként kezelt device-library célazonosító: 327.
- `PROMS.DL` memória/PROM célazonosító: 14 (`ra...`), kizárva.
- Virtuális cél: 1 (`virtual`), kizárva.
- A jelöltlista 327 fizikai PLD-azonosítót tartalmaz; a közvetlen CUPLC.EXE névpárok kitöltöttek, a többi név feloldásra vár.

## Típusnév-megfeleltetések első eredményei

- A CUPL4 README-ből közvetlenül származó CUPL mnemonicok a jelölt eszközlista típusnév mezőjébe is bekerültek; a gyártói típusszámok külön állományban maradnak.

- A CUPLC.EXE közvetlen belső azonosító–PAL/PMS típusnév párokat tartalmaz; ezek a `eszközjelöltek.tsv` típusnév mezőjébe kerültek.
- A CUPL4 README gyártó–mnemonic táblázatából 25 külön gyártói típusnév-sor került a `gyartoi_tipusnevek.tsv` fájlba.
- Az aliasok nem a CUPL32-ből származnak; minden kapcsolat a CUPL4 saját README vagy CUPLC.EXE állományából ered.

## Device-library egyeztetés lezárva

- PLD20.DL: 69 azonosító.
- PLD24.DL: 115 azonosító.
- PLD28.DL: 18 azonosító.
- PLD40.DL: 12 azonosító, ebből `virtual` kizárandó.
- PLD28SMT.DL: 109 azonosító.
- PLD44SMT.DL: 5 azonosító.
- PROMS.DL: 14 `ra...` memória/PROM cél, kizárandó.
- Összesen: 342 különböző azonosító; 327 fizikai PLD marad a főlistában.

## PTOC és további névjelöltek

- A `PTOC.EXE` 3.2a verziójú PALASM→CUPL fordító; 54 PAL típusnevet tartalmaz.
- 48 név belső azonosítóval névformailag egyeztethető; a CUPLC.EXE-ben közvetlenül párosítottakon túli nevek közül 15 került jelöltként a külön táblába.
- További 2 ATV2500/ATV2500 LCC névjelölt szerepel a `v2500` és `v2500lcc` azonosítókhoz; a kapcsolat nem explicit.
- `f7024` / PA7024, valamint 5AC312, 5AC324 és EP512 nem szerepelnek a CUPL4 eszközkönyvtárban; kizárva.

## Adatállományok aktuális számai

- Saját CUPL4 `.PLD` példák: 35; 31 fizikai PLD-cél, 3 PROM-cél, 1 cél nélkül.

- Fizikai PLD-jelöltek: 327.
- Jelölt eszközsorok kitöltött típusnévvel: 185; feloldatlan típusnév: 142. A 142 üres sor közül 13-hoz van külön gyártói aliasjelölt, 129-hez még nincs.
- Közvetlen CUPL4 README alapján rögzített gyártói típusnevek: 25.
- Külön típusnév-jelöltek: 493 (a MCUPL Device Selection Guide családszintű megfeleltetései is külön jelöltként szerepelnek).
- Végleges támogatott főlista: 1 sor (`g16v8s`); a többi 326 fizikai PLD-jelölt JED-kimenetének egyedi igazolása nyitott.

## MCUPL menüegyeztetés

- MCUPL.EXE belső Device List menüelemek: 180.
- 0DEV.LST-vel egyező belső mnemonicok: 177.
- Nem egyező elemek: két MISC kategória és P23SV8 (utóbbi nincs a CUPL4 device library-ben).
- A 327 fizikai PLD-jelöltből 177 sorhoz került közvetlen MCUPL menü-mnemonic; ezek közül 117 korábban üres `tipusnev` mezőt töltött ki. A MCUPL gyártói útmutatóból 531 egyedi gyártó–típusnév pár származik; 473 lehetséges belső azonosító-kapcsolat került külön jelöltként rögzítésre. A 177 menü-mnemonic közül a 0DEV.LST-vel egyezőket külön `mcupl_belso_menulista.tsv` tárolja.

## Végső könyvtár-egyeztetés

A `CUPL.DL` végső binárisban a 0DEV.LST mind a 342 azonosítója megtalálható (az `ep300` egy `Eep300` karakterláncba ágyazva). A forráskönyvtárak és a végső `CUPL.DL` egyezése teljes.

Az `INFO.TXT` CUPL-386-ra vonatkozó nagy PLD/FPGA megjegyzése általános, konkrét CUPL4 azonosítókat nem nevez meg, ezért önmagában nem alapja a 327 jelölt kizárásának. A PA7024 külön kivétel: a README csak CUPL-386 jövőbeli támogatásaként említi, és nincs CUPL4 device-library bejegyzése.

## Külső dokumentumokból származó részleges megerősítés

- A `g16v8s` belső azonosítóhoz CUPL 4.0a / DLIB-h-26-9 környezetből teljes JED-példa került elő. A saját 0DEV.LST ugyanezt a belső azonosítót 20 pin-es eszközként tartalmazza; ezért ez az első főlistába emelt, eszközazonosító-szinten igazolt tétel. A külső cikk JED-fájlja tényleges programozási adatokat tartalmaz, nem pusztán a `-j` opció említése.

A gyártói típusnév-külső bizonyíték táblában jelenleg 12 tétel van: National, Cypress, Signetics, Altera, Intel és Exel források. Az Intel és Exel bizonyíték másodlagos/keresőindex-alapú, a többi gyártói adatkönyv vagy termékdokumentum.

- A `p16r4` belső célhoz találtam egy 1990-es CUPL 4.XX mintát, amely JED fájlt készít. A mintakönyvtár DLIB-d-26-11, míg a CUPL4 4.0a DLIB-h, ezért ez nem tekinthető azonos verziójú bizonyítéknak.
- A National 1990 databook külsőleg megerősíti a README PAL1016C4 és PAL1016PE8 típuscsalád-neveit; a PAL1020RP4-re nem adott találatot.

## Device-library aliasvizsgálat

A hét `.DL` forrás és a végső `CUPL.DL` ASCII szövegében nem találtam gyártói alias-táblát; ezek belső azonosítókat tartalmaznak. A 142 üres típusnév-mezőből 13-hoz van MCUPL-alapú aliasjelölt, 129-hez nincs.

## Saját példafájlok ellenőrzése

- 35 `.PLD` példa; 31 fizikai PLD-jelölt azonosítója egyezik a `0DEV.LST`-vel.
- 3 `ra...` PROM-cél kizárva; 1 példa nem tartalmaz `Device` fejlécet.
- A példák nem JED-futtatási tesztek, csak a CUPL4 által deklarált célazonosítók bizonyítékai.
- A `pelda_celazonositok.tsv` tartalmazza a teljes egyeztetést, az eredeti `Allowable Target Device Types`, `Partno` és `Company` mezőket. A Partno nem lett automatikusan OPN-ként értelmezve. Ezek nem automatikus alias-megfeleltetések.

## Támogatási státusz – fontos korlátozás

A 327 fizikai PLD-azonosító jelenleg **jelölt**, nem véglegesen támogatott eszköz. A CUPLB programban létezik a `0015cb device not yet fully supported` végzetes hibakód; ezért a device-library jelenlét és a közös JEDEC-kódútvonal nem bizonyítja minden egyes cél teljes támogatását. A főlista ezért jelenleg egyetlen, külső JED-példával igazolt sort tartalmaz (`g16v8s`); a többi jelölt az `eszközjelöltek.tsv` fájlban marad.

## JED-előszűrés előkészítve

- `JEDPROBE.BAT`: 327 parancssori fordítási kísérlet, a pin-számhoz választott CUPL4 saját példafájllal.
- `JEDPROBE.md`: futtatás és eredményértelmezés.
- A script még nem futott le; az elemző környezetben nincs DOS futtató. A teljes 106 fájlos eredeti CUPL4 könyvtárban sem található kész `.JED` vagy `.ABS` kimenet, így az eszközönkénti futtatási bizonyítékot a DOS-os próba fogja szolgáltatni. A `JED_FOUND` pozitív eredmény, a `NO_JED_FILE + 0015cb` negatív, más hiba feloldatlan.

## Következő konkrét lépések

1. A `0015cb device not yet fully supported` feltétel pontos működésének feltárása a CUPLB.EXE és a CUPL.DL adatstruktúrái alapján; ha a bináris statikus elemzése nem oldja fel, egy reprodukálható CUPL4 4.0a futtatási tesztmátrix előkészítése.
2. A 327 PLD-jelölt közül azok azonosítása, amelyekhez a CUPL4 4.0a DLIB-h könyvtárral tényleges `.JED` állomány keletkezik; csak ezek kerülhetnek át a főlistába.
3. A 142 olyan fizikai PLD-azonosító típusnév-mezőjének feloldása, amelyhez jelenleg nincs kitöltött `tipusnev`; kizárólag CUPL4 saját binárisokból, README-ből és dokumentációból. A PTOC és külső források csak jelöltek maradnak.
4. A 488 típusnév-jelöltből a közvetlen CUPL4-kapcsolatok és a családszintű MCUPL-megfeleltetések további feloldása; a Cypress két-név/két-mnemonic sorai különösen nyitottak.
5. A 12 külső gyártói bizonyíték erősségének és hiányainak további bővítése; különösen a TI, AMD/MMI, SGS-Thomson, Exel és Intel típusnevek.
6. Az explicit LCC/PGA jelölések és egyéb tokozásinformációk ellenőrzése a CUPL4 saját forrásaiban; a lábszámból továbbra sem következtetünk tokozásra.

## Korlátok és tiltások

- Kizárólag `apps/CUPL4.zip` és `apps_extracted/CUPL4/` CUPL4-forrásai használhatók a támogatás igazolására.
- A CUPL32 csak fájlnév- és formátummintaként szolgál; a CUPL32 tartalma nem forrás.
- ABEL, PALASM, egyéb fejlesztőkörnyezet és a `tools/` könyvtár nem használható a CUPL4-adatok kiegészítésére.
- Pterm, fuse, fusemap, OLMC, rendelési kód és részletes architektúra-elemzés ebben a fázisban nem feladat.
- A `0DEV.LST`-ben való szereplés önmagában még nem elég a főlistába vételhez.

## Jelenlegi adatállományok

A főlista csak fejlécet tartalmaz, mert egyetlen cél JED-kimeneti képességét sem ellenőriztük még eszközönként. A 327 fizikai device-library azonosító külön jelöltállományban van.
