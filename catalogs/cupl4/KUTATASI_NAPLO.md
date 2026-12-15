# CUPL4 kutatási napló

## 2026-12-14 – Forrásazonosítás és elsődleges leltár

- A repozitórium `main` ágán az eredeti tömörített CUPL4-forrás az `apps/CUPL4.zip` (962 089 bájt; Git blob: `f40a5060dc0ac8acd82f0e16f67277da57504569`).
- A kibontott forrásgyökér: `apps_extracted/CUPL4/` (Git tree: `969196f110cf11e3ab2f5054db568ce9a9623082`).
- A `README` a CUPL 4.0a verziót és 1990-10-19 dátumot közöl; a `0DEV.LST` a CBLD Device Library Management Program 4.0a fejlécével, valamint a `CUPL.DL rev: DLIB-h` azonosítóval kezdődik.
- A `CUPL.BLD` kifejezetten a `PLD20.DL`, `PLD24.DL`, `PLD28.DL`, `PLD40.DL` és `PROMS.DL` forráskönyvtárakból építi a `CUPL.DL` célkönyvtárat.
- A `BUILD.BAT` a `CBLD -B CUPL.BLD` parancsot futtatja.
- A `CQRG.TXT` dokumentálja a parancssori alakot (`CUPL [-flags] [library] [target-device] filename`), a `.JED` kimenet jelentését és a JEDEC letöltési fájlt.
- A `0DEV.LST` ezért fontos elsődleges leltár a CUPL.DL-ben szereplő belső célazonosítókhoz és explicit lábszámokhoz. Önmagában azonban nem bizonyítja még minden sor egyedi JEDEC-kimeneti alkalmasságát.
- A listában szerepel `virtual` cél, továbbá `ra...` azonosítók; ezek besorolása nyitott. Nem kerülhetnek automatikusan a fizikai PLD-főlistába.
- A `PROMS.DL` bevonása miatt külön kell választani a PROM/memória célokat a vizsgálatba tartozó PLD-ktől.
- A `catalogs/cupl4/` könyvtár a vizsgálat kezdetekor még nem létezett; most önálló, CUPL4-specifikus alapfájlok jöttek létre.

## Lezárt vizsgálatok

- Repozitórium és ág ellenőrzése.
- Eredeti CUPL4 ZIP és kibontott CUPL4 gyökér azonosítása.
- Verzióazonosítás a CUPL4 saját README és 0DEV.LST fájljából.
- A device-library build lánc elsődleges konfigurációjának azonosítása.
- A JEDEC `.JED` kimenet dokumentációs azonosítása.

## Nyitott vizsgálatok

- A `0DEV.LST` teljes belsőazonosító-listájának gépi feldolgozása és osztályozása.
- A `PLD20/24/28/40.DL` és `PROMS.DL` tartalmának, illetve a `CUPL.DL`-lel való kapcsolatának részletes vizsgálata.
- A `virtual` és `ra...` célok pontos szerepének megállapítása.
- Annak igazolása, hogy az egyes fizikai PLD-célazonosítókhoz a CUPL4 valóban JEDEC-kimenetet állít elő.
- A belső azonosítókhoz rendelt gyártói típusnevek CUPL4-forrásból történő feltárása.
- Az explicit tokozásjelölések elkülönítése a puszta lábszámtól.
- A jelöltek és külső bizonyítékok különálló rögzítése.


## 2026-12-14 – A teljes device-library leltár első osztályozása

- A `0DEV.LST` gépi feldolgozása 342 sort adott a device-táblában.
- Ebből 327 belső azonosító nem tartozik a PROM-könyvtárhoz (`ra...`) és nem virtuális cél.
- A `PROMS.DL` saját bináris tartalmában pontosan 14 `ra...` azonosító található; ezek nem kerülnek a PLD-főlistába.
- A `PLD40.DL` tartalmazza a `virtual` azonosítót; ezt a CUPL4 README kifejezetten virtuális eszközként kezeli, PLA kimenettel, ezért nem fizikai PLD és kizárandó.
- A `CUPL.DL` bináris karakterláncai visszaigazolják a négy PLD-könyvtárból származó eszközazonosítókat, a `PROMS.DL` 14 `ra...` célja külön szerepel.
- A `CUPLC.EXE` karakterláncai tartalmazzák a `creating jedec map` műveletet és `.jed` kimeneti jelölést. A PAL/PMS névpár-tábla viszont a `PDS2XNF` figyelmeztetések és `.pds` kimeneti mezők közvetlen közelében található; ezért ezt PDS2XNF-export névtáblaként különítettem el, nem tekintem általános alias- vagy JED-támogatási bizonyítéknak. A 45 névpár a `cuplc_pds2xnf_nevtabla.tsv` fájlban szerepel.
- A `CUPL.EXE` parancssori súgója rögzíti a `-j` opciót mint JEDEC letöltési formátumot; a `CQRG.TXT` a `.JED` fájlt JEDEC letöltési fájlként definiálja.
- A főlista most a 327 fizikai PLD-könyvtári célazonosítót tartalmazza. A CUPLC.EXE-ben explicit típusnév-párként megtalált neveket kitöltöttük; a többi típusnév üresen maradt, nem lett találgatással kiegészítve. Az eszközönkénti JED-generálás külön futtatási tesztje még nyitott.


## 2026-12-14 – CUPLC.EXE aliasok és README gyártói megfeleltetések

- A `CUPLC.EXE` karakterlánc-párjait újraszűrtem; a 45 pár a PDS2XNF export névtáblájához tartozik, ezért külön állományba került, és nem használom őket általános CUPL4-alias bizonyítékként. A korábbi tágabb szűrésből származó három téves párt (f7024→xl78c800, xl78c800→ep312, ep312→ep324) eltávolítottam.
- Az `xl78c800` → `XL78C800` kapcsolatot nem a bináris szomszédos karakterláncokból, hanem a CUPL4 saját README-jének Exel-sorából vettem át.
- A README gyártó–belső mnemonic megfeleltetései külön táblába kerültek; a perjel által összefogott gyártói megnevezéseket külön sorokra bontottam.
- A README kifejezetten közli, hogy az SGS-Thomson GAL36V18 neve GAL6001-re változott; mindkét névváltozatot megőriztem a `g6001` belső azonosító alatt.


## 2026-12-14 – A teljes device-library buildlánc ellenőrzése

- A `CUPL.BLD` a normál alapkönyvtárat építi a `PLD20.DL`, `PLD24.DL`, `PLD28.DL`, `PLD40.DL` és `PROMS.DL` forrásokból.
- A `BUILDSMT.BAT` és a `SMT.BLD` külön kiterjesztési útvonalat mutat: a korábbi `CUPL.DL`-hez hozzáadja a `PLD28SMT.DL` és `PLD44SMT.DL` könyvtárakat.
- A bináris könyvtárak karakterláncainak egyeztetése a `0DEV.LST` minden sorát lefedte: PLD20.DL 69, PLD24.DL 115, PLD28.DL 18, PLD40.DL 12, PLD28SMT.DL 109, PLD44SMT.DL 5, PROMS.DL 14 azonosító. A hét könyvtár összesen 342 különböző azonosítót fed le; hiányzó vagy idegen sor nem maradt.
- A `0DEV.LST` 342 azonosítójából 14 a `PROMS.DL` `ra...` célja, 1 a `PLD40.DL` virtuális eszköze, és 327 a négy alap PLD + két SMT PLD könyvtár fizikai célazonosítója.
- A `0DEV.LST` a `CUPL.DL rev: DLIB-h` állapotát jelzi; a build fájlok alapján az SMT-kiterjesztés beépítése külön lépés. A 0DEV.LST ezért a készülő főlista teljes leltárának közvetlen forrása, a könyvtárfájlok pedig az egyes azonosítók forráskönyvtári jelenlétét igazolják.


## 2026-12-14 – A könyvtári jelenlét és a tényleges támogatás szétválasztása

- A külső CUPL hibaüzenet-dokumentáció a `0015cb device not yet fully supported` hibát végzetesnek definiálja: a device library tartalmazza az eszközt, de a CUPL verzió nem támogatja teljesen. Ez megerősíti, hogy a könyvtári jelenlét önmagában nem elegendő a főlistához.
- A külső hibadokumentáció a JEDEC kimenet hiányát is példázza PROM célokra. Ez összhangban van azzal, hogy a CUPL4 saját `PROMS.DL` könyvtára nem része a fizikai PLD-főlistának.
- Emiatt a 327 fizikai PLD device-library azonosítót ideiglenesen a `eszközjelöltek.tsv` fájlba helyeztem. A `tamogatott_eszközök.tsv` csak fejlécet tartalmaz, amíg az eszközönkénti JED-kimeneti képesség nincs igazolva.
- A jelölttábla minden sorához rögzítettem, hogy az azonosító melyik CUPL4 saját `.DL` forráskönyvtárban található. A hét könyvtár és a 0DEV.LST egyeztetése teljes: 342/342 azonosító lefedett.
- A külső hibaüzenet-dokumentum csak általános korlátbizonyíték; nem használható egyetlen konkrét CUPL4 cél támogatott/nem támogatott besorolására.


## 2026-12-14 – A PTOC.EXE külön vizsgálata és negatív eredmény

- A `PTOC.EXE` a CUPL4 csomagban található, de saját verziósztringje `3.2a`, copyrightja 1983/1989. A bináris saját megnevezése `PALASM to CUPL Translator`; nem a CUPL4 fő fordító/fitter.
- A PTOC.EXE 54 PAL-típusnevet tartalmazó szöveges listát tartalmaz. Ezek közül 48 név szabályos névformával megfeleltethető egy 0DEV.LST belső azonosítónak, de a PTOC-ben nincs explicit belső azonosító–típusnév pár.
- A CUPLC.EXE közvetlen PAL-név párokkal már igazolt neveit nem duplikáltam jelöltként. A PTOC-listából fennmaradó, 0DEV.LST azonosítóval névformailag egyező, de CUPLC.EXE-ben nem párosított neveket külön jelöltként rögzítettem. Ezek nem kerültek a megerősített gyártói típusnév-listába.
- A PTOC.EXE puszta jelenléte vagy PAL-típusneveinek listája nem bizonyítja, hogy az adott eszköz a CUPL4 4.0a fitterében JEDEC-kimenetre alkalmas.
- Negatív találat: `f7024` karakterlánc szerepel a `CUPLC.EXE`-ben, de nem szerepel a 0DEV.LST-ben és egyik CUPL4 `.DL` forráskönyvtárban sem. A CUPL4 README azt írja, hogy PA7024-támogatás CUPL-386-ban lesz elérhető; ezért a `f7024` nem CUPL4 4.0a cél.
- Pontosítás a MCUPL Device Selection Guide feldolgozása után: az Intel 5AC312 és 5AC324 típusnevekhez a menü/családsorrend alapján `ep312` és `ep324` belső azonosító-jelölt tartozik; ezek az azonosítók a 0DEV.LST-ben léteznek, de a kapcsolat továbbra is csak jelölt. Az Altera EP512-nek nincs CUPL4-es belső PLD-azonosítója, ezért kizárva.

- Külön névjelöltként felvettem az `ATV2500` ↔ `v2500` és az `ATV2500 LCC` ↔ `v2500lcc` kapcsolatot: a CUPL4 README mind az ATV2500 nevet, mind a v2500/v2500lcc mnemonic revíziókat említi, de a megfeleltetés nincs kifejezetten kimondva, ezért csak jelölt.

- A CUPL4 README közvetlen mnemonic megnevezéseit (például P16P8C/P16P8CLCC, PC224/PC224LCC, P1020EV8, G20V8A LCC, G16Z8 LCC) a jelölt eszközsorok `tipusnev` mezőjébe is átvezettem; a gyártói típusszámok külön maradtak a `gyartoi_tipusnevek.tsv` fájlban.


## 2026-12-14 – Dokumentációs és TSV-ellenőrzés

- A `CUPL0.TXT` saját parancssori súgója rögzíti a `cupl [-flags] [library] [device] source` alakot, és a `-j` opciót kifejezetten `jedec download format` néven nevezi meg. Ez megerősíti a `CQRG.TXT` és `CUPL.EXE` JED-útvonalra vonatkozó saját bizonyítékát.
- A 327 eszközjelöltből jelenleg 65 sorhoz van kitöltött belső típusnév/mnemonic; 262 sor típusneve még feloldatlan. A kitöltések CUPLC.EXE közvetlen PAL/PMS névpárokból vagy a CUPL4 README explicit mnemonic soraiból származnak.
- A megerősített gyártói típusnév-tábla 29 sort tartalmaz, mindegyik közvetlen CUPL4 README megfeleltetés. A külön típusnév-jelölt tábla 17 sort tartalmaz; ezek nem kerültek át a megerősített táblába.
- A főlista fejléc-only állapotát ellenőriztem: nincs benne olyan eszköz, amelynek eszközönkénti JED-kimenete még nincs igazolva.


## 2026-12-14 – CUPL.DL és INFO.TXT további ellenőrzése

- A végső `CUPL.DL` binárisban a `0DEV.LST` 342 azonosítójából 341 különálló karakterláncként, az `ep300` pedig `Eep300` karakterlánc részeként található meg; így mind a 342 azonosító visszakereshető a végső könyvtárban.
- A `INFO.TXT` külön termékként írja le a CUPL-386-ot, és azt állítja, hogy a nagy PLD-k és FPGA-k csak abban lesznek támogatva. Ezt nem alkalmaztam automatikus kizárásként a `0DEV.LST`-ben és a CUPL4 könyvtárban ténylegesen szereplő eszközökre; a pontos eszközkapcsolat nincs megadva. A PA7024-re viszont a README kifejezetten CUPL-386 jövőbeli támogatást ír, és a `f7024` hiányzik a device library-ből, ezért kizárt.
- A `CUPL0.TXT` parancssori súgó `-j` opciója kifejezetten JEDEC download formatként szerepel. Ez a 4.0a csomag saját, verzióazonos súgója.


## 2026-12-14 – Külső dokumentációs kereszthivatkozások

- A National Semiconductor 1990 PLD Data Book a PAL1016C4/PAL10016C4 és PAL1016PE8/PAL10016PE8 neveket tartalmazza. Ezek a CUPL4 README saját P1016C4 és P1016PE8 mnemonic-megfeleltetéseit külső gyártói termékadatként támasztják alá.
- Ugyanez a National 1990 adatkönyv nem adott pontos találatot a PAL1020RP4 vagy 10020RP4 nevekre. Ez nem cáfolat; a CUPL4 README-ben szereplő belső megfeleltetés marad, külső megerősítés nélkül.
- A CUPL Programmer's Reference Guide mintafuttatása `cupl -jaxfl p16r4 sample` parancsot, SAMPLE.JED JEDEC kimenetet és CUPL 4.XX / DLIB-d-26-11 adatot mutat 1990-08-20 dátummal. A dokumentum maga WinCUPL 5.0 súgóból készült, a bemutatott 4.XX minta régebbi DLIB revíziójú, mint a CUPL4 4.0a DLIB-h. Ezért a p16r4 erős külső JED-jelölt, de nem végleges 4.0a bizonyíték.
- A referencia mintafájl-listájából további 4 típusnév-jelöltet rögzítettem (CY7C330, EP600, GAL16V8, PAL23S8), de csak ott, ahol a megfelelő belső azonosító a CUPL4 saját 0DEV.LST listájában is szerepel. A dokumentumban szereplő, CUPL4-ből hiányzó 82S..., PALR19L8 és PALT19R6 célokat nem vettem fel.


## 2026-12-14 – A Cypress többes megfeleltetésének korrekciója

- A CUPL4 README 82–83. sorában a Cypressnél két gyártói név (`CY10E301/100E301`, illetve `CY10E302/100E302`) és két belső mnemonic (`P16P8C, P16P8CLCC`, illetve `P16P4C, P16P4CLCC`) szerepel egy-egy sorban. A szöveg nem ad explicit 1:1 párosítást.
- Emiatt a korábban feltételezett sorrendi párosításokat kivettem a megerősített gyártói típusnév-táblából, és minden lehetséges belső azonosító–típusnév kombinációt külön jelöltként rögzítettem.
- A Cypress 1989 adatkönyv megerősíti a CY10E301/CY100E301 és CY10E302/CY100E302 teljes neveket és a 16P8/16P4 PLD-családot, de nem oldja fel a CUPL4 mnemonicok közötti 1:1 kapcsolatot.


