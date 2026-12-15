# CUPL4 katalógus

Önálló, CUPL4 4.0a forrásokra épülő kutatás a `mx75/gepterv` repozitórium `main` ágán. A katalógusban szereplő minden belső azonosító és megfeleltetés a `apps_extracted/CUPL4/` fájlokból származik. Más fejlesztőkörnyezetből származó eszközadat nincs átvéve.

## Adatállományok

- `tamogatott_eszközök.tsv` – az egyetlen CUPL4-eszközlista: mind a 326 fizikai PLD-célazonosító. A CUPL4 belső mnemonic/típusnév, a lábszám, az explicit CUPL4 tokozásjelölés és a README-ben közvetlenül megadott gyártói típusnév külön mezőben szerepel. A változatoknál három mező mutatja az alap belső azonosítót, a külső változatjelöltet és a kapcsolat bizonyosságát; további két mezőben az adott belső azonosítóhoz rendelt összes gyártói típusnév-jelölt és azok forrása/korlátja szerepel. Ezek a jelöltek nem keverendők a CUPL4 saját mnemonicjával vagy a README közvetlen megfeleltetéseivel. A `NINCS_KÖZÖLVE` azt jelenti, hogy a CUPL4-forrás nem ad meg tokozásjelölést; a lábszám nem tokozás.
- `eszközjelöltek.tsv` – részletes kutatási munkatábla ugyanennek a 326 eszköznek a forrás- és megjegyzésadataival; nem külön eszközlista, a katalógus egyetlen listája a `tamogatott_eszközök.tsv`.
- `gyartoi_tipusnevek.tsv` – a CUPL4 README-ben közvetlenül megadott gyártó–mnemonic–típusnév kapcsolatok.
- `cuplc_pds2xnf_nevtabla.tsv` – a CUPLC.EXE PDS2XNF-exporthoz kötődő 45 belső mnemonic–PAL/PMS névpárja; nem általános JED-alias lista.
- `gyartoi_tipusnevek_jeloltek.tsv` – közvetett vagy explicit pár nélküli típusnév-jelöltek; nem keverendő a megerősített táblával.
- `mcupl_gyartoi_lista.tsv` – a MCUPL.EXE Device Selection Guide javított, 533 soros nyers gyártó–típusnév kivonata, karakterlánc-indexszel, belső ID-jelölttel és kizárási státusszal (473 PLD-aliasjelölt, 12 feloldott mnemonic/típusnév-kapcsolat, 46 kizárt Bipolar PROM, 1 virtuális célként kizárt PLD9000-bejegyzés, 1 egyeztetés nélkül maradt bejegyzés).
- `mcupl_belso_menulista.tsv` – a MCUPL.EXE belső Device List menüjének 177, a 0DEV.LST-ben is szereplő mnemonicja, bináris karakterlánc-indexszel.
- `valtozat_kapcsolatok.tsv` – 132 belső változat szerkezeti alapkapcsolata: 114 LCC/MLCC/PGA csomagváltozat és 18 nem csomagvégződésű családváltozat. Külön oszlopban mutatja a változatsaját aliasjelölteket is; az alapnév/alias nem öröklődik automatikusan.
- `gyartoi_tipusnevek_kulso_bizonyitek.tsv` – külső gyártói adatkönyvek és dokumentumok által alátámasztott vagy nyitva hagyott típusnév-kapcsolatok (90 tétel; ezek nem írják felül a CUPL4 saját megfeleltetéseit).
- `kulso_bizonyitekok.tsv` – a CUPL támogatási és JED-kimeneti korlátaira vonatkozó külső dokumentumok.
- `pelda_celazonositok.tsv` – mind a 35 eredeti CUPL4 `.PLD` példa Device fejlécének és a belső könyvtárnak az egyeztetése; az `Allowable Target Device Types` kommentek külön mezőben, aliasnak nem tekintve.
- A `SMALL.BLD`, `TRANSFER.BAT` és `PALASM.OPR` segédfájlokat is ellenőriztem; ezek nem bővítik a CUPL4 fizikai PLD-célkészletét.
- `KUTATASI_NAPLO.md` – lezárt vizsgálatok, negatív eredmények és döntések.
- `JEDPROBE.BAT` és `JEDPROBE.md` – opcionális, előkészített futtatási segédeszköz; nem kötelező része a katalóguskutatásnak.
- `FOLYTATASI_ALLAPOT.md` – a következő konkrét teendők és a kutatás pillanatnyi állapota.

## Ellenőrzött főprogramok

- `CUPL.EXE` – parancssori meghajtóprogram; a `-j` opciót a `CUPL0.TXT` JEDEC-kimenetként dokumentálja.
- `CBLD.EXE` – CBLD 4.0a Device Library Management Program; `-l` hosszú könyvtárlista, `-t` rövid könyvtárlista, `-b` könyvtárépítés.
- `CUPLA.EXE`, `CUPLM.EXE` – további CUPL4 modulok; binárisuk ellenőrizve, de új célazonosító-listát nem adtak.
- `CUPLC.EXE` – fordító; JEDEC-map készítésre utaló üzenet, valamint külön `PDS2XNF`-export névtábla (45 pár), amely nem általános JED-alias bizonyíték.
- `CUPLB.EXE` – a CUPL modulfolyamatban a cél-eszköz modellhez kapcsoló / egyenletleképező szakasz (a későbbi LDI kézikönyv „Design to Target Device Linker”, illetve az error appendix „equation fitter” megnevezést használja); nem a végső fusemap/JED-generáló modul. Hibaüzenet-táblájában szerepel a `device not yet fully supported` szöveg. A `0015cb` pontos jelentését az LDI kézikönyv tisztázza: van könyvtári bejegyzés, de az eszköz nem teljesen támogatott az adott CUPL-verzióban. A konkrét érintett célok és a hiányzó funkciók köre továbbra sem ismert.
- `CUPLX.EXE` – kiegészítő fordítómodul; új, külön célazonosító-listát nem találtam benne.
- `MCUPL.EXE` – menüprogram; Device Selection Guide és belső Device List, a külön kivonatok a katalógusban vannak.
- `PTOC.EXE` – 3.2a PALASM→CUPL fordító; típusnevei csak jelöltek, nem JED-támogatási bizonyíték.
- `WCSIM.EXE`, `CSIM.EXE`, `CSIMA.EXE` – szimulációs programok; új eszközcél-listát nem találtam bennük.
- `EZEDIT.EXE` – szerkesztő; `ARCE.COM` – archívumkezelő.

## Forrásazonosítás

