# CUPL4 – folytatási állapotlap

## 2026-12-15 – A 118 üres főlista-mező értelmezésének korrekciója

- A 118-as számláló a `tamogatott_eszközök.tsv` `cupl4_mnemonic_vagy_tipusnev` oszlopának üres celláit számolja; nem a gyártói típusnév nélkül maradt fizikai alkatrészek számát.
- A 118 üres cella bontása: 108 csomagváltozat és 10 belső családváltozat.
- A 108 csomagváltozat közül 97-nek a `valtozat_kapcsolatok.tsv` táblában kitöltött alap-mnemonicja/típusneve van; 11-nél az alapnévmező is üres. A korábbi csomagkutatás eredménye változatlan: 101 konkrét típus-/csomagjelölt, 4 családszintű csomagbizonyíték, 3 bizonyíték nélküli.
- A 10 családváltozat közül 8 alapcsaládhoz van külső gyártói típusjelölt, de a változatsaját alias nem bizonyított; 2 (`f18v8zd`, `f18v8zs`) alapcsaládjához sincs közvetlen gyártói típusforrás.
- Következésképpen a „118 üres típusmező” megfogalmazás félrevezető. Pontos megnevezés: „118 üres CUPL4 mnemonic/típusnév mező”. Ez nem jelenti 118 ismeretlen gyártói típusszám meglétét.
- A `g22v10lcc` példa jól mutatja a három külön szintet: CUPL4 belső azonosító/csomagváltozat (`g22v10lcc`), gyártói típus (`GAL22V10`), fizikai tokozás (PLCC). A felhasználó saját, feliratozott alkatrészzacskója ezt a GAL22V10 PLCC-változatot közvetlenül alátámasztja; ez felhasználói tárgyi bizonyíték, nem a CUPL4 csomag saját dokumentációja.
- A TSV-k automatikus átírását nem végeztük el: az alapnév vagy gyártói alias nem öröklődik át pusztán névhasonlóság alapján. A következő adatjavításnál a CUPL4 mnemonic, gyártói típus és tokozás külön mezőben kezelendő.

## 2026-12-15 – Aktuális fázisállapot: CUPL4 eszközlista és névfeloldási audit lezárva

- Az egyetlen fizikai eszközlista: 326 CUPL4 célazonosító; a `cupl4_mnemonic_vagy_tipusnev` mező 208 sorban kitöltött, 118 sorban üres. A főlista három új változatkapcsolati oszlopot kapott, így az alapazonosító, a külső gyártói típusnév-/csomagjelölt és a bizonyosság a főlistában is látható.
- A 118 üres mező nem 118 ismeretlen gyártói típus: 108 csomagváltozat (101 konkrét külső típus-/csomagjelölt, 4 családszintű csomagadat, 3 csomagbizonyíték nélkül) és 10 belső családváltozat.
- A 108 csomagváltozatból 97-nek a változatkapcsolati táblában kitöltött alap-mnemonicja/típusneve van; 11-nél az alapnévmező is üres. A 10 családváltozat közül 8 alapcsaládhoz van külső típusjelölt, 2-höz nincs közvetlen gyártói típusforrás.
- A változatsaját gyártói aliasok csak akkor vezethetők át, ha a pontos kapcsolat bizonyított; az alapnév puszta hasonlósága nem elegendő. A 108 csomagváltozat és a 10 családváltozat célzott vizsgálata lezárt.
- A 506 aliasjelölt külön kutatási állomány, nem része a 326 soros fizikai célkészlet tagsági feltételének. A gyártói aliasok teljes körű összeegyeztetése a későbbi, összes fejlesztőkörnyezetet együtt kezelő szakaszra marad; most nem indítok belőle újabb kutatási irányt.
- JEDPROBE/DOS-próbafordítás, pterm/fusemap/OLMC és rendelési kód-kutatás nem része ennek a lezárt CUPL4-listafázisnak.


## 2026-12-15 – Fizikai célkészlet korrekciója: PLD9000 kizárása

- A CUPL4 device-library nyers leltárában korábban 327 fizikai PLD-ként kezelt azonosító szerepelt. A PLD9000 felülvizsgálata alapján ez a szám eggyel csökken: a PLD9000 a korai CUPL virtuális célja, nem fizikai IC.
- A későbbi Advanced PLD kézikönyv a PLD mnemonic-előtagot Pseudo Logical Device-ként definiálja, és kimondja, hogy a virtuális eszköz nem fizikai eszköz; egy 1997-es CUPL-felhasználói beszámoló a PLD9000-et a VIRTUAL cél korábbi nevének nevezi. Ez későbbi/külső bizonyíték, nem a CUPL4 4.0a saját kézikönyve, ezért a kizárás indoklását bizonyítéki korláttal rögzítettem.
- A pld9000 sor kikerült a tamogatott_eszközök.tsv, eszközjelöltek.tsv és gyartoi_tipusnevek_jeloltek.tsv fájlokból. A nyers mcupl_gyartoi_lista.tsv kivonatban megmaradt, de VIRTUAL_CEL_KIZARVA besorolást kapott.
- Aktuális fizikai főlista: 326 cél, 208 kitöltött CUPL4 mnemonic/típusnév mező, 118 üres mező; a 118-as szám nem a gyártói típusnév nélkül maradt eszközök száma.
- Az explicit LCC/MLCC/PGA jelölés nélküli csoport 212 sor: 202 megnevezett, 10 üres. A fennmaradó 10 név nélküli célhoz nincs külön gyártói típusnév-jelölt; 108 további üres mező csomagváltozatokhoz tartozik, ahol az alapnév nem öröklődik automatikusan.
- A 0DEV.LST 342 bejegyzéséből 14 PROM/memória, valamint két nem fizikai cél (virtual, pld9000) marad kizárva; így 326 fizikai PLD-cél marad.
- A korábbi 118 üres főlista-mező célzott vizsgálata lezárult: a 108 csomagváltozatból 101 kapott konkrét külső típus-/csomagjelöltet, 4 csak családszintű csomagbizonyítékot, 3 csomagbizonyíték nélkül maradt; a 10 családváltozat egyikéhez sincs változatsaját gyártói alias. Külső gyártói név létezése önmagában nem bizonyítja a CUPL4 belső azonosítóval való pontos megfeleltetést.

## 2026-12-15 – A tokozásjelölés nélküli hiányzó nevek célzott felülvizsgálata

- A tamogatott_eszközök.tsv aktuális állapota: 326 célból 208-nak van kitöltött mnemonicja/típusneve, 118 mező üres.
- A 212, explicit LCC/MLCC/PGA jelölés nélküli sorból 202-nek van megnevezése, 10 maradt üres. A 212-es alcsoportban 15 sorhoz van közvetlen CUPL4 README-alapú gyártó–típusnév kapcsolat.
- A 10 üres sor mindegyike belső családváltozat: f16v8d, f16v8s, f18v8zd, f18v8zs, f20v8d, f20v8s, g16z8ma, g16z8ms, g16z8s, p16p8h. Mind a tíz szerepel a változatkapcsolati táblában, de egyikhez sincs közvetlen, változatsaját gyártói típusnév-megfeleltetés. Az alapcsalád neve nem örökíthető át automatikusan.
- A 506 fennmaradó gyártói típusnév-jelölt a már megnevezett architektúrák alternatív aliasait tartalmazza; ezek nem oldják fel automatikusan a tíz üres családváltozatot. A külső adatlapok a PLC16V8, PLC20V8, GAL16Z8 és HPL16P8 alapcsaládneveket igazolják, de nem a belső d/s/ma/ms/h variánsok pontos megfeleltetését.
- PLX448 feloldva: a CUPL4 saját EXAMPLES/VMESLAVE.PLD fájlja Device=plx448 és Company=PLX Technology mezőt, valamint Allowable Target Device Types: PLX448 megjegyzést tartalmaz. Ez közvetlen CUPL4-példaalapú névkapcsolat, ezért a főlistában a cupl4_mnemonic_vagy_tipusnev mező PLX448 értéket kapott. A részletes munkatáblát is frissítettem; a megoldott PLX448-sor kikerült a nyitott névjelöltek közül.
- A PLX448 névazonosítás nem JED-futtatási bizonyíték. A sor jed_kimenet_allapota értéke változatlanul nyitott; nem történt DOS-os futtatás vagy JEDPROBE.
- Az aktuális főlista: 326 fizikai PLD-cél, 208 kitöltött megnevezés, 118 üres megnevezés. A 212-es tokozásjelölés nélküli csoportból 10 maradt név nélkül.
**Állapot:** a CUPL4 fizikai PLD-eszközlistája összeállt: 326 fizikai célazonosító a saját DLIB-h device library alapján; a PLD9000 pszeudo/virtuális cél kizárva. A JEDPROBE nem kötelező munkalépés. A célonkénti JED-példák külön bizonyítéki megjegyzések, nem a lista tagsági feltételei.

## 2026-12-15 – Nyolc CUPL mnemonic mező kiegészítve

- A Lattice 1991 GAL Data Book compiler-support táblái közvetlenül megadják a GAL16V8A/B CUPL módneveit (G16V8MS, G16V8MA, G16V8AS), valamint a GAL20V8A/B módneveit (G20V8MS, G20V8MA, G20V8AS). A megfelelő CUPL4 belső azonosítók a 0DEV.LST-ben szerepelnek; a főlista mnemonic mezője kitöltve.
- A SGS 1988 CUPL 2.11b JEDEC-példa a g16v8s Device mnemonicot, a Praktyczny Elektronik 6/99 példaprogramja a g20v8s Device mnemonicot támasztja alá. Ezek külső, verziójukban eltérő példák; nem CUPL4 4.0a JED-futtatási igazolások.
- A nyolc új érték: G16V8MA, G16V8MS, G16V8AS, G20V8MA, G20V8MS, G20V8AS, G16V8S, G20V8S. A főlista korábbi állapota 194/327 kitöltött megnevezés volt; ezt a későbbi PLD9000-kizárás és további névfeloldások felülírták. Aktuális: 208/326 megnevezett, 118/326 üres. A 212 tokozásjelölés nélküli célból 202 megnevezett és 10 név nélküli.
- A gyártói GAL16V8A/B és GAL20V8A/B típusnév-kapcsolatok továbbra is külön jelöltként szerepelnek; a módnevek nem rendelési kódok.

## Az egyetlen eszközlista mezőinek aktuális állapota

A `catalogs/cupl4/tamogatott_eszközök.tsv` az egyetlen, 326 soros fizikai PLD-lista.

- **Belső CUPL4-azonosító:** 326/326 kitöltve.
- **Lábszám:** 326/326 kitöltve a `0DEV.LST` Pins mezője alapján.
- **CUPL/MCUPL mnemonic vagy belső típusnév:** 208/326 sorban van érték; ez nem minden esetben gyártói típusnév.
- **Közvetlen gyártó–típusnév páros:** a CUPL4 `README` 25 kapcsolatot közöl; ezek külön oszlopban szerepelnek.
- **Explicit tokozásjelölés a belső azonosítóban:** 94 `LCC`, 19 `MLCC`, 1 `PGA`; összesen 114 sor. A többi 212 sorban a CUPL4-forrás nem közöl explicit tokozásjelölést.
- A `LCC`, `MLCC`, `PGA` végződéseket változtatás nélkül őrizzük meg; nem következtetünk belőlük automatikusan PLCC/DIP vagy más konkrét tokozásra. A lábszám nem tokozás.