## 2026-12-14 – Gyártói adatkönyvek további kereszthivatkozásai

- A Cypress 1989 adatkönyv a PLDC18G8-at 18G8 generic PLD-ként, a 1996 adatkönyv a PAL22V10C/PAL22VP10C-t Cypress programozható logikai eszközként azonosítja.
- A Signetics 1990 PLD Data Handbook a PHD48N22-t Programmable High-Speed Decoderként, a 10H20EV8/10020EV8-at ECL PAL-típusként sorolja fel. Ezek megfelelnek a CUPL4 README F48N22 és P1020EV8 mnemonic-kapcsolatainak.
- Az Altera 1990 adatkönyv a EP330 és EP630 eszközöket Classic EPLD-ként sorolja fel, alátámasztva a CUPL4 README gyártói típusneveit.
- Egy külső programozó-kompatibilitási táblázat Intel PLD-ként sorolja a 85C060/090/220/224 neveket; ez másodlagos bizonyíték, nem gyártói adatlap.
- Egy Datasheet Archive OCR találat az XL78C800-at Exel/Rohn multi-level E2PLD-ként azonosítja; az eredeti Exel adatlap felkutatása továbbra is nyitott.


## 2026-12-14 – MCUPL.EXE belső Device List egyeztetése

- A `MCUPL.EXE` saját menüszövege `Device Selection Guide` és `Device List` funkciókat nevez meg. A belső menüben 180 eszközbejegyzés/menüpont található.
- A menü 177 egyedi belső mnemonicja pontosan egyezik a `0DEV.LST` fizikai vagy virtuális eszközazonosítóival. A fennmaradó menüelemek között két `MISC` kategória és a `P23SV8` szerepel; a `p23sv8` nincs a CUPL4 `0DEV.LST`-ben, ezért nem került be.
- A 327 fizikai PLD-jelölt közül 177-hez közvetlenül megtalálható a menüben a nagybetűs mnemonic; ezt új `mcupl_menu_mnemonic` oszlopban rögzítettem. 150 további fizikai könyvtári azonosító nincs a menülistában, de a `0DEV.LST` és `.DL` forráskönyvtárak továbbra is tartalmazzák őket.
- A menü gyártói Device Selection Guide része számos további gyártói típusszámot tartalmaz. A gyártói nevek és a belső mnemonic menü külön szövegtáblában jelenik meg; ezért a kettő közötti kapcsolatot csak jelöltként szabad felvenni, amíg az explicit összerendelés nem található meg.


## 2026-12-14 – MCUPL gyártói Device Selection Guide teljesebb feldolgozása

- A `MCUPL.EXE` Device Selection Guide szövegéből 531 egyedi gyártó–típusnév párt nyertem ki. A nyers jegyzék külön `mcupl_gyartoi_lista.tsv` fájlba került, a PROM/EPROM/memória vagy belső PLD-azonosító nélkül maradó sorokat is megőrizve.
- A gyártói nevek és a belső mnemonic-lista családprefixeinek/architektúra-kódjainak összevetésével 473 lehetséges gyártói név–belső azonosító kapcsolatot találtam 178 külön belső azonosítóhoz. Ezeket külön jelöltként rögzítettem; a MCUPL.EXE-ben a két lista külön szövegtáblában van, ezért nem emeltem át őket a megerősített táblába.
- 58 nyers bejegyzéshez nem találtam 0DEV.LST-beli PLD-azonosítót. A nem mappelt sorok között PROM/EPROM/memória-nevek, valamint a CUPL4 device library-ből hiányzó eszközök (például EP310, EP512, 82S101, 87X840, TC9801P, PALCE16V8, PALCE20V8, PLX464) vannak. Ezeket nem vittem be a PLD aliasjelöltek közé.
- A nyers lista és a jelölt párosítás külön fájlban marad; egyik sem bizonyítja önmagában a JEDEC-kimenetet.

- A nyers `MCUPL.EXE` Device Selection Guide sorok és a 177 belső menü-mnemonic indexpozíciója külön is rögzítve lett: `mcupl_gyartoi_lista.tsv` és `mcupl_belso_menulista.tsv`. A nyers gyártói jegyzék tartalmazza a karakterlánc-indexet is, így az egyes jelöltek visszakereshetők a binárisban.


## 2026-12-14 – A teljes CUPL4 csomag további segédprogramjainak ellenőrzése

- `SMALL.BLD` egy csökkentett `SMALLIB.DL` könyvtárat állít elő; a `TRANSFER.BAT` ezt átmenetileg `CUPL.DL` néven telepíti. Ez alternatív, szűkített könyvtárépítés, nem új eszközforrás és nem ad új célazonosítókat.
- `PALASM.OPR` a `PTOC.EXE` PALASM→CUPL fordító opciófájlja; önmagában nem eszközlista és nem JEDEC-bizonyíték.
- A `CUPLX.EXE`, `WCSIM.EXE`, `MCUPL.EXE`, `EZEDIT.EXE`, `CSIM.EXE`, `CSIMA.EXE` és `ARCE.COM` szövegállományait is átvizsgáltam. A gyártói Device Selection Guide és a belső Device List a `MCUPL.EXE`-ben található; a többi segédprogramban nem találtam új, 0DEV.LST-hez kapcsolható célazonosító-listát.


## 2026-12-14 – Az eredeti archívum és a kibontott könyvtár azonossága

- Az `apps/CUPL4.zip` központi ZIP-könyvtárát ellenőriztem: 108 bejegyzés, ebből 106 fájl és 2 könyvtár.
- Az `apps_extracted/CUPL4/` Git-fa 106 fájlt tartalmaz. A ZIP-ben lévő 106 fájlútvonal és a kibontott Git-fa 106 útvonala pontosan egyezik; nincs hiányzó vagy többletfájl.
- Ezzel igazolt, hogy az `apps_extracted/CUPL4/` az `apps/CUPL4.zip` teljes és pontos kibontása; a vizsgált CUPL4 forráskörnyezet nem keveredik más alkalmazással.

- A MCUPL.EXE Device List 177 belső mnemonicja közül 117 olyan fizikai PLD-sorban töltötte ki a `tipusnev` mezőt, ahol korábban nem volt típusnév. A 60 már kitöltött sor eredeti CUPLC/README típusnevét megtartottam. A menü-mnemonic külön oszlopban is megmaradt, ezért az eredet visszakövethető.

- A 327 eszközjelölt közül 185 sor `tipusnev` mezője most kitöltött (CUPLC/README/MCUPL mnemonic vagy korábban elkülönített névjelölt alapján), 142 soré üres. A 142 üresből 13 belső azonosítóhoz van legalább egy külön gyártói aliasjelölt, 129-hez jelenleg nincs ilyen jelölt.


## 2026-12-14 – Device-library binárisok aliasvizsgálata

- A hét eredeti `.DL` fájl és a végső `CUPL.DL` ASCII karakterláncait külön átvizsgáltam. A találatok belső CUPL-azonosítók (például `p16l8`, `f48n22`, `g20v8a`) és könyvtári jelölések; nem találtam bennük külön gyártói típusnév-alias táblát.
- Ez negatív eredmény: a `.DL` fájlok a belső azonosítók és eszközdefiníciók forrásai, de a gyártói aliasok feloldásához a README, CUPLC.EXE és MCUPL.EXE maradnak a használható CUPL4-források.
- A 142 típusnév nélküli PLD-sor közül 13-hoz van legalább egy MCUPL-alapú gyártói névjelölt; a többi 129-hez a jelenlegi belső és külső forrásokban nincs aliasjelölt.


## 2026-12-14 – Az eredeti EXAMPLES könyvtár és a hiányzó segédprogramok ellenőrzése

- A teljes `apps_extracted/CUPL4/EXAMPLES/` könyvtárban 35 `.PLD` példafájlt találtam; mindegyik Device fejlécét ellenőriztem.
- 31 példa olyan `Device` azonosítót használ, amely a `0DEV.LST`-ben is szerepel, és a 327 fizikai PLD-jelölt közé tartozik. Ez CUPL4 saját példafájl-alapú célazonosító-bizonyíték, de nem bizonyítja önmagában, hogy a példát ténylegesen lefuttatták, vagy hogy a JED-kimenet sikeres volt.
- Három példa (`ADDER_TT.PLD`, `HEXDISP.PLD`, `LOOKUP.PLD`) `ra...` célra hivatkozik. Mindhárom azonosító a `PROMS.DL`-hez és a PROM-kizárási csoporthoz tartozik; ezért a PLD-főlistán kívül marad.
- A `TMPL.PLD` fájlban nincs `Device` fejléc, ezért nem használható konkrét eszköztámogatási bizonyítékként.
- A `TTL.PLD` TTL-makrókat mutat be, de a fizikai célja `p16l8`; ez PLD-példa, nem TTL-IC cél.
- A részletes, géppel feldolgozható példa–cél egyeztetés a `pelda_celazonositok.tsv` fájlba került.
- A korábban nem külön dokumentált `CBLD.EXE` karakterláncai megerősítik a Device Library Management Program szerepet, és a `-l` (hosszú könyvtárlista), `-t` (könyvtárlista) kapcsolókat. A `0DEV.LST` a `CBLD 4.0a` kimenetével egyezik.
- A `CUPLA.EXE` és `CUPLM.EXE` binárisokat is ellenőriztem; további általános compiler/library hibaszövegeket tartalmaznak, de új, egyértelműen értelmezhető eszközlistát vagy gyártói alias-táblát nem találtam bennük. A pontos modul-szerepük további futtatási vagy bináris elemzést igényel.
- A jelenlegi elemző futtatókörnyezetben nincs DOSBox, DOSBox-X, DOSEMU, QEMU i386 vagy Wine; a 16 bites DOS-programok közvetlen futtatása itt nem lehetséges. Ezért eszközönkénti JED-futtatási tesztet nem állítok befejezettnek.

- A példákban szereplő `Allowable Target Device Types` / `Target Devices` megjegyzéseket is külön rögzítettem a `pelda_celazonositok.tsv` utolsó oszlopában. Ezeket nem kezeltem automatikusan a `Device` fejléc belső azonosítójának aliasaként: egyes megjegyzések több alternatív célra utalnak, így a kapcsolat csak kompatibilitási/névjelölt bizonyíték.

- Korrekció: a `CUPLC.EXE` 45 belső mnemonic–PAL/PMS névpárját a `.pds` és `PDS2XNF` szövegkörnyezet alapján export-specifikus táblának kell tekinteni. Ezek nem igazolják, hogy a párok a CUPL4 JED-fordításában általános gyártói aliasok. A katalógusban ezért külön fájlba kerültek, és nem emelik a bizonyított gyártói típusnév-számot.

- A 35 példafájl `Partno`, `Company` és `Device` fejlécmezőit is rögzítettem. A `Partno` mezőt nem kezelem automatikusan rendelési kódként vagy gyártói eszköznévként. A `CYP_CNT.PLD` (`Device p7c330`, `Partno CY7C330`, `Company Cypress Semiconductor`) és a `VMESLAVE.PLD` (`Device plx448`, `Company PLX Technology`, `Allowable Target Device Types: PLX448`) alapján a CY7C330 és PLX448 névkapcsolat külön jelöltként szerepel.


## 2026-12-14 – Első eszközszintű JED-támogatás igazolása