- Archívum: `apps/CUPL4.zip` (962 089 bájt; 106 fájl és 2 könyvtárbejegyzés).
- A ZIP és az `apps_extracted/CUPL4/` fájlútvonalai teljesen egyeznek (106/106); a kibontás teljessége ellenőrzött.
- Kibontott forrás: `apps_extracted/CUPL4/`.
- Verzió: CUPL 4.0a, 1990-10-19 (saját `README`).
- Device library: `CUPL.DL rev: DLIB-h` (`0DEV.LST`).
- A teljes eszközkönyvtár buildláncát a `CUPL.BLD`, `BUILD.BAT`, `SMT.BLD` és `BUILDSMT.BAT` írja le.

## Saját példafájlok

A 35 eredeti `.PLD` példa Device fejlécét külön feldolgoztam: 31 fizikai PLD-jelölt, 3 PROM-cél és 1 Device fejléc nélküli példa. Lásd `pelda_celazonositok.tsv`. Ezek a fájlok célazonosító-bizonyítékok, nem JED-futtatási eredmények.

## Jelenlegi leltár

- 326 fizikai PLD-célazonosító a CUPL4 device library-ben; ez a katalógus egyetlen eszközlistája.
- 208 eszközsorban van kitöltve a `cupl4_mnemonic_vagy_tipusnev` mező; 118 sorban üres. Ez nem 118 ismeretlen gyártói típust jelent: a 118 üres cella 108 csomagváltozatra és 10 belső családváltozatra esik. A változatok alapkapcsolatait és külső névjelöltjeit a `valtozat_kapcsolatok.tsv` külön kezeli.
- 25 közvetlen README-alapú gyártói típusnév.
- 516 külön gyártói típusnév-jelölt 185 belső CUPL4-azonosítóhoz rendelve; a 326 soros főlistában 185 sorhoz kapcsoltuk őket, 141 sorhoz nincs ilyen jelölt. A jelöltek nem elfogadott aliasok: a 398 MCUPL-sor családcsoport-/prefix-illesztésen alapul, 15 a PTOC PALASM→CUPL segédprogramból származik, a fennmaradó 103 különféle README-, példa-, kézikönyv- vagy külső bizonyítékot használ. A forrás és a feloldatlan kérdés a főlista új mezőiben és a `gyartoi_tipusnevek_jeloltek.tsv` fájlban is látható. A 118 üres főlista-mezőt nem szabad 118 gyártói név nélküli eszközként értelmezni: 108 csomagváltozat és 10 belső családváltozat.
- A `tamogatott_eszközök.tsv` egyetlen, 326 soros fizikai PLD-eszközlistát tartalmaz. A `g16v8s`-hez két CUPL 4.0a / DLIB-h-26-9 JED-példa, a `p16r4`-hez egy CUPL 4.XX / DLIB-d-26-11 külső JED-példa ismert; utóbbi nem azonos a repo pontos 4.0a buildjével. Ezek bizonyítéki megjegyzések, nem külön listakategóriák.

## Fontos határ

A device library 326 fizikai PLD-célazonosítót tartalmaz; ezek alkotják a CUPL4 katalógus egyetlen eszközlistáját. A `CUPLB` hibaüzenet-táblájában szerepel a `device not yet fully supported` figyelmeztetés, amely egyes eszközöknél korlátozásra utalhat, de a konkrét érintett célok nincsenek azonosítva. Ezért a figyelmeztetés nem ok a könyvtári célok kizárására vagy külön „nyitott jelölt” listába sorolására. A `g16v8s`-hez két pontos CUPL 4.0a / DLIB-h-26-9 JED-példa, a `p16r4`-hez egy külső CUPL 4.XX / DLIB-d-26-11 JED-példa ismert; a verziókülönbség megmarad. A `PROMS.DL` 14 memória/PROM célja, a `virtual` cél és a `pld9000` pszeudo/virtuális cél kizárva. A 326 cél egyedi DOS-fordítása nem kötelező lépés; a `JEDPROBE` opcionális segédeszköz marad.


A hét forráskönyvtár bináris rekordindexének és a végső CUPL.DL indexének részletes egyezését a kutatási napló rögzíti. A 24 bájtos rekord első 16 bájtja az azonosító, a következő 8 bájt metaadat; utóbbi értelmezése nem része a jelenlegi listázási fázisnak.


## Csomagváltozatok külső ellenőrzése

A 118 üres mnemonic/típusnév-mezőből 108 csomagváltozat. Ezek alapkapcsolatait és külső csomagolási bizonyítékait a `valtozat_kapcsolatok.tsv` rögzíti. Az első adatkönyvi kör konkrét PLCC/LCC opciót igazol Altera EP600/EP900, Lattice GAL20V8/GAL22V10/GAL6001, több National PAL-család, valamint AMD és TI PAL20L8/R4/R6/R8 esetén. Ezek külső csomagolási jelöltek, nem automatikusan végleges CUPL4-aliasok; a főlista 118 üres mezője változatlan.


## Második csomagváltozat-ellenőrzési kör

A Signetics PLS167/PLS173/PLC473, valamint az AMD/MMI PAL20RP és PAL20XRP családok több LCC-változatához külön csomagolási bizonyíték került a `valtozat_kapcsolatok.tsv` fájlba. A második körben 10 új belső változat kapott külső bizonyítékot; a két kör együtt 26 csomagváltozatot fed le a 108 üres sorból. A PADS CAD-könyvtári adatok másodlagos források, nem gyártói adatlapok.


## Harmadik csomagváltozat-ellenőrzési kör

Újabb 7 belső változathoz került csomagolási bizonyíték: Signetics PLS168/PLS179 (másodlagos forrás), National PAL20X4/X8/X10, AMD/MMI PAL10H20P8 és Philips PAL10H20EV8/PAL10020EV8. A három kör együtt 33 üres csomagváltozatot fed le; 75 marad külső csomagbizonyíték nélkül. A `p20l10lcc` csak feltételes, sales-office egyeztetést igénylő PLCC-opció, ezért nem számít megerősítettnek.


## Negyedik csomagváltozat-ellenőrzési kör

Atmel ATV750 PLCC (`v750lcc`), Signetics PLHS502 PLCC (`f502lcc`), AMD/MMI PAL32R16 LCC/PLCC (`p32r16lcc`), PAL64R32 PGA (`p64r32pga`) és PAL32VX10 PLCC (`p32vx10lcc`) csomagolási bizonyíték került a változatkapcsolati táblába. A négy kör összesen 38 üres csomagváltozatot fed le; 70 marad külső csomagbizonyíték nélkül.


## Ötödik csomagváltozat-ellenőrzési kör