A következő kiegészítő munka kizárólag a hiányzó típusmegnevezések és a konkrét tokozások bizonyíték-alapú feloldása lehet. Rendelési kódok és pterm/fusemap/OLMC-adatok továbbra sem tartoznak ebbe a fázisba.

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
- `CUPLB.EXE` – fitter; 27 far-pointeres hibaüzenet-táblájában szerepel a `device not yet fully supported` szöveg. A `0015cb` literális kód nem található a nyomtatható karakterláncok között; a kiváltó feltétel nem azonosított.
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
- `PLD20.DL`, `PLD24.DL`, `PLD28.DL`, `PLD40.DL`, `PLD28SMT.DL`, `PLD44SMT.DL`, `PROMS.DL` – a belső azonosítók bináris forráskönyvtárai; mindegyik offset 199-től 24 bájtos rekordindexet tartalmaz, amelynek azonosítói sorrendben egyeznek a `0DEV.LST` megfelelő részhalmazával.
- `MCUPL.CFG` – CUPL4 menü-konfiguráció; a `d:\apps\cupl4\examples\` munkakönyvtárat mutatja.
- `INFO.TXT` – a külön CUPL-386 termék és a nagyobb FPGA/CPLD-családok elkülönítésére figyelmeztető termékleírás.
- `EXAMPLES/*.PLD` – 35 saját példafájl Device fejlécének feldolgozása; eredménye `pelda_celazonositok.tsv`.
- `CUPL0.TXT` – a parancssori súgó, a `-j` opció kifejezetten JEDEC download formatként szerepel.
- `SMALL.BLD`, `TRANSFER.BAT`, `PALASM.OPR` – a csökkentett könyvtárépítés és a PALASM→CUPL segédfolyamat ellenőrzése.

## Jelenlegi leltár

- `0DEV.LST` összes eszközsora: 342 (a hét forráskönyvtár mindegyik azonosítója egyeztetve).
- Fizikai PLD-ként kezelt device-library célazonosító: 326.
- `PROMS.DL` memória/PROM célazonosító: 14 (`ra...`), kizárva.
- Virtuális cél: 1 (`virtual`), kizárva.
- A jelöltlista 326 fizikai PLD-azonosítót tartalmaz; a közvetlen CUPLC.EXE névpárok kitöltöttek, a többi név feloldásra vár.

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
- Összesen: 342 különböző azonosító; 326 fizikai PLD marad a főlistában (14 PROM/memória + virtual + pld9000 kizárva).

## PTOC és további névjelöltek

- A `PTOC.EXE` 3.2a verziójú PALASM→CUPL fordító; 54 PAL típusnevet tartalmaz.
- 48 név belső azonosítóval névformailag egyeztethető; a CUPLC.EXE-ben közvetlenül párosítottakon túli nevek közül 15 került jelöltként a külön táblába.
- További 2 ATV2500/ATV2500 LCC névjelölt szerepel a `v2500` és `v2500lcc` azonosítókhoz; a kapcsolat nem explicit.
- `f7024` / PA7024, valamint 5AC312, 5AC324 és EP512 nem szerepelnek a CUPL4 eszközkönyvtárban; kizárva.

## Adatállományok aktuális számai

- Saját CUPL4 `.PLD` példák: 35; 31 fizikai PLD-cél, 3 PROM-cél, 1 cél nélkül.

- Fizikai PLD-jelöltek: 326.
- Eszközsorok kitöltött mnemonic/típusnévvel: 199; feloldatlan megnevezés: 127. A 118 üres sorból egyikhez sincs külön típusnév-jelölt; a gyártói aliasjelöltek a már megnevezett architektúrákhoz tartoznak.
- Közvetlen CUPL4 README alapján rögzített gyártói típusnevek: 25.
- Külön típusnév-jelöltek: 493 (a MCUPL Device Selection Guide családszintű megfeleltetései is külön jelöltként szerepelnek).
- A `tamogatott_eszközök.tsv` az egyetlen fizikai PLD-eszközlista, 326 sorral. Pontos CUPL4 4.0a / DLIB-h-26-9 JED-példa a `g16v8s`-hez van (két független forrás); a `p16r4`-hez egy CUPL 4.XX / DLIB-d-26-11 külső JED-példa is ismert, de ez nem azonos a repo pontos 4.0a buildjével. A lista többi eleménél nem követelmény külön külső JED-példa.

## MCUPL menüegyeztetés

- MCUPL.EXE belső Device List menüelemek: 180.
- 0DEV.LST-vel egyező belső mnemonicok: 177.
- Nem egyező elemek: két MISC kategória és P23SV8 (utóbbi nincs a CUPL4 device library-ben).
- A 326 fizikai PLD-célból 177 sorhoz került közvetlen MCUPL menü-mnemonic; ezek közül 117 korábban üres `tipusnev` mezőt töltött ki. A MCUPL gyártói útmutató javított kivonata 533 soros, 486 PLD-aliasjelölt kapcsolatot tartalmaz. A 177 menü-mnemonic közül a 0DEV.LST-vel egyezőket külön `mcupl_belso_menulista.tsv` tárolja.

## Végső könyvtár-egyeztetés

A `CUPL.DL` végső binárisban a 0DEV.LST mind a 342 azonosítója megtalálható (az `ep300` egy `Eep300` karakterláncba ágyazva). A forráskönyvtárak és a végső `CUPL.DL` egyezése teljes.

Az `INFO.TXT` CUPL-386-ra vonatkozó nagy PLD/FPGA megjegyzése általános, konkrét CUPL4 azonosítókat nem nevez meg, ezért önmagában nem alapja a 327 jelölt kizárásának. A PA7024 külön kivétel: a README csak CUPL-386 jövőbeli támogatásaként említi, és nincs CUPL4 device-library bejegyzése.

## Külső dokumentumokból származó részleges megerősítés

- A `g16v8s` belső azonosítóhoz két független CUPL 4.0a / DLIB-h-26-9 JED-példa került elő: az Oakland-anyag explicit fuse-map JEDEC-fájlt, az Elektronika Praktyczna cikke CUPL 4.0a / DLIB-h-26-9 fejlécű, fuse-adatokat és CSIM-tesztvektorokat is tartalmazó JED-fájlt közöl; a CUPL hozza létre a letölthető JED-et, a CSIM pedig a sikeresen ellenőrzött tesztvektorokat hozzáfűzheti. A saját 0DEV.LST ugyanezt a belső azonosítót 20 pin-es eszközként tartalmazza; ezért ez az első főlistába emelt, eszközazonosító-szinten igazolt tétel. A külső cikk JED-fájlja tényleges programozási adatokat tartalmaz, nem pusztán a `-j` opció említése.

A gyártói típusnév-külső bizonyíték táblában jelenleg 17 tétel van: National, Cypress, Signetics, Altera, Intel, Exel, SGS, Lattice és Praktyczny Elektronik források. Az Intel és Exel bizonyíték másodlagos/keresőindex-alapú; a Lattice 1991-es GAL-adatkönyve közvetlenül megfelelteti a G16V8MS/MA/AS és G20V8MS/MA/AS CUPL módneveket a GAL16V8A/B és GAL20V8A/B családoknak.

- A `p16r4` belső célhoz találtam egy 1990-es CUPL 4.XX mintát, amely JED fájlt készít. A mintakönyvtár DLIB-d-26-11, míg a CUPL4 4.0a DLIB-h, ezért ez nem tekinthető azonos verziójú bizonyítéknak.
- A National 1990 databook külsőleg megerősíti a README PAL1016C4 és PAL1016PE8 típuscsalád-neveit; a PAL1020RP4-re nem adott találatot.

## Device-library aliasvizsgálat

A hét `.DL` forrás és a végső `CUPL.DL` ASCII szövegében nem találtam gyártói alias-táblát; ezek belső azonosítókat tartalmaznak. A 128 üres típusnév-mezőből 10-hez van legalább egy gyártói típusnév-jelölt, 118-hoz nincs.

## Saját példafájlok ellenőrzése

- 35 `.PLD` példa; 31 fizikai PLD-jelölt azonosítója egyezik a `0DEV.LST`-vel.
- 3 `ra...` PROM-cél kizárva; 1 példa nem tartalmaz `Device` fejlécet.
- A példák nem JED-futtatási tesztek, csak a CUPL4 által deklarált célazonosítók bizonyítékai.
- A `pelda_celazonositok.tsv` tartalmazza a teljes egyeztetést, az eredeti `Allowable Target Device Types`, `Partno` és `Company` mezőket. A Partno nem lett automatikusan OPN-ként értelmezve. Ezek nem automatikus alias-megfeleltetések.

## Támogatási státusz – fontos korlátozás

A 326 fizikai PLD-azonosító könyvtári jelenléte igazolt, és mind a 326 szerepel az egyetlen eszközlistában. A CUPLB hibaüzenet-táblájában megtalálható a `device not yet fully supported` szöveg; az LDI kézikönyv ezt a könyvtári bejegyzéshez képest részleges eszköztámogatásként magyarázza. A konkrét érintett belső célazonosítók nem ismertek, ezért a figyelmeztetés nem eredményez külön kizárási vagy jelöltlistát. A `g16v8s`-hez két független külső JED-példa ismert.

## JEDPROBE – opcionális, nem kötelező segédeszköz

- `JEDPROBE.BAT` és `JEDPROBE.md` előkészített, de le nem futtatott állományok. A batch 327 célon próbafordítást készítene, azonban ez nem része a kötelező kutatási módszernek.
- A CUPL32 kutatásához hasonló statikus bizonyítékalapú feldolgozás önmagában folytatható; nem szükséges minden célra DOS-fordítást indítani.
- A JEDPROBE később opcionális ellenőrző eszközként használható, ha egy konkrét, statikusan fel nem oldható cél miatt indokolt. A jelenlegi feladatban nem kell futtatni.

## Következő konkrét lépések

1. A CUPL4 saját 106 fájlos forráskészletének szöveges és könyvtári leltára lezárult; a 326 fizikai PLD-cél, az 533 soros MCUPL Guide-kivonat, a 132 üres típusnévmező és a 132 változatkapcsolat külön állományokban rögzített.
2. A PLX464 MCUPL Guide-sor egyeztetése lezárva: a PLX gyártói csoport része, de nincs hozzá CUPL4 belső célazonosító vagy saját példa. Nem kerül a fizikai PLD-célok közé.
3. A 118 név nélküli, jelölt nélküli sor fel van bontva 108 csomagváltozatra és 10 családváltozatra. Nyolc családváltozathoz Lattice mód/família, National PAL16P8V, illetve általános GAL20V8 típusjelölt került; ezek nem rendelési kódok és nem JED-támogatási bizonyítékok.
4. A CUPLB `0015cb` jelölésének pontos oka statikus karakterlánc- és hibaüzenet-tábla-vizsgálattal nem oldható fel. A további érdemi lépés mélyebb 16 bites disassembly lenne, nem DOS-futtatás vagy JEDPROBE.
5. JED-bizonyíték szintenként: a `g16v8s`-hez két független, pontos CUPL 4.0a / DLIB-h-26-9 példa áll rendelkezésre; a `p16r4`-hez egy CUPL 4.XX / DLIB-d-26-11 külső JED-minta ismert, de ez nem azonos a repo 4.0a/DLIB-h buildjével. A `p16rp4` COUNT10 példája forráskód, nem JED. Ezek a példák kiegészítő bizonyítékok, nem módosítják a 326 soros eszközlista tagságát.

## Korlátok és tiltások

- Kizárólag `apps/CUPL4.zip` és `apps_extracted/CUPL4/` CUPL4-forrásai használhatók a támogatás igazolására.
- A CUPL32 csak fájlnév- és formátummintaként szolgál; a CUPL32 tartalma nem forrás.
- ABEL, PALASM, egyéb fejlesztőkörnyezet és a `tools/` könyvtár nem használható a CUPL4-adatok kiegészítésére.
- Pterm, fuse, fusemap, OLMC, rendelési kód és részletes architektúra-elemzés ebben a fázisban nem feladat.
- A `0DEV.LST`-ben való szereplés önmagában még nem elég a főlistába vételhez.

## Jelenlegi adatállományok

A főlista (`tamogatott_eszközök.tsv`) 326 fizikai PLD-célazonosítót tartalmaz. Nincs külön 326 soros nyitott jelöltlista; a JED-példával rendelkező `g16v8s` csak kiegészítő bizonyítéki megjegyzésben tér el.


## Bináris indexstruktúra – ellenőrzött

A hét forráskönyvtár mindegyikében offset 199-től 24 bájtos fix rekordindex található: 16 bájt nullával kitöltött belső azonosító és 8 bájt nem értelmezett bináris metaadat. A rekorddarabszám és sorrend minden könyvtárban pontosan egyezik a 0DEV.LST megfelelő részhalmazával (69 + 115 + 18 + 12 + 109 + 5 + 14 = 342). A végső CUPL.DL ugyanilyen indexe 342/342 egyezést ad a 0DEV.LST-vel. Ez a könyvtári tagság és a forrás→végső könyvtár átvezetés erős statikus bizonyítéka, de nem célonkénti JED-kimeneti bizonyíték.


## Explicit tokozásjelölések a belső azonosítókban

A 326 fizikai PLD-cél között 94 azonosító végződik `LCC`, 19 `MLCC`, 1 `PGA` jelöléssel. A jelöltek TSV-jében a 19 MLCC-sor külön javítva lett: `MLCC` végződésként szerepel, nem lett LCC-re normalizálva. Ezek a nyers CUPL4 belső azonosítókban explicit jelölések; a jelentésüket nem bővítjük találgatással. A lábszám és a jelölés külön információ.


## 2026-12-15 – frissített folytatási állapot

### A három párhuzamos vizsgálati szál eredménye

**1. CUPLB cél-eszköz modellhez kapcsoló szakasz / 0015cb**
- Az eredeti CUPLB.EXE statikus karakterlánc-vizsgálata megtörtént.
- A `device not yet fully supported:` üzenet a binárisban megtalálható; a szó szerinti `0015cb` kód nem.
- A CUPLB.EXE külön `p7c330` és `p7c331` azonosítókat is tartalmaz, de ezekből önmagukban nem következik teljes eszköztámogatás.
- Az LDI 1998-as Users Guide későbbi kiadása a `0015cb` jelentését tisztázza: van bejegyzés az eszközhöz a device library-ben, de az adott CUPL-verzió nem támogatja teljesen. A hiba konkrét célazonosítóhoz rendelése és a hiányzó képesség továbbra sem ismert. A 327 cél egyikét sem zárom ki és egyikét sem emelem támogatottá pusztán e hiba alapján.

**2. Feloldatlan típusnevek**
- A 326 fizikai PLD-célból 198 sorban van mnemonic/típusnév és 128 sor maradt üres.
- A 128 üres sorból 10 belső azonosítóhoz van legalább egy külön típusnév-jelölt; 118-hoz jelenleg nincs.
- A 24 azonosító: `v2500lcc`, `ep300`, `ep1200`, `ep1800`, `f100`, `f839`, `f9800`, `p16sp8`, `p20xrp8`, `p20xrp10`, `p20rsp6`, `p20rsp8`, `pc508`, `plx448`, `g16v8s`, `pld9000`, `g16v8ma`, `g16v8ms`, `g16v8as`, `g20v8ma`, `g20v8ms`, `g20v8as`, `p16p8v`, `g20v8s`.
- Ez a 24-es szám felülírja a korábbi 23-as összesítést. A jelöltek továbbra sem végleges gyártói aliasok.

**3. MCUPL Guide és belső Device List**
- A Device Selection Guide javított nyers listája 533 gyártó–típusnév bejegyzést tartalmaz.
- A korábbi 473 illesztéshez 11 családcsoport-alapú jelölt, valamint 2 közvetlen Guide-név/0DEV-ID egyezés (PLX448→plx448 és PLD9000→pld9000) társult; összesen 486 jelölt kapcsolat tartozik 180 különböző CUPL4 belső ID-hez.
- 46 Guide-bejegyzés a külön Bipolar PROM szakaszhoz tartozik, ezért kizártam. További 11 bejegyzés családcsoport-alapú ID-jelöltet kapott (EP310→ep300; EP512→ep312; Fairchild 93Z458/459→f100; Signetics 82S101/PLS101→f100; National 87X840 és TI TIFPLA840→f839; TC9801P→f9800; PALCE16V8→g16v8; PALCE20V8→g20v8), de ezek nem explicit alias-kapcsolatok. Két közvetlen név/ID-egyezést is felvettem: PLX448→plx448 és PLD9000→pld9000. Egy Guide-bejegyzés maradt egyeztetés nélkül: PLX464.
- A belső Device List 180 menüeleméből 177 egyezik a `0DEV.LST`-vel; két MISC kategória és a P23SV8 nem. A 177 menü-mnemonicból 117 korábban üres típusnévmezőt töltött ki.

### Módosított kutatási állomány

- `mcupl_gyartoi_lista.tsv`: 486 PLD-aliasjelölt (180 belső ID), 46 kizárt Bipolar PROM-bejegyzés és 1 egyeztetés nélkül maradt Guide-bejegyzés (PLX464).
- `valtozat_kapcsolatok.tsv`: 132 szerkezeti változatkapcsolat (114 csomagváltozat, 18 családváltozat), automatikus típusnév-örökítés nélkül. A `gyartoi_tipusnevek_jeloltek.tsv` 13 új MCUPL Guide-kapcsolattal (11 családcsoport-alapú, 2 közvetlen név/ID-egyezés), valamint 6 Lattice GAL mód/família, 1 National PAL16P8V és 1 generic GAL20V8 jelölttel bővült.
- `KUTATASI_NAPLO.md`: a 2026-12-15-i részletes vizsgálati eredmények rögzítve.
- A `gyartoi_tipusnevek_jeloltek.tsv` és a végleges `gyartoi_tipusnevek.tsv` közötti különbség változatlan: a bizonytalan MCUPL/Guide-kapcsolatok nem kerülnek át automatikusan a végleges táblába.

### Következő munka – ugyanebben a CUPL4-körben

1. A PLX464 Guide-sor vizsgálata lezárva: a bináris karakterlánctáblában a PLX448 utáni, gyártómezőt öröklő sor; nincs hozzá 0DEV.LST célazonosító, és saját példa sem. PLX448 viszont a VMESLAVE.PLD-ben közvetlenül szerepel.
2. A 118 név nélküli, jelölt nélküli sor teljes belső szerkezeti bontása elkészült: 108 csomagváltozat és 10 nem csomagvégződésű családváltozat. Hat családváltozathoz külső Lattice adatkönyv ad mód/família jelöltet, egyhez National PAL16P8V, egyhez pedig a Praktyczny Elektronik cikke GAL20V8 családjelöltet ad; automatikus névátörökítés nem történt. A részletes 132 soros változatkapcsolati munkatábla: `valtozat_kapcsolatok.tsv`.
3. A CUPLB `0015cb` dokumentációs jelentése tisztázott (device library-bejegyzés létezik, de a jelenlegi CUPL-verzió nem támogatja teljesen az eszközt). Nyitott kérdés már nem a hibaszöveg jelentése, hanem az, hogy a CUPL 4.0a 326 fizikai PLD-célja közül mely belső azonosítók érintettek, és pontosan mely eszközmodell-képesség hiányzik. A hiba a CUPLB cél-eszköz modellhez kapcsoló/egyenletleképező szakaszában keletkezik; a végső fusemap/JED-generáló modul a CUPLC. További 16 bites disassembly csak a célonkénti feltétel megismeréséhez lehet érdemi; kötelező DOS-futtatás és JEDPROBE nincs.
4. A JED-kimeneti főlista csak új, célazonosítóhoz köthető JED-bizonyíték alapján bővíthető. Jelenleg továbbra is egyetlen igazolt célazonosító van: `g16v8s`, egy fuse-map JEDEC-példával és egy CSIM-tesztvektoros JED-példával.

**Korlátlanul érvényes:** a jelenlegi fázis továbbra sem pterm/fuse/fusemap/OLMC- vagy rendelésikód-kutatás. Ezek későbbi fázisok.


### A típusnév nélküli sorok csomagváltozat szerinti bontása

- A 128 üres típusnévmezőből 89 `LCC`, 19 `MLCC`, 1 `PGA` végződésű; 19 belső azonosítón nincs ilyen végződés.
- Mind a 109 csomagváltozatnak van azonosítható alapazonosítója a CUPL4 326 soros fizikai listájában.
- A 109 alapazonosítóból 98-nak már van típusneve; 11 alapazonosító maga is név nélküli: `g16z8ma`, `g16z8ms`, `g16z8s`, `g20v8ma`, `g20v8ms`, `g20v8s`, `g20v8as`, `p20rsp6`, `p20rsp8`, `p20xrp10`, `p20xrp8`.
- A 24 jelöltes üres sorból 1 csomagváltozat (`v2500lcc`) és 23 család-/alapazonosító; a 118 jelölt nélküli sorból 108 csomagváltozat és 10 további családváltozat.
- Az alapazonosító-kapcsolat nem bizonyít gyártói alias-egyezést; a névátörökítés nem történt meg.

A CUPLB.EXE MZ fejléc szerinti DOS-kép 86 412 bájt, a GitHubon tárolt teljes fájl 87 852 bájt; a különbség 1 440 bájt, amely teljes egészében nullákból áll. A fejléc 1192 relokációt és 5120 bájtos fejlécet jelez, CS:IP = 0000:0000. Ez nem oldotta fel a `0015cb` hiba feltételét.


### A megmaradt 118 név nélküli sor pontosabb bontása

- 108 sor csomagváltozat (LCC/MLCC/PGA); mindegyikhez létezik alapazonosító, de a típusnév öröklése nem bizonyított.
- A 18 családváltozatból 8-hoz van külső típusnév-jelölt: 6 Lattice mód/família jelölt (`g16v8ma`, `g16v8ms`, `g16v8as`, `g20v8ma`, `g20v8ms`, `g20v8as`), egy National `PAL16P8V` jelölt (`p16p8v`) és egy általános `GAL20V8` jelölt (`g20v8s`). A további 10 jelölt nélküli: `f16v8s`, `f16v8d`, `f18v8zd`, `f18v8zs`, `p16p8h`, `f20v8s`, `f20v8d`, `g16z8s`, `g16z8ma`, `g16z8ms`.
- A 6 Lattice-jelölt közvetlenül a gyártói GAL-adatkönyv CUPL módválasztó táblájából származik; a National `p16p8v` kapcsolatot az exact PAL16P8V gyártói adatlap és a belső ID suffixe együtt csak jelöltként támasztja alá; a `g20v8s`→GAL20V8 kapcsolatot egy 1999-es CUPL-példa Device sora és az ugyanott megnevezett fizikai GAL20V8 alkatrész támasztja alá. A többi 10 családváltozathoz nincs közvetlen gyártói alias-bizonyíték. A típusneveket egyik esetben sem örökítettem át automatikusan.

### CUPLB hibaüzenet-tábla

A CUPLB.EXE-ben 27 far-pointeres hibaüzenet-tábla található. A `device not yet fully supported:` szöveg a 0-alapú 15. (16.) bejegyzés, a `132B:043E` mutatóval. Ez az üzenet helyét azonosítja, de a `0015cb` jelölés és a kiváltó feltétel közötti kapcsolatot nem.

## 2026-12-15 – legutóbbi folytatási állapot

### CUPLB.EXE
- A teljes, GitHubról lekért CUPLB.EXE bájtszintű vizsgálata pontosította a fájlméretet: 87 852 tárolt bájt; az MZ fejléc 86 412 bájtos DOS-képet deklarál, utána 1 440 nulla bájt áll.
- A `device not yet fully supported:` üzenet a fájl 0x14AEE offsetjén, egy általános, nullával lezárt hibaüzenet-sorozatban található. A 27 far-pointeres táblában a 16. bejegyzés mutatója 132B:043E.
- A `0015cb` literális továbbra sincs a binárisban. A mutató és a szöveg helye ismert, de a kiváltó kódág, a hibakód jelentése és az érintett célok köre nem. Teljes 16 bites disassembly nem készült; ebből a vizsgálatból nem következik kizárás vagy támogatás.

### JED-kimenet
- Új, célzott keresési körben a `p16r4`, `p20l8`, `g20v8s`, `p16l8` és `p22v10` belső célokra nem találtam CUPL 4.0a / DLIB-h-26-9 verzióazonos JED-példát.
- A keresés újra megtalálta az Elektronika Praktyczna 2/94 JED-fájlját, de az is `g16v8s`; az Oakland University explicit fuse-map JEDEC-példája szintén `g16v8s`. Ezek két független forrás, de csak egyetlen belső célazonosítót igazolnak.
- A CUPL 4.7a / DLIB-h-36-11, 4.9a / DLIB-h-39-8 és 5.0a / DLIB-h-40-2 példák verzióeltérés miatt nem használhatók CUPL4 4.0a bizonyítékként.

### Aktuális döntés
- A `tamogatott_eszközök.tsv` egyetlen, 327 fizikai PLD-célt tartalmazó lista; a `g16v8s` külső JED-példája kiegészítő bizonyíték, nem külön státuszkategória.
- A 326 fizikai PLD-cél egyetlen listában szerepel a CUPL4 device-library tagsága alapján; a célonkénti JED-futtatási vizsgálat nem a lista tagsági feltétele.
- JEDPROBE és kötelező DOS-futtatás továbbra sincs napirenden. Pterm/fuse/fusemap/OLMC és rendelési kód kutatása továbbra is későbbi fázis.
- A típusnév-jelölt állomány aktuális összesítése: 507 jelöltsor, 22 külső bizonyítéksor; a 128 üres típusnévmezőből 10-hez van jelölt, 118-hoz nincs (108 csomagváltozat + 10 családváltozat).

A részletes binárisvizsgálat és a keresési források a `KUTATASI_NAPLO.md` legutolsó, 2026-12-15-i bejegyzésében szerepelnek.

### SGS 1992 adatkönyvi ellenőrzés
- A SGS 1992 GAL adatkönyvében talált CUPL 4.0a / ST-CUPL példák (`g16v8s`, DLIB-h-200-9) dokumentációs/Expanded Product Terms fájlok, nem JED-fájlok; új támogatott célazonosítót nem adnak.
- A DLIB-h-200-9 eltér a csomag saját DLIB-h revíziójától. A CUPL 2.11b példák verzióeltérés miatt kizártak.
- Ez a negatív ellenőrzés sem változtat a főlistán: egyetlen igazolt JED-cél marad `g16v8s`.

### 0015cb – dokumentációs jelentés tisztázva
- A Logical Devices, Inc. CUPL Users Guide (©1983, 1998) CUPLB hibatáblázata szerint: `0015cb device not yet fully supported` = van bejegyzés az eszközhöz a device library-ben, de az aktuális CUPL-verzió nem támogatja teljesen.
- A CUPLB a leírás szerint a cél-eszköz modellhez kapcsoló / egyenletleképező lépés; a CUPLC a végső Design Fitter, amely fusemapet és JEDEC-fájlt készít. A 0015cb ezért korai eszközmodell-támogatási korlát, nem közvetlenül a JED-fájl generálási hibája.
- A hivatkozott kézikönyv 1998-as, nem a csomag 1990-es mellékelt dokumentációja. A hibaszöveg egyezése erős bizonyíték a jelentésre, de nem azonosítja, hogy a CUPL 4.0a 326 fizikai PLD-célja közül melyek érintettek, és pontosan mely funkciók hiányoznak.
- A `0015cb` számjegyes kód nem szerepel a CUPLB.EXE karakterláncaiban; a hiba jelentését a kézikönyv szöveges dokumentációja oldotta fel. További bináris visszafejtés ennek a jelentésnek a megállapításához már nem szükséges.
- A főlista 326 fizikai PLD-célt tartalmaz; a külső JED-példával rendelkező `g16v8s` nem különül el a listában, és a többi célra nem állítunk eszközönkénti JED-futtatási igazolást.
- JEDPROBE és kötelező DOS-futtatás továbbra sincs napirenden.

Forrás: LDI CUPL Users Guide (©1983, 1998), CUPLB Module Error Messages, 221–222. oldal; modulfolyamat, 13–14. oldal: https://www.qsl.net/bh1phl/a/cupl_for_gal16v8/CUPL_USERS_GUIDE.pdf

## 2026-12-15 – A tíz belső családváltozat külső ellenőrzése

- A 10 családváltozatból négy alapcsaládhoz találtam külső gyártói dokumentumot: f16v8 → Signetics PLC16V8; f20v8 → Signetics PLC20V8; g16z8 → SGS/Lattice GAL16Z8; p16p8 → Harris HPL16P8.
- A Signetics 1989 PLD Data Manual a PLC16V8 és PLC20V8 típusokat fizikai, erasable/OTP PAL-eszközként dokumentálja. Az SGS-Thomson 1988 GAL Products Manual a GAL16Z8-at fizikai 24 lábú, nyolc OLMC-s GAL-ként írja le. A Protel eszközlistája a Harris HPL16P8 létezését igazolja.
- Ezek a külső források az alapcsalád fizikai gyártói típusát igazolják, nem a CUPL4 belső változatok pontos megfeleltetését. A Guide a PLC16V8, PLC20V8, GAL16Z8 és HPL16P8 neveket csak az alap f16v8/f20v8/g16z8/p16p8 azonosítókhoz kapcsolja. Ezért a f16v8d/s, f20v8d/s, g16z8s/ma/ms és p16p8h sorokban nem örökítettem át automatikusan a neveket.
- Az f18v8zd és f18v8zs családváltozatokhoz ebben a körben sem gyártói típusnevet, sem közvetlen aliasforrást nem találtam.
- A főlista változatlanul 326 fizikai célt, 208 megnevezett és 118 üres sort tartalmaz. A 10 családváltozatból egyikhez sem áll rendelkezésre közvetlen, belső variánsra szóló névmegfeleltetés; 108 további üres sor csomagváltozat.


## 2026-12-15 – A 108 üres csomagváltozat első adatkönyvi köre

- A GitHub-visszaolvasás alapján a `valtozat_kapcsolatok.tsv` 114 csomagváltozatot tartalmaz; közülük 108-nak üres a főlista típusnév-mezője, 6 már megnevezett.
- Külső adatkönyvek alapján konkrét PLCC/LCC opciót dokumentáltam 16 külön belső változathoz: Altera EP600/EP900 (2), Lattice GAL20V8/GAL22V10/GAL6001 (3), National PAL12L10/PAL14L8/PAL16L6/PAL18L4/PAL20L2/PAL20C1/PAL20L8/PAL20R4/PAL20R6/PAL20R8/PAL20RA10 (11), valamint AMD/TI PAL20L8/R4/R6/R8 (ugyanaz a 4 belső cél, két gyártói családjelölttel).
- A gyártói típusnevek csomagváltozat-specifikus jelöltként kerültek a `valtozat_kapcsolatok.tsv` utolsó oszlopába. A főlista nem változott; nincs automatikus alapnév-örökítés, rendelésikód-kutatás vagy JED-támogatási állítás.
- A további 92 üres csomagváltozat és a 10 családváltozat kutatása nyitott.


## 2026-12-15 – Csomagváltozatok második külső ellenőrzési köre

Újabb 10 üres csomagváltozathoz találtam konkrét külső csomagolási adatot:

- Signetics: `f167lcc` → PLS167 (24-pin DIP és 28-pin PLCC); `f173lcc` → PLS173 (24-pin DIP és 28-pin PLCC); `f473lcc` → PLC473 (24-pin DIP és 28-pin PLCC). Ezekhez az 1987/1989 Signetics PLD Data Book közvetlen ordering-information táblákat tartalmaz.
- AMD/MMI: `p20rp4lcc`, `p20rp6lcc`, `p20rp8lcc`, `p20xrp4lcc`, `p20xrp6lcc`, `p20xrp8lcc`, `p20xrp10lcc`. A PADS Libraries Reference Guide AMD CAD-könyvtára a PAL20RP4L/6L/8L és PAL20XRP4L/6L/8L/10L változatokat LCC28SQ csomaghoz rendeli. Ez másodlagos CAD-könyvtári bizonyíték, nem gyártói adatlap; ezért csak csomagváltozat-jelöltként rögzítettem.

A két kör együtt 26 külön, korábban üres CUPL4 csomagváltozathoz ad külső csomagolási bizonyítékot. A 108 üres csomagváltozatból így 82 marad külső csomagbizonyíték nélkül. A főlista továbbra is 326 fizikai célból 208 megnevezett és 118 üres sort tartalmaz; a főlista mezőit nem töltöttem ki automatikusan. Rendelési kód- és JED-kutatás nem történt.

Források:
- Signetics 1987 PLD Data Book, PLS167: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1987_Signetics_pldData.pdf#page=192
- Signetics 1989 PLD Data Book, PLS173: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=177
- Signetics 1989 PLD Data Book, PLC473: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=195
- PADS Libraries Reference Guide, AMD library, PAL20RP/PAL20XRP: https://www.freecalypso.org/pub/CAD/PADS/pdfdocs/pads_libraries_ref.pdf#page=47


## 2026-12-15 – Csomagváltozatok harmadik ellenőrzési köre

Újabb 7 korábban üres belső csomagváltozathoz került külső bizonyíték:

- Signetics: `f168lcc` → PLS168 és `f179lcc` → PLS179 PLCC(28) változatára másodlagos programozó-/kompatibilitási listák adnak adatot. Ezek nem gyártói adatlapok, ezért gyengébb bizonyítéki fokozatban maradnak.
- National: `p20x4lcc`, `p20x8lcc`, `p20x10lcc` → PAL20X4/X8/X10. A National 1990 PLD Data Book az Exclusive-OR PAL családhoz 28-lead PLCC JEDEC és non-JEDEC pin-konverziót, valamint V/XV csomagkódot ad.
- AMD/MMI: `p1020p8lcc` → PAL10H20P8 (24-pin SKINNYDIP/28-pin PLCC); `p1020ev8lcc` → PAL10H20EV8/PAL10020EV8 (24-pin DIP/28-pin PLCC). Az utóbbihoz Philips gyártói adatlap áll rendelkezésre.

A három kör összesen 33 külön, eredetileg név nélküli CUPL4 csomagváltozathoz ad külső csomagolási bizonyítékot. A 108 üres csomagváltozatból 75 marad külső csomagbizonyíték nélkül. A `p20l10lcc` esetén a National adatlap csak sales-office egyeztetéssel elérhető PLCC-opciót említ; ezt nem számoltam megerősített csomagváltozatnak. A főlista változatlan, és a bizonyítékok nem jelentenek JED-kimeneti igazolást.

Források:
- National PAL20X4/X8 adatlapok és 1990 PLD Data Book: https://datasheets.pl/elementy_czynne/IC/PAL/PAL20X4.pdf#page=9 ; https://datasheets.pl/elementy_czynne/IC/PAL/PAL20X8.pdf#page=9 ; https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=112
- AMD/MMI PAL10H20P8 adatlap: https://device.report/m/1ca2d08993138223d7928ad2110741a14d0f89f2414f6871ef2ec5b4af9f04bc
- Philips 10H20EV8/10020EV8 adatlap: https://www.alldatasheet.com/html-pdf/15020/PHILIPS/10H20EV8-4F/250/1/10H20EV8-4F.html
- Signetics PLS168/PLS179 másodlagos csomaglisták: https://manuals.plus/m/396fee0b0c545d6e7f4064292987ff76f51e58c1356ec967c43bcc8280f6fecc.pdf#page=15 ; https://device-search.up.railway.app/sa?adapter=ASM28P


## 2026-12-15 – Csomagváltozatok negyedik ellenőrzési köre

Újabb 5 belső változathoz találtam csomagolási bizonyítékot:

- Atmel `v750lcc` → ATV750 PLCC: az Atmel 0459 alkalmazási jegyzet közvetlenül a CUPL `V750LCC` nevet rendeli az ATV750 PLCC változathoz. Ez az eddigi legerősebb, közvetlen CUPL-azonosítót és gyártói változatot összekapcsoló csomagbizonyíték.
- Signetics `f502lcc` → PLHS502: az 1987 Philips/Signetics PLD Data Book 52-pin PLCC változatot dokumentál.
- AMD/MMI `p32r16lcc` → PAL32R16: az 1986 MMI Data Book 40/44-pin LCC/PLCC opciót sorol fel.
- AMD/MMI `p64r32pga` → PAL64R32: ugyanaz a Data Book 84/88-pin változatnál PGA opciót is megad.
- AMD/MMI `p32vx10lcc` → PAL32VX10: az AMD Data Book PLCC csomagot és külön PLCC package jelölést mutat.

A négy kutatási kör összesen 38 külön, korábban üres CUPL4 csomagváltozathoz ad külső csomagolási bizonyítékot. A 108 üres csomagváltozatból 70 marad bizonyíték nélkül. A főlista változatlan; ezek továbbra is külső csomagváltozat-jelöltek, nem automatikusan végleges CUPL4 aliasok, és nem JEDEC-kimeneti igazolások.

Források:
- Atmel 0459 Application Note: https://ww1.microchip.com/downloads/en/Appnotes/Atmel-0459-PLD-Using-ATV750-750B-ATF750C-ApplicationNote.pdf#page=1
- Signetics PLHS502 Data Book: https://bitsavers.trailing-edge.com/components/philips/_dataBooks/1987_IC13_Philips_Semi-Custom_PLD_Logic_Devices.pdf#page=94
- MMI 1986 LSI Data Book: https://datasheet.datasheetarchive.com/originals/scans/Scans-107/DSASCANS15-58650.pdf#page=4
- AMD PAL32VX10 Data Book: https://device.report/m/1ca2d08993138223d7928ad2110741a14d0f89f2414f6871ef2ec5b4af9f04bc


## 2026-12-15 – Csomagváltozatok ötödik ellenőrzési köre

Újabb 12 belső változathoz került csomagolási bizonyíték:

- TI `f506lcc`/`f507lcc` → TIBFPLS506/TIBPSG507: 28-pin PLCC-ként másodlagos adapter-/programozói listák említik. A TIBPSG507 TI adatlapja a megtalált változatban JT/NT DIP-t mutat, ezért ez a két megfeleltetés alacsonyabb bizonyosságú, nem gyártói ordering proof.
- MMI `p20s10lcc`, `p20rs10lcc`, `p20rs8lcc`, `p20rs4lcc` → PAL20S10/RS10/RS8/RS4: az 1985 MMI LSI Data Book mind a négy architektúránál 24(28) pin és L/NL chip-carrier/PLCC opciót ad.
- TI `p20sp8lcc` → TIBPAL20SP8: a TI 1988 Data Book kifejezetten műanyag és kerámia chip-carrier csomagokat sorol fel.
- Cypress `p20g10lcc` → PLDC20G10: gyártói adatlap külön LCC, standard PLCC és JEDEC PLCC pinoutot dokumentál.
- AMD/TI/Atmel `p22v10lcc` → PAL22V10/TIBPAL22V10/AT22V10: AMD gyártói ordering tábla PLCC-t, TI referencia commercial PLCC és military chip-carrier csomagokat, másodlagos BPM lista Atmel PLCC-változatot igazol.
- TI `p22vp10lcc` → TIBPAL22VP10: gyártói adatlap PLCC (FN) és LCCC (FK) 28-pin változatot sorol.
- AMD `p22p10alcc` → AMPAL22P10A: PADS 9.4 CAD-könyvtár LCC28SQ csomagot, másodlagos BPM lista PLCC(28) változatot mutat.
- AMD `p22xp10lcc` → AMPAL22XP10: másodlagos BPM programozói eszközlista PLCC(28) változatot sorol fel; gyártói ordering tábla még hiányzik.

Az öt kör összesen 50 külön, korábban név nélküli CUPL4 csomagváltozathoz ad külső csomagolási adatot. A 108 üres csomagváltozatból 58 marad bizonyíték nélkül. A gyengébb másodlagos források külön jelölve maradnak; a főlista nem változott, és nincs JED-kimeneti állítás.

Források:
- TI TIBPAL20SP8 Data Book: https://device.report/m/58f94626777034986ddfb15e213ec154fcaef06b6657a2ceea9b949709dbe61e
- MMI 1985 LSI Data Book: https://yibeiic-shop.oss-cn-hangzhou.aliyuncs.com/media/collection/pal20rs8cnshrpp01234-YaBJdlIn-bqVVrzL6q.pdf#page=4
- Cypress PLDC20G10 datasheet: https://www.teledynedefenseelectronics.com/e2vhrel/Signal%20Chain%20Datasheets/Documents/CYP_20G10_10B.pdf#page=9
- AMD PAL22V10 datasheet: https://www.silicon-ark.co.uk/datasheets/pal22v10-pal22v10a-datasheet-amd.pdf#page=3
- TI PAL Programming Reference Guide: https://www.ti.com.cn/cn/lit/ug/szza050/szza050.pdf#page=2
- TI TIBPAL22VP10 datasheet: https://img.quarktwin.com/product/pdf/bf44e30829342d25a588036f6c8d8140.pdf#page=17
- PADS 9.4 AMD library: https://www.freecalypso.org/pub/CAD/PADS/pdfdocs/pads_libraries_ref.pdf#page=47
- Másodlagos adapter/programozói listák: https://support.elmark.com.pl/programatory/hilo/archiwum/All-11P2/devlist/Converter.pdf#page=4 ; https://device-search.up.railway.app/sa?adapter=ASM28P


## 2026-12-15 – Csomagváltozatok hatodik ellenőrzési köre

Újabb 14 belső változathoz került külső csomagolási adat:

- Lattice RAL: `p14p8lcc` → RAL14P8, `p16p6lcc` → RAL16P6, `p18p4lcc` → RAL18P4, `p20p2lcc` → RAL20P2, `p20p8lcc` → RAL20P8. Másodlagos Elnec programozói listák PLCC28 változatokat sorolnak fel; gyártói ordering táblát még nem találtam.
- TI `p20l10lcc` → TIBPAL20L10: az 1988 TI Data Book FN (28-pin PLCC) és FK (28-pin ceramic leadless chip carrier) csomagváltozatot dokumentál. A National PAL20L10 PLCC opciója ugyanabban a National könyvben csak sales-office egyeztetéssel érhető el, ezért azt nem tekintettem megerősítettnek.
- TI 19-input PAL család: `p19l8rlcc`, `p19r4rlcc`, `p19r6rlcc`, `p19r8rlcc` → TIBPALR19L8/R4/R6/R8; valamint `p19l8tlcc`, `p19r4tlcc`, `p19r6tlcc`, `p19r8tlcc` → TIBPALT19L8/R4/R6/R8. A TI 1988 Master Selection Guide FK/FN/JT/NT csomagokat sorol a 24-pin R19/T19 családhoz; az 1987 AMP socket katalógus a PLCC28 változatokat is egyenként felsorolja.

A hat kutatási kör összesen 64 külön, eredetileg név nélküli CUPL4 csomagváltozathoz ad külső csomagolási adatot. A 108 üres csomagváltozatból 44 marad bizonyíték nélkül. A Lattice RAL tételek másodlagos programmer-lista adatai, a TI R19/T19 tételekhez gyártói package-family adat és külön socket-katalógus is rendelkezésre áll. A főlista továbbra is változatlan.

Források:
- TI 1988 Master Selection Guide: https://www.bitsavers.org/components/ti/_dataBooks/1988_SSYC005A_TI_Semiconductor_Products_Circuit_Design_Tools_and_Support_Master_Selection_Guide.pdf#page=212
- AMP 1987 IC Socket Catalog: https://www.bitsavers.org/components/amp/catalogs/1987_87-798_AMP_IC_Sockets.pdf#page=127
- TI TIBPAL20L10 Data Book: https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf#page=148
- Lattice RAL package listing (secondary): https://www.elnec.com/sw/dev_html/lattice_dev.htm


## 2026-12-15 – MLCC csomagváltozatok MMI-adatkönyvi feloldása

A 19 darab `MLCC` végű CUPL4 csomagváltozathoz közös, erős külső forrás került elő: az 1985-ös MMI LSI Data Book 20/24-pin PAL/HAL táblája az alábbi típusoknál felsorolja az opcionális L/NL chip-carrier csomagokat: PAL12L10, PAL14L8, PAL16L6, PAL18L4, PAL20L2, PAL20C1, PAL20L10, PAL20X10, PAL20X8, PAL20X4, PAL20L8, PAL20R8, PAL20R6, PAL20R4, PAL20RA10, PAL20S10, PAL20RS10, PAL20RS4 és PAL20RS8.

A könyv csomagkulcsa szerint L = Leadless Chip Carrier, NL = Plastic Leadless Chip Carrier; a part-number kulcsban M = military temperature grade. Ez erősen alátámasztja, hogy a CUPL4 `MLCC` belső végződése katonai/kerámia LCC csomagváltozatot jelölhet, de a CUPL4 saját fájljaiban nem találtam explicit rövidítésfeloldást. Ezért a változatkapcsolati táblában a 19 sorhoz MMI típusnév-jelölt és forrás került, a rövidítés pontos szemantikája továbbra is dokumentációs megjegyzésként szerepel.

Ez a kör 19 új belső változatot érintett; a hat korábbi körrel együtt 83 külön, korábban üres CUPL4 csomagváltozathoz van külső csomagolási adat. A 108 üres csomagváltozatból 25 marad külső bizonyíték nélkül. A főlista változatlan, és a rendelési kódokat nem bontottam ki.

Forrás: 1985 MMI LSI Data Book, PAL part-number/package key és 20/24-pin PAL/HAL package tables: https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf


## 2026-12-15 – Csomagváltozatok hetedik ellenőrzési köre

Újabb 16 belső változathoz került konkrét típus-/csomagadat, további 4-hez csak családszintű csomagbizonyíték:

- Lattice GAL20V8: `g20v8malcc` → GAL20V8A/883 (28-pin LCC), `g20v8slcc` → GAL20V8S (28-lead PLCC), `g20v8aslcc` → GAL20V8AS (28-lead PLCC). A `g20v8mslcc` csak családszintű csomagbizonyítékot kapott; a pontos belső változatmegfeleltetés nincs igazolva.
- SGS-Thomson GAL16Z8: `g16z8malcc`, `g16z8mslcc`, `g16z8slcc` esetén az 1988 GAL Products Manual C = Plastic Chip Carrier opciót dokumentál. A három CUPL belső változat pontos gyártói suffix-megfeleltetése nem ismert, ezért csak családszintű megjegyzés került be.
- National ECL PAL: `p1016ld4lcc`, `p1016ld8lcc`, `p1016rd4lcc`, `p1016rd8lcc` → PAL1016LD4/LD8/RD4/RD8. PLCC opciót másodlagos Dataman eszközlista sorol fel; közvetlen National ordering tábla nem került elő.
- AMD/MMI ECL PAL: `p1020eg8lcc` → PAL10H20EG8/PAL10020EG8; a PADS CAD-könyvtár LCC28SQ változatot sorol fel.
- AMD Enhanced PAL20RP10 család: `p20rp4alcc`, `p20rp6alcc`, `p20rp8alcc`, `p20rp10alcc`. Az AMD 1988 adatkönyv közös LCC/PLCC package diagramot és 28-pin PLCC opciót ad a család RP4/RP6/RP8/RP10 tagjaihoz. A CUPL belső `a` suffix jelentését nem oldottam fel.
- AMD `p22cv10lcc` → PALC22V10H (FN = PLCC), `p22rx8lcc` → PAL22RX8A (28-pin chip carrier/PLCC), `p29m16lcc` → PALC29M16, `p29ma16lcc` → PALC29MA16 (LCC és azonos pinoutú PLCC).

A hetedik kör 16 konkrét típus-/csomagkapcsolatot és 4 családszintű csomagmegjegyzést adott. A korábbi körökkel együtt 99 csomagváltozathoz van típus-/csomagjelölt, 4 továbbihoz csak családszintű csomagadat; 5 változathoz még nincs külső csomagbizonyíték. A főlista változatlan.

Források:
- Lattice 1992 GAL Data Book, GAL20V8A/883: https://bitsavers.trailing-edge.com/components/latticeSemiconductor/_dataBooks/1992_Lattice_GAL_Data_Book.pdf#page=196
- Lattice 1991 GAL Data Book: https://www.scribd.com/document/410718052/GAL-Databook-1991-pdf
- SGS-Thomson 1988 GAL Products Manual: https://bitsavers.trailing-edge.com/components/sgs/_dataBooks/1988_SGS-THOMSON_Programmable_Logic_Manual_GAL_Products_1st_Ed.pdf#page=56
- Dataman 2017 device list (National PAL1016 PLCC, secondary): https://datasheet.datasheetarchive.com/originals/crawler/dataman.com/dc7ac059faae9a053931d9b63b7081fa.pdf#page=23
- PADS 9.4 AMD library (PAL10H20EG8 LCC): https://www.freecalypso.org/pub/CAD/PADS/pdfdocs/pads_libraries_ref.pdf#page=45
- AMD 1988 PAL Device Data Book (AmPAL20RP10 family, PAL22RX8A, PALC29M16/MA16, PALC22V10H): https://manuals.plus/m/4aac0fca854549d518272dbd99f87a89dc713fed947bc0ee563448a9c5fda7e6


## 2026-12-15 – A 108 csomagváltozat célzott vizsgálatának lezárása

Az utolsó két, korábban bizonyíték nélküli változathoz is előkerült gyártói csomagadat:

- `p1020g8lcc` → AMD/MMI PAL10H20G8: az 1988 AMD PAL Device Data Book 24-pin SKINNYDIP és 28-pin PLCC csomagot, FN = PLCC jelölést ad.
- `p12p10lcc` → TI TIBPAL12P10: az 1985 TI TTL Data Book a TIBPAL12H10/L10/P10 csoporthoz műanyag és kerámia chip-carrier opciót is megad, és a P10 28-pin chip-carrier pinoutját is közli.

**A 108-as üres csomagváltozat-csoport végső állapota:**

- 101 sorhoz konkrét gyártói típusnév- és csomagjelölt került a változatkapcsolati táblába.
- 4 sorhoz csak családszintű csomagbizonyíték van; a CUPL belső változat pontos gyártói aliasa nincs igazolva: `g16z8malcc`, `g16z8mslcc`, `g16z8slcc`, `g20v8mslcc`.
- 3 sorhoz nem találtam hiteles külső csomagolási bizonyítékot: `p20rsp4lcc`, `p20rsp6lcc`, `p20rsp8lcc`. A CUPL4 MCUPL jelöltlistában a TIBPAL20RSP4/RSP6/RSP8 nevek szerepelnek, de TI gyártói adatlapot vagy package-ordering táblát nem találtam; ezeket nem vezettem le a PAL20RS vagy PAL20SP családból.

A teljes 108-as célzott vizsgálat ezzel lezárható: 105 sorhoz van legalább külső csomagolási adat, ezen belül 101 konkrét típus-/csomagjelölt és 4 családszintű megjegyzés; 3 sor dokumentáltan bizonyíték nélkül maradt. A főlista változatlanul 326 fizikai PLD-célt, 208 megnevezett és 118 üres gyártói típusnév-mezőt tartalmaz. A 108-as vizsgálat nem töltötte fel automatikusan a főlistát, nem kutatott rendelési kódokat, és nem állított JED-kimeneti támogatást.

Források:
- AMD PAL10H20G8 Data Book: https://manuals.plus/m/4aac0fca854549d518272dbd99f87a89dc713fed947bc0ee563448a9c5fda7e6
- TI TIBPAL12P10 Data Book: https://electronicsandbooks.com/edt/manual/Electronic%20Component%20Databook%20Datasheet/Brand/Texas%20Instruments/Data%20Book/1985%20Texas%20Instruments%20The%20TTL%20Data%20Book%20for%20Design%20Engineers%20Volume%203%20European%20Edition%203880780579%20%5B350%5D.pdf#page=71


## 2026-12-15 – A 10 belső családváltozat vizsgálatának lezárása

A 118 üres főlista-mezőből a 108 csomagváltozat vizsgálatát követően a fennmaradó 10 belső családváltozatot is külön ellenőriztem:

| CUPL4 belső ID | Alapcsalád | Külsőleg igazolt alapcsalád-típus | Változatsaját megfeleltetés |
|---|---|---|---|
| `f16v8d` | `f16v8` | Signetics PLC16V8 | nincs igazolva |
| `f16v8s` | `f16v8` | Signetics PLC16V8 | nincs igazolva |
| `f18v8zd` | `f18v8z` | nincs közvetlen típusforrás | nincs igazolva |
| `f18v8zs` | `f18v8z` | nincs közvetlen típusforrás | nincs igazolva |
| `f20v8d` | `f20v8` | Signetics PLC20V8 | nincs igazolva |
| `f20v8s` | `f20v8` | Signetics PLC20V8 | nincs igazolva |
| `g16z8ma` | `g16z8` | SGS/Lattice GAL16Z8 | nincs igazolva |
| `g16z8ms` | `g16z8` | SGS/Lattice GAL16Z8 | nincs igazolva |
| `g16z8s` | `g16z8` | SGS/Lattice GAL16Z8 | nincs igazolva |
| `p16p8h` | `p16p8` | Harris HPL16P8 | nincs igazolva |

A CUPL4 MCUPL Guide a PLC16V8, PLC20V8, GAL16Z8 és HPL16P8 neveket az alapazonosítókhoz kapcsolja. A Signetics 1989, SGS-Thomson 1988, illetve a Protel 98 külső dokumentumok az alapcsaládok fizikai típusainak létezését alátámasztják. Ezekből azonban nem következik a CUPL4 belső `d`, `s`, `z`, `ma`, `ms` vagy `h` változatok pontos gyártói típusa, üzemmódja vagy programozási megfeleltetése. Az `f18v8z` családhoz közvetlen gyártói típusforrás sem került elő.

**Lezárási döntés:** egyik alapcsalád-típusnevet sem örökítjük át a változatokra. A 10 sor üres marad a főlista gyártói típusnév-mezőjében, amíg változatsaját bizonyíték nem kerül elő. Ez nem jelenti azt, hogy az eszközök fizikailag nem léteznek vagy a CUPL4 nem tartalmazza őket; kizárólag a pontos gyártói névkapcsolat nincs bizonyítva.

Ezzel a korábbi 108 csomagváltozatos kutatással együtt a 118 üres főlista-mező mindegyike célzott vizsgálaton esett át. A főlista változatlan: 326 fizikai PLD-cél, 208 kitöltött és 118 üres gyártói típusnév-mező. A 118 üres mezőből 101 csomagváltozathoz konkrét külső típus-/csomagjelölt, 4-hez csak családszintű csomagadat, 3-hoz nincs csomagbizonyíték; a 10 családváltozatnál nincs változatsaját gyártói alias.

Ez a lezárás nem JED-futtatási igazolás, nem rendelési kód-kutatás, és nem pterm/fusemap/OLMC-feldolgozás.

Kapcsolódó külső források:
- Signetics 1989 PLD Data Manual, PLC16V8: https://bitsavers.computerhistory.org/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=63
- Signetics 1989 PLD Data Manual, PLC20V8: https://bitsavers.org/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=99
- SGS-Thomson 1988 GAL Products Manual, GAL16Z8: https://bitsavers.trailing-edge.com/components/sgs/_dataBooks/1988_SGS-THOMSON_Programmable_Logic_Manual_GAL_Products_1st_Ed.pdf#page=56
- Protel 98 PLD device catalog, HPL16P8: https://www.paperzz.com/doc/5629484/protel-98-%E5%BD%93%E6%99%82%E3%81%AE%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0


## 2026-12-15 – A változatkapcsolatok megjelenítése a főlistában

- A `tamogatott_eszközök.tsv` 326 sora változatlanul egyetlen fizikai célkészletet alkot; három új oszloppal bővült: alap belső azonosító, külső változat-típusnévjelölt és bizonyítéki/bizonyossági megjegyzés.
- A 118 üres CUPL4 mnemonic/típusnév mező ettől nem változott, mert ezek a cellák a CUPL4 belső mnemonic/típusnév mezői, nem a gyártói aliasok. A külső típusnév-jelöltek most külön oszlopban láthatók.
- `g22v10lcc`: alap `g22v10`; külső típusjelölt `Lattice:GAL22V10`; a PLCC csomagkapcsolat külső adatkönyvi forrásokkal és a felhasználó saját feliratozott GAL22V10 PLCC alkatrészeivel is összhangban van.
- A felhasználó TIBPAL22V10-es korábbi tesztje `g22v10` célként sikeres volt. Ez gyakorlati kompatibilitási tapasztalat, nem bizonyíték arra, hogy a `p22v10` kizárólag TI-típus lenne.
- A `p22v10` többgyártós jelöltkapcsolatait nem szűkítettük le: a TI TIBPAL22V10 mellett AMD/Atmel/Cypress és más PAL22V10-változatok is külön forrásadatok.



## 2026-12-15 – Gyártói típusnév-jelöltek főlistához rendelése

- A `gyartoi_tipusnevek_jeloltek.tsv` 506 rekordját belső CUPL4-azonosító szerint összerendeltem a `tamogatott_eszközök.tsv` főlistával.
- A 506 rekord 185 külön belső azonosítóhoz tartozik; mind a 185 azonosító megtalálható a 326 soros főlistában. Így 185 főlistasor kapott összesített jelöltlistát és jelöltenkénti forrás-/korlátozás-leírást; 141 sorban ezek a mezők üresek maradtak.
- A főlista 14 oszlopos. Az új mezők: `kulso_gyartoi_tipusnev_jeloltek_osszesitve` és `jeloltek_forras_es_korlatozas`.
- A 326 célazonosító, a belső mnemonic/típusnév és a közvetlen CUPL4 README-alapú gyártói névkapcsolatok nem változtak. Egyetlen jelöltet sem emeltünk át automatikusan elfogadott aliasnak.
- A 506 jelölt forrásmegoszlása: 448 MCUPL Device Selection Guide családcsoport-/prefix-illesztés; 15 PTOC 3.2a PALASM→CUPL típusnév-lista; 43 egyéb README-, példafájl-, kézikönyv- vagy külső adatkönyvi kapcsolat. Az eredeti bizonytalansági megjegyzések minden jelöltnél megmaradtak.
- A `gyartoi_tipusnevek_jeloltek.tsv` marad a részletes, rekord-szintű munkatábla; a főlista új mezői ennek az azonosító szerinti összesítését adják.
- JED-futtatás, rendelési kód-bontás, pterm/fusemap/OLMC-kutatás nem történt.


## 2026-12-15 – A gyártói típusnév-jelöltek bizonyossági szintjének szétválasztása

- A `gyartoi_tipusnevek_jeloltek.tsv` mezőneve `cupl4_belso_azonosito_jelolt` lett, mert a korábbi név túl erős, igazolt kapcsolat látszatát kelthette.
- Új `kapcsolat_szintje` oszlop rögzíti a jelölt forrásának típusát. A főlista `jeloltek_forras_es_korlatozas` mezője ezt a besorolást is tartalmazza.
- 506 rekord besorolása: 448 családcsoport/prefix-alapú MCUPL-jelölt; 15 PTOC külső segédprogram-lista; 12 többes README-név, nem egyértelmű párosítással; 11 MCUPL célcsoport/menükörnyezet; 9 példa-/kézikönyv-kapcsolat; 11 külső forrásalapú jelölt.
- A 448 MCUPL-jelölt nem 448 bizonyított gyártói alias. A `cupl4_belso_azonosito_jelolt` a kutatásban használt célazonosító-jelöltet jelenti; a konkrét egyedi alias-kapcsolat nincs igazolva.
- Példa: az `ep600` családcsoporthoz társított EP600/EP610/EP630 és más gyártói nevek nem tekinthetők automatikusan az `ep600` pontos CUPL4-aliasainak. A forrás csak csoport-/prefix-környezetet ad.
- A 326 főlistasor, a 185 érintett azonosító és a 141 jelölt nélküli sor változatlan. A jelöltek státuszát nem emeltük igazolt aliasra.
- JEDPROBE, DOS-futtatás, rendelési kód-kutatás és pterm/fusemap/OLMC-feldolgozás nem történt.


A 448 családcsoport/prefix-alapú rekord 171 külön belső azonosító-jelöltet érint. Ezért a 448-as szám rekordokat, a 171-es szám érintett célazonosító-csoportokat jelent; egyik szám sem bizonyított alias-kapcsolatok száma. A fennmaradó 58 rekord 44 további belső azonosítóhoz kapcsolódik, más típusú bizonyítéki alapokon (15 PTOC-listaelem és 43 README-, MCUPL-célcsoport/menükörnyezet-, példa-/kézikönyv- vagy külső forrású jelölt).


## 2026-12-15 – GAL16V8/GAL20V8 bizonyítékmező pontosítása

A Lattice 1991-es GAL Data Book 16V8/20V8 fejezete az alap G16V8/G20V8 mnemonicot is Auto Mode Select módként sorolja fel a G16V8MA/MS/AS, illetve G20V8MA/MS/AS mellett. A külső bizonyítéktábla belsőazonosító-mezőjét ennek megfelelően javítottam. Ez külső család-/módmegfeleltetés, nem CUPL4 4.0a JED-bizonyíték; a GAL16V8/GAL20V8 jelöltek státusza változatlan. A 448/171 családcsoportos jelöltkészletből ez a korrekció nem emel át rekordot igazolt aliasnak.


## 2026-12-15 – EP312 családcsoport keresztellenőrzése

Az Intel 5AC312 és az Altera EP512 egyaránt 12-makrocellás, programozható product-term allokációt használó EPLD a gyártói adatlapok szerint; a CUPL4 README mindkettőt automatikus product-term allokációval rendelkező eszközként említi, a MCUPL Guide pedig az `ep312` célcsoport környezetében sorolja fel őket. Ez megerősíti a családszintű kapcsolatot, de nem ad egyedi alias-kulcsot. A két név jelölt marad. Az 1995-ös Altera EP312/EP324 adatlap CUPL-támogatási megjegyzése későbbi verziójú bizonyíték, nem a CUPL4 4.0a igazolása.


## 2026-12-15 – EP600/EP610 családszintű bizonyíték

Az 1990-es Altera Data Book az EP610A, EP630 és EP610 típusokat az EP600 sorozat tagjaiként nevezi meg. A CUPL4 README az EP630-at közvetlenül az EP600 belső mnemonichoz rendeli; ez az EP610-re családszintű kapcsolatot támogat, de nem bizonyít egyedi CUPL4 alias-kulcsot vagy JED-kimenetet. Az EP610 ezért jelölt marad.


## 2026-12-15 – EP900/EP1800 családtagok keresztellenőrzése

Az 1990-es Altera Data Book az EP910-et az EP900 sorozat, az EP1810-et az EP1800 sorozat tagjaként nevezi meg. A MCUPL Guide ezekhez az `ep900`, illetve `ep1800` célcsoportot társítja. Az Intel 5C180 48-makrocellás EPLD-ként dokumentált, összhangban az Altera EP1810 48 makrocellás architektúrájával. Ezek családszintű kapcsolatok; az EP910, EP1810 és 5C180 nem vált igazolt CUPL4 alias-szá.


## 2026-12-15 – Intel 5C121 kompatibilitási jelölt

Az 1989-es Intel Microcomputer Programmable Logic Handbook szerint az Intel 5C121 teljesen kompatibilis az Altera EP1210-zel. A CUPL4 MCUPL Guide az EP1210-et az `ep1200` célcsoportban sorolja fel, ezért a 5C121 külső kompatibilitási jelöltként bekerült az `ep1200` sorhoz. Ez nem explicit CUPL4 alias-kulcs és nem JED-bizonyíték; jelöltként marad. A jelölttábla 507 rekordos, a 185 érintett belső ID és a 326 fizikai cél változatlan; a külső bizonyítéktábla 38 tételes.


## 2026-12-15 – P22V10 Atmel/TI keresztmegfeleltetések

Az 1996-os WinCUPL 4.7b kézikönyv az Atmel AT22V10/L DIP-változatát P22V10, PLCC-változatát P22V10lcc néven sorolja fel; a TI 1989-es proLogic 1.97 kézikönyve a TIBPAL22V10 típust explicit módon P22V10 névhez rendeli. Ezek a CUPL4 MCUPL Guide családcsoportos jelöltjeit erősítik, de nem CUPL4 4.0a alias-bizonyítékok. A jelöltek státusza változatlan. A külső bizonyítéktábla 40 tételes; a jelölttábla 507 rekordos maradt.


## 2026-12-15 – Atmel ATF22V10B/L jelölt a G22V10 célhoz

Az 1996-os WinCUPL 4.7b kereszthivatkozás az Atmel ATF22V10B/L DIP változatát G22V10, PLCC változatát G22V10lcc mnemonicra rendeli. Ez külső, későbbi compiler-forrásból származó jelölt, nem CUPL4 4.0a alias- vagy JED-bizonyíték. A jelölttábla 508 rekordos, a 185 érintett belső ID és a 326 fizikai cél változatlan; a külső bizonyítéktábla 41 tételes.


## 2026-12-15 – TI proLogic kereszthivatkozás: 15 további célcsalád

A TI 1989-es proLogic kézikönyv B függelékének kereszthivatkozása további 15, a CUPL4 MCUPL Guide-ban is szereplő TI-típust rendel P-mnemonicokhoz (P16N8/P18N8, P16L8/R4/R6/R8, P20L8/R4/R6/R8/L10/X4/X8/X10, P22VP10). A megfeleltetés másik compilerből származik, ezért a jelöltek státusza változatlan; nem bizonyít CUPL4 4.0a JED-kimenetet. A 15 rekord forrásleírása és a főlista aggregált sora frissült. A külső bizonyítéktábla 56 tételes, a jelölttábla 508 rekordos maradt.


## 2026-12-15 – AMD AmPAL22V10 / P22V10 keresztellenőrzés

Az AMD 1988-as PLPL V2.1 kézikönyve szerint az AmPAL22V10 adatbázisfájl neve P22V10; a CUPL4 MCUPL Guide az AmPAL22V10-et a p22v10 célcsoportban sorolja fel. Ez a jelöltet erősítő külső keresztellenőrzés, nem CUPL4 4.0a alias- vagy JED-bizonyíték. A jelölttábla 508 rekordos, a külső bizonyítéktábla 57 tételes maradt.


## 2026-12-15 – AMD PLPL V2.1: 13 további AmPAL-család

Az AMD 1988-as PLPL V2.1 leírása 13 további, a CUPL4 MCUPL Guide-ban szereplő AMD/MMI jelöltet támogat a P + numerikus típusjelölésű adatbázisnév-szabállyal (18P8, 23S8, 20L10, 20RP, 22XP10, 20XRP, 29M16/29MA16 családok). Ez külső compiler-korroboráció, nem CUPL4 4.0a alias- vagy JED-bizonyíték; a jelöltek státusza változatlan. A külső bizonyítéktábla 70 tételes, a jelölttábla 508 rekordos maradt.


## 2026-12-15 – Atmel 4.0a verziószintű keresztellenőrzés

Az 1996-os WinCUPL 4.7b kereszthivatkozás az ATF16V8B/L→G16V8 és ATF20V8B/L→G20V8 kapcsolatokat, továbbá az ATV750→V750 és ATV2500→V2500 kapcsolatokat 4.0a ajánlott verziószinttel sorolja fel. Az ATF16V8B/L és ATF20V8B/L új külső jelölt lett; az ATV750/ATV2500 meglévő jelöltek bizonyítékleírása frissült. Ez erős verziószintű külső korroboráció, nem a repo CUPL4 4.0a binárisainak futtatási/JED-példája. A jelölttábla 510 rekordos, a 185 érintett ID és 326 fizikai cél változatlan; a külső bizonyítéktábla 73 tételes.


## 2026-12-15 – Intel 5C060/5C090/5C180 explicit Altera-kompatibilitás

Az Intel 1989-es adatkönyve explicit módon 100%-os hardverkompatibilitást állít: 5C060↔EP600, 5C090↔EP900, 5C180↔EP1800. A CUPL4 MCUPL Guide mindhárom Intel-típust a megfelelő célcsoportban sorolja fel. Ez erős hardver-kompatibilitási bizonyíték, de nem CUPL4 alias- vagy JED-futtatási bizonyíték; a jelöltek státusza változatlan. A külső bizonyítéktábla 75 tételes, a jelölttábla 510 rekordos maradt.


## 2026-12-15 – Intel 85C060/85C090 JEDEC-kompatibilitás

Az Intel PLD610/85C060 adatlap function/pin/JEDEC kompatibilitást sorol fel EP600/EP610/EP610A/EP630/PALCE610/85C060/5C060 eszközökre; a PLD910/85C090 adatlap ugyanezt EP900/EP910/EP910A/85C090/5C090 eszközökre. Ez összhangban van a CUPL4 README 85C060→EP600 és 85C090→EP900 megfeleltetésével, de nem CUPL4 4.0a futtatási/JED-példa. A külső bizonyítéktábla 77 tételes.


## 2026-12-15 – Tektronix P22V10 CUPL-tervpélda

A Tektronix 1990/1991-es szervizkézikönyvében szerepel Device p22v10 fejlécű .PLD terv, amely a GAL22V10 és PALCE22V10 típusokat engedélyezett alternatívaként sorolja fel. A PALCE22V10 p22v10 jelöltje közvetlen CUPL-tervpélda kategóriába került; a Lattice GAL22V10 új p22v10 jelöltként bekerült (a g22v10 jelöltje mellett). A compiler verziója és CUPL4 4.0a JED-kimenet nincs megadva, ezért egyik kapcsolat sem igazolt alias. A jelölttábla 511 rekordos, a 185 belső ID és 326 fizikai cél változatlan; a külső bizonyítéktábla 78 tételes.


## 2026-12-15 – Cypress PALC22V10 és PAL22V10C különválasztása

Az 1994-es Cypress adatkönyv a PALC22V10, PALC22V10B és PAL22V10C típusokat külön termékként sorolja fel. A CUPL4 README csak a PAL22V10C→P22V10 kapcsolatot mondja ki; a PALC22V10 külön jelölt marad, nem örökli automatikusan a másik típus megfeleltetését. A külső bizonyítéktábla 79 tételes, a jelölttábla 511 rekordos.


## 2026-12-15 – Jelölt-azonosító átfedés pontosítása

Újraszámolva: a családcsoport/prefix kategória 447 rekordot és 171 belső ID-t tartalmaz; a többi kategória 64 rekordja 46 ID-t érint. A két ID-halmaz 32 elemben átfed; csak 14 ID szerepel kizárólag a családcsoporton kívüli kategóriákban. Így a teljes unió 185 belső ID. A README korábbi „44 további ID” száma hibás volt, javítva.


## 2026-12-15 – Cypress PALCE22V10/PALC22V10 kapcsolat

A Cypress adatlap szerint a PALCE22V10 a PALC22V10, PALC22V10B és PALC22V10D helyettesítő eszköze. A CUPL4 MCUPL Guide a PALC22V10-et p22v10 családcsoportban sorolja fel, a Tektronix P22V10-tervpélda pedig a PALCE22V10-et engedélyezett alternatívaként nevezi meg. Ez család-/helyettesítési korroboráció, nem explicit CUPL4 4.0a alias vagy JED-bizonyíték. A külső bizonyítéktábla 80 tételes.


## 2026-12-15 – F153 Signetics/Harris/ICT keresztellenőrzés

A Signetics 82S153/PLS153/PLHS153 eszközök 18×42×10 FPLA-családkörnyezetben szerepelnek; Harris közös HPL-77153/82S153 adatlapot adott ki; ICT PEEL153 pedig pin- és JEDEC-fájl-kompatibilis drop-in replacement a PLS153-hoz. A PLS153A nem került a jelöltek közé, mert saját adatlapja szerint a PLS153 algoritmussal nem programozható. Ezek gyártói/fizikai kapcsolatok, nem CUPL4 4.0a alias- vagy JED-futtatási bizonyítékok. A külső bizonyítéktábla 83 tételes.


## 2026-12-15 – F105/F173 Signetics/TI/ICT keresztellenőrzés

A Signetics/Mullard katalógus a 82S105→PLS105 és 82S173→PLS173 átnevezést dokumentálja; a Signetics termékadatok PLS105 16×48×8 FPLS, PLS173 22×42×10 FPLA szervezést adnak. ICT PEEL173 pin- és JEDEC-fájl-kompatibilis drop-in replacement a PLS173-hoz. A TI proLogic TIB82S105B-t A105B-nek nevezi, nem F105-nek; ez nem CUPL4 ellenbizonyíték, de nem is erősíti a TIB82S105/F105 kapcsolatot. A külső bizonyítéktábla 87 tételes.


## 2026-12-15 – P16R4/P16RP4 CUPL-példák és JED-bizonyíték

A CUPL Programmer's Reference Guide p16r4 SAMPLE.JED példája tényleges CUPL 4.XX JED-fejlécet és fuse-map sorokat mutat, `Device p16r4`, DLIB-d-26-11, Allowable Target Types PAL16R4/82S155 mellett. Ez külső CUPL 4.XX példa, nem a repo pontos 4.0a/DLIB-h futtatása. A 82S155→PLS155 gyártói átnevezés alapján mindkettő p16r4 jelölt lett. A COUNT10.PLD `Device p16rp4` és PAL16RP4 allowable target példát ad, de JED-et nem. A repo WAITGEN/WGTTL példái f155 alatt PAL16R4/82S155 alternatívát neveznek meg; a jelölt besorolása frissült. A jelölttábla 513 rekordos, a külső bizonyítéktábla 88 tételes.


## 2026-12-15 – Jelölt-azonosító átfedés a P16R4/P16RP4 bővítés után

Újraszámolva: 513 rekord; 445 családcsoport/prefix rekord 171 ID-n; a másik 68 rekord 49 ID-t érint. Az ID-halmazok 35 elemben átfednek, 14 ID csak a nem-családcsoportos kategóriákban szerepel; teljes unió 185 ID.


## 2026-12-15 – PAL16R4 alternatíva f155 és p16r4 alatt

A repo WAITGEN.PLD/WGTTL.PLD példái `Device f155` mellett PAL16R4/82S155 alternatívákat neveznek meg; a National PAL16R4 új CUPL4-példa jelölt lett az f155 célhoz. A külső CUPL 4.XX SAMPLE.PLD/SAMPLE.JED példa `Device p16r4` mellett ugyanezt a PAL16R4/82S155 párt sorolja fel, és p16r4 JED-fájlt mutat; a National PAL16R4 p16r4 jelöltje is CUPL-példa kategóriába került. Ezek tervszintű alternatívák, nem általános CUPL4 4.0a aliasok. A jelölttábla 514 rekordos, 444 családcsoport/prefix és 17 CUPL-példa kategóriájú rekorddal.


## 2026-12-15 – Jelölt-azonosító átfedés a PAL16R4 bővítés után

Újraszámolva: 514 rekord; 444 családcsoport/prefix rekord 171 ID-n; a másik 70 rekord 49 ID-t érint. Az ID-halmazok 35 elemben átfednek, 14 ID csak a nem-családcsoportos kategóriákban szerepel; teljes unió 185 ID. A 70 nem-családcsoportos rekord 15 PTOC és 55 egyéb rekord.


## 2026-12-15 – P22CV10: PEEL22CV10/PAL22V10 JEDEC-kompatibilitás

Az ICT 1989-es kézikönyve szerint a PAL22V10 JEDEC-fájlja kompatibilis a PEEL22CV10 eszközzel, fordítás nélkül használható. A CUPL4 MCUPL Guide az ICT PEEL22CV10 típust p22cv10 családkörnyezetben sorolja fel. Ez fizikai JEDEC-kompatibilitás, nem CUPL4 4.0a fitter/JED-futtatási bizonyíték. A külső bizonyítéktábla 89 tételes.


## 2026-12-15 – Lattice GAL/CUPL compiler-support mátrix

A Lattice 1991 GAL Data Book 7-1. oldali, 1991. májusi Logic Compiler Support táblázata a Logical Devices CUPL támogatását jelöli GAL16V8A/B, GAL20V8A/B, GAL18V10, GAL22V10/B, GAL26CV12, GAL20RA10 és GAL6001 családokra. A CUPL4 MCUPL Guide a megfelelő Lattice típusokat a g16v8/g20v8/g18v10/g22v10/g26cv12/g20ra10/g6001 családkörnyezetben sorolja fel. Ez gyártói compiler-support korroboráció, nem pontos CUPL4 alias vagy JED-bizonyíték; a jelöltstátuszok változatlanok. A külső bizonyítéktábla 90 tételes.


## 2026-12-15 – Lattice GAL16V8/GAL20V8 CUPL-mód-mnemonic megfeleltetés

A Lattice 1991 GAL Data Book explicit CUPL neveket ad meg: GAL16V8A/B → G16V8 (Auto), G16V8MS (Registered), G16V8MA (Complex), G16V8AS (Simple); GAL20V8A/B → G20V8/G20V8MS/G20V8MA/G20V8AS. A CUPL4 0DEV.LST tartalmazza ezeket a célazonosítókat. A két alap Lattice jelölt külső forrásalapú státuszt kapott; a módváltozatok már ilyenek voltak. Ez explicit gyártói compiler-mnemonic kapcsolat, nem CUPL4 4.0a JED-futtatási bizonyíték.


## 2026-12-15 – Jelöltstatisztika a Lattice GAL16V8/GAL20V8 pontos mnemonicok után

A két alap Lattice jelölt külső forrásalapú státuszba került, ezért a 514 rekordos táblában 442 családcsoport/prefix, 15 PTOC, 12 README-többes név, 11 MCUPL-környezet, 17 CUPL-példa és 17 külső forrásalapú rekord van. A családcsoportos 442 rekord 171 ID-t érint; a többi 72 rekord 49 ID-t, ebből 35 ID átfedés, 14 csak a többi kategóriában. A teljes unió 185 ID.


## 2026-12-15 – Lattice GAL18V10/22V10/26CV12/20RA10/6001 support

A Lattice 1991 GAL Data Book compiler-support mátrixa a Logical Devices CUPL támogatását jelöli GAL18V10, GAL22V10/B, GAL26CV12, GAL20RA10 és GAL6001 családokra. A CUPL4 MCUPL Guide a megfelelő Lattice típusokat a g18v10/g22v10/g26cv12/g20ra10/g6001 családkörnyezetben sorolja fel. Az öt jelölt külső forrásalapú státuszt kapott; a pontos CUPL mnemonic és a repo 4.0a JED-kimenete nincs külön igazolva.


## 2026-12-15 – Aktuális jelöltstatisztika a Lattice GAL-bővítés után

Az 514 rekordos jelölttábla jelenlegi kategóriái: 437 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 22 külső forrásalapú jelölt. A családcsoportos 437 rekord 169 ID-t érint; a másik 77 rekord 52 ID-t, ebből 36 ID átfedés és 16 csak a nem-családcsoportos kategóriákban szerepel. A teljes unió 185 ID; a főlista 326 fizikai célazonosítója változatlan.


## 2026-12-15 – ispGAL16Z8 / G16V8S

A Lattice 1991 GAL Data Book az ispGAL16Z8 Simple módjához CUPL G16V8S device type-ot rendel, és azt írja, hogy GAL16V8-ként kezelhető, GAL16V8 JEDEC-fájlokkal programozható. A CUPL4 0DEV.LST-ben szerepel g16v8s, ezért a Lattice ispGAL16Z8 külső forrásalapú jelöltként bekerült. A forrás későbbi a repo 4.0a csomagjánál; runtime-próba nincs.


## 2026-12-15 – Aktuális jelöltstatisztika az ispGAL16Z8 után

A jelölttábla 515 rekordos: 437 családcsoport/prefix, 15 PTOC, 12 README-többes név, 11 MCUPL-környezet, 17 CUPL-példa és 23 külső forrásalapú jelölt. A családcsoportos 437 rekord 169 ID-t érint; a másik 78 rekord 52 ID-t, 36 ID átfedéssel és 16 csak a nem-családcsoportos kategóriákban. A teljes unió 185 ID.


## 2026-12-15 – Signetics 82S/PLS átnevezések nyolc F-családban

Az 1991-es Signetics/Mullard katalógus explicit módon rögzíti a 82S103/151/157/159/161/162/167/168 típusok PLS103/151/157/159/161/162/167/168 nevekre átnevezését (167/168 A változatokkal együtt). A CUPL4 MCUPL Guide a neveket a megfelelő f103/f151/f157/f159/f161/f162/f167/f168 családkörnyezetekben sorolja fel. A 16 Signetics jelölt külső forrásalapú státuszt kapott; ez gyártói névkapcsolat, nem CUPL4 4.0a alias- vagy JED-bizonyíték.


## 2026-12-15 – Aktuális jelöltstatisztika a Signetics 82S/PLS átnevezések után

Az aktuális 515 rekordos jelölttábla kategóriái: 421 családcsoport/prefix, 15 PTOC, 12 README-többes név, 11 MCUPL-környezet, 17 CUPL-példa és 39 külső forrásalapú jelölt. A családcsoportos 421 rekord 163 ID-t érint; a másik 94 rekord 60 ID-t, ebből 38 átfedés és 22 kizárólag nem-családcsoportos ID. A teljes unió 185 ID; a külső bizonyítéktábla 91 tételes.


## 2026-12-15 – F163 Signetics 82S163→PLS163

A Signetics/Mullard 1991-es katalógus a 82S163 típust PLS163 névre átnevezettként jelöli; a CUPL4 MCUPL Guide mindkét nevet f163 családcsoportban sorolja fel. A két jelölt külső forrásalapú státuszt kapott, de ez nem explicit CUPL4 4.0a alias- vagy JED-bizonyíték.


## 2026-12-15 – Aktuális jelöltstatisztika az F163 átnevezés után

A jelölttábla 515 rekordos: 419 családcsoport/prefix, 15 PTOC, 12 README-többes név, 11 MCUPL-környezet, 17 CUPL-példa és 41 külső forrásalapú jelölt. A családcsoportos 419 rekord 162 ID-t érint; a másik 96 rekord 61 ID-t, ebből 38 átfedés és 23 kizárólag nem-családcsoportos ID. A teljes unió 185 ID; a külső bizonyítéktábla 91 tételes.


## 2026-12-15 – Aktuális jelöltstatisztika a f105/f153/f173/f179 bővítés után

A jelölttábla 515 rekordos: 411 családcsoport/prefix, 15 PTOC, 12 README-többes név, 11 MCUPL-környezet, 17 CUPL-példa és 49 külső forrásalapú jelölt. A családcsoportos 411 rekord 161 ID-t érint; a másik 104 rekord 65 ID-t, ebből 41 átfedés és 24 csak a nem-családcsoportos kategóriákban. A teljes unió 185 ID; a külső bizonyítéktábla 92 tételes.


## 2026-12-15 – F100: 82S100/PLS100

Az Advanced PLD3 User Guide a 82S100 típust F100 CUPL mnemonic alá rendeli; a Signetics/Mullard 1991-es katalógus 82S100→PLS100 átnevezést és PLS100 (82S100), 16×48×8 FPLA termékadatot ad. A 82S100 bekerült az f100 jelöltek közé, a PLS100 külső forrásalapú státuszt kapott. A 82S101/PLS101 külön típuscsaládi név marad, nem lett PLS100-zal összevonva.


## 2026-12-15 – Aktuális jelöltstatisztika az F100/82S100 bővítés után

A jelölttábla 516 rekordos: 410 családcsoport/prefix, 15 PTOC, 12 README-többes név, 11 MCUPL-környezet, 17 CUPL-példa és 51 külső forrásalapú jelölt. A családcsoportos 410 rekord 160 ID-t érint; a másik 106 rekord 65 ID-t, ebből 40 átfedés és 25 csak a nem-családcsoportos kategóriákban. A teljes unió 185 ID; a külső bizonyítéktábla 92 tételes.


## 2026-12-15 – TI PAL16H8/HD8/LD8 adatkönyv

A TI 1988-as adatkönyve igazolja a TIBPAL16H8, TIBPAL16HD8 és TIBPAL16LD8 típuscsaládokat, 16 bemenet/8 kimenet/20 láb és FK/FN/J/N tokozáskódok mellett. A CUPL4 MCUPL Guide a megfelelő neveket a p16h8/p16hd8/p16ld8 családkörnyezetekben sorolja fel. A három jelölt külső forrásalapú státuszt kapott; ez fizikai típus-/tokozásbizonyíték, nem közvetlen CUPL4 alias vagy JED-bizonyíték.


## 2026-12-15 – Aktuális jelöltstatisztika a TI PAL16H8/HD8/LD8 után

A jelölttábla 516 rekordos: 407 családcsoport/prefix, 15 PTOC, 12 README-többes név, 11 MCUPL-környezet, 17 CUPL-példa és 54 külső forrásalapú jelölt. A családcsoportos 407 rekord 160 ID-t érint; a másik 109 rekord 65 ID-t, ebből 40 átfedés és 25 csak a nem-családcsoportos kategóriákban. A teljes unió 185 ID; a külső bizonyítéktábla 93 tételes.


## 2026-12-15 – TI TIBPAL20SP8

A TI 1988-as Programmable Logic Data Book TIBPAL20SP8-20C/-30M adatlapja 14 dedikált bemenetet, 8 kimenetet, 6 I/O portot, termékterm-megosztást, 24 lábú JT és 28 lábú FK/FN tokozásokat dokumentál. A CUPL4 MCUPL Guide a típust p20sp8 alatt sorolja fel. A jelölt külső forrásalapú státuszt kapott; ez fizikai típus-/tokozásbizonyíték, nem CUPL4 JED-bizonyíték.


## 2026-12-15 – Aktuális jelöltstatisztika a TIBPAL20SP8 után

A jelölttábla 516 rekordos: 406 családcsoport/prefix, 15 PTOC, 12 README-többes név, 11 MCUPL-környezet, 17 CUPL-példa és 55 külső forrásalapú jelölt. A családcsoportos 406 rekord 159 ID-t érint; a másik 110 rekord 66 ID-t, ebből 40 átfedés és 26 csak a nem-családcsoportos kategóriákban. A teljes unió 185 ID; a külső bizonyítéktábla 94 tételes.


## 2026-12-15 – TI PAL20L10/20X4/20X8/20X10

A TI 1988-as Programmable Logic Data Book a TIBPAL20L10, TIBPAL20X4, TIBPAL20X8 és TIBPAL20X10 típusokat High-Performance Exclusive-OR IMPACT PAL eszközként sorolja fel; 24 lábú JT és 28 lábú FK/FN tokozási rajzokat ad. A CUPL4 MCUPL Guide a neveket a p20l10/p20x4/p20x8/p20x10 csoportokban sorolja fel. A négy jelölt külső forrásalapú státuszt kapott; ez fizikai típus-/tokozásbizonyíték, nem CUPL4 JED-bizonyíték.


## 2026-12-15 – Aktuális jelöltstatisztika a TI PAL20L10/X4/X8/X10 után

A jelölttábla 516 rekordos: 402 családcsoport/prefix, 15 PTOC, 12 README-többes név, 11 MCUPL-környezet, 17 CUPL-példa és 59 külső forrásalapú jelölt. A családcsoportos 402 rekord 159 ID-t érint; a másik 114 rekord 70 ID-t, ebből 44 átfedés és 26 csak a nem-családcsoportos kategóriákban. A teljes unió 185 ID; a külső bizonyítéktábla 95 tételes.


## 2026-12-15 – TI PAL20L8/20R4/20R6/20R8

A TI 1988-as adatkönyve igazolja a TIBPAL20L8, TIBPAL20R4, TIBPAL20R6 és TIBPAL20R8 típusokat, 24 lábú JT és 28 lábú FK/FN tokozási rajzokkal. Az 1989-es proLogic kézikönyv a megfelelő P20L8/P20R4/P20R6/P20R8 mnemonicokat adja; a CUPL4 MCUPL Guide a típusokat az azonos nevű belső csoportokban sorolja fel. A négy jelölt külső forrásalapú státuszt kapott; ez nem közvetlen CUPL4 alias/JED bizonyíték.


## 2026-12-15 – Aktuális jelöltstatisztika a TI PAL20L8/R4/R6/R8 után

A jelölttábla 516 rekordos: 398 családcsoport/prefix, 15 PTOC, 12 README-többes név, 11 MCUPL-környezet, 17 CUPL-példa és 63 külső forrásalapú jelölt. A családcsoportos 398 rekord 159 ID-t érint; a másik 118 rekord 74 ID-t, ebből 48 átfedés és 26 csak a nem-családcsoportos kategóriákban. A teljes unió 185 ID; a külső bizonyítéktábla 96 tételes.