- A az Elektronika Praktika 2/94 cikk (https://ep.com.pl/files/7251.pdf#page=1) 1. listája tényleges JED-állományt közöl: CUPL 4.0a, `Device g16v8s`, `Library DLIB-h-26-9`, JEDEC fejléc és tényleges programozási adatblokkok.
- A saját `apps_extracted/CUPL4/0DEV.LST` ugyanezt a `g16v8s` belső azonosítót tartalmazza 20 pin-es célként. A belső ID és a pin-szám egyezik; a repo csak `DLIB-h` jelölést mutat, a külső cikk ennek `-26-9` alverzióját közli.
- A `g16v8s` bekerült a `tamogatott_eszközök.tsv` főlistába `KÜLSŐ JED-PÉLDÁVAL IGAZOLT` státusszal. Ez az első nem pusztán könyvtári jelenléten alapuló, eszközazonosító-szintű támogatási tétel.
- A gyártói típusnév külön kérdés: a SGS-Thomson 1988 GAL kézikönyv a CUPL `G16V8S` mnemonicot a GAL16V8 családdal kapcsolja össze, de régebbi CUPL 2.11b / DLIB-f verzióból származik. Ezért `g16v8s` → `GAL16V8` külön külső jelölt, nem CUPL4-bizonyított alias.
- A 327 PLD-jelöltből jelenleg 1 került a főlistába; 326 továbbra is egyedi JED-bizonyítékra vár.

- A `JEDPROBE.BAT` és `JEDPROBE.md` elkészült: 327 célazonosítóra készít elő JED-próbát, az eredeti CUPL4 példafájlok felhasználásával. A batch nem futott le, mert a jelenlegi elemző környezetben nincs DOS futtató; az eredményállományok és a log formátuma előre meghatározott.

- Az eredeti példafájlok egyetlen `Allowable Target Device Types` megnevezést tartalmazó eseteiből öt új aliasjelöltet külön rögzítettem: `p22v10`→PAL22V10, `p19l8r`→PAL19L8R, `f507`→PSG507 (TI), `g20ra10`→PAL20RA10, `p19r6t`→PALT19R6. Ezek továbbra is jelöltek, nem kerültek a bizonyított típusnév-listába.

- A teljes 106 fájlos `apps_extracted/CUPL4/` Git-fa kiterjesztéseit is ellenőriztem. Nincs benne `.JED`, `.HEX`, `.ABS`, `.DOC`, `.MX`, `.PLA` vagy `.XNF` kimeneti példa; az egyetlen `.LST` a `0DEV.LST`. A 35 `.PLD` és 33 `.SI` fájl forrás/példa, nem előre elkészített fordítási eredmény. Ezért a repó önmagában nem tartalmaz eszközönkénti JED-futtatási bizonyítékot.
- A `JEDPROBE.BAT` tartalmi ellenőrzése: a 327 jelölt belső azonosító mindegyike pontosan egyszer szerepel benne; nincs kihagyott vagy ismételt cél. A sablonmegoszlás: 69 ADDER, 115 COUNT8, 127 CYP_CNT, 16 COUNT13 próba. Ez csak a script lefedettségét igazolja, nem a futtatás eredményét.


## 2026-12-14 – A JEDPROBE státuszának pontosítása és a könyvtárépítési útvonalak elkülönítése

- A CUPL4 saját `CUPL.BLD` fájlja az alap `CUPL.DL` könyvtárat öt forrásból építi: `PLD20.DL`, `PLD24.DL`, `PLD28.DL`, `PLD40.DL` és `PROMS.DL`. A `BUILD.BAT` ezt a `CBLD -B CUPL.BLD` paranccsal indítja.
- A felületszerelt eszközök külön kiegészítő útvonalon kerülnek be: a `BUILDSMT.BAT` átnevezi a meglévő `CUPL.DL`-t, majd a `SMT.BLD` az összes korábbi bejegyzéshez hozzáadja a `PLD28SMT.DL` és `PLD44SMT.DL` tartalmát. A két SMT-forrás tehát nem része a normál `CUPL.BLD` építésnek, hanem külön bővítés.
- A `0DEV.LST` 342 bejegyzése a hét forráskönyvtárból áll össze: PLD20 69, PLD24 115, PLD28 18, PLD40 12, PLD28SMT 109, PLD44SMT 5, PROMS 14. Ebből 327 fizikai PLD, 14 PROM/memória és 1 virtuális cél.
- A `0DEV.LST` pin oszlopa explicit lábszám, nem tokozásmegjelölés. Az `LCC`/`PGA` végződésű belső azonosítókat csak ott lehet tokozásjelölésként rögzíteni, ahol a saját CUPL4-forrás egyértelműen így használja; puszta lábszámból tokot nem következtetünk.
- A `JEDPROBE.BAT` és `JEDPROBE.md` előkészített, de le nem futtatott segédeszköz marad. Nem része a kötelező kutatási módszernek, és nem feltétele a CUPL4 statikus forrásainak feldolgozásához. A 327 célon végrehajtandó kötelező DOS-fordítási sorozatot töröltem a következő lépések közül.
- A kutatás a CUPL32-nél alkalmazott statikus bizonyítékalapú eljárást követi: CUPL4 saját adatbázisok, compiler/fitter nyomok, menü- és dokumentációs források. A `0015cb` hiba általános jelentését nem szabad minden célra automatikusan rávetíteni; konkrét célhoz csak célazonosító-szintű bizonyíték rendelhető.


## 2026-12-14 – A hét eredeti device-library bináris indexstruktúrája

- A hét eredeti `.DL` fájlt base64 bináris tartalomként, nem pusztán ASCII karakterlánc-szűréssel vizsgáltam. Mind a hét fájl offset 199 pozícióján 24 bájtos, fix szélességű bejegyzésindex kezdődik.
- Minden bejegyzés első 16 bájtja nullával kitöltött belső eszközazonosító; ezt 8 bájt bináris metaadat követi. A 8 bájtos mezőt nem értelmeztem, mert a jelenlegi célhoz nincs szükség fuse/pterm/architektúra-vizsgálatra.
- A rekordok száma és sorrendje a forráskönyvtárakban pontosan egyezik a `0DEV.LST` megfelelő részhalmazával: PLD20 69, PLD24 115, PLD28 18, PLD40 12 (a `virtual` céllal együtt), PLD28SMT 109, PLD44SMT 5, PROMS 14. Mind a hét fájlban nulla az eltérés.
- A végső `CUPL.DL` ugyanilyen 24 bájtos indexet tartalmaz offset 199-től; 342 rekordja sorrendben és név szerint 342/342 egyezik a teljes `0DEV.LST` táblával.
- Ez közvetlen bináris bizonyíték arra, hogy a 0DEV.LST azonosítólistája a CUPL4 saját device-library adatstruktúrájához tartozik, és a forráskönyvtárakból a végső könyvtárba átkerül. Nem bizonyítja önmagában, hogy mind a 327 fizikai PLD cél teljes JEDEC-kimeneti támogatással rendelkezik.


## 2026-12-14 – Tokozásjelölések pontosítása a belső azonosítókban

- A 327 fizikai PLD-jelölt belső azonosítóit újraellenőriztem az explicit végződésekre. 94 azonosító `LCC`, 19 `MLCC`, 1 pedig `PGA` végződésű.
- A jelöltek táblájában a lábszám mellett csak a belső azonosítóban szó szerint szereplő végződést rögzítem; nem bontom ki és nem normalizálom más tokozásnévvé.
- A korábbi táblában a 19 `MLCC` végződés tévesen `LCC`-ként szerepelt. Javítottam: most `MLCC végződéssel` olvasható, a nyers belső azonosító változatlan.
- A `PGA` jelölés egyetlen jelenlegi előfordulása: `p64r32pga` (88 pin). Az `LCC` és `MLCC` jelölések külön maradnak; az `MLCC` jelentését nem találgatom.


## 2026-12-15 – CUPLB fitter, névfeloldás és MCUPL Guide együttes vizsgálata

### CUPLB.EXE – a 0015cb hiba vizsgálata

- Az eredeti `apps_extracted/CUPL4/CUPLB.EXE` binárist közvetlenül a repóból kértem le; Git blob SHA: `e8fa1534bbd4a79e8542156ac547756b583c7f16`.
- A binárisból 136 nyomtatható karakterlánc került elő. A `device not yet fully supported:` hibaüzenet a fájl 84718. bájtpozícióján található.
- A szó szerinti `0015cb` kód nem szerepel a CUPLB.EXE nyomtatható karakterláncai között. A kód és a hibaüzenet közötti belső vezérlési kapcsolatot a jelenlegi statikus karakterlánc-vizsgálat nem oldotta fel.
- A CUPLB.EXE külön karakterláncként tartalmazza a `p7c330` és `p7c331` azonosítókat (84051 és 84058 bájtpozíció), valamint több `virtual` előfordulást. Ez külön fitter-specifikus kódelágazásra utalhat, de önmagában nem bizonyít teljes JED-támogatást.
- A CUPLA.EXE, CUPLC.EXE, CUPLM.EXE, CUPLX.EXE, CUPL.EXE és CBLD.EXE karakterláncainak összevetése nem adott további, a `0015cb` feltételét megnevező CUPL4-szöveget. A GitHub-repón belüli szöveges keresés sem adott ilyen találatot.
- **Következtetés:** a hiba pontos előfeltétele statikus stringvizsgálattal továbbra sem állapítható meg. Nem kötöm automatikusan sem az összes PLD-hez, sem egyetlen architektúrához. A 327 jelölt státusza ezért változatlan; JEDPROBE-futtatás nem következik ebből.

### A 142 feloldatlan típusnév újraszámolása

- Az aktuális `eszközjelöltek.tsv` 327 sorából 185-ben van kitöltött típusnév és 142-ben üres.
- A 142 üres sor közül 16 belső azonosítóhoz található legalább egy külön típusnév-jelölt a `gyartoi_tipusnevek_jeloltek.tsv` fájlban; 126-hoz jelenleg nincs ilyen jelölt.
- A 16 jelölttel rendelkező belső azonosító: `v2500lcc`, `ep300`, `ep1200`, `ep1800`, `f100`, `f839`, `f9800`, `p16sp8`, `p20xrp8`, `p20xrp10`, `p20rsp6`, `p20rsp8`, `pc508`, `plx448`, `g16v8s`, `pld9000`.
- A korábbi állapotlap 13-as száma elavult volt; a jelenlegi jelölttábla gépi újraszámolása 16-ot ad. A jelöltek nem kerültek automatikusan a végleges gyártói típusnév-táblába.

### MCUPL.EXE – Device Selection Guide és belső Device List szétválasztása

- Az eredeti `MCUPL.EXE` Git blob SHA-ja: `aa882e45081ca3c90257e9960ea5a0292a3f7828`.
- A Device Selection Guide nyers listája a kihagyott PLX448 és PLD9000 sorok pótlása, valamint a PLX464 gyártómező javítása után 533 gyártó–típusnév bejegyzést tartalmaz. A korábbi 473 jelöltkapcsolathoz 11 családcsoport-alapú jelölt, továbbá 2 közvetlen Guide-név/0DEV-ID egyezés (PLX448→plx448, PLD9000→pld9000) társult. Így összesen 486 PLD-aliasjelölt tartozik 180 különböző CUPL4-azonosítóhoz.
- A korábban közvetlenül nem egyeztetett guide-bejegyzések közül 46 a külön `Bipolar PROM` szakaszhoz tartozik, ezért kizártam; 11 családcsoport-alapú jelöltként belső ID-t kapott; 2 további sor (PLX448 és PLD9000) közvetlen név/ID-egyezést kapott; 1 bejegyzés maradt egyeztetés nélkül.
- 1 bejegyzés maradt egyeztetés nélkül: PLX464. A családcsoport-alapú jelöltek között szerepel: EP310→ep300; EP512→ep312; Fairchild 93Z458/459→f100; Signetics 82S101/PLS101→f100; National 87X840 és TI TIFPLA840→f839; Toshiba TC9801P→f9800; AMD/MMI PALCE16V8→g16v8; AMD/MMI PALCE20V8→g20v8. Ezek a kapcsolatok továbbra is csak jelöltek, mert a Guide családcsoportja nem explicit, soronkénti alias-kulcs.
- A belső Device List külön adat: 180 menüeleméből 177 egyezik a `0DEV.LST` belső azonosítóival; a két MISC kategória és a P23SV8 nem ilyen egyezés. A 177 egyezésből 117 korábban üres típusnévmezőt töltött ki.
- A két MCUPL-adatforrást nem mosom össze: a gyártói Guide családneveket/típusneveket sorol, a belső Device List a CUPL4 saját menü-mnemonicjait; a köztük lévő családszintű kapcsolat nem lesz automatikusan gyártói alias.

### Következmény

- A `mcupl_gyartoi_lista.tsv` most 533 sort tartalmaz: 486 PLD-aliasjelöltet, 46 kizárt Bipolar PROM-sort és 1 egyeztetés nélkül maradt Guide-bejegyzést. A korábbi kivonatból kimaradt a 830-as PLX/PLX448 és a 832-es Logical Dev./PLD9000 sor; a 831-es PLX464 gyártómezőt PLX-re javítottam.
- A 327 fizikai PLD-cél, az egyetlen JED-példával igazolt `g16v8s` státusza, valamint a JEDPROBE opcionális jellege változatlan.


## 2026-12-15 – A 142 üres típusnévmező szerkezeti bontása

- A 142 üres típusnévmezőből 89 belső azonosító `LCC`, 19 `MLCC`, 1 pedig `PGA` végződésű; 33 azonosítón nincs ilyen csomagváltozat-végződés.
- Mind a 109 LCC/MLCC/PGA végződésű sorhoz megtalálható a végződés eltávolításával kapott alapazonosító a 327 soros CUPL4-eszközlistában.
- A 109 alapazonosító közül 98 típusnévmezője már kitöltött (78 LCC-alap, 19 MLCC-alap, 1 PGA-alap); 11 alapazonosító típusneve is üres.
- A 11 üres alapazonosító: `g16z8ma`, `g16z8ms`, `g16z8s`, `g20v8ma`, `g20v8ms`, `g20v8s`, `g20v8as`, `p20rsp6`, `p20rsp8`, `p20xrp10`, `p20xrp8`.
- A 16 jelölttel rendelkező üres azonosító közül 1 csomagváltozat (`v2500lcc`) és 15 nem csomagvégződésű alapazonosító. A 126 jelölt nélküli üres sorból 108 csomagváltozat és 18 nem csomagvégződésű azonosító.
- **Fontos:** az alapazonosító-kapcsolat a belső azonosító végződéséből származó szerkezeti jelölt, nem bizonyított gyártói alias vagy rendelési kód. A típusneveket nem másoltam át automatikusan a csomagváltozatokra.

### CUPLB.EXE – DOS binárisfejléc

- A CUPLB.EXE MZ formátumú DOS végrehajtható állomány, 86 412 bájt; 1192 relokációs bejegyzés, 320×16 bájtos fejléc, belépési pont CS:IP = 0000:0000.
- A fejléc és a nyomtatható karakterláncok vizsgálata megerősíti a bináris statikus elemzésének kereteit, de nem adja meg a `0015cb` hiba feltételét. Teljes vezérlési útvonalhoz 16 bites DOS disassembly kellene; ez a jelenlegi bizonyítékokból nem készült el.


## 2026-12-15 – További statikus szűkítés: CUPLB hibatábla és 18 név nélküli alapváltozat

### CUPLB.EXE hibaüzenet-táblája

- A fitter hibaüzenetei előtt 27 darab far-pointerből álló üzenetmutató-tábla található; a mutatók a bináris adat-szegmensében lévő szövegekre mutatnak.
- A `device not yet fully supported:` üzenet a tábla 0-alapú 15. indexű, azaz 16. bejegyzése; a mutató `132B:043E`.
- Ez megerősíti, hogy a hiba egy általános fitter-hibaüzenet-táblában szerepel. A `0015cb` jelöléshez nem találtam olyan kódtáblát vagy közvetlen kapcsolatot, amely a kiváltó feltételt vagy az érintett eszközöket azonosítaná.

### A 126 jelölt nélküli üres névmező további bontása

- A 126 jelölt nélküli üres névmezőből 108 LCC/MLCC/PGA csomagváltozat; ezekhez az alapazonosító létezik, de a névátörökítés nem bizonyított.
- A fennmaradó 18 nem csomagvégződésű belső azonosító: `f16v8s`, `f16v8d`, `f18v8zd`, `f18v8zs`, `g16v8ma`, `g16v8ms`, `g16v8as`, `p16p8h`, `p16p8v`, `f20v8s`, `f20v8d`, `g16z8s`, `g16z8ma`, `g16z8ms`, `g20v8ma`, `g20v8ms`, `g20v8s`, `g20v8as`.
- Mind a 18-hoz van olyan alapazonosító a CUPL4 listában, amelynek a típusnévmezője kitöltött: `f16v8s/d`→`f16v8`; `f18v8zd/zs`→`f18v8z`; `g16v8ma/ms`→`g16v8`; `g16v8as`→`g16v8a`; `p16p8h/v`→`p16p8`; `f20v8s/d`→`f20v8`; `g16z8s/ma/ms`→`g16z8`; `g20v8ma/ms/s`→`g20v8`; `g20v8as`→`g20v8a`.
- A GitHub-repón belüli szöveges keresés ezekre a 18 belső azonosítókra nem adott további CUPL4-forrásfájlt. Az alapcsaládnév átvétele ezért csak szerkezeti jelölt marad; a 18 sor típusnévmezője üres.


## 2026-12-15 – A változatkapcsolatok és a PLX464 sor végső CUPL4-belső ellenőrzése

### Változatkapcsolati munkatábla

- A `0DEV.LST` 327 fizikai PLD-azonosítója között 114 olyan belső azonosító van, amelynek vége `LCC`, `MLCC` vagy `PGA`; mindegyikhez létezik a végződés eltávolításával kapott alapazonosító.
- Ebből 109 változatnak üres a típusnévmezője, 5-nek már van. A 109 üres csomagváltozatból 108 a 126 jelölt nélküli sor része; egy (`v2500lcc`) külön típusnév-jelöltet kapott.
- További 18 üres, nem csomagvégződésű azonosító családváltozatként kapcsolható egy névvel rendelkező alapazonosítóhoz (pl. `f16v8s`→`f16v8`, `g16v8ma`→`g16v8`, `p16p8h`→`p16p8`). Ezeknél a kapcsolat csak az azonosító szerkezetén alapul.
- A `valtozat_kapcsolatok.tsv` 132 sort tartalmaz: 114 csomagváltozatot és 18 családváltozatot. A tábla feltünteti az alapazonosító nevét, menü-mnemonicját és az alapazonosítóhoz tartozó gyártói típusnév-jelölteket, de egyiket sem örökíti át a változatra.
- A 126 név nélküli, jelölt nélküli sor így teljesen két csoportba rendezhető: 108 csomagváltozat + 18 családváltozat. A CUPL4 saját szöveges forrásaiban egyik csoporthoz sem találtam további közvetlen gyártói alias-párosítást.

### MCUPL Guide – PLX464

- A `MCUPL.EXE` Device Selection Guide nyers karakterlánc-sorrendjében a `PLX           PLX448` sort közvetlenül követi a gyártómezőt nem ismétlő `PLX464` sor; ez a táblázatos csoportban a PLX gyártó folytatósora.
- A `0DEV.LST` nem tartalmaz `plx464` belső azonosítót, és a 35 saját `.PLD` példában sincs `PLX464` cél.
- Ezzel szemben a `EXAMPLES/VMESLAVE.PLD` közvetlenül `Company PLX Technology`, `Device plx448` és `Allowable Target Device Types: PLX448` mezőket tartalmaz.
- Következtetés: a `PLX448` névkapcsolatot a saját példa megerősíti; a `PLX464` a Guide gyártói listájának PLX-csoportjához tartozik, de a CUPL4 0DEV célkészletéhez nem egyeztethető. Nem került be a 327 fizikai cél közé.

### A CUPL4 szöveges forráskészlet lezáró ellenőrzése

- A `apps_extracted/CUPL4/` gyökér 38 fájljának és az `EXAMPLES/` 68 fájljának listáját újra ellenőriztem; a ZIP 106 fájlútvonala és a kibontott tartalom korábban igazoltan teljes egyezést adott.
- A hat PLD-könyvtár (`PLD20.DL`, `PLD24.DL`, `PLD28.DL`, `PLD40.DL`, `PLD28SMT.DL`, `PLD44SMT.DL`) nyomtatható karakterláncai azonosítókat és belső logikai/architektúra-szövegeket tartalmaznak; további gyártói típusnév-alias táblát nem találtam bennük.
- A CUPL4 saját README, INFO, CQRG, parancssori súgó, build-fájlok, konfiguráció és példafájlok átnézése után a 126 jelölt nélküli típusnévmezőhöz nem maradt további közvetlen szöveges alias-bizonyíték.
- A `CUPLB.EXE` hibaüzenet-táblájában a `device not yet fully supported` üzenet megtalálható; a `0015cb` karakterlánc vagy kódtábla-kapcsolat továbbra sem azonosított. A kiváltó feltétel csak mélyebb 16 bites kód-visszafejtéssel lenne tisztázható; runtime/JEDPROBE nem szükséges.

## 2026-12-15 – Második független CUPL 4.0a JED-példa

- Az Oakland University WinCUPL oktatási anyagának online átirata külön „JEDEC File” részt közöl: CUPL 4.0a, Device g16v8s, Library DLIB-h-26-9, *QP20, *QF2194, tényleges *L fuse-adatblokkok és checksum (*C394C, *DB34).
- Ez független, célazonosító-szintű JED-példa az Elektronika Praktika 2/94 cikkében közölt g16v8s állomány mellett. A forrás egy másodlagos webes átirat, nem az eredeti egyetemi kézirat; ezért kiegészítő megerősítésként, nem elsődleges dokumentumként szerepel.
- Új belső célazonosítót nem igazol: a JED-kimeneti főlista továbbra is egyetlen eszközt tartalmaz (g16v8s), immár két független CUPL 4.0a / DLIB-h-26-9 példával.

## 2026-12-15 – Lattice GAL compiler-mode táblák: hat új családszintű típusnév-jelölt

- A Lattice 1991-es GAL Data Book a GAL16V8A/B compiler-mode táblájában kifejezetten CUPL-eszköznévként sorolja a G16V8MS (Registered), G16V8MA (Complex), G16V8AS (Simple) és G16V8 (Auto) neveket.
- Ugyanez a 1991-es adatkönyv a GAL20V8A/B táblájában G20V8MS, G20V8MA, G20V8AS és G20V8 neveket ad a CUPL-hez. Ez közvetlen gyártói bizonyíték a belső `g16v8ma/ms/as` és `g20v8ma/ms/as` változatok GAL16V8A/B, illetve GAL20V8A/B családhoz kapcsolására.
- A hat kapcsolat bekerült a `gyartoi_tipusnevek_jeloltek.tsv` fájlba, és a `gyartoi_tipusnevek_kulso_bizonyitek.tsv` két új forrássorral bővült. Ezek család-/módmegfeleltetések, nem rendelési kódok, és nem CUPL4 4.0a JED-támogatási bizonyítékok.
- Az üres típusnévmezők száma változatlanul 142; a jelöltet kapott üres sorok száma 16-ról 22-re nőtt, a jelölt nélkül maradt soroké 126-ról 120-ra csökkent. A 120 sor 108 csomagváltozatból és 12 családváltozatból áll.
- A 18 nem csomagvégződésű családváltozat közül 6 kapott külső Lattice családjelöltet; 12 továbbra is feloldatlan. A `valtozat_kapcsolatok.tsv` külön változatsaját aliasjelölt-oszloppal bővült.
- A gyártói típusnév-külső bizonyíték táblában 15 sor van. A JED-főlista változatlanul egyetlen célazonosítót tartalmaz (`g16v8s`), immár két független CUPL 4.0a / DLIB-h-26-9 JED-példával.

## 2026-12-15 – National PAL16P8V: további családváltozat-jelölt

- A National Semiconductor PAL16P8V adatlapja igazolja, hogy a PAL16P8V önálló gyártói típusnév a PAL Series 24 családban. A CUPL4 0DEV.LST tartalmazza a `p16p8v` belső azonosítót, és külön a `p16p8` alapazonosítót, amelynek típusneve PAL16P8.
- A `p16p8v`→National `PAL16P8V` kapcsolat bekerült a jelölttáblába és a változatkapcsolati tábla változatsaját jelölt oszlopába. Ez csak család-/suffix-alapú jelölt: a gyártói adatlap nem nevezi meg a CUPL4 belső mnemonicját, ezért nem került át a végleges típusnév-táblába.
- Az üres típusnévmezők száma továbbra is 142; a jelöltet kapott sorok száma 22-ről 23-ra nőtt, a jelölt nélkül maradtaké 120-ról 119-re csökkent. A 119 sor 108 csomagváltozatból és 11 családváltozatból áll.
- A 18 családváltozatból 7-hez van külső típusnév-jelölt (6 Lattice mód/família, 1 National PAL16P8V), 11 továbbra is jelölt nélkül maradt. A külső gyártói bizonyítéktábla 16-ról 17 sorra bővült.

## 2026-12-15 – g20v8s ↔ GAL20V8 családjelölt

- A Praktyczny Elektronik 6/99 cikk egy PLD-forrás fejlécében `Device g20v8s` azonosítót használ. Ugyanennek a konstrukciónak a kapcsolási rajza és alkatrészlistája a fizikai US13 áramkört `GAL20V8`-ként jelöli.
- A `g20v8s`→`GAL20V8` kapcsolat ezért közvetlen, generic családjelöltként bekerült a `gyartoi_tipusnevek_jeloltek.tsv` fájlba és a külső bizonyítéktáblába. A cikk CUPL-verziót nem nevez meg, és a gyártót sem azonosítja; nem bizonyít CUPL4 4.0a JED-kimenetet.
- Az üres típusnévmezők száma továbbra is 142; a jelöltet kapott sorok száma 23-ról 24-re nőtt, a jelölt nélkül maradtaké 119-ről 118-ra csökkent. A 118 sor 108 csomagváltozatból és 10 családváltozatból áll.
- A 18 családváltozatból 8-hoz van jelölt (6 Lattice mód/família, National PAL16P8V, generic GAL20V8), 10 továbbra is feloldatlan. A jelölttábla 514 soros, a külső típusnév-bizonyítéktábla 17 soros.


## 2026-12-15 – CUPLB.EXE binárisleltár pontosítása és új JED-keresési kör

### CUPLB.EXE – közvetlen bájtszintű ellenőrzés

- A GitHub-repozitóriumból a teljes `apps_extracted/CUPL4/CUPLB.EXE` állomány base64-tartalma lekérhető és dekódolható volt; a tényleges tárolt állományhossz 87 852 bájt.
- Az MZ fejléc által deklarált DOS EXE-hossz 86 412 bájt; a fájl végén további 1 440 bájt található, és mind az 1 440 bájt nulla. Ezt a különbséget külön kell kezelni: a 86 412 bájt az MZ fejléc szerinti kép, a 87 852 bájt a repozitóriumban tárolt teljes fájl.
- Az MZ fejléc 1 192 relokációt és 5 120 bájtos fejlécet jelez; CS:IP = 0000:0000. Ezek a fejlécadatok önmagukban nem adnak választ a fitter hibafeltételére.
- A `device not yet fully supported:` karakterlánc a fájl 0x14AEE offsetjén kezdődik. Közvetlenül egy nullával lezárt hibaüzenet-sorozat része (`invalid input`, `no expression assigned to`, `out of memory` stb.). A szó szerinti `0015cb` továbbra sem található meg a binárisban.
- A korábban azonosított 27 far-pointeres üzenettábla 16. bejegyzése a `132B:043E` mutatót használja; ez az üzenetszöveg helyét azonosítja, nem a kiváltó kódágat. Teljes 16 bites disassembly és vezérlésifolyamat-visszafejtés nem készült, ezért a `0015cb` jelentése és a hiba pontos hatóköre továbbra is nyitott.
- Következtetés változatlan: a hibaüzenet alapján egyetlen PLD-cél sem zárható ki és nem minősíthető támogatottnak.

### Újabb célzott JED-példakeresés – nincs új célazonosító

- A CUPL 4.0a / DLIB-h-26-9 változatra és további belső célokra célzott keresések (`p16r4`, `p20l8`, `g20v8s`, `p16l8`, `p22v10`) nem adtak új, verzióazonos JED-példát.
- A keresés ismét felszínre hozta az Elektronika Praktyczna 2/94 CSIM-cikkét: a közölt JED fejléc CUPL 4.0a / MD-40A-8209, Device `g16v8s`, Library DLIB-h-26-9; a fájl fuse-adatokat és tesztvektorokat is tartalmaz. Ez a már nyilvántartott második, független `g16v8s`-példa, nem új cél.
- Az Oakland University oktatási anyagában szereplő explicit fuse-map JEDEC-fájl szintén `g16v8s`, CUPL 4.0a / DLIB-h-26-9. A két külön forrás továbbra is ugyanazt az egy belső azonosítót igazolja.
- A keresési találatok között megjelent WinCUPL 4.7a / DLIB-h-36-11, 4.9a / DLIB-h-39-8 és CUPL 5.0a / DLIB-h-40-2 példákat kizártam: eltérő verziók és könyvtárrevíziók, ezért nem igazolják a CUPL4 4.0a célkészletét.
- Új támogatott sor nem került a főlistába. A `tamogatott_eszközök.tsv` továbbra is 1 eszközazonosítót (`g16v8s`) tartalmaz; 326 további fizikai PLD-cél marad jelölt.

Források:
- Oakland University WinCUPL-anyag, JEDEC File rész: https://slideum.com/doc/3372762/wincupl---computer-science-and-engineering-at-oakland
- Elektronika Praktyczna 2/94, „Układy PLD, część 4 – Symulator CSIM”: https://ep.com.pl/files/7251.pdf
- Eltérő verzióként kizárt kontrollpéldák: Atmel WinCUPL 4.7a kézikönyv (DLIB-h-36-11), valamint CUPL 4.9a / 5.0a minták.

## 2026-12-15 – SGS 1992 CUPL 4.0a adatkönyvi példák ellenőrzése

- A SGS-Thomson 1992 GAL adatkönyvében további CUPL 4.0a / ST-CUPL példák találhatók: `g16v8s`, Library `DLIB-h-200-9`, többek között a „Gates” és „Hexdisp” dokumentációs kimenetek.
- A megnyitott példák „Documentation File” / „Expanded Product Terms” jellegű fordítói dokumentációk, nem JEDEC-fájlok: nem tartalmaznak teljes fuse-adatblokkokat és JEDEC checksumot. Ezért nem adnak új, JED-kimenetre alkalmas célazonosítót.
- A DLIB-h-200-9 eltér a CUPL4 csomag saját DLIB-h revíziójától, a konkrét példák pedig továbbra is csak `g16v8s`-t neveznek meg. A főlista ezért nem változik.
- A SGS adatkönyv 1988-as GAL programozási példájában CUPL 2.11b szerepel; ezt verzióeltérés miatt kizártam.

Források:
- SGS-Thomson, 1992 GAL Programmable Logic Devices Databook, „Gates” documentation file: https://bitsavers.trailing-edge.com/components/sgs/_dataBooks/1992_SGS-THOMSON_GAL_Programmable_Logic_Devices_Databook_1st_Ed.pdf#page=151
- SGS-Thomson, 1992 GAL Programmable Logic Devices Databook, „Hexdisp” documentation file: https://bitsavers.trailing-edge.com/components/sgs/_dataBooks/1992_SGS-THOMSON_GAL_Programmable_Logic_Devices_Databook_1st_Ed.pdf#page=178
- SGS-Thomson, 1988 Programmable Logic Manual, GAL Products: CUPL 2.11b példa, nem CUPL4.0a.

### Kiegészítő exact-device keresés

- További, CUPL 4.0a verzióra szűkített keresések a `p16p8`, `p20x8`, `g20v8` és `p22v10` belső célnevekkel nem adtak találatot JED/JEDEC fájlra.
- Ezek a negatív találatok nem bizonyítják a célok támogatásának hiányát; csak azt, hogy ebben a keresési körben nem került elő hozzájuk verzióazonos, nyilvánosan indexelt JED-példa.
- A státusz ezért változatlan: 1 igazolt cél (`g16v8s`), 326 nyitott PLD-jelölt.

## 2026-12-15 – a CUPLB 0015cb hibakód dokumentációs jelentése azonosítva

- Megtaláltam a Logical Devices, Inc. CUPL Users Guide (Copyright 1983–1998) teljes, 252 oldalas kézikönyvének nyilvánosan olvasható példányát. A 221–222. nyomtatott oldalon (PDF 222. oldal) a CUPLB Module Error Messages rész szó szerint felsorolja: `0015cb device not yet fully supported: “device”`; a magyarázat: a device library-ben van bejegyzés az eszközhöz, de a CUPL aktuális verziója nem támogatja teljesen.
- Ez a jelentés megegyezik a CUPLB.EXE-ben megtalált `device not yet fully supported:` szöveggel, ezért a hibaüzenet jelentése most már dokumentációval alátámasztott. A `0015cb` számjegyes azonosító továbbra sem szerepel a bináris nyomtatható karakterláncai között; a hibaüzenet szövege és a kézikönyv alapján kapcsolható hozzá.
- A kézikönyv későbbi, 1998-as kiadás; nem a CUPL 4.0a csomaghoz mellékelt 1990-es kézikönyv. Ezért a szemantikai egyezés erős, de a 4.0a konkrét célonkénti korlátozásait nem lehet belőle visszakövetkeztetni.
- A kézikönyv a CUPLB-t a cél-eszköz modellhez kapcsoló / egyenletleképező szakaszként írja le (a fejezetben „Design to Target Device Linker”, az error appendix moduljegyzékében „equation fitter”); a CUPLC a végső Design Fitter / fusemap-generáló szakasz. Ez pontosítja a korábbi rövid megfogalmazást: a 0015cb nem a JEDEC-fájl végső generálásának hibája, hanem korábbi eszközmodell-leképezési támogatási korlát.
- A hiba alapján a könyvtári tagság önmagában még kevésbé használható a JED-kimenet igazolására. Ugyanakkor a hiba nem jelenti automatikusan, hogy az adott cél egyáltalán nem használható: csak a teljes támogatás hiányát mondja ki, a részleges képesség és a konkrét korlátozás nincs megadva.
- A CUPL4 1990.10.19-i README külön említi a verzióban újonnan hozzáadott architektúrákat/eszközöket és néhány architektúra-korlátozást, de nem kapcsolja ezeket a 0015cb hibához; ezért nem rendeltem hozzá célazonosítókat.

Források:
- LDI, CUPL Users Guide (©1983, 1998), CUPLB Module Error Messages, nyomtatott 221–222. oldal: https://www.qsl.net/bh1phl/a/cupl_for_gal16v8/CUPL_USERS_GUIDE.pdf
- Ugyanott, System Overview, CUPL modulfolyamat és CUPLB/CUPLC leírás, nyomtatott 13–14. oldal.
- A pontosan vizsgált CUPL 4.0a forrás saját README-je: `apps_extracted/CUPL4/README` (1990.10.19.).


## 2026-12-15 – Kiegészítő keresés: eltérő CUPL-könyvtárrevíziók és verziókontrollok

- A SGS-Thomson 1992 GAL adatkönyv további CUPL 4.0a / ST-CUPL példáit is ellenőriztem. A példák g16v8s, DLIB-h-200-9 kombinációt használnak; ez nem azonos a repo CUPL4 csomagjának DLIB-h könyvtárával, és a közölt kimenet dokumentációs/expanded-product-terms lista, nem JEDEC fusemap.
- Ugyanebben az adatkönyvben megjelenik g20v8bas és g6001 cél is, de a talált oldalak nem közölnek ezekhez JED-fusemapet. A puszta CUPL 4.0a fejléc vagy dokumentációs listing nem elég a JED-támogatás bizonyításához.
- Egy másik keresési találat CUPL 2.15b / DLIB-h-24-9 verziójú g16v8s JED-fusemapet tartalmazott; verzióeltérés miatt nem használható a CUPL4 4.0a célkészletének bizonyítékaként.
- A keresési körben nem került elő új, a repo 4.0a / DLIB-h könyvtárához köthető, más belső célazonosítót igazoló JED-példa. A támogatott eszközök főlistája változatlan: 1 igazolt cél (g16v8s), 326 nyitott PLD-jelölt.

Források:
- SGS-Thomson 1992 GAL Databook, g16v8s / DLIB-h-200-9 dokumentációs példa: https://bitsavers.org/components/sgs/_dataBooks/1992_SGS-THOMSON_GAL_Programmable_Logic_Devices_Databook_1st_Ed.pdf#page=151
- SGS-Thomson 1992 GAL Databook, g20v8bas dokumentációs példa: https://bitsavers.org/components/sgs/_dataBooks/1992_SGS-THOMSON_GAL_Programmable_Logic_Devices_Databook_1st_Ed.pdf#page=187
- SGS-Thomson 1992 GAL Databook, g6001 dokumentációs példa: https://bitsavers.org/components/sgs/_dataBooks/1992_SGS-THOMSON_GAL_Programmable_Logic_Devices_Databook_1st_Ed.pdf#page=127


## 2026-12-15 – CSIM/JED adatfolyam pontosítása

- Az Elektronika Praktyczna 2/94 cikkének JED-példája továbbra is ugyanazt a `g16v8s` célt igazolja, tehát új belső célazonosító nem került elő.
- A CUPL Users Guide adatfolyam-leírása alapján pontosítani kell a korábbi rövid megfogalmazást: a CUPL fordító hozza létre a letölthető JED/fusemap fájlt; a CSIM a szimuláció után a sikeresen ellenőrzött tesztvektorokat ehhez a már létező letöltési fájlhoz fűzheti hozzá. Az EP 2/94 cikkben bemutatott JED tehát nem pusztán a CSIM által a semmiből előállított fájl: a fuse-adatok a CUPL fordítási kimenetéhez tartoznak, a tesztvektoros kiegészítés a CSIM művelete.
- A kézikönyv 1998-as, ezért az adatfolyam-értelmezés a CUPL rendszer dokumentált működését támasztja alá, nem önmagában a konkrét 1990-es 4.0a build egyedi viselkedését. Az EP cikk fejlécében CUPL 4.0a / DLIB-h-26-9 / `g16v8s` szerepel. Ez a második, független külső forrás továbbra is ugyanazt az egy célt erősíti meg.
- A JED főlista változatlan: 1 igazolt belső cél (`g16v8s`), 326 nyitott PLD-jelölt.

Forrás: LDI CUPL Users Guide (©1983, 1998), CUPL Data Flow, 5. oldal (a CUPL által létrehozott letöltési fájlhoz a CSIM hozzáfűzheti a tesztvektorokat), valamint Output Files, 156. oldal: https://www.qsl.net/bh1phl/a/cupl_for_gal16v8/CUPL_USERS_GUIDE.pdf

## 2026-12-15 – A 33 hiányzó névmező célzott áttekintése és PLX448 feloldása

- A főlista 213 soros, explicit tokozásjelölés nélküli alcsoportjában eredetileg 33 üres cupl4_mnemonic_vagy_tipusnev mezőt azonosítottam. A 33 belső azonosító: ep300, f16v8s, f16v8d, f9800, f18v8zd, f18v8zs, g16v8ma, g16v8ms, g16v8s, g16v8as, p16p8h, p16p8v, p16sp8, f839, f20v8s, f20v8d, g16z8s, g16z8ma, g16z8ms, g20v8ma, g20v8ms, g20v8s, g20v8as, p20rsp6, p20rsp8, p20xrp8, p20xrp10, plx448, f100, pc508, ep1200, ep1800, pld9000.
- A gyartoi_tipusnevek_jeloltek.tsv és valtozat_kapcsolatok.tsv egyeztetése azt mutatta, hogy mind a 33-hoz van legalább valamilyen jelölt vagy szerkezeti változatkapcsolat. Ez nem jelenti azt, hogy minden névjelölt igazolt gyártói alias: a családszintű és külső megfeleltetések jelöltként maradnak.
- A CUPL4 saját EXAMPLES/VMESLAVE.PLD példája közvetlenül összekapcsolja a plx448 belső azonosítót a PLX448 névvel: Device plx448, Company PLX Technology, Allowable Target Device Types: PLX448. A főlista és az eszközjelöltek.tsv sorát ennek megfelelően frissítettem; a plx448 kikerült a nyitott névjelöltek táblájából.
- Az eredmény: a 213-as alcsoportban 181 kitöltött és 32 üres megnevezés maradt. A teljes 327-es főlistában 186 kitöltött és 141 üres megnevezés van.
- A fennmaradó 32 üres sor közül 22-nek van gyártói/típusnév-jelöltje, 18-nak családváltozat-kapcsolata; a két halmaz uniója 32. Tíz sor kizárólag családváltozat-kapcsolattal rendelkezik: f16v8d, f16v8s, f18v8zd, f18v8zs, f20v8d, f20v8s, g16z8ma, g16z8ms, g16z8s, p16p8h.
- A PLX448 névazonosítás nem bizonyít eszközönkénti JEDEC-kimenetet; JEDPROBE és DOS-futtatás nem történt.


## Aktuális döntés – a korábbi 1+326 JED-státusz felosztás felülírása

A napló korábbi, időrendben megőrzött bejegyzéseiben szereplő „1 igazolt + 326 nyitott JED-jelölt” felosztás már nem érvényes katalógusszabály. A végleges CUPL4-eszközlista egyetlen listában tartalmazza mind a 327 fizikai PLD-célazonosítót a saját device-library tagság alapján. A külső JED-példák (jelenleg a g16v8s-hez) kiegészítő bizonyítékok; nem feltételei a listába kerülésnek, és nem hoznak létre külön „nyitott jelölt” csoportot. A CUPLB „device not yet fully supported” figyelmeztetés általános, az érintett konkrét célazonosítók nem ismertek; ezért nem alkalmazható a 327-es lista célonkénti kizárására. A JEDPROBE nem kötelező munkalépés, és nem futott le.


## 2026-12-15 – Nyolc CUPL mnemonic feloldása külső dokumentált compiler-nevekből

- A Lattice 1991 GAL Data Book GAL16V8A/B fejezetének „Compiler Support for OLMC” táblázata (2-3. oldal) kifejezetten megadja a CUPL módneveket: Registered = G16V8MS, Complex = G16V8MA, Simple = G16V8AS, Auto = G16V8. A GAL20V8A/B fejezet (2-27. oldal) ugyanezt a mintát adja: G20V8MS, G20V8MA, G20V8AS, G20V8. A CUPL4 0DEV.LST-ben szereplő hat belső ID pontosan megfelel a hat módnévnek, ezért ezek mnemonic mezőjét kitöltöttem.
- A SGS-Thomson 1988 GAL Products Manual CUPL 2.11b JEDEC-példájának fejlécében Device=g16v8s szerepel; ez a CUPL4 0DEV.LST azonos belső céljával egyezik. A főlista mnemonic mezőjébe G16V8S került, a megjegyzés jelzi, hogy ez korábbi CUPL-verzióból származó külső bizonyíték.
- A Praktyczny Elektronik 6/99 példaprogramjának fejlécében Device=g20v8s szerepel, a cikk kapcsolási rajza és alkatrészlistája pedig GAL20V8 fizikai IC-t nevez meg. A főlista mnemonic mezőjébe G20V8S került; a forrás nem nevezi meg a CUPL-verziót és a gyártót.
- E nyolc kitöltés compiler-mnemonic vagy eszköznév azonosítás, nem CUPL4 4.0a eszközönkénti JED-futtatási bizonyíték. A hat Lattice módnév továbbra sem külön gyártói rendelési kód; a gyártói típusnév-jelöltek külön táblában maradnak.
- Új főlista-állapot: 327 célból 194 megnevezett, 133 megnevezés nélküli. A 213 tokozásjelölés nélküli célból 189 megnevezett, 24 megnevezés nélküli maradt. A 24 üres sor közül 14-hez van külön névjelölt, 18-hoz szerkezeti családváltozat-kapcsolat; a két halmaz uniója 24. A 10 kizárólag változatkapcsolattal rendelkező azonosító változatlanul: f16v8d, f16v8s, f18v8zd, f18v8zs, f20v8d, f20v8s, g16z8ma, g16z8ms, g16z8s, p16p8h.

## 2026-12-15 – PLD9000 virtuális célként való kizárása

- A MCUPL Guide 832-es string-indexű sora Logical Dev. / PLD9000 névvel szerepel, és korábban a pld9000 belső azonosítóhoz rendeltük jelöltként.
- Az Advanced PLD3 User Guide eszköz-mnemonic fejezete (28. oldal) a PLD előtag jelentését Pseudo Logical Device-ként adja meg; a virtuális eszköz fejezet (29. oldal) kimondja, hogy a virtual device nem eszköz, hanem korlátlan logikai erőforrású tervezési cél. A 1997. március 27-i CUPL-felhasználói beszélgetésben egy korai felhasználó a PLD9000-et a későbbi VIRTUAL cél korábbi neveként azonosítja.
- Ez későbbi kézikönyv és felhasználói beszámoló, nem a CUPL4 4.0a saját dokumentációja. A két forrás együtt erős bizonyíték arra, hogy a PLD9000 nem fizikai PLD-IC, hanem virtuális/pseudo target. A fizikai katalógusból ezért kizártam.
- A pld9000 sor a tamogatott_eszközök.tsv, eszközjelöltek.tsv és gyartoi_tipusnevek_jeloltek.tsv állományból törölve; a nyers MCUPL Guide kivonatban megmaradt VIRTUAL_CEL_KIZARVA státusszal.
- A fizikai lista 327-ről 326-ra változott. A főlista 194 megnevezett és 132 üres mezőt tartalmaz; a tokozásjelölés nélküli csoport 212 soros, ebből 23 név nélküli.
- A nyers 0DEV.LST továbbra is 342 bejegyzést tartalmaz: 14 PROM/memória + 2 nem fizikai cél (virtual, pld9000) kizárása után 326 fizikai PLD marad.

## 2026-12-15 – Négy típusnév/mnemonic közvetlenebb feloldása

- ep300 → EP300: a CUPL4 MCUPL Device Selection Guide Altera EP300 bejegyzése karakterre egyezik a 0DEV.LST belső ep300 célazonosítójával. Az Altera adatkönyv és korabeli termékprofil megerősíti, hogy az EP300 fizikai EPLD.
- ep1200 → EP1200: a CUPL4 MCUPL Guide Altera EP1200 bejegyzése karakterre egyezik a 0DEV.LST ep1200 azonosítójával; Altera külső adatkönyv megerősíti az EPLD terméket.
- ep1800 → EP1800: a CUPL4 MCUPL Guide Altera EP1800 bejegyzése karakterre egyezik a 0DEV.LST ep1800 azonosítójával; az Altera adatkönyv a fizikai 48-macrocellás EPLD-t igazolja.
- f100 → F100: az Advanced PLD3 kézikönyv explicit módon azt írja, hogy a 82S100 device mnemonicja F100. A Signetics adatlap a 82S100/82S101 fizikai, bipoláris PLA-kat igazolja; a CUPL4 MCUPL Guide a Signetics 82S100-at az F100/101 családkörnyezetben sorolja. Ez erős, de későbbi verzióból származó mnemonic-megerősítés, nem CUPL4 4.0a JED-bizonyíték.
- A négy feloldás bekerült a főlistába és a részletes munkatáblába; a megfelelő négy jelöltsor kikerült a nyitott jelöltállományból. Az alternatív család-/gyártói változatok jelöltként megmaradtak.
- Új állapot: 326 fizikai célból 198 megnevezett és 128 üres. A tokozásjelölés nélküli 212 célból 193 megnevezett és 19 üres. A fennmaradó üres mezők közül 10-hez van külön típusnév-jelölt: 9 a tokozásjelölés nélküli csoportban, egy pedig a v2500lcc csomagváltozat.
- A PLD9000 korábbi virtuális célként való kizárása változatlanul érvényes; a 326-os főlista csak fizikai PLD-célokat tartalmaz.

## 2026-12-15 – Atmel ATV2500 PLCC / V2500LCC közvetlen megfeleltetés

- Az Atmel alkalmazási jegyzet „Using the ATV2500 and ATV2500B” dokumentumának 1. táblázata közvetlenül megadja a CUPL-eszközneveket: ATV2500 DIP → V2500; ATV2500 PLCC → V2500LCC; ATV2500B DIP → V2500B; ATV2500B PLCC → V2500BLCC.
- Az Atmel 1990/91 adatkönyv a fizikai ATV2500 EPLD DIP és LCC tokozásváltozatait is felsorolja. A CUPL4 0DEV.LST belső v2500lcc azonosítója pontosan egyezik az alkalmazási jegyzet V2500LCC nevével.
- A v2500lcc főlista- és munkatáblamezője V2500LCC értéket kapott; a korábbi jelöltsor kikerült. A MCUPL Guide Atmel ATV2500 sora közvetlen névkapcsolatként lett besorolva.
- Új főlista-állapot: 326 fizikai cél, 199 megnevezett és 127 üres. A fennmaradó 9 névjelöltes belső azonosító mind a tokozásjelölés nélküli csoportban van.
- Ez közvetlen típusnév-megfeleltetés, nem CUPL4 4.0a eszközönkénti JED-futtatási bizonyíték.

## 2026-12-15 – Kilenc további architektúra-mnemonic / típusnév feloldása

- f839 → F839: a CUPL4 MCUPL Guide a TI TIFPLA839 és National 87X839 eszközöket az F839/840 családkörnyezetben sorolja; a TI adatlap igazolja a fizikai TIFPLA839 FPLA-t. Az F előtag és a 839 típusszám a későbbi CUPL-mnemonic leírás szerint F839 architektúra-mnemonicot ad.
- f9800 → F9800: a CUPL4 MCUPL Guide a Toshiba TC9800P/TC9801P eszközöket az F9800/9801 családkörnyezetben sorolja; a Toshiba adatlap a TC9800P-t fizikai EEPROM-alapú PLD-ként azonosítja. F9800 architektúra-mnemonicként szerepel, a gyártói típusnév TC9800P külön aliasjelölt.
- p16p8v → P16P8V: a National adatlap pontos PAL16P8V eszközt azonosít, és a belső p16p8v azonosító suffixe megegyezik. A CUPL PAL mnemonic P előtag + standard típusszám szabálya alapján P16P8V architektúra-mnemonic.
- p16sp8 → P16SP8; p20rsp6 → P20RSP6; p20rsp8 → P20RSP8: a CUPL4 MCUPL Guide pontos TI TICPAL16SP8, TIBPAL20RSP6 és TIBPAL20RSP8 bejegyzéseket tartalmaz. A P előtag + standard típusszám szabálya adja a mnemonicokat; független gyártói adatlapot ezekhez a konkrét típusokhoz ebben a körben nem találtam.
- p20xrp8 → P20XRP8; p20xrp10 → P20XRP10: a CUPL4 MCUPL Guide AMD/MMI AMPAL20XRP8 és AMPAL20XRP10 bejegyzéseit az AMD PAL Device Handbook is megerősíti fizikai PAL-eszközként; a CUPL mnemonic P előtag + standard típusszám.
- pc508 → 85C508: a CUPL4 MCUPL Guide Intel 85C508 bejegyzése a pc508 belső célhoz tartozik; az Intel 1989 Microcomputer Programmable Logic Handbook a 85C508-at fizikai CHMOS EPLD-ként azonosítja.
- A kilenc érték bekerült a főlistába és a részletes munkatáblába. A főlista aktuális állapota 326 fizikai célból 208 megnevezett és 118 üres. A fennmaradó 118 üres sor 108 csomagváltozatból és 10 belső családváltozatból áll; ezeknél a base név automatikus örökítése továbbra sem történt meg.
- Ezek az adatok architektúra-mnemonic vagy gyártói típusnév-azonosítások; nem CUPL4 4.0a eszközönkénti JED-futtatási bizonyítékok.

## 2026-12-15 – Családváltozatok külső bizonyítékai, aliasátvitel nélkül

- A Signetics 1989 PLD Data Manual igazolja a PLC16V8 és PLC20V8 fizikai PAL-típusokat; a CUPL4 MCUPL Guide ezeket a base f16v8 és f20v8 belső családokhoz rendeli. A f16v8d/s és f20v8d/s változatok pontos aliasa/módja nem tisztázott.
- Az SGS-Thomson 1988 GAL Products Manual igazolja a fizikai 24-pin GAL16Z8-at; a CUPL4 MCUPL Guide a GAL16Z8-at a base g16z8 célhoz kapcsolja. A g16z8s/ma/ms variánsok pontos leképezése nem ismert.
- A Protel PLD katalógus és a CUPL4 MCUPL Guide igazolja a Harris HPL16P8 létezését és a p16p8 alapcsalád-környezetet; a p16p8h belső variánshoz való pontos hozzárendelés nem bizonyított.
- Az f18v8zd/f18v8zs célokhoz nem került elő közvetlen gyártói névforrás. A tíz családváltozat közül egyik sem kapott automatikusan örökölt típusnevet.


## 2026-12-15 – Csomagváltozatok első külső PLCC/LCC ellenőrzése

A 118 név nélküli főlista-sor bontásánál 108 csomagváltozatot különítettünk el. A változatkapcsolati tábla összesen 114 csomagváltozatot tartalmaz; ebből 6 már rendelkezik kitöltött mnemonic/típusnév-mezővel, ezért nem része a 108-as üres alcsoportnak.

Az első gyártói adatkönyvi ellenőrzés konkrét csomagopciót talált az alábbi CUPL4 belső változatokhoz:

- Altera: `ep600lcc` → EP600 PLCC; `ep900lcc` → EP900 PLCC.
- Lattice: `g20v8lcc` → GAL20V8A/B; `g22v10lcc` → GAL22V10; `g6001lcc` → GAL6001.
- National: `p12l10lcc`, `p14l8lcc`, `p16l6lcc`, `p18l4lcc`, `p20l2lcc`, `p20c1lcc`, `p20l8lcc`, `p20r4lcc`, `p20r6lcc`, `p20r8lcc`, `p20ra10lcc`.
- AMD: `p20l8lcc`, `p20r4lcc`, `p20r6lcc`, `p20r8lcc`.
- Texas Instruments: ugyanezekhez a négy PAL20 belső változathoz a TIBPAL20L8/R4/R6/R8 chip-carrier csomagolása dokumentált.

**Értelmezési korlát:** ezek külső gyártói adatkönyvi csomagolási bizonyítékok. Nem bizonyítják önmagukban, hogy a CUPL4 adott belső LCC-változata minden felsorolt gyártói alkatrészváltozattal egyenértékű, és nem bizonyítanak JEDEC-kimenetet. A gyártói típusneveket ezért a `valtozat_kapcsolatok.tsv` utolsó oszlopában külön, csomagváltozat-specifikus jelöltként rögzítettem; a főlista 118 üres mezőjét nem töltöttem ki automatikusan. Rendelési kódokat, sebesség- és hőmérséklet-suffixeket nem dolgoztam fel.

Források:
- Altera 1988 Data Book: https://bitsavers.org/components/altera/_dataBooks/1988_Altera_Data_Book.pdf#page=14
- Lattice 1990 GAL Data Book: https://bitsavers.trailing-edge.com/components/latticeSemiconductor/_dataBooks/1990_Lattice_GAL_Data_Book.pdf#page=164
- Lattice 1991 GAL Data Book: https://bitsavers.trailing-edge.com/components/latticeSemiconductor/_dataBooks/1991_Lattice_GAL_Data_Book.pdf#page=2
- National 1990 PLD Data Book: https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf
- AMD 1990 PAL Device Data Book: https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf#page=147
- TI TIBPAL20L8/R4 product pages: https://www.ti.com/product/TIBPAL20L8-20M ; https://www.ti.com/product/TIBPAL20R4-20M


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


## 2026-12-15 – A 118 üres főlista-mező értelmezésének korrekciója

- A 118-as számláló a `tamogatott_eszközök.tsv` `cupl4_mnemonic_vagy_tipusnev` oszlopának üres celláit számolja; nem a gyártói típusnév nélkül maradt fizikai alkatrészek számát.
- A 118 üres cella bontása: 108 csomagváltozat és 10 belső családváltozat.
- A 108 csomagváltozat közül 97-nek a `valtozat_kapcsolatok.tsv` táblában kitöltött alap-mnemonicja/típusneve van; 11-nél az alapnévmező is üres. A korábbi csomagkutatás eredménye változatlan: 101 konkrét típus-/csomagjelölt, 4 családszintű csomagbizonyíték, 3 bizonyíték nélküli.
- A 10 családváltozat közül 8 alapcsaládhoz van külső gyártói típusjelölt, de a változatsaját alias nem bizonyított; 2 (`f18v8zd`, `f18v8zs`) alapcsaládjához sincs közvetlen gyártói típusforrás.
- Következésképpen a „118 üres típusmező” megfogalmazás félrevezető. Pontos megnevezés: „118 üres CUPL4 mnemonic/típusnév mező”. Ez nem jelenti 118 ismeretlen gyártói típusszám meglétét.
- A `g22v10lcc` példa jól mutatja a három külön szintet: CUPL4 belső azonosító/csomagváltozat (`g22v10lcc`), gyártói típus (`GAL22V10`), fizikai tokozás (PLCC). A felhasználó saját, feliratozott alkatrészzacskója ezt a GAL22V10 PLCC-változatot közvetlenül alátámasztja; ez felhasználói tárgyi bizonyíték, nem a CUPL4 csomag saját dokumentációja.
- A TSV-k automatikus átírását nem végeztük el: az alapnév vagy gyártói alias nem öröklődik át pusztán névhasonlóság alapján. A következő adatjavításnál a CUPL4 mnemonic, gyártói típus és tokozás külön mezőben kezelendő.



## 2026-12-15 – A változatkapcsolatok megjelenítése a főlistában

- A `tamogatott_eszközök.tsv` 326 sora változatlanul egyetlen fizikai célkészletet alkot; három új oszloppal bővült: alap belső azonosító, külső változat-típusnévjelölt és bizonyítéki/bizonyossági megjegyzés.
- A 118 üres CUPL4 mnemonic/típusnév mező ettől nem változott, mert ezek a cellák a CUPL4 belső mnemonic/típusnév mezői, nem a gyártói aliasok. A külső típusnév-jelöltek most külön oszlopban láthatók.
- `g22v10lcc`: alap `g22v10`; külső típusjelölt `Lattice:GAL22V10`; a PLCC csomagkapcsolat külső adatkönyvi forrásokkal és a felhasználó saját feliratozott GAL22V10 PLCC alkatrészeivel is összhangban van.
- A felhasználó TIBPAL22V10-es korábbi tesztje `g22v10` célként sikeres volt. Ez gyakorlati kompatibilitási tapasztalat, nem bizonyíték arra, hogy a `p22v10` kizárólag TI-típus lenne.
- A `p22v10` többgyártós jelöltkapcsolatait nem szűkítettük le: a TI TIBPAL22V10 mellett AMD/Atmel/Cypress és más PAL22V10-változatok is külön forrásadatok.



## 2026-12-15 – A 506 gyártói típusnév-jelölt összerendelése a főlistával

A `gyartoi_tipusnevek_jeloltek.tsv` és a `tamogatott_eszközök.tsv` teljes, belső azonosító szerinti összekapcsolását elvégeztem.

- Jelöltrekordok: 506.
- Külön érintett CUPL4 belső azonosítók: 185.
- A 185 azonosító mindegyike szerepel a 326 soros főlistában; nem keletkezett új célazonosító és nem veszett el jelölt.
- A főlista 14 oszlopra bővült. Az új oszlopok: `kulso_gyartoi_tipusnev_jeloltek_osszesitve` és `jeloltek_forras_es_korlatozas`.
- 185 főlistasorban összesített jelöltnevek és jelöltenkénti forrás-/bizonytalansági adatok szerepelnek; 141 sorban üresen maradtak az új mezők.
- Forrásmegoszlás: 448 MCUPL családcsoport-/prefix-illesztésen alapuló rekord; 15 PTOC 3.2a PALASM→CUPL listaelem; 43 egyéb CUPL4 README-, példafájl-, kézikönyv- vagy külső adatkönyvi kapcsolat.

**Fontos korlátozás:** az összerendelés adatmegjelenítési és nyomkövetési művelet. Nem teszi a jelölteket megerősített gyártói aliasokká. A 448 MCUPL-jelölt között a gyártói név és a belső mnemonic gyakran csak családcsoportból/prefixből következtethető; a PTOC 15 sora pedig nem CUPL4 fitter-támogatási bizonyíték. Minden rekord eredeti `kapcsolat_alapja` és `megoldatlan_kerdes` mezője változatlanul bekerült a főlista összesített bizonyítéki mezőjébe. A közvetlen README-megfeleltetések, a CUPL4 belső mnemonicok és a 326 fizikai célazonosító változatlanok maradtak.

Nem történt DOS-os próbafordítás, JEDPROBE-futtatás, rendelési kód-kutatás vagy pterm/fusemap/OLMC-feldolgozás.


## 2026-12-15 – Jelöltkapcsolatok bizonyossági szintjének pontosítása

A korábbi `cupl4_belso_azonosito` mezőnév a `gyartoi_tipusnevek_jeloltek.tsv` táblában túl könnyen úgy volt olvasható, mintha a gyártói típusnév és a CUPL4 belső azonosító kapcsolata igazolt lenne. A mezőt `cupl4_belso_azonosito_jelolt` névre változtattam, és külön `kapcsolat_szintje` oszlopot adtam hozzá. A főlista összesített bizonyítéki mezője is átveszi a besorolást.

| Besorolás | Rekord |
|---|---:|
| `CSALADCSOPORT_PREFIX_ALAPU_JELOT` | 448 |
| `PTOC_KULSO_SEGEDPROGRAM_LISTA` | 15 |
| `README_TOBBES_NEV_NEM_EGYERTELMU` | 12 |
| `MCUPL_CELCSOPORT_VAGY_MENU_KONTEXTUS` | 11 |
| `CUPL_PELDA_VAGY_KEZIKONYV_KAPCSOLAT` | 9 |
| `KULSO_FORRAS_ALAPU_JELOT` | 11 |
| **Összesen** | **506** |

A legfontosabb korrekció: a 448 MCUPL-bejegyzés családcsoport/prefix alapján társított jelölt. A Device Selection Guide menü- és családkörnyezete önmagában nem bizonyít egyedi gyártói alias-kulcsot. Például az `ep600` környezetében felsorolt EP600, EP610, EP630, PALCE630 és más gyártói megnevezések nem kezelhetők automatikusan az `ep600` belső célazonosító pontos aliasaként. Ezért a főlista jelöltként mutatja őket, nem igazolt névkapcsolatként.

A főlista 326 sora, a 185 érintett belső azonosító, a 141 jelölt nélküli sor és a közvetlen CUPL4 README-megfeleltetések változatlanok. Nem történt JED-futtatás vagy új eszköztámogatási állítás.


A 448 családcsoport/prefix-alapú rekord 171 külön belső azonosító-jelöltet érint. Ezért a 448-as szám rekordokat, a 171-es szám érintett célazonosító-csoportokat jelent; egyik szám sem bizonyított alias-kapcsolatok száma. A fennmaradó 58 rekord 44 további belső azonosítóhoz kapcsolódik, más típusú bizonyítéki alapokon (15 PTOC-listaelem és 43 README-, MCUPL-célcsoport/menükörnyezet-, példa-/kézikönyv- vagy külső forrású jelölt).


## 2026-12-15 – GAL16V8/GAL20V8 külső CUPL-módmegfeleltetés pontosítása

- A 1991-es Lattice GAL Data Book 16V8 és 20V8 fejezete a gyártói GAL16V8A/B és GAL20V8A/B családhoz explicit CUPL mód-mnemonicokat rendel: G16V8MS/G20V8MS (Registered), G16V8MA/G20V8MA (Complex), G16V8AS/G20V8AS (Simple), továbbá az alap G16V8/G20V8 mnemonicot Auto Mode Select módként sorolja fel.
- A `gyartoi_tipusnevek_kulso_bizonyitek.tsv` két Lattice-sorának belsőazonosító-mezője korábban csak a három módváltozatot tartalmazta, noha a leírás az alap mnemonicot is említette. A mezőket kiegészítettem `g16v8`, illetve `g20v8` azonosítóval.
- Ez külső gyártói család-/módmegfeleltetés. Nem bizonyítja, hogy a CUPL4 4.0a valamennyi ilyen változathoz JEDEC-kimenetet ad, és nem azonos a CUPL4 README közvetlen gyártói aliaslistájával.
- A jelölttábla 506 rekordja, 448 családcsoport/prefix rekordja és 171 érintett belső azonosítója változatlan. Nem történt státuszemelés, új alias felvétele vagy célkészlet-módosítás.


## 2026-12-15 – Intel 5AC312 / Altera EP512 családszintű keresztellenőrzés

- A CUPL4 README az Intel 5AC312 és az Altera EP512 eszközöket egyaránt az automatikus product-term allokációt támogató eszközök között nevezi meg.
- A MCUPL Device Selection Guide az `ep312` célcsoport környezetében sorolja fel a 5AC312 és EP512 típusokat; a jelölttábla mindkét nevet az `ep312` célhoz kapcsolja, de eltérő bizonyítéki alapokon.
- Az Intel 1988-as adatlapja 12-makrocellás, programozható product-term allokációt használó EPLD-ként írja le az 5AC312-t. Az Altera 1988-as adatkönyve ugyanezeket a lényegi architekturális jellemzőket adja meg az EP512-re.
- A két adatlap megerősíti, hogy a két gyártói eszköz azonos makrocellaszámú, product-term-allokációs architekturális környezetbe tartozik. Ez családszintű korroboráció, nem egyedi CUPL4 alias-bizonyíték; a `5AC312` és `EP512` nevek jelöltek maradnak.
- Az 1995-ös Altera EP312/EP324 adatlap későbbi CUPL-támogatást említ, és 12/24 makrocellás változatként azonosítja őket. A későbbi verziójú forrás nem igazolja önmagában a CUPL4 4.0a támogatást.
- A külső bizonyítéktáblába új `EXT-INTEL-5AC312-ALTERA-EP512` sor került. A 506 jelölt rekord, a 448 családcsoport/prefix rekord, a 171 érintett belső ID és a 326 fizikai cél változatlan.


## 2026-12-15 – EP600 család további ellenőrzése

- Az 1990-es Altera Data Book EP600-Series EPLD adatlapja kifejezetten felsorolja az EP610A, EP630 és EP610 eszközöket az EP600 sorozat tagjaiként.
- A CUPL4 README az EP630-at közvetlenül az EP600 belső mnemonichoz rendeli. Ezért az EP610 ugyanazon gyártói sorozathoz tartozó, erős családszintű jelölt az `ep600` célhoz.
- A gyártói adatlap nem ad explicit CUPL4 `ep600`↔EP610 alias-kulcsot, így az EP610 jelölt marad; nem emeltük igazolt aliasra.
- A külső bizonyítéktáblába bekerült az `EXT-ALTERA-EP600-SERIES-EP610` rekord. A 506/448/171 jelöltstatisztika és a 326 fizikai célazonosító változatlan.


## 2026-12-15 – EP900 és EP1800 családok további ellenőrzése

- Az 1990-es Altera Data Book az EP910-et az EP900 sorozat tagjaként sorolja fel; a CUPL4 MCUPL Guide az EP900/EP910 neveket az `ep900` célcsoport környezetében hozza.
- Az Altera adatkönyv az EP1810-et az EP1800 sorozat tagjaként sorolja fel; a MCUPL Guide az EP1810-et az `ep1800` célcsoporthoz társítja.
- Az Intel 1988-as adatlapja a 5C180-at 1800-gate, 48-makrocellás EPLD-ként írja le; az Altera EP1810 adatlapja 48 makrocellát közöl. Ez architekturális családszintű korroboráció, nem pontos CUPL4 aliasbizonyíték.
- Új külső bizonyítéksorok: `EXT-ALTERA-EP900-SERIES-EP910` és `EXT-ALTERA-EP1800-SERIES-EP1810-INTEL-5C180`. Az EP910, EP1810 és 5C180 jelölt marad; nem emeltük őket igazolt aliasra.
- A CUPL4 326 fizikai célazonosítója és a 506 jelölt 448/171 családcsoportos bontása változatlan.


## 2026-12-15 – Intel 5C121 kompatibilitási jelölt az EP1210 célhoz

- Az 1989-es Intel Microcomputer Programmable Logic Handbook 5C121 adatlapja kifejezetten teljes kompatibilitást állít az Altera EP1210-zel.
- A CUPL4 MCUPL Device Selection Guide az Altera EP1210-et az `ep1200` célcsoportban sorolja fel. A kompatibilitási lánc alapján az Intel 5C121 új, külső forrásalapú jelöltként bekerült a `gyartoi_tipusnevek_jeloltek.tsv` táblába, és az `ep1200` főlistasor összesített jelöltjei közé.
- A kapcsolat nem explicit CUPL4 alias-kulcs: a forrás csak az Intel 5C121 és az Altera EP1210 teljes kompatibilitását mondja ki. A 5C121 ezért jelölt marad, nem igazolt alias, és nem JED-futtatási bizonyíték.
- A jelölttábla 507 rekordos lett; besorolás: 448 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 9 példa-/kézikönyv-kapcsolat, 12 külső forrásalapú jelölt. A 185 érintett belső azonosító és a 326 fizikai célazonosító változatlan.
- A külső gyártói bizonyítéktábla 38 tételes lett.


## 2026-12-15 – P22V10 Atmel/TI külső keresztmegfeleltetés

- Az 1996-os WinCUPL 4.7b PLD Mnemonic/Manufacturer Cross Reference az Atmel AT22V10/L DIP változatot `P22V10`, PLCC változatát `P22V10lcc` néven sorolja fel (ajánlott verziószint: 2.11a).
- A TI 1989-es proLogic Compiler User's Guide B függeléke a `TIBPAL22V10` típust explicit módon `P22V10` proLogic névhez rendeli.
- Ezek a megfeleltetések a WinCUPL 4.7b, illetve a TI proLogic 1.97 fejlesztőkörnyezetből származnak. A CUPL4 MCUPL Guide az Atmel AT22V10 és TI TIBPAL22V10 neveket már korábban a `p22v10` családcsoport környezetében sorolta fel; az új külső források megerősítik a jelölteket, de nem bizonyítanak CUPL4 4.0a alias-támogatást vagy JED-kimenetet.
- A két meglévő jelölt sor kapcsolat-alapja és korlátozása pontosítva lett; a főlista `p22v10` sorának aggregált jelöltleírása frissült. A jelöltek státusza változatlan.
- A külső gyártói bizonyítéktábla 40 tételes lett. A jelölttábla továbbra is 507 rekordos, a 185 érintett belső ID, a 326 fizikai cél és a korábbi kategóriaszámok változatlanok.


## 2026-12-15 – Atmel ATF22V10B/L jelölt a G22V10 célhoz

- Az 1996-os WinCUPL 4.7b PLD Mnemonic/Manufacturer Cross Reference az Atmel ATF22V10B/L DIP-változatát `G22V10`, PLCC-változatát `G22V10lcc` mnemonichoz rendeli (ajánlott verziószint: 2.11a).
- A CUPL4 MCUPL Device Selection Guide a Lattice/National GAL22V10 jelölteket a `g22v10` családcsoportban tartalmazza; az Atmel keresztmegfeleltetés ezért külső forrásalapú jelöltként került be a `g22v10` célhoz.
- Ez későbbi WinCUPL 4.7b dokumentáció, nem CUPL4 4.0a alias-bizonyíték és nem JED-futtatási bizonyíték. A státusz jelölt maradt.
- A jelölttábla 508 rekordos: 448 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 9 példa-/kézikönyv-kapcsolat és 13 külső forrásalapú jelölt. A 185 belső ID és 326 fizikai cél változatlan; a külső bizonyítéktábla 41 tételes.


## 2026-12-15 – TI proLogic kereszthivatkozás: további 15 célcsalád

- A TI 1989-es proLogic Compiler User's Guide B függelékének Device Cross Reference táblája további 15, a CUPL4 jelölttáblában szereplő TI-típust rendeli a megfelelő P-mnemonicokhoz: TIBPAD16N8-7→P16N8, TIBPAD18N8-6→P18N8, TIBPAL16L8→P16L8, TIBPAL16R4/R6/R8→P16R4/R6/R8, TIBPAL20L8/R4/R6/R8/L10/X4/X8/X10→P20L8/R4/R6/R8/L10/X4/X8/X10, TIBPAL22VP10→P22VP10.
- A CUPL4 MCUPL Device Selection Guide ugyanazokat a TI típuscsaládokat a megfelelő belső célcsoportok környezetében sorolja fel. Ez erős, két külön fejlesztőkörnyezetből származó keresztellenőrzés, de nem CUPL4 aliaslista: a 15 jelölt státusza változatlan, nincs CUPL4 4.0a JED-bizonyíték.
- A 15 jelölt rekord kapcsolat-alapja/korlátozása pontosítva lett, a `tamogatott_eszközök.tsv` megfelelő sorainak összesített leírása frissült. Új jelöltrekord nem keletkezett.
- A külső bizonyítéktábla 56 tételes lett; a jelölttábla 508 rekordos, a 185 érintett belső ID és a 326 fizikai cél változatlan.


## 2026-12-15 – AMD AmPAL22V10 / P22V10 keresztellenőrzés

- Az AMD 1988-as PAL Device Data Book PLPL V2.1 leírása explicit módon közli: az AmPAL22V10 adatbázisfájl neve P22V10.
- A CUPL4 MCUPL Device Selection Guide az AmPAL22V10 típust a `p22v10` családcsoport környezetében sorolja fel. Ez külső, gyártói/compiler-keresztellenőrzés, nem CUPL4 alias-bizonyíték.
- Az AMD jelölt rekordjának forrásleírása és korlátozása, valamint a `p22v10` főlistasor összesítése frissült; a jelölt státusza változatlan.
- A külső bizonyítéktábla 57 tételes lett; a jelölttábla 508 rekordos maradt.


## 2026-12-15 – AMD PLPL V2.1: további 13 AmPAL-család

- Az AMD 1988-as PAL Device Data Book PLPL V2.1 leírása a támogatott AmPAL eszközök között felsorolja a 18P8, 23S8, 20L10, 20RP10/8/6/4, 22XP10, 20XRP10/8/6/4, 29M16 és 29MA16 családokat.
- Ugyanez a leírás rögzíti, hogy a támogatott eszközök adatbázisfájl-neve P betű + numerikus típusjelölés. Ez 13, már meglévő CUPL4 jelöltre ad külső P-mnemonic keresztellenőrzést.
- A forrás AMD PLPL V2.1 dokumentáció, nem CUPL4 4.0a aliaslista. A jelöltek státusza változatlan; JED-kimenetet nem bizonyít.
- A 13 érintett jelölt rekord kapcsolat-alapja/korlátozása és a főlista aggregált sora frissült. Új jelölt nem keletkezett.
- A külső bizonyítéktábla 70 tételes lett; a jelölttábla 508 rekordos, a 185 érintett ID és a 326 fizikai cél változatlan.


## 2026-12-15 – Atmel 16V8/20V8/V750/V2500 verziószintű keresztellenőrzés

- Az 1996-os WinCUPL 4.7b PLD Mnemonic/Manufacturer Cross Reference az ATF16V8B/L→G16V8 és ATF20V8B/L→G20V8 megfeleltetéseknél ajánlott verziószintként 4.0a-t ad meg.
- Ugyanez a táblázat ATV750→V750 és ATV2500→V2500 kapcsolatot is közöl 4.0a ajánlott verziószinttel. Az ATV2500 korábbi Atmel alkalmazási jegyzetes megfeleltetése változatlanul megmarad, a külső bizonyíték leírása kiegészült.
- Az ATF16V8B/L és ATF20V8B/L új, külső forrásalapú jelöltként bekerült a `gyartoi_tipusnevek_jeloltek.tsv` és a főlista megfelelő `g16v8` / `g20v8` sorába. Az ATV750 és ATV2500 jelölt rekordjainak forrásleírása frissült.
- A WinCUPL 4.7b táblázat nem a repo eredeti CUPL4 4.0a binárisainak futtatási/JED-példája; a 4.0a verziószint erős külső korroboráció, de nem futtatási bizonyíték.
- A jelölttábla 510 rekordos: 448 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 9 példa-/kézikönyv-kapcsolat és 15 külső forrásalapú jelölt. A 185 belső ID és 326 fizikai cél változatlan; a külső bizonyítéktábla 73 tételes.


## 2026-12-15 – Intel 5C060/5C090/5C180 explicit Altera-kompatibilitás

- Az Intel 1989-es Microcomputer Programmable Logic Handbook kifejezetten kimondja: 5C060 = 100% compatible with EP600; 5C090 = 100% compatible with EP900; 5C180 = 100% compatible with EP1800.
- A CUPL4 MCUPL Device Selection Guide ezeket az Intel-típusokat a megfelelő `ep600`, `ep900` és `ep1800` célcsoportokban sorolja fel. Ez explicit hardver-kompatibilitási bizonyíték, erősebb a puszta makrocellaszám-egyezésnél.
- A 5C060 és 5C090 új külső bizonyítéksort kapott; a korábbi EP1800/5C180 bizonyítéksor kiegészült az explicit 100%-os kompatibilitási állítással. A jelöltek státusza változatlan, mert a forrás nem CUPL4 aliaslista és nem JED-futtatás.
- A külső bizonyítéktábla 75 tételes lett; a jelölttábla 510 rekordos, a 185 belső ID és 326 fizikai cél változatlan.


## 2026-12-15 – Intel 85C060/85C090 JEDEC-kompatibilitás

- Az Intel PLD610/85C060 adatlapja explicit function/pin/JEDEC kompatibilitást állít az EP600, EP610, EP610A, EP630, PALCE610, 85C060 és 5C060 eszközökkel.
- Az Intel PLD910/85C090 adatlapja ugyanezt az EP900, EP910, EP910A, 85C090 és 5C090 típusokra mondja ki.
- A CUPL4 README közvetlenül a 85C060→EP600 és 85C090→EP900 kapcsolatot adja meg. A két Intel adatlap ezt külső, eszközszintű JEDEC-kompatibilitási bizonyítékkal erősíti.
- Új bizonyítéksorok: `EXT-INTEL-85C060-EP600-JEDEC` és `EXT-INTEL-85C090-EP900-JEDEC`. Ez nem CUPL4-futtatási/JED-példa; a célazonosítók és jelöltstatisztikák változatlanok.
- A külső bizonyítéktábla 77 tételes lett.


## 2026-12-15 – Tektronix CUPL-tervpélda: P22V10 / GAL22V10 / PALCE22V10

- A Tektronix 070-8693-00 szervizkézikönyv 1990/1991-es `.PLD` forrásai között szerepel explicit `Device p22v10` fejlécű terv; az `Allowable Device Types` megjegyzés GAL22V10 és PALCE22V10 típusokat sorol fel. Egy második P22V10 példa ismét megadja a GAL22V10 típust.
- A PALCE22V10 meglévő p22v10 jelöltjének bizonyítéki besorolása `CUPL_PELDA_VAGY_KEZIKONYV_KAPCSOLAT` szintre változott; a Lattice GAL22V10 új jelöltként bekerült a p22v10 célhoz. A GAL22V10 továbbra is szerepel a g22v10 cél jelöltjei között is.
- A szervizkézikönyv nem nevezi meg a compiler verzióját, és nem tartalmaz CUPL4 4.0a JED-kimenetet; a megjegyzés a terv alternatív eszközeit dokumentálja, nem futtatási tesztet.
- A jelölttábla 511 rekordos: 447 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 11 példa-/kézikönyv-kapcsolat és 15 külső forrásalapú jelölt. A 185 belső ID és 326 fizikai cél változatlan; a külső bizonyítéktábla 78 tételes.


## 2026-12-15 – Cypress PALC22V10 és PAL22V10C különválasztása

- Az 1994-es Cypress Programmable Logic Data Book termékválasztója külön termékként sorolja fel a PALC22V10, PALC22V10B és PAL22V10C típusokat.
- A CUPL4 README a PAL22V10C típust közvetlenül a P22V10 célhoz rendeli; a MCUPL Guide a PALC22V10-et külön jelöltként tartalmazza a p22v10 családcsoportban.
- A PAL22V10C közvetlen megfeleltetése nem örökíthető át automatikusan a PALC22V10-re. A jelölt rekord bizonyítékleírása és a p22v10 főlistasor frissült; státuszváltozás nem történt.
- A külső bizonyítéktábla 79 tételes lett; a jelölttábla 511 rekordos maradt.


## 2026-12-15 – Jelölt-azonosító átfedés újraszámolása

A 511 rekordos jelölttábla pontos újraszámolása:
- családcsoport/prefix kategória: 447 rekord, 171 külön belső ID;
- minden más kategória együtt: 64 rekord, 46 külön belső ID;
- a két ID-halmaz átfedése: 32 ID;
- kizárólag a nem-családcsoportos kategóriákban szereplő ID: 14;
- teljes unió: 171 + 14 = 185 belső ID.

A README korábbi „44 további ID” megfogalmazása hibás volt, mert nem vette figyelembe az átfedést. A szöveg javítva: a 64 másik rekord 46 ID-t érint, ezek közül 32 átfed a családcsoportos ID-kkel, 14 pedig csak a többi kategóriában szerepel. A rekord- és célazonosító-darabszám nem változott.


## 2026-12-15 – Cypress PALCE22V10 helyettesíti a PALC22V10 családot

- A Cypress 2004-es PALCE22V10 adatlapja explicit módon kimondja, hogy a PALCE22V10 a PALC22V10, PALC22V10B és PALC22V10D helyettesítő eszköze.
- A CUPL4 MCUPL Guide a PALC22V10-et a p22v10 családcsoportban sorolja fel; a Tektronix 1990/1991-es P22V10-tervpélda a PALCE22V10-et engedélyezett alternatívaként nevezi meg.
- A kapcsolat a PALC22V10 jelöltet erősíti, de kétlépcsős család-/helyettesítési korroboráció, nem explicit CUPL4 4.0a alias. A jelölt státusza változatlan.
- A külső bizonyítéktábla 80 tételes lett.


## 2026-12-15 – F153 Signetics/Harris/ICT keresztellenőrzés

- A Signetics 82S153/PLS153/PLHS153 adatlapok ugyanazt az 18×42×10, 20 tűs FPLA-családkörnyezetet mutatják.
- A Harris 1984-es adatkönyve közös HPL-77153/82S153 adatlapot és funkcionális rajzot ad, amely a Harris HPL77153 megnevezést a 82S153 családhoz köti.
- Az ICT 1990-es PEEL153 adatlap kifejezetten drop-in replacementnek nevezi a PEEL153-at a Signetics PLS153-hoz képest, és pin-/JEDEC-fájl-kompatibilitást állít.
- A Signetics PLS153A adatlap figyelmeztet, hogy a PLS153A az extra tesztoszlopai miatt nem programozható a PLS153 programozói algoritmusával; ezért PLS153A nem került a CUPL4 f153 jelöltjei közé.
- A jelöltrekordok és a f153 főlistasor bizonyítékleírása frissült; a jelöltek státusza változatlan. A külső bizonyítéktábla 83 tételes lett.


## 2026-12-15 – F105/F173 Signetics/TI/ICT keresztellenőrzés

- Az 1991-es Signetics/Mullard katalógus kifejezetten rögzíti a 82S105→PLS105 és 82S173→PLS173 átnevezést.
- A Signetics termékadatok a PLS105 családot 16×48×8 FPLS-ként, a PLS173 családot 22×42×10, 24 tűs FPLA-ként írják le; a PLUS105-45, illetve PLUS173B/D külön sebességváltozatok.
- Az ICT PEEL173 adatlap a PEEL173-at a PLS173 drop-in helyettesítőjeként, pin- és JEDEC-fájl-kompatibilis eszközként nevezi meg.
- A TI proLogic 1.97 a TIB82S105B típust A105B mnemonicra rendeli, nem F105-re. Ez másik compiler eltérő belső neve; nem CUPL4 ellenbizonyíték, de nem is igazolja a TIB82S105→F105 kapcsolatot.
- A f105/f173 jelöltek és főlistasorok forrásleírása frissült; a jelölt státuszok változatlanok. A külső bizonyítéktábla 87 tételes lett.


## 2026-12-15 – P16R4/P16RP4 CUPL-példák és JED-bizonyíték

- A CUPL Programmer's Reference Guide SAMPLE.PLD/SAMPLE.JED példája `Device p16r4` fejlécet, `Allowable Target Device Types: PAL16R4, 82S155` megjegyzést, tényleges CUPL 4.XX JED-fejlécet, DLIB-d-26-11 könyvtárat és fuse-map sorokat tartalmaz. Ez külső CUPL 4.XX JED-példa a p16r4 célhoz; nem a repo pontos 4.0a/DLIB-h futtatása.
- Az 1991-es Signetics/Mullard katalógus 82S155→PLS155 átnevezést rögzít; ezért mindkét név új jelöltként bekerült a p16r4 célhoz, a 82S155/PLS155 kapcsolat csak allowable-target/átnevezési bizonyíték.
- A CUPL COUNT10.PLD példa `Device p16rp4` és PAL16RP4 megengedett eszköztípust mutat; JED-fájl ehhez a példához nincs. A p16rp4/PAL16RP4 jelölt CUPL-példa kategóriába került.
- A repo saját WAITGEN.PLD és WGTTL.PLD példái `Device f155` mellett PAL16R4/82S155 alternatívákat neveznek meg; az f155/82S155 jelölt CUPL4-példa kategóriába került.
- A jelölttábla 513 rekordos: 445 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 15 példa-/kézikönyv-kapcsolat és 15 külső forrásalapú jelölt. A külső bizonyítéktábla 88 tételes.


## 2026-12-15 – Jelölt-azonosító átfedés újraszámolása a P16R4/P16RP4 bővítés után

A 513 rekordos jelölttábla pontos számai: 445 családcsoport/prefix rekord 171 belső ID-n; a másik 68 rekord 49 belső ID-t érint; az ID-halmazok 35 elemben átfednek, 14 ID csak a nem-családcsoportos kategóriákban szerepel. A teljes unió 185 belső ID. A 68 másik rekord 15 PTOC és 53 egyéb rekord.


## 2026-12-15 – PAL16R4 jelölt két CUPL-célhoz

- A repo saját WAITGEN.PLD és WGTTL.PLD példái `Device f155` mellett PAL16R4/82S155 alternatívákat neveznek meg; ezért National PAL16R4 új, CUPL4-példa kategóriájú jelöltként bekerült az f155 célhoz.
- A külső CUPL 4.XX SAMPLE.PLD/SAMPLE.JED példa `Device p16r4` mellett ugyanazt a PAL16R4/82S155 alternatívapárt sorolja fel, és tényleges p16r4 JED-fájlt közöl. A National PAL16R4 p16r4 jelöltje CUPL-példa kategóriába került.
- A két kapcsolat tervszintű alternatívaként dokumentált, nem általános CUPL4 4.0a alias. A jelölttábla 514 rekordos: 444 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 15 külső forrásalapú jelölt.


## 2026-12-15 – Jelölt-azonosító átfedés újraszámolása a PAL16R4 bővítés után

A 514 rekordos jelölttábla pontos számai: 444 családcsoport/prefix rekord 171 belső ID-n; a másik 70 rekord 49 belső ID-t érint; az ID-halmazok 35 elemben átfednek, 14 ID csak a nem-családcsoportos kategóriákban szerepel. A teljes unió 185 belső ID. A 70 másik rekord 15 PTOC és 55 egyéb rekord.


## 2026-12-15 – P22CV10: PEEL22CV10/PAL22V10 JEDEC-kompatibilitás

- Az ICT 1989-es PEEL Software and Applications Handbook kifejezetten kimondja, hogy a PAL22V10 JEDEC-fájlja kompatibilis a PEEL22CV10 eszközzel, ezért nincs szükség fordításra.
- A CUPL4 MCUPL Guide az ICT PEEL22CV10 típust a p22cv10 célcsaládban sorolja fel. A jelöltrekord és a főlistasor bizonyítékleírása frissült.
- Ez fizikai JEDEC-kompatibilitás, nem CUPL4 4.0a fitter/JED-futtatási bizonyíték. A külső bizonyítéktábla 89 tételes lett.


## 2026-12-15 – Lattice 1991 GAL Data Book CUPL support matrix

- A Lattice 1991 GAL Data Book 7-1. oldalának Logic Compiler Support táblázata (1991. májusi állapot) a Logical Devices CUPL fordítót hét GAL-család támogatójának jelöli: GAL16V8A/B, GAL20V8A/B, GAL18V10, GAL22V10/B, GAL26CV12, GAL20RA10 és GAL6001.
- A CUPL4 MCUPL Guide a megfelelő Lattice típusokat a g16v8, g20v8, g18v10, g22v10, g26cv12, g20ra10 és g6001 családkörnyezetében sorolja fel. A hét jelölt rekord és főlistasor bizonyítékleírása frissült.
- A májusi 1991-es táblázat nem ad pontos CUPL-verziót vagy belső mnemonicot; ez compiler-support korroboráció, nem CUPL4 4.0a alias- vagy JED-bizonyíték. A jelöltek státusza változatlan.
- A külső bizonyítéktábla 90 tételes lett.


## 2026-12-15 – Lattice GAL16V8/GAL20V8 pontos CUPL-mnemonicok

- A Lattice 1991 GAL Data Book compiler device-type táblája GAL16V8A/B esetén explicit módon megadja: G16V8 (Auto), G16V8MS (Registered), G16V8MA (Complex), G16V8AS (Simple). GAL20V8A/B esetén a megfelelő G20V8/G20V8MS/G20V8MA/G20V8AS neveket adja.
- A CUPL4 0DEV.LST tartalmazza mind a nyolc belső ID-t. A Lattice GAL16V8 és GAL20V8 alapjelöltek státusza külső forrásalapú jelöltre változott; a módváltozatok már korábban ilyen besorolásúak voltak.
- A gyártói táblázat explicit mnemonic-kapcsolatot ad, de nem igazolja a repo pontos CUPL4 4.0a JED-futtatását.


## 2026-12-15 – Jelöltstatisztika frissítése a Lattice mód-mnemonicok után

A Lattice GAL16V8/GAL20V8 alapjelöltek családcsoportos státuszból külső forrásalapú jelölt státuszba kerültek. Az újraszámolt 514 rekordos jelölttábla: 442 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 17 külső forrásalapú jelölt. A családcsoportos 442 rekord 171 ID-t érint; a másik 72 rekord 49 ID-t érint, 35 ID átfedéssel és 14 kizárólag nem-családcsoportos ID-vel. A teljes unió 185 ID.


## 2026-12-15 – Lattice compiler-support mátrix további GAL-családokra

A Lattice 1991 GAL Data Book 7-1. oldali Logic Compiler Support táblázata a Logical Devices CUPL támogatását jelöli GAL18V10, GAL22V10/B, GAL26CV12, GAL20RA10 és GAL6001 családokra. A CUPL4 MCUPL Guide a megfelelő Lattice típusokat g18v10, g22v10, g26cv12, g20ra10 és g6001 családkörnyezetben sorolja fel. Az öt Lattice jelölt külső forrásalapú státuszt kapott; a pontos belső mnemonic és JED-kimenet nincs igazolva.


## 2026-12-15 – Jelöltstatisztika a Lattice GAL-családok külső támogatási bizonyítéke után

A Lattice 1991-es GAL Data Book CUPL-support mátrixa alapján öt további Lattice jelölt (GAL18V10, GAL22V10, GAL26CV12, GAL20RA10, GAL6001) külső forrásalapú státuszt kapott. Az aktuális 514 rekordos jelölttábla: 437 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 22 külső forrásalapú jelölt. A családcsoportos 437 rekord 169 ID-t érint; a másik 77 rekord 52 ID-t, 36 ID átfedéssel és 16 kizárólag nem-családcsoportos ID-vel. A teljes unió 185 ID.


## 2026-12-15 – Lattice ispGAL16Z8 / G16V8S kapcsolat

- A Lattice 1991 GAL Data Book az ispGAL16Z8 Simple módjához CUPL G16V8S device type-ot rendel; külön kimondja, hogy ispGAL16Z8 GAL16V8-ként kezelhető és GAL16V8 JEDEC-fájlokkal programozható.
- A CUPL4 0DEV.LST tartalmazza a g16v8s célt, ezért a Lattice ispGAL16Z8 új külső forrásalapú jelöltként bekerült. A forrás későbbi a repo CUPL4 4.0a csomagjánál, így runtime-bizonyíték nincs.


## 2026-12-15 – Jelöltstatisztika az ispGAL16Z8 felvétele után

A Lattice ispGAL16Z8 új g16v8s jelöltként bekerült. Az aktuális jelölttábla 515 rekordos: 437 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 23 külső forrásalapú jelölt. A családcsoportos 437 rekord 169 ID-t érint; a másik 78 rekord 52 ID-t, 36 ID átfedéssel és 16 kizárólag nem-családcsoportos ID-vel. A teljes unió 185 ID.


## 2026-12-15 – Signetics 82S→PLS átnevezések nyolc F-családban

Az 1991-es Signetics/Mullard katalógus explicit átnevezési adatokat ad: 82S103→PLS103, 82S151→PLS151, 82S157→PLS157, 82S159→PLS159, 82S161→PLS161, 82S162→PLS162, 82S167/82S167A→PLS167/PLS167A, 82S168/82S168A→PLS168/PLS168A. A CUPL4 MCUPL Guide a megfelelő Signetics neveket a f103/f151/f157/f159/f161/f162/f167/f168 csoportokban sorolja fel. A 16 jelölt külső forrásalapú státuszt kapott; az internal ID kapcsolat továbbra is MCUPL családkörnyezetből származik, nem közvetlen alias-táblából.


## 2026-12-15 – Aktuális jelöltstatisztika a Signetics 82S/PLS átnevezések után

A nyolc F-család 16 Signetics 82S/PLS jelöltje külső forrásalapú státuszt kapott. Az aktuális 515 rekordos jelölttábla: 421 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 39 külső forrásalapú jelölt. A családcsoportos 421 rekord 163 ID-t érint; a másik 94 rekord 60 ID-t, 38 ID átfedéssel és 22 kizárólag nem-családcsoportos ID-vel. A teljes unió 185 ID. A külső bizonyítéktábla 91 tételes.


## 2026-12-15 – F163 Signetics 82S163→PLS163

Az 1991-es Signetics/Mullard katalógus kifejezetten 82S163→PLS163 átnevezést rögzít; a CUPL4 MCUPL Guide mindkét nevet az f163 családcsoportban tartalmazza. A két jelölt külső forrásalapú státuszt kapott, de az f163 kapcsolat továbbra is MCUPL családkörnyezetből ered, nem közvetlen CUPL4 alias-táblából.


## 2026-12-15 – Aktuális jelöltstatisztika az F163 átnevezés után

Az f163 két Signetics jelöltje külső forrásalapú státuszt kapott. Az aktuális 515 rekordos jelölttábla: 419 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 41 külső forrásalapú jelölt. A családcsoportos 419 rekord 162 ID-t érint; a másik 96 rekord 61 ID-t, 38 ID átfedéssel és 23 kizárólag nem-családcsoportos ID-vel. A teljes unió 185 ID; a külső bizonyítéktábla 91 tételes.


## 2026-12-15 – Signetics 82S/PLS névkapcsolatok f105/f153/f173/f179

A Signetics/Mullard 1991-es katalógus és a Signetics terméktáblák közvetlenül párosítják: 82S105→PLS105, 82S153→PLS153, 82S173→PLS173, 82S179→PLS179. A PLS153/173/179 terméktáblás sorok az architektúrát is megadják. A nyolc 82S/PLS jelölt külső forrásalapú státuszt kapott; a CUPL4 f105/f153/f173/f179 ID-kapcsolat továbbra is MCUPL családkörnyezetből ered.


## 2026-12-15 – Aktuális jelöltstatisztika a f105/f153/f173/f179 82S/PLS kapcsolatok után

Az aktuális 515 rekordos jelölttábla: 411 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 49 külső forrásalapú jelölt. A családcsoportos 411 rekord 161 ID-t érint; a másik 104 rekord 65 ID-t, 41 ID átfedéssel és 24 kizárólag nem-családcsoportos ID-vel. A teljes unió 185 ID. A külső bizonyítéktábla 92 tételes.


## 2026-12-15 – F100: 82S100/PLS100 különválasztása

Az Advanced PLD3 User Guide kifejezetten a F100 mnemonicot rendeli a Signetics 82S100 típushoz. A Signetics/Mullard 1991-es katalógus a 82S100→PLS100 átnevezést rögzíti, és PLS100 (82S100) néven 16×48×8 FPLA-ként listázza. A 82S100 új külső forrásalapú jelöltként bekerült f100 alá; a PLS100 jelölt státusza is külső forrásalapú lett. A 82S101 és PLS101 külön marad, nem lett a PLS100-zal összevonva.


## 2026-12-15 – Aktuális jelöltstatisztika az F100/82S100 bővítés után

Az aktuális 516 rekordos jelölttábla: 410 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 51 külső forrásalapú jelölt. A családcsoportos 410 rekord 160 ID-t érint; a másik 106 rekord 65 ID-t, 40 ID átfedéssel és 25 kizárólag nem-családcsoportos ID-vel. A teljes unió 185 ID; a külső bizonyítéktábla 92 tételes.


## 2026-12-15 – TI PAL16H8/16HD8/16LD8 adatkönyv-bizonyíték

A TI 1988-as Standard TTL Logic Data Book funkcionális indexe felsorolja a TIBPAL16H8, TIBPAL16HD8 és TIBPAL16LD8 -15/-25 változatait; mindhárom 16 bemenetű, 8 kimenetű, 20 lábú, FK/FN/J/N tokozású PAL. A CUPL4 MCUPL Guide ezeket a neveket a p16h8/p16hd8/p16ld8 családkörnyezetekhez köti. A három jelölt külső forrásalapú státuszt kapott, de az adatkönyv nem ad CUPL mnemonicot vagy JED-bizonyítékot.


## 2026-12-15 – Aktuális jelöltstatisztika a TI PAL16H8/HD8/LD8 után

Az aktuális 516 rekordos jelölttábla: 407 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 54 külső forrásalapú jelölt. A családcsoportos 407 rekord 160 ID-t érint; a másik 109 rekord 65 ID-t, 40 ID átfedéssel és 25 kizárólag nem-családcsoportos ID-vel. A teljes unió 185 ID; a külső bizonyítéktábla 93 tételes.


## 2026-12-15 – TI TIBPAL20SP8 adatlap-bizonyíték

A TI 1988-as Programmable Logic Data Book TIBPAL20SP8-20C/-30M adatlapja 14 dedikált bemenetet, 8 kimenetet, 6 I/O portot, termékterm-megosztást, 24 lábú JT és 28 lábú FK/FN tokokat dokumentál. A CUPL4 MCUPL Guide a típust p20sp8 alatt sorolja fel. A jelölt külső forrásalapú státuszt kapott; nincs közvetlen CUPL4 mnemonic/JED bizonyíték.


## 2026-12-15 – Aktuális jelöltstatisztika a TIBPAL20SP8 után

Az aktuális 516 rekordos jelölttábla: 406 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 55 külső forrásalapú jelölt. A családcsoportos 406 rekord 159 ID-t érint; a másik 110 rekord 66 ID-t, 40 ID átfedéssel és 26 kizárólag nem-családcsoportos ID-vel. A teljes unió 185 ID; a külső bizonyítéktábla 94 tételes.


## 2026-12-15 – TI PAL20L10/20X4/20X8/20X10 adatlap-bizonyíték

A TI 1988-as Programmable Logic Data Book a TIBPAL20L10, TIBPAL20X4, TIBPAL20X8 és TIBPAL20X10 típusokat High-Performance Exclusive-OR IMPACT PAL eszközökként dokumentálja, 24 lábú JT és 28 lábú FK/FN tokozási rajzokkal. A CUPL4 MCUPL Guide a megfelelő neveket a p20l10/p20x4/p20x8/p20x10 csoportokhoz köti. A négy jelölt külső forrásalapú státuszt kapott; nincs közvetlen CUPL4 mnemonic/JED bizonyíték.


## 2026-12-15 – Aktuális jelöltstatisztika a TI PAL20L10/X4/X8/X10 után

Az aktuális 516 rekordos jelölttábla: 402 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 59 külső forrásalapú jelölt. A családcsoportos 402 rekord 159 ID-t érint; a másik 114 rekord 70 ID-t, 44 ID átfedéssel és 26 kizárólag nem-családcsoportos ID-vel. A teljes unió 185 ID; a külső bizonyítéktábla 95 tételes.


## 2026-12-15 – TI PAL20L8/20R4/20R6/20R8 adatlap-bizonyíték

A TI 1988-as Programmable Logic Data Book a TIBPAL20L8, TIBPAL20R4, TIBPAL20R6 és TIBPAL20R8 típusokat High-Performance IMPACT PAL családként dokumentálja, 24 lábú JT és 28 lábú FK/FN tokozási rajzokkal. Az 1989-es proLogic kézikönyv a megfelelő P20L8/P20R4/P20R6/P20R8 mnemonicokat adja, a CUPL4 MCUPL Guide pedig az azonos nevű belső csoportokba sorolja a TI típusokat. A négy jelölt külső forrásalapú státuszt kapott, de a proLogic mnemonic nem CUPL4 alias-bizonyíték.


## 2026-12-15 – Aktuális jelöltstatisztika a TI PAL20L8/R4/R6/R8 után

Az aktuális 516 rekordos jelölttábla: 398 családcsoport/prefix, 15 PTOC, 12 többes README-név, 11 MCUPL célcsoport/menükörnyezet, 17 példa-/kézikönyv-kapcsolat és 63 külső forrásalapú jelölt. A családcsoportos 398 rekord 159 ID-t érint; a másik 118 rekord 74 ID-t, 48 ID átfedéssel és 26 kizárólag nem-családcsoportos ID-vel. A teljes unió 185 ID; a külső bizonyítéktábla 96 tételes.