Újabb 12 csomagváltozat kapott külső adatot: TI TIBFPLS506/TIBPSG507 (másodlagos), MMI PAL20S10/RS10/RS8/RS4, TI TIBPAL20SP8, Cypress PLDC20G10, AMD/TI/Atmel 22V10, TI 22VP10, AMD 22P10A és 22XP10. A teljesen és részlegesen bizonyított tételek külön megjegyzéssel szerepelnek a változatkapcsolati táblában. Az öt kör együtt 50 üres csomagváltozatot érint; 58 marad külső csomagbizonyíték nélkül.


## Hatodik csomagváltozat-ellenőrzési kör

Újabb 14 változat kapott külső csomagolási adatot: Lattice RAL14P8/RAL16P6/RAL18P4/RAL20P2/RAL20P8 (másodlagos programmer-lista), TI TIBPAL20L10, valamint a TI TIBPALR19/TIBPALT19 család nyolc variánsa. A hat kör együtt 64 üres csomagváltozatot érint; 44 marad bizonyíték nélkül.


## MLCC csomagváltozatok

Az 1985-ös MMI LSI Data Book 19 `MLCC` végű CUPL4 csomagváltozathoz ad PAL-családonkénti L/NL chip-carrier opciót. A könyv szerint L = leadless chip carrier, NL = plastic leadless chip carrier, M = military temperature grade. Ez erős, de külső alapú megfeleltetés; a CUPL4 MLCC rövidítés explicit feloldása továbbra sem található. A hat kutatási körrel együtt 83/108 csomagváltozathoz van külső csomagolási adat, 25 marad bizonyíték nélkül.


## Hetedik csomagváltozat-ellenőrzési kör

Újabb 16 belső változathoz került konkrét típus-/csomagjelölt (Lattice GAL20V8 variánsok, National PAL1016, AMD/MMI PAL10H20EG8, Enhanced AmPAL20RP10 család, PALC22V10H, PAL22RX8A, PALC29M16/MA16), további 4-hez csak családszintű package adat. Összesen 99/108 sorhoz van típus-/csomagjelölt, 4-hez csak családszintű adat; 5 marad külső bizonyíték nélkül.


## A 108 csomagváltozat vizsgálatának lezárása

A 108 korábban név nélküli csomagváltozatból 101 kapott konkrét gyártói típus-/csomagjelöltet, 4 csak családszintű csomagbizonyítékot, 3 pedig külső csomagbizonyíték nélkül maradt (`p20rsp4lcc`, `p20rsp6lcc`, `p20rsp8lcc`). A főlista nem változott: 326 fizikai cél, 208 megnevezett és 118 üres gyártói típusnév-mező.


## A 10 belső családváltozat vizsgálatának lezárása

A 10 fennmaradó családváltozatot is célzottan ellenőriztük. A `f16v8d/s`, `f20v8d/s`, `g16z8ma/ms/s` és `p16p8h` esetében az alapcsalád fizikai gyártói típusa ismert (PLC16V8, PLC20V8, GAL16Z8, HPL16P8), de a változatsaját megfeleltetés nem bizonyított. Az `f18v8zd/zs` esetében közvetlen gyártói típusforrás sincs. Alapcsaládnév egyik változatnál sem öröklődik automatikusan. A 118 korábbi üres főlista-mező mindegyikét célzottan megvizsgáltuk; a főlista továbbra is 326 cél, 208 megnevezett és 118 üres.


## A 118 üres mnemonic/típusnév-mező értelmezésének pontosítása (2026-12-15)

A `tamogatott_eszközök.tsv` 118 üres cellája a `cupl4_mnemonic_vagy_tipusnev` oszlopban van; nem 118 ismeretlen gyártói típust vagy 118 új PLD-családot jelent. A sorok szerkezeti bontása:

- 108 csomagváltozat. A `valtozat_kapcsolatok.tsv` alapján 97 esetben az alapazonosító mnemonicja/típusneve kitöltött, 11 esetben az alapnévmező is üres. A 108-ból 101-hez konkrét külső típus-/csomagjelölt, 4-hez csak családszintű csomagbizonyíték, 3-hoz nem találtunk csomagbizonyítékot.
- 10 belső családváltozat. Ezek közül 8 alapcsaládhoz van külső gyártói típusjelölt, de a változatsaját megfeleltetés nincs igazolva; 2 (`f18v8zd`, `f18v8zs`) alapcsaládjához sincs közvetlen gyártói típusforrás.

A CUPL4 belső mnemonic, a gyártói típusnév és a tokozás három külön adat. Például a `g22v10lcc` CUPL4 belső célazonosító/csomagváltozat; a `GAL22V10` gyártói típusnév, a PLCC pedig a fizikai tokozás. A változatkapcsolat és a külső package-bizonyíték nem teszi automatikusan a gyártói aliasokat a CUPL4 saját megfeleltetésévé. A 118-as számot ezért üres főlista-cellák számaként, nem megoldatlan gyártói típusok számaként kell értelmezni.


## A változatnevek és gyártói típusnevek külön mezői

A `tamogatott_eszközök.tsv` három új oszloppal bővült: `valtozat_alap_belso_azonosito`, `kulso_valtozat_tipusnev_jeloltek_es_bizonyitek`, `valtozat_nevkapcsolat_bizonyossag`. Ezek a `valtozat_kapcsolatok.tsv` megfelelő adatait viszik közvetlenül az egyetlen főlistába. Így a CUPL4 belső célazonosító/mnemonic, a gyártói típusnév és a tokozás külön kezelhető. A külső jelölt mező bizonyítéki megjegyzés, nem automatikusan elfogadott vagy CUPL4 által deklarált alias.

Példa: `g22v10lcc` alapazonosítója `g22v10`, külső gyártói típusjelöltje `Lattice:GAL22V10`, a CUPL4 belső tokozásjelölése `LCC` (PLCC-kivitelre vonatkozó külső forrásokkal). A felhasználó saját, feliratozott alkatrészzacskóban tárolt GAL22V10 PLCC példányokról számolt be; ez további tárgyi tapasztalat, de a katalógus külső forrásmezőjét nem helyettesíti.

A felhasználó azt is jelezte, hogy korábbi tesztben TIBPAL22V10 alkatrészt használt `g22v10` célként, és a teszt sikeres volt. Ez a GAL22V10 célmodell és a TI PAL22V10 közötti gyakorlati kompatibilitási tapasztalat; önmagában nem bizonyítja, hogy a CUPL4 `p22v10` célazonosító kizárólag TIBPAL22V10-et jelent. A `p22v10` külső jelöltjei között a TI típus továbbra is szerepel, más gyártói lehetőségekkel együtt.


## Gyártói típusnév-jelöltek összekapcsolása a főlistával (2026-12-15)

A `tamogatott_eszközök.tsv` 14 oszlopos lett. Az utolsó két oszlop (`kulso_gyartoi_tipusnev_jeloltek_osszesitve`, `jeloltek_forras_es_korlatozas`) a `gyartoi_tipusnevek_jeloltek.tsv` 516 rekordját belső CUPL4-azonosító szerint összerendeli a 326 soros főlistával. 185 célazonosítóhoz tartozik legalább egy jelölt; 141-hez nincs ilyen jelölt. Az összerendelés nem változtatta meg a 326 célkészletet, a belső mnemonicokat vagy a közvetlen README-alapú gyártói megfeleltetéseket. A jelöltek nem lettek automatikusan elfogadott aliasok: minden jelölt mellett megmaradt az eredeti kapcsolat-alap és a megoldatlan kérdés. Különösen a 410 MCUPL családcsoport-/prefix-illesztésen alapuló és a 15 PTOC-listából származó tétel csak jelöltként kezelendő. A 516 rekord 185 azonosítóhoz történő aggregálása csak megjelenítési/összerendelési művelet; nem jelent új bizonyítékot vagy támogatási állítást.


## A gyártói típusnév-jelöltek kapcsolatának bizonyossági szintje (2026-12-15)

A `gyartoi_tipusnevek_jeloltek.tsv` első mezője most `cupl4_belso_azonosito_jelolt`: ez kifejezetten jelzi, hogy a gyártói név és a belső célazonosító kapcsolata nem minden esetben bizonyított. Új `kapcsolat_szintje` oszlop került a táblába, és a főlista `jeloltek_forras_es_korlatozas` mezője is tartalmazza ezt a besorolást.

A 516 rekord besorolása:

- 410 `CSALADCSOPORT_PREFIX_ALAPU_JELOT`: MCUPL Device Selection Guide családcsoport/prefix szerinti jelölt; nem bizonyított, hogy a csoportban felsorolt minden gyártói típus az adott CUPL4 belső azonosító pontos aliasa.
- 15 `PTOC_KULSO_SEGEDPROGRAM_LISTA`: a PALASM→CUPL segédprogram típusnév-listájából származik; ez önmagában nem CUPL4 alias- vagy JED-támogatási bizonyíték.
- 12 `README_TOBBES_NEV_NEM_EGYERTELMU`: a README több nevet/mnemonicot közöl, de az egyedi párosítás nem egyértelmű.
- 11 `MCUPL_CELCSOPORT_VAGY_MENU_KONTEXTUS`: MCUPL-célcsoport vagy menükörnyezet adja a kapcsolatot; az egyedi alias-kulcs nincs igazolva.
- 17 `CUPL_PELDA_VAGY_KEZIKONYV_KAPCSOLAT`: példa- vagy kézikönyvi előfordulás kapcsolódik a CUPL4 belső célhoz; a példában szereplő név nem feltétlen gyártói alias.
- 22 `KULSO_FORRAS_ALAPU_JELOT`: külső dokumentum vagy adatkönyv által támogatott jelöltkapcsolat, a rekordban megőrzött korlátozással.

Az összesített főlista megjeleníti ezeket a jelölteket, de egyik besorolás sem emeli automatikusan a nevet CUPL4 által deklarált alias rangjára. A 398-es csoport különösen családszintű kutatási irány, nem 410 egyedi igazolt megfeleltetés.


A 398 családcsoport/prefix-alapú rekord 159 külön belső azonosító-jelöltet érint. Ezért a 398-as szám rekordokat, a 159-es szám érintett célazonosító-csoportokat jelent; egyik szám sem bizonyított alias-kapcsolatok száma. A családcsoport/prefix kategórián kívüli 118 rekord 74 belső azonosítót érint; ezek közül 48 azonosító átfed a 159 családcsoportos azonosítóval, 26 pedig csak a többi kategóriában szerepel. A 118 rekord 15 PTOC-listaelemből és 103 README-, MCUPL-célcsoport/menükörnyezet-, példa-/kézikönyv- vagy külső forrású jelöltből áll.


## Külső gyártói kézikönyv: GAL16V8/GAL20V8 CUPL-módok (2026-12-15)

A 1991-es Lattice GAL Data Book 16V8 és 20V8 fejezete nemcsak a G16V8MA/MS/AS, illetve G20V8MA/MS/AS mód-mnemonicokat sorolja fel, hanem az alap G16V8 és G20V8 mnemonicot is Auto Mode Select módként. A korábbi külső bizonyítéktábla a szöveges leírásban már megemlítette az alap mnemonicokat, de az azonosítómezőből kihagyta őket; ezt javítottam. Ez külső, gyártói család-/módmegfeleltetés, nem CUPL4 4.0a saját aliaslista és nem külön JED-futtatási bizonyíték. A GAL16V8/GAL20V8 jelöltek ezért továbbra is jelöltek maradnak, nem kerültek át a közvetlen CUPL4 README-megfeleltetések közé.


## Intel 5AC312 / Altera EP512 – EP312 családcsoport (2026-12-15)

A CUPL4 README az Intel 5AC312-t és az Altera EP512-t is az automatikus product-term allokációt támogató eszközök között említi. A MCUPL Device Selection Guide az `ep312` belső célcsoport környezetében hozza őket. Az 1988-as Intel adatlap a 5AC312-t, az Altera adatkönyv az EP512-t 12-makrocellás EPLD-ként írja le; mindkettőnél szerepel a programozható product-term allokáció. Ez megerősíti a közös architekturális családkörnyezetet, de nem bizonyít egyedi, egy-az-egyhez CUPL4 alias-kulcsot. A `5AC312` és `EP512` nevek ezért továbbra is jelöltek maradnak az `ep312` célhoz, nem kerültek át az igazolt aliasok közé. Az Altera későbbi EP312/EP324 adatlapja CUPL-támogatást is említ, de az 1995-ös adatlap nem bizonyítja a CUPL4 4.0a támogatását.


## EP600 család – EP610/EP630 (2026-12-15)

Az 1990-es Altera Data Book kifejezetten azt írja, hogy az EP600 sorozat tagjai az EP610A, EP630 és EP610. A CUPL4 README közvetlenül az EP630-at rendeli az EP600 belső mnemonichoz, ezért az EP610 a gyártói családtagság alapján erős családszintű jelölt ugyanahhoz a célhoz. Ez azonban nem egyedi CUPL4 alias-kulcs: az EP610 nem került át az igazolt gyártói megfeleltetések közé, és a forrás nem bizonyít CUPL4 4.0a JED-kimenetet.


## EP900 és EP1800 családtagok (2026-12-15)

Az 1990-es Altera Data Book az EP900 család tagjaként sorolja fel az EP910-et; az EP1800 család tagjaként pedig az EP1810-et (és EP1830-at). A CUPL4 MCUPL Guide az EP910-et az `ep900`, az EP1810-et az `ep1800` belső célcsoporttal kapcsolja össze. Az Intel 5C180 adatlapja 48 makrocellás, 1800-gate EPLD-t ír le, ami architekturálisan összhangban van az Altera EP1810 48 makrocellás családjával. Ezek a források a családszintű kapcsolatot erősítik, de nem adnak egyedi CUPL4 alias-kulcsot; az EP910, EP1810 és 5C180 jelöltek maradnak.


## Intel 5C121 – EP1210 kompatibilitási jelölt (2026-12-15)

Az 1989-es Intel Microcomputer Programmable Logic Handbook a 5C121 adatlapján kifejezetten azt állítja, hogy az Intel 5C121 teljesen kompatibilis az Altera EP1210-zel. A CUPL4 MCUPL Device Selection Guide az EP1210-et az `ep1200` célcsoporthoz társítja. Ezért a `Intel:5C121` külső kompatibilitási jelöltként bekerült a jelölttáblába és az `ep1200` főlistasor összesítésébe. A forrás nem mondja ki, hogy a CUPL4 4.0a `ep1200` belső célazonosító explicit aliasa a 5C121; ezért a kapcsolat jelölt marad, és nem bizonyít JED-kimenetet.

A frissítés után a jelölttábla 516 rekordos: 398 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 63 külső forrásalapú jelölt.


## P22V10 – Atmel és TI külső keresztmegfeleltetések (2026-12-15)

A 1996-os WinCUPL 4.7b gyártói kereszthivatkozása az Atmel AT22V10/L DIP-változatot `P22V10`, a PLCC-változatot `P22V10lcc` néven sorolja fel (ajánlott verziószint: 2.11a). A TI 1989-es proLogic 1.97 kézikönyvének B függeléke a `TIBPAL22V10` típust explicit módon `P22V10` névhez rendeli. Mindkettő erősíti a `p22v10` családhoz kapcsolt Atmel és TI jelölteket. Ezek azonban másik/későbbi fejlesztőkörnyezetek keresztmegfeleltetései, nem a CUPL4 4.0a saját aliaslistája; a két jelölt státusza ezért változatlan.


## G22V10 – Atmel ATF22V10B/L külső keresztmegfeleltetés (2026-12-15)

Az 1996-os WinCUPL 4.7b PLD Mnemonic/Manufacturer Cross Reference az Atmel `ATF22V10B/L` típust DIP esetén `G22V10`, PLCC esetén `G22V10lcc` mnemonicra rendeli (ajánlott verziószint: 2.11a). Ez a gyártói név új, külső forrásalapú jelöltként bekerült a `g22v10` főlistasorhoz. A megfeleltetés későbbi WinCUPL-verzióból származik, ezért nem bizonyít CUPL4 4.0a alias-támogatást vagy JED-kimenetet; a jelölt státusza változatlan.

A jelölttábla frissített állapota 516 rekord: 398 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 63 külső forrásalapú jelölt.


## TI proLogic 1.97 – 15 további PAL-család keresztmegfeleltetése (2026-12-15)

A TI 1989-es proLogic Compiler User's Guide B függelékének Device Cross Reference táblája további 15, a CUPL4 jelölttáblában már szereplő TI-típust rendel a megfelelő P-mnemonicokhoz: P16N8, P18N8, P16L8, P16R4/R6/R8, P20L8/R4/R6/R8/L10/X4/X8/X10 és P22VP10. A CUPL4 MCUPL Guide ezeket a TI-típusokat a megfelelő belső célcsoportok környezetében sorolja fel. A két, egymástól független fejlesztőkörnyezetből származó egyezés erős külső keresztellenőrzés, de a TI proLogic nem CUPL4: a jelöltek státusza változatlan, és a forrás nem bizonyít CUPL4 4.0a JED-kimenetet. A 15 meglévő jelöltrekord forrásleírását és a főlista aggregált sorait pontosítottam; új jelöltet nem vettem fel.

A külső gyártói bizonyítéktábla 96 tételes lett. A jelölttábla 516 rekordos maradt; a 326 fizikai cél és a 185 érintett belső azonosító változatlan.


## P22V10 – AMD AmPAL22V10 külső keresztmegfeleltetés (2026-12-15)

Az AMD 1988-as PAL Device Data Bookjának PLPL V2.1 leírása explicit módon kimondja, hogy az `AmPAL22V10` adatbázisfájl neve `P22V10`. A CUPL4 MCUPL Guide az AmPAL22V10 típust a `p22v10` célcsoportban sorolja fel. Ez erős gyártói/fejlesztőkörnyezeti keresztellenőrzés, de a névkapcsolat az AMD PLPL-re vonatkozik, nem a CUPL4 4.0a-ra; a jelölt státusza változatlan.


## AMD PLPL V2.1 – további 13 AmPAL-család keresztellenőrzése (2026-12-15)

Az AMD 1988-as PAL Device Data Bookja a PLPL V2.1 által támogatott AmPAL-eszközök között felsorolja a 18P8, 23S8, 20L10, 20RP10/8/6/4, 22XP10, 20XRP10/8/6/4, 29M16 és 29MA16 családokat. Ugyanez a leírás kimondja, hogy minden támogatott eszköz adatbázisfájl-neve a P betűből és a numerikus típusjelölésből áll. A CUPL4 MCUPL Guide-ban szereplő megfelelő AMD/MMI jelöltek ezért külső P-mnemonic keresztellenőrzést kaptak. A dokumentum az AMD PLPL compileréhez tartozik, nem CUPL4-hez; a jelöltek státusza változatlan. 13 meglévő rekord forrásleírása és főlista-összesítése frissült.

A külső gyártói bizonyítéktábla 96 tételes lett; a jelölttábla továbbra is 516 rekordos, a 326 fizikai cél és a 185 érintett belső azonosító változatlan.


## Atmel 16V8/20V8 és V750/V2500 – 4.0a verziószintű keresztellenőrzés (2026-12-15)

Az 1996-os WinCUPL 4.7b gyártói kereszthivatkozás az Atmel ATF16V8B/L típust G16V8, az ATF20V8B/L típust G20V8 mnemonicra rendeli, mindkettőnél 4.0a ajánlott verziószinttel. Ugyanebben a táblában az ATV750→V750 és ATV2500→V2500 kapcsolatoknál is 4.0a szerepel. Ez a legközvetlenebb külső verziószintű korroboráció eddig: a dokumentum a 4.0a támogatási szintet nevezi meg, de nem a repo eredeti CUPL4 4.0a binárisainak futtatási/JED-példája. Az ATF16V8B/L és ATF20V8B/L új külső jelöltként bekerült a főlistába; az ATV750/ATV2500 meglévő jelöltjeinek bizonyítékleírása frissült.

A jelölttábla frissített állapota 516 rekord: 398 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 63 külső forrásalapú jelölt.


## Intel 5C060/5C090/5C180 – explicit Altera-kompatibilitás (2026-12-15)

Az Intel 1989-es Microcomputer Programmable Logic Handbook adatlapjai nem csupán hasonló architektúrát írnak le: kifejezetten kimondják, hogy az 5C060 100%-ban kompatibilis az Altera EP600-zal, az 5C090 az EP900-zal, az 5C180 pedig az EP1800-zal. A CUPL4 MCUPL Guide mindhárom Intel-típust a megfelelő `ep600` / `ep900` / `ep1800` célcsoportban sorolja fel. Ez erős, explicit hardver-kompatibilitási bizonyíték a jelöltekre, de továbbra sem CUPL4 4.0a alias- vagy JED-futtatási bizonyíték. A 5C180 külső bizonyítéksora frissült; az 5C060 és 5C090 két új sort kapott.

A külső gyártói bizonyítéktábla 96 tételes lett; a jelölttábla 516 rekordos, a 185 érintett belső azonosító és a 326 fizikai cél változatlan.


## Intel 85C060/85C090 – JEDEC-kompatibilitási keresztellenőrzés (2026-12-15)

Az Intel PLD610/85C060 adatlapja kifejezetten function/pin/JEDEC kompatibilitást állít az EP600, EP610, EP610A, EP630, PALCE610, 85C060 és 5C060 eszközökkel. Az Intel PLD910/85C090 adatlapja ugyanezt az EP900, EP910, EP910A, 85C090 és 5C090 típusokra mondja ki. Ez külső, eszközszintű JEDEC-kompatibilitási bizonyíték, és összhangban van a CUPL4 README 85C060→EP600, illetve 85C090→EP900 megfeleltetéseivel. Nem bizonyítja önmagában, hogy a CUPL4 4.0a binárisai külön futtatás nélkül vagy minden eszközmódra helyes JED-et generálnak.


## P22V10 – Tektronix CUPL-tervpélda: GAL22V10 és PALCE22V10 (2026-12-15)

A Tektronix 070-8693-00 szervizkézikönyv 1990/1991-es `.PLD` forrásai között szerepel egy explicit `Device p22v10` fejlécű terv, amelynek megjegyzése az engedélyezett eszköztípusok között felsorolja a `GAL22V10` és `PALCE22V10` típusokat. Egy második P22V10 példa a GAL22V10-et ismét megnevezi. Ez közvetlen, valós CUPL-tervhez kapcsolódó bizonyíték arra, hogy mindkét fizikai típus a P22V10 célterv környezetében alternatívaként szerepelt. A compiler pontos verziója és a CUPL4 4.0a által generált JED-fájl azonban nem látható, ezért mindkettő jelölt marad.

A jelölttábla 516 rekordos: 398 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 63 külső forrásalapú jelölt.


## Cypress PALC22V10 és PAL22V10C – névazonosság helyett külön termékcsalád (2026-12-15)

Az 1994-es Cypress Programmable Logic Data Book termékválasztója külön sorban sorolja fel a PALC22V10, PALC22V10B és PAL22V10C típusokat. A CUPL4 README közvetlenül a PAL22V10C típust rendeli a P22V10 célhoz, míg a MCUPL Guide a PALC22V10-et külön jelöltként sorolja a p22v10 családkörnyezetben. Ezért a PAL22V10C igazolt README-kapcsolata nem örökíthető át automatikusan a PALC22V10-re; a két név külön marad.

A külső gyártói bizonyítéktábla 96 tételes lett; a jelölttábla 516 rekordos, a 185 érintett belső azonosító és a 326 fizikai cél változatlan.


## Cypress PALC22V10 ↔ PALCE22V10 – gyártói helyettesítési kapcsolat (2026-12-15)

A Cypress 2004-es PALCE22V10 adatlapja kifejezetten azt írja, hogy a PALCE22V10 a PALC22V10, PALC22V10B és PALC22V10D helyettesítő eszköze. A CUPL4 MCUPL Guide a PALC22V10-et a p22v10 családcsoportban sorolja fel, a Tektronix 1990/1991-es P22V10-tervpélda pedig a PALCE22V10-et engedélyezett alternatívaként nevezi meg. Ez megerősíti a két típus családkapcsolatát, de a helyettesíthetőség nem azonos a CUPL4 4.0a pontos alias-kulcsával vagy a JED-kimenet bizonyításával.

A külső gyártói bizonyítéktábla 96 tételes lett; a jelölttábla 516 rekordos maradt.


## F153 – Signetics/Harris/ICT gyártói keresztellenőrzés (2026-12-15)

A Signetics 82S153, PLS153 és PLHS153 dokumentációja ugyanazt az 18×42×10, 20 tűs FPLA-családkörnyezetet mutatja. A Harris 1984-es adatkönyve egy közös HPL-77153/82S153 adatlapot ad, amely a Harris HPL77153 nevet közvetlenül a 82S153 családhoz kapcsolja. Az ICT 1990-es adatlapja a PEEL153-at a Signetics PLS153 drop-in helyettesítőjeként írja le, kifejezetten pin- és JEDEC-fájl-kompatibilitással. Ezek a f153 jelölteket erősítő gyártói kapcsolatok, de nem CUPL4 4.0a alias- vagy futtatási bizonyítékok.

Fontos negatívum: a Signetics PLS153A adatlapja külön figyelmeztet, hogy a PLS153A a PLS153 programozói algoritmusával nem programozható az extra tesztoszlopok miatt. Ezért a PLS153A nem került be a CUPL4 f153 jelöltjei közé.

A külső gyártói bizonyítéktábla 96 tételes lett; a jelölttábla 516 rekordos maradt.


## F105 és F173 – Signetics/TI/ICT gyártói keresztellenőrzés (2026-12-15)

Az 1991-es Signetics/Mullard katalógus a 82S105→PLS105 és 82S173→PLS173 átnevezést kifejezetten rögzíti. A Signetics termékadatok a PLS105 családot 16×48×8 FPLS-ként, a PLS173 családot 22×42×10, 24 tűs FPLA-ként írják le; a PLUS105-45, illetve PLUS173B/D külön sebességváltozatok. Az ICT PEEL173 adatlap a PEEL173-at a PLS173 drop-in helyettesítőjeként, pin- és JEDEC-fájl-kompatibilis eszközként nevezi meg. A TI proLogic kézikönyv ezzel szemben a TIB82S105B-t A105B mnemonicra rendeli, nem F105-re; ez másik compiler eltérő belső neve, ezért nem használható CUPL4 F105 alias bizonyítására.

A külső gyártói bizonyítéktábla 96 tételes lett; a jelölttábla 516 rekordos maradt.


## P16R4 és P16RP4 – CUPL 4.XX JED-/tervpéldák (2026-12-15)

A CUPL Programmer's Reference Guide SAMPLE.PLD/SAMPLE.JED példája `Device p16r4` fejlécet, `Allowable Target Device Types: PAL16R4, 82S155` megjegyzést, valamint tényleges `CUPL 4.XX` JED-fejlécet, `DLIB-d-26-11` könyvtárat és fuse-map sorokat mutat. Ez új, külső JED-példa a p16r4 célazonosítóhoz; nem azonos a repo CUPL4 4.0a/DLIB-h binárisainak futtatásával. A Signetics katalógus a 82S155 típust PLS155 névre átnevezett eszközként azonosítja, ezért mindkettő jelöltként bekerült a p16r4 célhoz.

Ugyanez a CUPL útmutató a COUNT10.PLD példában `Device p16rp4` fejlécet és `PAL16RP4` megengedett céltípust ad meg; JED-fájlt ehhez a példához nem mutat. A repo saját WAITGEN.PLD és WGTTL.PLD példái `Device f155` fejléc mellett PAL16R4/82S155 alternatívákat neveznek meg, ezért az f155/82S155 jelölt közvetlen CUPL4-példa kategóriába került. A p16rp4/PAL16RP4 jelöltje szintén CUPL-példa kategóriát kapott.

A jelölttábla 516 rekordos: 398 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 63 külső forrásalapú jelölt.


## PAL16R4 – két CUPL-cél és a PAL16R4/82S155 alternatívák (2026-12-15)

A repo saját WAITGEN.PLD és WGTTL.PLD példái `Device f155` mellett `PAL16R4` és `82S155` alternatív eszközöket neveznek meg; ezért a National PAL16R4 is bekerült az f155 cél CUPL-példa jelöltjei közé. A külső CUPL 4.XX SAMPLE.PLD/SAMPLE.JED példa ugyanezt a PAL16R4/82S155 alternatívapárt adja meg `Device p16r4` mellett, és tényleges p16r4 JED-fájlt is közöl. A National PAL16R4 p16r4 jelöltje ezért szintén CUPL-példa kategóriába került. Ezek tervszintű alternatívák, nem bizonyított, általános CUPL4 4.0a aliasok.

A jelölttábla 516 rekordos: 398 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 63 külső forrásalapú jelölt.


## P22CV10 – ICT PEEL22CV10 és PAL22V10 JEDEC-kompatibilitás (2026-12-15)

Az ICT 1989-es PEEL Software and Applications Handbook kifejezetten rögzíti, hogy a PAL22V10 JEDEC-fájlja kompatibilis a PEEL22CV10 eszközzel, ezért nincs szükség fájlfordításra. A CUPL4 MCUPL Guide az ICT PEEL22CV10 típust a p22cv10 célcsaládban sorolja fel. Ez erős fizikai JEDEC-kompatibilitási kapcsolat, de nem bizonyítja, hogy a CUPL4 4.0a p22cv10 fitter közvetlenül PAL22V10-hez való JED-et készít, vagy hogy minden PEEL22CV10-változat azonos módon támogatott.

A külső gyártói bizonyítéktábla 96 tételes lett; a jelölttábla 516 rekordos maradt.


## Lattice 1991 GAL Data Book – CUPL compiler support matrix (2026-12-15)

A Lattice 1991 GAL Data Book 7-1. oldalán lévő „Logic Compiler Support” táblázat (1991. májusi állapot) a Logical Devices CUPL fordítót hét GAL-család támogatójának jelöli: GAL16V8A/B, GAL20V8A/B, GAL18V10, GAL22V10/B, GAL26CV12, GAL20RA10 és GAL6001. A CUPL4 MCUPL Guide ezeket a Lattice típusokat a g16v8, g20v8, g18v10, g22v10, g26cv12, g20ra10 és g6001 családkörnyezetében sorolja fel. Ez erős, gyártói compiler-support korroboráció, de a táblázat nem nevezi meg a pontos CUPL-verziót vagy a belső mnemonicot; ezért a jelöltek státusza családcsoport/prefix marad, és ez nem JED-futtatási bizonyíték.

A külső gyártói bizonyítéktábla 96 tételes lett; a jelölttábla 516 rekordos maradt.


## GAL16V8/GAL20V8 – explicit CUPL mód-mnemonic megfeleltetés (2026-12-15)

A Lattice 1991 GAL Data Book nemcsak azt mondja ki, hogy a Logical Devices CUPL támogatja a GAL16V8A/B és GAL20V8A/B családokat: a compiler device-type táblák a pontos CUPL mnemonicokat is megadják. GAL16V8A/B esetén `G16V8` (Auto), `G16V8MS` (Registered), `G16V8MA` (Complex), `G16V8AS` (Simple); GAL20V8A/B esetén a megfelelő `G20V8`, `G20V8MS`, `G20V8MA`, `G20V8AS` nevek szerepelnek. Ezek a belső azonosítók a CUPL4 0DEV.LST-ben is megtalálhatók. Ez explicit gyártói compiler-mnemonic megfeleltetés, de nem bizonyítja a repo 4.0a binárisainak konkrét JED-futtatását.


## További Lattice GAL családok – CUPL compiler-support megerősítés (2026-12-15)

A Lattice 1991-es GAL Data Book 7-1. oldali compiler-support mátrixa a Logical Devices CUPL támogatását jelöli a GAL18V10, GAL22V10/B, GAL26CV12, GAL20RA10 és GAL6001 családokra is. A CUPL4 MCUPL Guide ezeket a Lattice típusokat a g18v10, g22v10, g26cv12, g20ra10 és g6001 belső családkörnyezetében sorolja fel. E jelöltek státusza külső forrásalapú lett; a pontos CUPL mnemonic és a repo 4.0a JED-kimenete továbbra sincs külön igazolva.


## ispGAL16Z8 – G16V8S és GAL16V8 JEDEC-kompatibilitás (2026-12-15)

A Lattice 1991-es GAL Data Book az ispGAL16Z8 eszköz Simple módjához a CUPL `G16V8S` device type-ot rendeli, és külön kimondja, hogy az ispGAL16Z8 GAL16V8-ként kezelhető, illetve GAL16V8 JEDEC-fájlokkal programozható. Mivel a CUPL4 0DEV.LST-ben szerepel a `g16v8s` cél, a Lattice ispGAL16Z8 új, külső forrásalapú jelöltként bekerült ehhez az ID-hez. A forrás 1991-es, tehát későbbi a repo 4.0a csomagjánál; ez gyártói mnemonic/JED-kompatibilitási kapcsolat, nem a repo binárisainak runtime-próbája.


## Signetics 82S→PLS átnevezések – F103/F151/F157/F159/F161/F162/F167/F168 (2026-12-15)

Az 1991-es Signetics/Mullard katalógus névmutatója kifejezetten rögzíti a 82S103→PLS103, 82S151→PLS151, 82S157→PLS157, 82S159→PLS159, 82S161→PLS161, 82S162→PLS162, 82S167/82S167A→PLS167/PLS167A és 82S168/82S168A→PLS168/PLS168A átnevezéseket. A CUPL4 MCUPL Guide ezeket a Signetics neveket a megfelelő f103/f151/f157/f159/f161/f162/f167/f168 belső családcsoportokban sorolja fel. A nyolc ID 16 Signetics jelöltje külső forrásalapú státuszt kapott; ez gyártói átnevezési bizonyíték, nem explicit CUPL4 4.0a alias- vagy JED-futtatási bizonyíték.


## F163 – Signetics 82S163→PLS163 átnevezés (2026-12-15)

Az 1991-es Signetics/Mullard katalógus a 82S163 típust kifejezetten PLS163 névre átnevezettként sorolja fel. A CUPL4 MCUPL Guide mindkét Signetics nevet az f163 családcsoportban tartalmazza; a két jelölt külső forrásalapú státuszt kapott. Ez gyártói átnevezési kapcsolat, nem explicit CUPL4 4.0a alias- vagy JED-futtatási bizonyíték.


## F105/F153/F173/F179 – 82S/PLS névkapcsolatok (2026-12-15)

A Signetics/Mullard 1991-es katalógusa és a Signetics terméktáblák további közvetlen névkapcsolatokat igazolnak: 82S105→PLS105, 82S153→PLS153, 82S173→PLS173, 82S179→PLS179. A PLS153 (82S153), PLS173 (82S173), PLS179 (82S179) terméktáblás sorok a logikai szervezést is megadják. A megfelelő CUPL4 MCUPL-családkörnyezetek f105/f153/f173/f179; a nyolc 82S/PLS jelölt külső forrásalapú státuszt kapott, de az internal ID kapcsolat továbbra sem explicit CUPL4 alias-tábla.


## F100 – 82S100 és PLS100 pontosítása (2026-12-15)

Az Advanced PLD3 User Guide kifejezetten a `F100` CUPL-családmnemonicot rendeli a Signetics `82S100` típushoz. A Signetics/Mullard 1991-es katalógus a 82S100-at PLS100 névre átnevezettként sorolja fel, a terméktáblázat pedig `PLS100 (82S100)` alakban, 16×48×8 FPLA-ként adja meg. Ezért a `82S100` új jelöltként bekerült az f100 célhoz, a `PLS100` jelölt pedig külső forrásalapú státuszt kapott. Fontos különbség: a katalógus a 82S100→PLS100 kapcsolatot igazolja; a `82S101` és `PLS101` külön név marad, nem vontuk össze a PLS100-zal.


## TI PAL16H8/16HD8/16LD8 – 1988 gyártói adatkönyv (2026-12-15)

A Texas Instruments 1988-as Standard TTL Logic Data Book funkcionális indexe felsorolja a TIBPAL16H8-15/-25, TIBPAL16HD8-15/-25 és TIBPAL16LD8-15/-25 típusokat. Mindhárom család 16 bemenetű, 8 kimenetű, 20 lábú PAL; a táblázat FK/FN/J/N tokozáskódokat ad meg. A CUPL4 MCUPL Guide a megfelelő TI alapneveket a p16h8/p16hd8/p16ld8 belső csoportokban sorolja fel. A három jelölt külső forrásalapú státuszt kapott; a TI adatkönyv fizikai típus- és tokozásbizonyíték, nem közvetlen CUPL4 alias/JED bizonyíték.


## TI TIBPAL20SP8 – 1988 termékadatlap (2026-12-15)

A TI 1988-as Programmable Logic Data Book TIBPAL20SP8-20C/-30M adatlapja termékterm-megosztásos PAL-ként írja le a típust: 14 dedikált bemenet, 8 kimenet és 6 I/O port; 24 lábú JT, illetve 28 lábú FK/FN tokozási rajzokkal. A CUPL4 MCUPL Guide a TIBPAL20SP8 típust a p20sp8 családcsoportban sorolja fel. A jelölt külső forrásalapú státuszt kapott; a TI adatlap fizikai eszköz-/tokozásbizonyíték, nem közvetlen CUPL4 alias/JED bizonyíték.


## TI PAL20L10/20X4/20X8/20X10 – 1988 XOR-IMPACt adatlapcsalád (2026-12-15)

A TI 1988-as Programmable Logic Data Book külön adatlapcsaládban sorolja fel a TIBPAL20L10, TIBPAL20X4, TIBPAL20X8 és TIBPAL20X10 eszközöket, High-Performance Exclusive-OR IMPACT PAL-ként. A dokumentum 24 lábú JT és 28 lábú FK/FN tokozási rajzokat ad. A CUPL4 MCUPL Guide a megfelelő TI alapneveket a p20l10/p20x4/p20x8/p20x10 belső csoportokban sorolja fel. A négy jelölt külső forrásalapú státuszt kapott; a gyártói adatkönyv fizikai típus-/tokozásbizonyíték, nem közvetlen CUPL4 alias/JED bizonyíték.


## TI PAL20L8/20R4/20R6/20R8 – 1988 gyártói adatlapcsalád (2026-12-15)

A TI 1988-as Programmable Logic Data Book a TIBPAL20L8, TIBPAL20R4, TIBPAL20R6 és TIBPAL20R8 típusokat High-Performance IMPACT PAL családként dokumentálja, 24 lábú JT és 28 lábú FK/FN tokozási rajzokkal. Az 1989-es TI proLogic kézikönyv ezeket a típusokat P20L8/P20R4/P20R6/P20R8 mnemonicokhoz rendeli, a CUPL4 MCUPL Guide pedig a megfelelő belső csoportokban sorolja fel őket. A négy jelölt külső forrásalapú státuszt kapott; ez fizikai típus-/tokozás- és keresztfordító-megerősítés, nem közvetlen CUPL4 alias/JED bizonyíték.
