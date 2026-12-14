# CUPL 3.2 – támogatott PLD-eszközök

A jegyzék kizárólag a repository `apps_extracted/CUPL/` könyvtárában található CUPL 3.2a anyagából készült.

## Elsődleges CUPL-források

- `apps/CUPL.zip` – a csomag azonosítása CUPL 3.2-ként.
- `apps_extracted/CUPL/CUPL.DL` – a CUPL 3.2 eszközadatbázisa.
- `apps_extracted/CUPL/CBLD.EXE` – az eredeti CUPL Device Library Management Program, a bináris fejlécszövege szerint CBLD 3.2a.
- `apps_extracted/CUPL/0.LST` – a CBLD 3.2a által kiírt eszközjegyzék (Device, Rev, Pins, Fuses, Pterms).
- `apps_extracted/CUPL/BUILD.BAT`, `CUPL.BLD`, `BUILDSMT.BAT`, `SMT.BLD` – az adatbázis felépítésének forrásai; a kötegelt fájlok közvetlenül a `CBLD -B` parancsot hívják.
- `apps_extracted/CUPL/DOK/LEV2.CDT`, `LEV4.CDT` – a CUPL saját felhasználói útmutatójának eszköz- és családpéldái.
- `apps_extracted/CUPL/CQRG.DOC` – a CUPL Quick Reference Guide; a `.JED` kimenetet kifejezetten JEDEC letöltési fájlként írja le, fuse- és opcionális tesztvektor-adatokkal.


## Eredeti CBLD 3.2a

A csomagban megtalálható az eredeti `CBLD.EXE` (31 520 bájt). A bináris saját szövegtáblájában ez szerepel: `CBLD CUPL Device Library Management Program 3.2a`, valamint a Logical Devices 1983/1989 szerzői jogi megjelölése. A parancssori súgó a következő műveleteket nevezi meg:

- `-b`: eszközkönyvtár létrehozása build fájlból;
- `-t`: a könyvtár tartalmának listázása;
- `-l`: a könyvtár részletes tartalmának listázása;
- `-e`: érvényes változó-kiterjesztések listázása (a későbbi WinCUPL kézikönyv szerint flip-flop-/OE-funkciók; nem tokozási jelölések);
- `-m`: lábanként megengedett makrók listázása;
- `-u`: a listázáshoz használandó könyvtár megadása.

A `BUILD.BAT` a hét ARC-forráskönyvtárból a `CBLD -B CUPL.BLD` hívásokkal építi fel a `CUPL.DL` fájlt; a `BUILDSMT.BAT` a két SMT-könyvtárat illeszti hozzá. A `0.LST` fejlécében ugyanez a CBLD 3.2a programnév és verzió szerepel, a listázás pedig 326 bejegyzést tartalmaz. Ez közvetlenül azonosítja a csomagban lévő eredeti könyvtárkezelő programot. A későbbi `-l` és `-m` részletes lekérdezések tartalma nem része ennek a fázisnak. A csomagban található `CUPLM.EXE` ettől különálló modul: az LDI 1998-as felhasználói kézikönyve a CUPLM-et logikai minimalizálóként, a CUPLC-t eszközillesztőként/fitterként azonosítja; a CBLD külön könyvtárkezelő program.


## Szűrés

A nyers `0.LST` 326 sort tartalmaz, 325 különböző belső azonosítóval.

- A `virtual` bejegyzés nem fizikai eszköz, ezért kimaradt.
- A 14 darab `ra...` eszköz PROM-csoport: a `0.LST` fuse- és pterm-értékei memória-szervezést mutatnak (például RA5P8: 32×8, RA8P4: 256×4). A `BUILD.BAT` külön `PROMS.ARC` könyvtárat épít be, a CUPL Level 2 útmutatója pedig a PROM-okat a PLD logikai eszközöktől külön tárgyalja. Ezért az RA-csoport nem kerül a PLD-jegyzékbe.
- A `p1016et6` kétszer szerepel az eredeti listában azonos revízióval, lábszámmal, fuse- és pterm-adattal; egyszer szerepel.

A végeredmény 310 egyedi fizikai PLD-célazonosítót tartalmaz: 85 `lcc`, 19 `mlcc`, 1 `pga` jelölésű és 205 olyan bejegyzés van, amelynél a CUPL belső azonosítója nem tartalmaz csomagjelölést.

## Típusmegnevezés

A számmal folytatódó `p` azonosítóknál PAL, a számmal folytatódó `g` azonosítóknál GAL előtag szerepel. A `pa...`, `pc...`, `plx...` és `pld...` azonosítók nem PAL-eszközök pusztán a kezdőbetűjük miatt; ezeknél a CUPL token nagybetűs alakját tartottam meg. Ezt a CUPL útmutató példái közvetlenül alátámasztják (például PAL16L8, PAL20X4, PAL20X8, PAL20X10, PAL22V10, PAL20S10, PAL20RS8, GAL16V8 és GAL20V8). A többi családnál (például `EP`, `F`, `PA`, `PC`, `PLX`, `PLD`, `V`) a CUPL token nagybetűs alakját tartottam meg. Ezeknél ez munkajellegű típus-/családnév, nem igazolt gyártói teljes típusmegnevezés.

A 19-es családnál a CUPL útmutató PALR19 és PALT19 családneveket említ. Ezért a `p19...r` tokenek PALR19, a `p19...t` tokenek PALT19 családnéven szerepelnek; az egyedi teljes rendelési megnevezés nincs kibontva.

## Tokozás

- A `0.LST` lábszámát vettem át.
- Az `lcc`, `mlcc` és `pga` belső tokenvégződéseket nyers jelölésként őriztem meg a lábszámmal együtt (például LCC28, MLCC28, PGA88). A CUPL-csomagban nem találtam olyan eszközönkénti táblázatot, amely az `lcc`/`mlcc` pontos fizikai tokformáját feloldaná, ezért ezeket nem alakítottam át automatikusan PLCC/DIP megnevezéssé.
- A többi eszköznél a CUPL lista csak a lábszámot adja meg; a tokformát nem. Ilyenkor „nincs megadva (N láb)” szerepel. A CUPL Level 5 útmutatója általános TI-csomagolási lehetőségeket mutat be, de nem ad eszközönkénti tokozás-megfeleltetést.

## Hatókör

Ez a fájl csak a belső azonosítót, a típuscsalád megnevezését és a CUPL-forrásból kinyerhető tokozási információt tartalmazza. Fuse-, pterm- és OLMC-adatok, valamint rendelési kódok nem részei ennek a munkafázisnak.

A CUPL 3.2 Quick Reference Guide a `.JED` kimenetet JEDEC letöltési fájlként azonosítja, és leírja, hogy a kimenet a fuse-adatok mellett tesztvektorokat is tartalmazhat. Ez igazolja a fejlesztőkörnyezet JED-kimeneti képességét; a jelen jegyzék eszközsorai ettől függetlenül a CUPL saját eszközadatbázisából származnak.

Az `MCUPL.EXE` külön `Device Selection Guide` és `Device List` szövegtáblákat is tartalmaz. A választólista 191 eszköz-/családnevet tartalmaz; ez nem azonos a `0.LST` teljes, 325 azonosítós jegyzékével, mert több változatot összevon, és általános menüelemeket is tartalmaz. A gyártói táblában többek között AMD/MMI, Atmel, Cypress, Fairchild, Gould, Harris, ICT, Intel, Lattice, National, Samsung, SGS-Thompson, Signetics és Texas Instruments megnevezések szerepelnek. Ez a tábla fontos elsődleges CUPL-bizonyíték a gyártói típusnevekhez, de a bináris programban nincs egyszerű, soronkénti belsőazonosító-megfeleltetés; ezért a gyártói neveket nem kevertem bele automatikusan a 310 soros alapjegyzékbe. Külön megfeleltetési ellenőrzést igényelnek.


## Adatbázis- és archívumellenőrzés

A `CUPL.DL` bináris adatbázisban végzett eszközazonosító-token ellenőrzés 325 olyan azonosítót talált, amely pontosan megegyezik a `0.LST` 325 egyedi eszközazonosítójával. Két további rövid belső karakterlánc (`fig`, `fbmux`) nem szerepel a CBLD eszközjegyzékében, ezért nem került a célazonosítók közé. Ez a vizsgálat a `0.LST` lista teljességét ellenőrzi, nem új eszközöket ad hozzá.

A csomag saját építőfájljai az archívumok szerepét is rögzítik:

- A `BUILD.BAT` a `PLD20.ARC`, `PLD24.ARC`, `PLD28.ARC`, `PLD40.ARC` és `PROMS.ARC` könyvtárakat egyesíti a normál `CUPL.DL` felépítéséhez.
- A külön `BUILDSMT.BAT` a `PLD28SMT.ARC` és `PLD44SMT.ARC` könyvtárakat adja hozzá a már felépített adatbázishoz.
- A `CUPL.BLD` és `SMT.BLD` leírófájlok megerősítik a fenti forráskönyvtár-összeállítást.

A hét archívumot ténylegesen kibontottam, és mindegyik belső `.DL` állományán ellenőriztem a fejlécben tárolt eredeti méretet és CRC-16 értéket. Mind a hét ellenőrzés egyezett: `PLD20.DL` 214 161 bájt (CRC `3DAC`), `PLD24.DL` 527 607 bájt (`41F1`), `PLD28.DL` 200 447 bájt (`48DF`), `PLD28SMT.DL` 440 448 bájt (`DC53`), `PLD40.DL` 215 305 bájt (`9A41`), `PLD44SMT.DL` 112 601 bájt (`7952`), `PROMS.DL` 27 259 bájt (`E051`). A kibontott archívumokban az eszközrekord-tokenek száma forrásonként: `PLD20` 66, `PLD24` 110, `PLD28` 20, `PLD28SMT` 96, `PLD40` 11 (a `virtual` bejegyzéssel együtt), `PLD44SMT` 9, `PROMS` 14. Ez összesen 326 előfordulás; a `p1016et6` a `PLD20` és `PLD24` könyvtárban is szerepel, ezért 325 különböző azonosító marad. Ez pontosan lefedi a `0.LST` 325 egyedi azonosítóját. Két további rövid karakterlánc (`fig`, `fbmux`) nem eszközazonosító. A 325 azonosítóból a `virtual` és a 14 PROM-cél kizárásával adódik a 310 fizikai PLD-cél. Az archívumok feldolgozása tehát megerősíti a `0.LST` teljességét, és nem indokol új célazonosító felvételét a 310 soros fizikai PLD-jegyzékbe. Ez az ellenőrzés nem oldja fel az `LCC` és `MLCC` jelölések pontos fizikai tokformáját.


### Archívumformátum és SMT-jelölések

A hét archívum mindegyike egy azonos nevű `.DL` könyvtárat tartalmaz. A `PLD20.ARC` és `PLD24.ARC` ARC 9-es, a `PLD28.ARC`, `PLD28SMT.ARC`, `PLD40.ARC`, `PLD44SMT.ARC` és `PROMS.ARC` ARC 8-as módszerrel tömörített. A mellékelt `ARCE.COM` 4.0c verziójú DOS-os kibontó; az archívumokat végül a módszer 8/9 dekódolásával bontottam ki, és a méret- valamint CRC-ellenőrzés mindegyiknél sikeres volt.

A `0.LST` szerint mind a 19 `mlcc` végű azonosító 28 lábú. Ez összhangban áll azzal, hogy a `BUILDSMT.BAT` külön SMT könyvtárakat illeszt be, de önmagában nem bizonyítja, hogy az `MLCC` pontosan milyen fizikai tokformát vagy gyártói csomagolási elnevezést jelent. Emiatt az `MLCC` jelölés változatlanul nyers CUPL-jelölés marad.


## Gyártói típusnevek – forrásvizsgálat (MCUPL)

A gyártói aliasok és a CUPL belső azonosítói közötti közvetlen kapcsolat vizsgálatához a következő CUPL 3.2 fájlokat is ellenőriztem:

- `MCUPL.EXE`: a `Device Selection Guide` gyártó/típus sorokat tartalmazó táblája több, eszközcsaládok szerint rendezett blokkra tagolódik. Például a PAL22V10-hez tartozó blokkban AMD/MMI `AMPAL22V10`, Atmel `AT22V10`, Cypress `PALC22V10`, Gazelle `GA22V10`, Samsung `CPL22V10` és Texas Instruments `TIBPAL22V10` szerepel. A GAL22V10 környezetében külön blokkban AMD/MMI `PALCE22V10`, Lattice `GAL22V10` és National `GAL22V10` található. Ez igazolja, hogy a gyártói név nem vezethető le pusztán a CUPL belső tokenből, és egy belső eszközcsaládhoz több gyártói megnevezés tartozhat.
- A gyártói sorok mellett azonban nem szerepelnek a `CUPL.DL` belső tokenjei (például `p22v10`, `g22v10`). A program bináris blokkstruktúrája családonként csoportosítja a sorokat, de a vizsgálat nem talált olyan explicit, soronkénti kulcsot, amely egyértelműen összekötné az aliasblokkot a belső tokennel. Emiatt az aliasokat még nem szabad automatikusan végleges belsőazonosítóhoz rendelni.
- A `CUPL.DL` az eszköz-tokeneket és a hozzájuk tartozó bináris adatokat tartalmazza; a vizsgált adatbázisban nem találtam gyártói alias karakterláncokat, amelyek közvetlen megfeleltetést adnának.
- A `MCUPL.CFG` nem alias-adatbázis: a benne található `DP67`, `DP71`, `DP72`, `DP73` kódok a felhasználó által beállított F6–F9 gyorsbillentyűkhöz tartoznak (például F6 → P16L8). Ezek nem tekinthetők a teljes eszközadatbázis belsőazonosítóinak.
- A `BUILD.BAT`, `CUPL.BLD`, `BUILDSMT.BAT` és `SMT.BLD` az adatbázis-állományok összeállítását írják le, nem tartalmaznak gyártói alias-megfeleltetést.
- A `DOK/LEV1.CDT`–`LEV5.CDT`, `DOK/SDS.CDT` és `CQRG.DOC` dokumentációs anyagokban vannak eszközcsalád-példák és általános célválasztási leírások, de nem találtam bennük a teljes belsőazonosító–gyártói típusnév megfeleltetést.

Következtetés: a `MCUPL.EXE` gyártói táblája megbízható forrás a gyártó/típusnév párokra, és a blokkok a választott eszközcsaládot jelölik. A blokkok belső CUPL-tokenhez rendelése viszont jelenleg csak családnév-alapú értelmezéssel végezhető el, nem közvetlen, géppel olvasható kulccsal. A külön aliasjegyzék létrehozását ezért addig halasztom, amíg a blokkazonosítás és a belső tokenekhez rendelés módszere további ellenőrzéssel nem igazolható. A 310 soros alapjegyzék változatlan marad.


### Az MCUPL gyártói táblájának bináris rekordformátuma

A `MCUPL.EXE` teljes gyártó/típusnév-adatterületének bájtszintű vizsgálata pontosította a korábbi megállapítást:

- A rekordok szöveges formája változó behúzásból, egy 14 bájtos, szóközökkel kitöltött gyártónévmezőből, majd egy nullával lezárt típusnévből áll. Például a `AMD/MMI       PAL20X8\0` rekord gyártómezője `AMD/MMI`, a típusnév pedig `PAL20X8`.
- A teljes táblában 375 gyártó/típusnév rekordot lehetett ilyen formátummal azonosítani, 327 különböző típusnév-szöveggel. Ez nyers bináris rekorddarabszám, nem 375 PLD-alias: a táblában EPROM-, PROM-, FPGA- és egyéb, a jelen katalógus hatókörén kívüli eszközök is vannak.
- A gyártó/típus rekordok között nincs explicit CUPL belső eszközazonosító-mező. A `CUPL.DL` tartalmazza például a `p20x8`, `p22v10`, `p22cv10` és `p22cv10z` belső azonosítókat, de nem tartalmazza mellettük a gyártói neveket; a `CUPL.EXE`-ben sem találhatók meg a vizsgált gyártói típusnév-karakterláncok.
- A táblázat sorrendje családjellegű csoportosítást mutat, de a rekordok között nincs olyan explicit csoportazonosító vagy határjelölés, amely minden esetben egyetlen belső tokenhez kötné őket. Például a `p22cv10` és `p22cv10z` belső célokhoz közeli táblarészben az `AMPAL22CV10` és a `PEEL22CV10Z` nevek egyaránt megjelennek; pusztán a szomszédság alapján nem bizonyítható, hogy az aliasok hogyan oszlanak meg a két belső cél között.
- Egy egyértelmű családpélda a `p20x8`: a táblában `PAL20X8`, `DMPAL20X8`, `SPL20XC8` és `TIBPAL20X8` gyártói típusnevek szerepelnek. A `p22v10` környezetében `AMPAL22V10`, `AT22V10`, `PALC22V10`, `GA22V10`, `PEEL22CV10`, `CPL22V10` és `TIBPAL22V10` olvasható. Ezek erős családszintű jelöltek, de a bináris állomány önmagában nem ad teljes, géppel ellenőrizhető belsőazonosító-kulcsot.

Következmény: a gyártómező és a típusnév szétválasztása most már reprodukálható, de ez még nem oldja meg a belső CUPL-tokenhez rendelést. A családszintű, kézzel ellenőrzött megfeleltetés és a tok-/változat-azonosítókra való kiterjesztés külön bizonyítást igényel. Ezért továbbra sem készült automatikusan generált aliasjegyzék, és a 310 soros alapjegyzék változatlan.


## Közvetlen belsőazonosító–típusnév megfeleltetés a CUPLC.EXE fájlban

A további binárisvizsgálat során a korábban ellenőrzött `CUPL.EXE` mellett a csomag többi végrehajtható állományát is átnéztem. A döntő új forrás az `apps_extracted/CUPL/CUPLC.EXE`:

- A fájlban egy nullával lezárt karakterlánc-párokból álló táblázat található: először a CUPL belső eszközazonosítója, közvetlenül utána a hozzá tartozó típusmegnevezés. Példák: `p20x8\0PAL20X8\0`, `p22v10\0PAL22V10\0`, `p16l8\0PAL16L8\0`, `p14r21\0PMS14R21\0`.
- A táblában 46 párbejegyzés van, 45 különböző belső azonosítóval; a `p32vx10` pár ismétlődik. Mind a 45 különböző azonosító szerepel a `0.LST`-ben és a 310 soros fizikai PLD-jegyzékben. Ez tehát közvetlen, CUPL32-belső bizonyíték, nem tokenből képzett név.
- A táblázat 45 azonosítója közül 42-nél a korábbi TSV-típusnév egyezett a közvetlen párral (a kis-/nagybetű eltérés nem jelent típuseltérést). Három korábbi megnevezést javítottam a közvetlen forrás alapján:
  - `p1020p8`: `PAL1020P8` helyett `PAL10H20P8`;
  - `p1020g8`: `PAL1020G8` helyett `PAL10H20G8`;
  - `p14r21`: `PAL14R21` helyett `PMS14R21`.
- A fő TSV háromoszlopos formátuma nem változott, a sorok száma továbbra is 310. A javítás a `CUPLC.EXE` közvetlen megfeleltetéseit emeli át.
- A táblázat nem fedi le mind a 310 belső azonosítót, ezért a fennmaradó soroknál továbbra is a korábbi, forrással alátámasztott családnév-képzési szabályok érvényesek. A `CUPLC.EXE` táblája belső token → kanonikus típusnév kapcsolatot ad, nem teljes gyártói aliaslistát.

Ez a közvetlen megfeleltetés most már használható horgonyként a `MCUPL.EXE` gyártó/típus táblájának családszintű összekapcsolásához. A gyártói sorokat továbbra is csak ott lehet egy belső azonosítóhoz rendelni, ahol a családhatár és a kapcsolat egyértelmű; a csomagváltozatok automatikus szétosztása nem következik ebből a táblából.


## Első ellenőrzött gyártói típusnév-jegyzék

A `CUPLC.EXE` közvetlen belsőazonosító–típusnév tábláját összekapcsoltam a `MCUPL.EXE` gyártó/típus rekordjaival. Az eredmény külön fájlba került: `catalogs/cupl32/gyartoi_tipusnevek.tsv`.

- 182 egyedi gyártó/típusnév sor szerepel benne, 45 különböző CUPL belső azonosítóhoz.
- Minden sor megőrzi a CUPLC-beli belsőazonosító–kanonikus típusnév pár és az MCUPL-beli gyártó/típus rekord fájlon belüli hexadecimális pozícióját.
- A `közvetlen névegyezés` azt jelenti, hogy az MCUPL gyártói rekord típusneve azonos a CUPLC kanonikus típusnevével (a kis-/nagybetű eltérés figyelmen kívül hagyásával). A `gyártói előtag normalizálása` a gyártó által használt névelőtag leválasztását jelöli, amely után a maradék típuscsalád a CUPLC közvetlen táblájának típusnevével egyezik.
- A jegyzék csak azokat a kapcsolatokat tartalmazza, amelyek ezzel a szabályrendszerrel egyértelműen visszavezethetők a CUPLC táblájára. Nem tartalmazza a bizonytalan, eltérő családjelölésű neveket. Példák a nyitva hagyott jelöltekre: `SPL20XC8`, `SPL16LC8`, `PEEL22CV10`, `PEEL22CV10Z`, illetve a GAL/PALCE családok, amelyekhez a CUPLC-ben nincs megfelelő közvetlen token–típusnév pár.
- Az MCUPL-ben a `F16RP6` és a `RAL16RP6` rekord kétszer is előfordul. A külön jegyzékben a duplikált gyártó/típus sorokat egyszer tartottam meg, az első előfordulás forráseltolásával.
- A 182 soros aliasjegyzék nem osztja szét a gyártói neveket a `lcc`/ `mlcc` csomagváltozatok között. A megfeleltetés a CUPL belső családazonosítójának szintjén érvényes; a konkrét tokváltozat és rendelési kód későbbi munkafázis.

A fő `tamogatott_eszközök.tsv` továbbra is 310 soros és háromoszlopos. A `CUPLC.EXE` közvetlen táblája alapján három típusmegnevezés javult benne: `p1020p8 → PAL10H20P8`, `p1020g8 → PAL10H20G8`, `p14r21 → PMS14R21`. A gyártói aliasok külön fájlban maradnak. A `p1020p8lcc` és `p1020g8lcc` csomagváltozatok típusneveit ugyanezekhez az alapazonosítókhoz igazítottam (`PAL10H20P8`, illetve `PAL10H20G8`), hogy az LCC-sorok ne őrizzék meg a korábbi hibás alakokat.


### Külön kezelt családszintű jelöltek

A közvetlen CUPLC-kereszttáblával nem rendelkező belső azonosítókra külön, nem végleges jelöltjegyzék készült: `catalogs/cupl32/gyartoi_tipusnevek_jeloltek.tsv`.

- 171 jelölt gyártó/típusnév sor, 115 különböző további alap (nem `lcc`/`mlcc`) belső azonosítóhoz. A jelöltek gyártói előtag-normalizálásból, illetve kézi család-/funkcióegyezésből származnak; a célzott MCUPL-ellenőrzés során három további jelölt kapcsolat került be: `pc220` → Intel `85C220`, `pc508` → Intel `85C508`, valamint `plx448` → PLX `PLX448`.
- A jelöltek a gyártói típusnév ismert előtagjának normalizálásával és a fő TSV típuscsalád-megnevezésével való egyezéssel készültek. Minden sor egyértelműen jelöltként van megjelölve, és tartalmazza az MCUPL forrásbeli eltolását.
- Ezek nem kerültek át a `gyartoi_tipusnevek.tsv` ellenőrzött jegyzékbe. Külön ellenőrzés szükséges hozzájuk, mert a `CUPLC.EXE` nem ad hozzájuk közvetlen belsőazonosító–típusnév párt.
- A 206 különböző, `lcc`/`mlcc` végződés nélküli alapazonosítóból 45-öt fed le a közvetlen CUPLC-tábla és az ellenőrzött aliasjegyzék, további 115 szerepel a jelöltjegyzékben; 46 alapazonosítóhoz még nincs felvett gyártói megfeleltetés. A 104 `lcc`/`mlcc` csomagváltozatot nem osztottam szét külön gyártói típusnevekre.

A két jegyzéket szándékosan külön tartom: a megerősített családszintű kapcsolat nem keveredik a további vizsgálatot igénylő jelöltekkel.


A kézi jelöltek között különösen óvatosan kezelendő a `p1020eg8` és `p1020ev8`: az MCUPL gyártói táblája `AMPAL10H20EG8` és `AMPAL10H20EV8` neveket tartalmaz, miközben a jelenlegi alapjegyzék `PAL1020EG8` és `PAL1020EV8` alakot használ. Ezeket a fő TSV-ben nem javítottam automatikusan; a jelöltfájlban névstruktúra-eltérésként szerepelnek. Ugyanígy jelölt, nem végleges kapcsolat a `PAL1012C4A` és a `p1012c4`, illetve az A-végződésű `p20rp...a`/`p22p10a` célok és a végződés nélküli AMD/MMI nevek között.

## A még le nem fedett belső azonosítók célzott ellenőrzése

A külső kutatás megkezdésekor fennmaradt 46 alapazonosítót korábban már összevetettem a CUPL 3.2 `MCUPL.EXE` binárisával. A vizsgálat elkülönítette a Device Selection Guide menüjében szereplő belső/családneveket a külön gyártó–típus rekordoktól: a menüben látható név önmagában nem gyártói alias.

Három új kapcsolat került a külön jelöltjegyzékbe:

- `pc220` – a menü belső neve `PC220`; a gyártói rekordtáblában Intel `85C220` szerepel (MCUPL-eltolás: `0x11924`). A közös 220-as családkód erős kapcsolat, de az eltérő gyártói típusjelölés miatt jelölt marad.
- `pc508` – a menü belső neve `PC508`; a gyártói rekordtáblában Intel `85C508` szerepel (eltolás: `0x1193a`). Ugyanilyen okból jelölt.
- `plx448` – a menüben `PLX448`, a gyártói rekordban PLX `PLX448` szerepel (eltolás: `0x11958`). A név egyezik, de a CUPLC közvetlen token–típusnév táblája nem tartalmazza ezt az azonosítót, ezért ez is a jelöltfájlban marad.

A 46-os kezdeti nyitott csoporthoz a vizsgált MCUPL-forrás önmagában nem adott olyan egyértelmű gyártói rekordot, amelyet a korábbi szabályok szerint hozzá lehetett volna rendelni; ezért indult el a külön külső dokumentumkutatás. Különösen az `EP312/EP324`, az `F...` családváltozatok, a `GAL...MA/MS/S` változatok és a PAL `...V/H` változatok menübejegyzései nem tekinthetők önmagukban gyártói típusnév-bizonyítéknak. Ezeket nem kötöttem automatikusan más családok aliasaihoz.

A három új sor az akkori MCUPL-alapú jelöltjegyzékbe került. Ez a korábbi, külső dokumentumkutatás előtti állapotot rögzíti; a későbbi, külön forrású megfeleltetéseket a `gyartoi_tipusnevek_kulso_bizonyitek.tsv` tartalmazza. A 104 LCC/MLCC csomagváltozat kezelése változatlan.


## Külső elsődleges dokumentumokkal igazolt GAL-megfeleltetések

A CUPL 3.2 csomagon kívüli, de közvetlenül a CUPL eszközneveit tárgyaló korabeli gyártói dokumentumokkal néhány korábban jelölt GAL-kapcsolat egyértelművé vált. Ezeket külön fájlba rögzítettem: `gyartoi_tipusnevek_kulso_bizonyitek.tsv`. Nem kevertem őket a CUPLC.EXE-alapú, 45 közvetlen belső párt tartalmazó aliasjegyzékbe, mert más bizonyítékláncon alapulnak.

- A Lattice GAL16V8 adatlapjának „Compiler Device Types by OLMC Mode” táblázata a CUPL fordítóhoz név szerint rendeli a `G16V8MS` (registered), `G16V8MA` (complex), `G16V8AS` (simple) és `G16V8` (auto) alakokat. A CUPL32 `0.LST` és az MCUPL menü alapján a `g16v8`, `g16v8ma` és `g16v8ms` belső azonosítók pontosan megfelelnek a táblázatban szereplő első, második és negyedik névnek. Ezért a `g16v8ma` és `g16v8ms` most már külső, közvetlen CUPL-módnév-bizonyítékkal alátámasztott; a `g16v8s` nem lett automatikusan azonosítva a `G16V8AS` alakkal.
- A Lattice GAL20V8 adatlapjának megfelelő táblázata a `G20V8MS`, `G20V8MA`, `G20V8AS` és `G20V8` CUPL-neveket rendeli a GAL20V8 családhoz. Ennek alapján a `g20v8ma` és `g20v8ms` megfeleltetés igazolt; a `g20v8s` és a `G20V8AS` azonosságát külön bizonyíték nélkül nem állítom.
- Az SGS-Thomson 1988-as GAL-termék kézikönyve a fizikai eszközt `GAL16Z8` néven írja le, és a fejlesztőeszközök táblázatában a CUPL V2.15-öt is felsorolja. A CUPL32 saját MCUPL eszközválasztó menüjében `G16Z8` szerepel, ami egyezik a `CUPL.DL` `g16z8` belső azonosítójával. Ez alátámasztja a `g16z8` → SGS-Thomson `GAL16Z8` kapcsolatot. A `g16z8ma`, `g16z8ms` és `g16z8s` változatok fizikai GAL16Z8 eszközhöz rendelését később a 24 lábú célazonosítók és a CUPL V2.15 támogatási adat alapján külön is alátámasztottam; ezek most már szerepelnek a bizonyított külső megfeleltetések között.

A fenti források a gyártói típuscsalád és a CUPL fordítóeszköz-nevek közötti kapcsolatot bizonyítják; rendelési kódot, tokozási változatot vagy sebességfokozatot nem. A három módkódos GAL16V8/GAL20V8 kapcsolat, valamint az alap GAL16Z8-kapcsolat ezért külön, külső bizonyítékú fájlban szerepel, és nem módosítja a 310 soros alap eszközlistát.

A dokumentációs könyvtár további ellenőrzése során a `DOK/DEMO.CDT`, `LEV1.CDT`–`LEV5.CDT`, `SDS.CDT` és a hozzájuk tartozó `.COD` állományok a CUPL Programmable Logic User's Guide összeállított képernyő-/súgóadatainak bizonyultak. A szöveges tartalomban nem találtam belsőazonosító–gyártói típusnév megfeleltetést. A `DOK/README` a `PLUG` program futtatását írja le; ez a dokumentációs felület nem további eszközadatbázis.

A CUPL32 MCUPL Device Selection Guide menüje ugyanakkor családcsoportokat is megnevez: FPLA Series, FPLS Series, FPSG Series, továbbá külön MISC blokkot. Ez segít a rövid F-azonosítók csoportosításában, de a menübejegyzés önmagában nem gyártói típusnév, ezért a fennmaradó F-családtagokat nem emeltem át megerősített aliasnak.


## FPLA/FPLS megfeleltetések – 1990-es gyártói eszközlista

A 46 nyitott azonosító célzott külső vizsgálata során előkerült az Intertek, Inc. 1990. október 15-i **SUPER-EX PROGRAMMER – Programming Device List** dokumentuma. A Signetics gyártói fejezet külön oszlopban adja meg a gyártót, az eredeti eszköznevet és az architektúrakódot. A következő kód–név párok szerepelnek benne: `F100 → PLS100`, `F103 → PLS103`, `F151 → PLS151`, `F155 → PLS155`, `F157 → PLS157`, `F159 → PLS159 / PLS159A`, `F161 → PLS161`, `F162 → PLS162`, `F163 → PLS163`, `F179 → PLS179`, valamint `F473 → PLC473 / PLHS473`.

Ezek a rövid F-kódok a CUPL32 `0.LST` belső azonosítóival és az MCUPL eszközválasztó menüjében szereplő FPLA/FPLS családnevekkel egyeznek. Ez a programozói lista nem CUPL-forrás és nem használom fejlesztőkörnyezetként; kizárólag korabeli gyártó–eszköz–architektúra kereszttáblaként szolgál a már CUPL32-ben meglévő célokhoz. A célazonosítókat nem bővíti, és nem bizonyít JED-generálási képességet – azt továbbra is a CUPL32 saját forrásai igazolják.

A `F159 → Signetics PLS159` kapcsolatot a Signetics 1987/1988-as gyártói adatlapja is megerősíti. A `F473` kapcsolatot a Signetics 1988-as PLC473 adatlap és a Data I/O 1991-es eszköztáblája is megerősíti.

A 46-os kezdeti nyitott csoportból eddig **25 belső azonosítóhoz** került dokumentált gyártói típusnév: 11 F-családtaghoz, 2 EP-típushoz, 1 MegaPAL-típushoz, 8 GAL-módváltozathoz és 3 F18V8Z-módváltozathoz: `f100`, `f103`, `f151`, `f155`, `f157`, `f159`, `f161`, `f162`, `f163`, `f179`, `f473`, `ep312`, `ep324`, `p64r32pga`, `g16v8ma`, `g16v8ms`, `g16v8s`, `g20v8ma`, `g20v8ms`, `f18v8z`, `f18v8zd`, `f18v8zs`, `g16z8ma`, `g16z8ms`, `g16z8s`. A korábbi GAL-kutatással együtt a mostani kutatási körben 25, a kezdeti 46-os csoportba tartozó azonosítóhoz került külső forrású bizonyíték. A fennmaradó nyitott halmaz jelenlegi mérete **21**; a 21 elemű nyitott listát az eredeti 46 alapazonosító és a 25 feloldott azonosító halmazkülönbségeként számoltam. A teljes, forrásmegjelöléses lista a `gyartoi_tipusnevek_kulso_bizonyitek.tsv` fájlban található.


A korábban rögzített 46 nyitott azonosítóból 25 dokumentált megfeleltetés kivonása után fennmaradó, 21 elemes nyitott halmaz:
`f16v8`, `f16v8d`, `f16v8s`, `f20v8`, `f20v8d`, `f20v8s`, `f22v8z`, `f22v8zd`, `f22v8zs`, `f405`, `g20v8s`, `p10p8v`, `p12p6v`, `p14p4v`, `p16p2v`, `p16p8h`, `p16p8v`, `p16rp4v`, `p16rp6v`, `p16rp8v`, `pa7024`.


## Talált, de a CUPL32-bizonyítékhiány miatt nyitva hagyott kapcsolatok

- **`f405`**: a CUPL32 MCUPL menüje az F405-öt az FPLS csoportban sorolja. A Signetics 1989-es PLD Data Manual a PLS405-öt dokumentálja; a Philips Semiconductors 1993-as PLUS405-55 adatlapja pedig kifejezetten CUPL-támogatást jelez a 16×64×8 architektúrához. A CUPL32 `0.LST` F405 sora 28 lábat és 64 ptermet ad, ami illeszkedik a PLUS405-55 28 lábú, 16×64×8 eszközhöz. A programozói lista F405→PLS405 kapcsolatot is közöl, de egyik külső dokumentum sem nevezi meg közvetlenül a CUPL32 `f405` tokent a PLUS405-55 mellett. Ezért mindkét gyártói név jelölt marad, nem igazolt alias.
- **`g16v8s`**: az SGS-Thomson 1988-as GAL kézikönyvében van egy CUPL 2.11b JEDEC-példa, amelynek eszközmezője `g16v8s`, a vállalatmező pedig SGS-THOMSON Microelectronics; a példa 20 lábú GAL16V8-hoz tartozik. Ez korábbi CUPL-kiadásból származó, de közvetlen gyártói dokumentációs kapcsolat. Mivel a CUPL32 3.2 saját `0.LST` jegyzékében ugyanez a belső azonosító szerepel, a két bizonyíték együtt elegendő a SGS-Thomson GAL16V8 megfeleltetés felvételéhez.
- **`g20v8s`**: A Lattice 1991-es GAL20V8 táblázata a simple módra `G20V8AS` alakot ad, nem `G20V8S`-t; a két írásmódot nem normalizáltam automatikusan.

A Lattice 1991-es **GAL Data Book** eredeti gyártói példánya pontosítja ezt a különbséget: a GAL20V8A/B compiler-táblázatában a CUPL módnevei `G20V8MS` (registered), `G20V8MA` (complex), `G20V8AS` (simple) és `G20V8` (auto select). Az `ispGAL16Z8` külön táblázata viszont `G16V8MS`, `G16V8MA`, `G16V8S` és `G16V8` alakokat ad, továbbá kifejezetten kimondja, hogy az ispGAL16Z8 GAL16V8-ként kezelhető és GAL16V8 JEDEC-fájlokkal programozható. Ez fontos gyártói compiler-mnemonic bizonyíték, de nem ad `G20V8S` alakot, és nem köti a CUPL32 `g20v8s` vagy `g16z8s` belső tokeneket a Lattice típusaihoz. A 1999-es EPE-példa a `g20v8s` Device mezőt és a fizikai GAL20V8 alkatrészt együtt mutatja, de a fordítóverziót/gyártót nem azonosítja. Az Atmel ATF20V8B saját adatlapja a CUPL módneveket `G20V8MS`, `G20V8MA`, `G20V8` és `G20V8A` alakban sorolja fel; `G20V8S` nincs a táblázatban. Ezért a korábbi Atmel `ATF20V8B` jelöltet visszavontam. A `g20v8s` továbbra is nyitott, a Lattice `ispGAL16Z8` kapcsolat pedig csak jelölt; a 21-es nyitott darabszám nem változik. Források: [Lattice GAL Data Book (1991), GAL20V8 compiler support, 2-27. oldal](https://bitsavers.trailing-edge.com/components/latticeSemiconductor/_dataBooks/1991_Lattice_GAL_Data_Book.pdf#page=27); [ugyanott, ispGAL16Z8 compiler device types, 2-123. oldal](https://bitsavers.trailing-edge.com/components/latticeSemiconductor/_dataBooks/1991_Lattice_GAL_Data_Book.pdf#page=123); [Praktyczny Elektronik 6/99, OSCYLO4](https://www.zanotowane.pl/1013/9334/); [Atmel ATF20V8B datasheet, Compiler Mode Selection, 6. oldal](https://pf.unikeyic.com/datasheet/0c/17/88d6/0c/13066a92fb843411314386065d2dc1bb.pdf#page=7).
- **`g16z8ma`, `g16z8ms`, `g16z8s`**: a fizikai SGS GAL16Z8 alias már igazolt a három 24 lábú CUPL32 módváltozathoz. A Lattice `ispGAL16Z8` változat továbbra is csak jelölt, mert a gyártói kézikönyv `G16V8MA/MS/S` módneveket ad, nem `G16Z8MA/MS/S` alakot.
- **P-család, V/H végződések**: a korabeli Data I/O eszköztáblákban szerepelnek hasonló P16P8/P16RP4 eszköznevek és VLSI/Harris gyártói termékek, de a CUPL32 belső azonosítók `...h`/`...v` végződésének közvetlen feloldását nem találtam. A puszta alapszám-egyezés nem elegendő a megfeleltetéshez.

Ezeket a találatokat nem számoltam a 25 igazolt belsőazonosító-megfeleltetés közé; a nyitott halmaz továbbra is 21 elem.


### Altera EP312/EP324

Az Altera 1995-ös **EP312 & EP324 Classic EPLDs** adatlapja a két eszköz pontos típusnevét és különálló architektúráját ismerteti, majd a támogatott külső logikai fordítók között kifejezetten felsorolja a CUPL-t. Mivel a CUPL32 `0.LST` belső azonosítói `ep312` és `ep324`, a típusnév-egyezés és a CUPL-kompatibilitás együtt elégséges a két külső megfeleltetés rögzítéséhez. A forrás nem állítja, hogy kifejezetten a 3.2-es kiadást tesztelték; a CUPL32 saját listájában való jelenlét igazolja, hogy ez a két cél a vizsgált 3.2-es környezetben is szerepel.


### ICT/Gould PA7024

A CUPL32 `pa7024` belső azonosítója és a gyártói PA7024 terméknév szövege egyezik, de a JEDEC-kimenethez szükséges technikai kapcsolat nem bizonyított. Az ICT 1993/1994-es PEEL Products Data Book a PA7024-hez CUPL-to-PEEL Advanced Fittert dokumentál; a fitter leírása kifejezetten CUPL 4.4 vagy újabb verziót követel. Ezért a CUPL 3.2 környezet PA7024-re történő JED-előállítását nem tekintem igazoltnak. A korábbi Gould AMI adatlap ugyanazt a fizikai PA7024 terméket dokumentálja, de a verziókorlátot nem oldja fel. A két gyártói név most a külső jelöltek fájlban szerepel, a `pa7024` pedig visszakerült a nyitott azonosítók közé.


### MMI PAL64R32 – 88 lábú PGA-változat

A korábban nyitva hagyott `p64r32pga` esetében most már a gyártói csomagadat is előkerült. Az 1985-ös Monolithic Memories LSI Databook a PAL64R32 eszközt 84 lábú LCC és 88 lábú PGA kivitelben dokumentálja. A CUPL32 `0.LST` azonosítója kifejezetten `p64r32pga`, és 88 lábat jelez; ez a gyártói adatkönyvvel együtt közvetlenül feloldja a korábbi csomagváltozat-bizonytalanságot. Az MMI, illetve a CUPL32 MCUPL-táblában megjelenő AMD/MMI gyártómegnevezést külön sorban rögzítettem.


A `g16v8s` korábban nyitva hagyott kapcsolatát a fenti történeti CUPL-bizonyíték alapján most feloldottam. Ez az azonosító így már nem szerepel a 21 elemű nyitott listában.


### Külső P-család device-file jelöltek – még nem feloldott kapcsolatok

A Data I/O 1991-es Wall Chart CMOS PLD táblázata több olyan gyártói eszközt sorol fel, amelynek device-file kódja azonos a CUPL32 belső token alapszavával:
- VLSI: `P10P8`, `P14P4`, `P16P2`, `P16P8`, `P16RP4`, `P16RP6`, `P16RP8`.
- Harris: `16LC8L` és `16RC8L`, mindkettőhöz `P16P8` device-file kóddal.

Ezeket a lehetséges kapcsolatokat a `gyartoi_tipusnevek_kulso_jeloltek.tsv` fájlban rögzítettem. A CUPL32 azonosítók `...v` és `...h` végződésének jelentését azonban a Data I/O táblázat nem fejti meg, és a táblázat nem CUPL32-forrás. Ezért a jelölteket nem vettem át a bizonyított megfeleltetések közé, és a 21-es nyitott darabszámot sem csökkentettem. A `p12p6v`-hez nem találtam egyező P12P6 device-file sort; a táblázatban P12P8 szerepel, ezért nem vettem fel jelöltként.


### Külső kutatási fájlok állapota

- `gyartoi_tipusnevek_kulso_bizonyitek.tsv`: 42 gyártói típusnév-sor, 29 különböző CUPL32 belső azonosító; ezek közül 25 szerepel az eredeti 46-os nyitott csoportban, további 4 alapazonosító (G16V8, G20V8, G16Z8, F105) a megfeleltetések kontextusához került be.
- `gyartoi_tipusnevek_kulso_jeloltek.tsv`: 33 jelöltsor, 29 belső azonosító. A `g20v8s` → Atmel `ATF20V8B` jelöltet visszavontam, mert az Atmel módlistája nem tartalmaz `G20V8S` nevet; külön Lattice GAL20V8A/B jelölt szerepel, mert a Lattice a CUPL simple módot `G20V8AS` néven dokumentálja. Emellett a Lattice 1991-es compiler-support mátrixa öt további családjelöltet támaszt alá: `g18v10` → GAL18V10, `g20ra10` → GAL20RA10, `g22v10` → GAL22V10/B, `g26cv12` → GAL26CV12 és `g6001` → GAL6001; ehhez külön SGS-Thomson GAL6001 jelölt is szerepel egy CUPL 4.0a példából, de ez nem CUPL32-bizonyíték. Ezekhez nincs belső CUPL32-tokenes crosswalk, ezért jelöltek maradnak. A jelöltfájlban szereplő belső azonosító részben átfedhet a bizonyított fájllal, ha egy másik gyártó vagy másik fizikai modell kapcsolata még csak jelölt (például `f159` alternatív 82S-változata, illetve a SGS GAL16Z8 mellett vizsgált Lattice ispGAL16Z8).


### CUPL 3.2b közvetlen F155 → 82S155 bizonyíték

Lesley Bissland 1996-os, a Glasgow-i Egyetemen készült doktori értekezésének WAITGEN példája közvetlenül feloldja az `f155` → Signetics `82S155` kapcsolatot. A bemutatott CUPL-forrás `Device F155` sort tartalmaz, és az `Allowable Target Device Types` megjegyzés kifejezetten `PAL16R4, 82S155` célokat sorol fel. Az értekezés 2.2.4.3 fejezete ugyanennek a tervnek a JEDEC-kimenetét is közli: a fejléc `CUPL 3.2b`, `Device f155`, `Library DLIB-h-25-14`; a JED-adatok között `QP20` és `QF2108` szerepel. Ez közvetlen, tényleges CUPL 3.2b fordítási bizonyíték, nem puszta architektúrakód-egyezés. A `82S155` alias ezért átkerült a bizonyított fájlba; a külön `PLS155` megfeleltetés változatlanul megmarad. Forrás: [Bissland, *Hardware and Software Aspects of Parallel Computing*, PhD thesis, University of Glasgow, 1996, 2.2.4.1 és 2.2.4.3, 53. és 61. oldal](https://theses.gla.ac.uk/3953/1/1996BisslandPhD.pdf#page=76); [Signetics 1981 Integrated Fuse Logic, 82S154–159 FPLS adatlap, 75–88. oldal](https://www.bitsavers.org/components/signetics/_dataBooks/1981_Integrated_Fuse_Logic.pdf.pdf#page=85).


### A CUPL32 saját EXAMPLES könyvtárának célmegnevezései

A teljes `apps_extracted/CUPL/EXAMPLES` könyvtár `.PLD` fájljait is átvizsgáltam. Ezekben a `Device` mező és az `Allowable Target Device Types` megjegyzés közvetlen belső ID–célmegnevezés kapcsolatot ad:
- `KEYBOARD.PLD`: `Device F100` → `Signetics 82S100`.
- `DECADE.PLD`: `Device f157` → `82S157`; a Signetics 1981-es adatkönyve a 82S157-et saját FPLS eszközként sorolja fel.
- `BUSARB.PLD`: `Device f105` → `82S105`; a Signetics adatkönyv ezt is saját FPLS eszközként azonosítja. Ez az ID nem volt része a kezdeti 46-os nyitott csoportnak.

A 82S100 és 82S157 további gyártói aliasokként bekerültek a külső bizonyítékfájlba. Ezek a CUPL32 saját példafájljain alapulnak, tehát erősebbek a külső programozói listából származó puszta architektúrakód-egyezésnél. A `.PLD` fájlok `Company` mezője a példát készítő tervező/cég adata, nem feltétlenül a chip gyártója; ezért a gyártói típust az `Allowable Target Device Types` megjegyzésből vettem.


Az `EXAMPLES.ARC` archívum 65 bejegyzését fejlécszinten összevetettem az `EXAMPLES/` kibontott könyvtárával: a két fájlnévhalmaz pontosan egyezik (65/65, hiányzó és többlet nincs). A 30 körüli `.PLD` és `.SI` példafájlban külön átnéztem a `Device`, `Company` és `Allowable Target Device Types` mezőket; a fenti három közvetlen F100/F105/F157 megfeleltetésen kívül nem került elő új, a kezdeti 46-os nyitott csoportba tartozó közvetlen belső ID–gyártói típusnév kapcsolat.


Az Atmel 1990-es évekbeli szoftvertámogatási táblázata CUPL 3.0 támogatást jelez az ATF16V8B és ATF20V8B eszközökhöz, de a gyártói adatlapok a CUPL módneveket `G16V8...` és `G20V8...` alakban adják meg. Ezért az előzetes `f16v8`→ATF16V8B és `f20v8`→ATF20V8B jelölteket visszavontam: a hasonló alapszám önmagában nem elegendő, és a CUPL32 belső azonosító nem egyezik a gyártói adatlap CUPL-mnemonicjával.


A CUPL32 példákban szereplő `WAITGEN.PLD` (PAL16R4, 82S155) és `SHFTCNT4.PLD` (82S159) további Signetics FPLS-típusneveket adnak. Mivel az első fájl belső Device mezője `P16R4`, a másodikban pedig nincs Device mező, a `f155`/`f159` kapcsolatok nem közvetlenek; ezért a 82S155 és 82S159 nevek csak külső jelöltként szerepelnek, nem csökkentik a nyitott 21-es halmazt.


### Atmel ATF16V8B és ATF20V8B – gyártónként eltérő CUPL módnevek

Az Atmel saját ATF16V8B adatlapja a CUPL fordítóhoz név szerint rendeli a `G16V8MS` (Registered), `G16V8MA` (Complex), `G16V8AS` (Simple) és `G16V8` (Auto Select) módokat. Ez közvetlenül alátámasztja az Atmel `ATF16V8B` aliasokat a CUPL32 `g16v8ma`, `g16v8ms` és `g16v8` azonosítókhoz.

Az Atmel ATF20V8B adatlapján a CUPL-módnevek eltérnek: `G20V8MS` (Registered), `G20V8MA` (Complex), `G20V8` (Simple), `G20V8A` (Auto Select). Ez alátámasztja az Atmel `ATF20V8B` aliasokat a `g20v8ms`, `g20v8ma` és `g20v8` azonosítókhoz. A Lattice GAL20V8 adatlapja ezzel szemben a Simple módra `G20V8AS`, az Auto Selectre `G20V8` alakot ad. Ezért a `g20v8s` belső azonosítót nem normalizáltam automatikusan sem `G20V8`, sem `G20V8AS` alakra.


### Signetics F18V8Z / PLC18V8Z

A 1991-es gyártói PLD Data Handbook a `PLC18V8Z` eszköz támogatott fejlesztőrendszerei között kifejezetten felsorolja a CUPL-t. A CUPL32 belső listájában szereplő `f18v8z` azonosító azonos 18V8Z architektúrát jelöl, ezért a `PLC18V8Z` alias bekerült a külső bizonyítékfájlba. A `f18v8zd` és `f18v8zs` változatokat is ugyanahhoz a fizikai PLC18V8Z típushoz rendeltem: a gyártói adatlap egyetlen fizikai modellt dokumentál, a CUPL32 célok pedig azonos 20 lábú architektúrák. A D/S végződés pontos módjelentése ettől még nyitott marad.


A `f22v8z`, `f22v8zd`, `f22v8zs` csoporthoz a későbbi Philips/Signetics eszközlistákban megtaláltam a `PLC22V8Z` terméket. A CUPL32-ben igazolt `f18v8z` → `PLC18V8Z` kapcsolat hasonló névmintát mutat, de a 22V8Z-re nem találtam közvetlen CUPL-támogatási táblát. Ezért a három F22V8Z kapcsolat csak jelölt, a 22-es nyitott darabszám változatlan.


A `f16v8`/`f20v8` családnál most erős, de még nem közvetlen kapcsolatjelöltek kerültek elő: a Signetics 1989-es gyártói adatkönyve dokumentálja a `PLC16V8` és `PLC20V8` eszközöket, a CUPL32 belső listája pedig `F16V8` és `F20V8` azonosítókat tartalmaz. A már igazolt `f18v8z` → `PLC18V8Z` kapcsolat ugyanebbe az FxxV8Z/PLCxxV8Z mintába illeszkedik. A `f16v8d/s` és `f20v8d/s` módváltozatok pontos jelentése továbbra sem ismert, ezért mind a hat kapcsolat csak jelölt.


A `g16z8ma/ms/s` változatokhoz a Lattice 1991-es GAL Data Book további, de nem közvetlen nyomot ad: az `ispGAL16Z8` a GAL16V8 JEDEC-fájllal programozható, a CUPL módnevek pedig `G16V8MA/MS/S`. A CUPL32 belső azonosítók viszont `G16Z8MA/MS/S` alakúak, ezért ezeket a Lattice GAL16Z8-hoz csak jelöltként rögzítettem; a Z8 token eltérését nem normalizáltam.


A `g16z8ma/ms/s` módváltozatok fizikai SGS GAL16Z8 megfeleltetését felvettem a bizonyított fájlba: a gyártói kézikönyv a GAL16Z8-at 24 lábú eszközként írja le, CUPL V2.15 támogatással, a CUPL32 célazonosítók pedig ugyancsak 24 lábúak. A különböző MA/MS/S belső módok ugyanahhoz a fizikai típushoz tartoznak. A Lattice `ispGAL16Z8` külön jelölt maradt.


## A CUPL 3.2 belső súgóanyagának kiegészítő ellenőrzése

A `apps_extracted/CUPL/DOK/` könyvtár nyolc `.CDT` dokumentum-/súgóállományát (DEMO, LEV1–LEV5, MAIN, SDS) külön is átvizsgáltam a korábban nyitva maradt belső azonosítók és a gyártói célnevek szempontjából.

- A LEV3 a 82S105 logikai szekvenszert általános példaként említi, a LEV4 pedig PAL20X4/PAL20X8/PAL20X10 példákat mutat. Ezek nem adnak új, a kezdeti 46-os nyitott csoportba tartozó belső ID–gyártói típusnév kereszttáblát.
- Az SDS súgóanyag indexében szerepel a 82S155, de ez önmagában nem kapcsolja a típust a CUPL32 `f155` belső azonosítójához. A `WAITGEN.PLD` példában a Device mező `P16R4`, ezért a 82S155–`f155` kapcsolat továbbra is csak jelölt.
- A többi vizsgált súgóanyagban nem találtam új, közvetlen kapcsolatot a fennmaradó 21 nyitott azonosítóhoz.

A külső elsődleges dokumentumok célzott újraellenőrzése sem adott új, közvetlen CUPL32-megfeleltetést:

- A Signetics 1989-es PLD Data Manual külön dokumentálja a PLC16V8 és PLC20V8 eszközöket, és PAL-eszközökhöz kimenet-/lábkonfigurációs kereszttáblákat közöl. Ez a gyártói termékek létezését és PAL-emulációs viselkedését igazolja, de nem kapcsolja a CUPL32 `f16v8` vagy `f20v8` belső azonosítóját ezekhez a modellekhez. Ezért a hat F16V8/F20V8 cél nyitott marad.
- A Lattice GAL20V8 adatlapja a CUPL-módneveket pontosan `G20V8MS` (registered), `G20V8MA` (complex), `G20V8AS` (simple) és `G20V8` (auto-select) alakban sorolja fel. A CUPL32 `g20v8s` azonosítója nem egyezik a dokumentált `G20V8AS` névvel; a különbséget nem normalizáltam, ezért ez a kapcsolat továbbra is nyitott.
- A Signetics 1989-es adatkönyve a PLS405-öt, a Philips Semiconductors 1993-as PLUS405-55 adatlapja pedig a 16×64×8 architektúrát dokumentálja, és kifejezetten kimondja, hogy a CUPL támogatja a PLUS405-55-öt. A CUPL32 `f405` sorának 28 láb/64 pterm adata ehhez illeszkedik. Mivel azonban a gyártói adatlap nem adja meg a CUPL32 belső `f405` tokent, a PLUS405-55 továbbra is erős, de nem közvetlenül bizonyított jelölt; a PLS405 kapcsolat is jelölt marad.
- A Data I/O 1991-es táblázat a VLSI P-család több hasonló eszközét és device-file kódját dokumentálja, de nem fejti meg a CUPL32 `...v`/`...h` tokenvégződéseket. A P-család jelöltkapcsolatai változatlanul nyitottak.

A `f405` jelöltet illetően egy további, későbbi Philips adatlapot is ellenőriztem: a PLUS405-37/-45 1996. november 12-i termékspecifikációja kifejezetten kijelenti, hogy az architektúrát az ABEL és a CUPL fejlesztőszoftverek is támogatják. Ez megerősíti, hogy a CUPL-támogatás nem csak a korábban vizsgált PLUS405-55 változatnál szerepel. A dokumentum azonban továbbra sem nevezi meg a CUPL32 `f405` belső azonosítót, ezért a PLUS405 család és az F405 közötti kapcsolat nem lép át a bizonyított kategóriába.

Forrás: [Philips Semiconductors PLUS405-37/-45, Product specification, 1996-11-12](https://dtsheet.com/doc/208786/philips-plus405-45n).

A fenti ellenőrzések egyike sem indokolta a bizonyított megfeleltetések vagy a nyitott ID-k számának módosítását; a 21 elemű nyitott azonosítóhalmaz változatlan. A PLUS405-37/-45 forrása csak a már meglévő `f405` jelölt bizonyítékjegyzékének forrásmezőjét egészíti ki.


### Új forráskritikai ellenőrzés: Signetics PLC16V8/PLC20V8 és a Data I/O 1991-es Wall Chart

A Signetics 1989-es PLD Data Manual PLC16V8 és PLC20V8 adatlapjait külön ellenőriztem. Mindkét gyártói leírás dokumentálja a konkrét eszközcsaládot, de a tervezéshez, szimulációhoz és programozáshoz a Signetics saját **AMAZE** szoftverét nevezi meg (PLC16V8: 3-6. oldal; PLC20V8: 3-46. oldal). A kézikönyv nem kapcsolja ezeket a termékeket a CUPL32 `f16v8` vagy `f20v8` belső azonosítójához, és CUPL32-támogatást sem állít. Ezért a `f16v8`/ `f20v8` → PLC16V8/PLC20V8 családszintű megfeleltetés továbbra is csak jelölt; a gyártói termékadatlap nem tekinthető CUPL32-kompatibilitási bizonyítéknak.

A Data I/O 1991-es Wall Chart táblázatának oszlopfejlécei külön felsorolják az ABEL-FPGA, ABEL, ABEL-PLD, PLDlink és PLDtest Plus szoftvereket, de **CUPL oszlop nincs benne**. A VLSI P10P8, P14P4, P16P2, P16P8 és P16RP-családoknál a táblázatban látható `3.2` verzió az ABEL-PLD oszlophoz tartozik, nem CUPL-hez. A táblázat így a VLSI eszközök és device-file kódok létezését alátámasztja, de a CUPL32 belső `p...v` azonosítókhoz nem ad CUPL-kapcsolatot. A P-család összes ilyen egyezése jelölt marad; a másik fejlesztőkörnyezet támogatási adatait nem emelem át CUPL32-bizonyítékként.

Források: [Signetics PLD Data Manual (1989), PLC16V8/PLC20V8](https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf); [Data I/O 1991 Wall Chart, CMOS PLDs](https://ftpmirror.your.org/pub/misc/bitsavers/test_equipment/dataIO/wall_chart/1991_DIO_Wall_Chart.pdf).


### Új külső jelölt: `g20v8s` és az ATF20V8B

Egy 1999. júniusi magyar szaklap (Praktyczny Elektronik 6/99, OSCYLO4 projekt) ugyanazon cikkben GAL20V8 eszközt nevez meg az alkatrészjegyzékben, és a hozzá közölt CUPL forrásprogram `Device g20v8s;` sort tartalmazza. A program fejlécének dátuma 1999. április 3. Ez független, valós felhasználási példa arra, hogy a `g20v8s` token GAL20V8 fizikai eszközzel együtt fordult elő.

Egy külön, Atmel WinCUPL 5.0-hoz készült CUPL Programmers Reference Guide az ATF20V8B eszköz Device Selection adatlapján a `g20v8a` mnemonicot mutatja, és a kapcsolódó mnemonicok között felsorolja a `g20v8s` alakot is. Ezért az Atmel ATF20V8B bekerült a külső jelöltek közé a `g20v8s` azonosító lehetséges gyártói kapcsolatának vizsgálati irányaként.

A két dokumentum együtt sem bizonyítja közvetlenül a CUPL 3.2 megfeleltetést: a szaklapcikk nem nevezi meg a GAL20V8 gyártóját vagy a fordító pontos verzióját, az Atmel útmutató pedig WinCUPL 5.0-ra vonatkozik. A jelöltet ezért nem emeltem át a bizonyított fájlba, és a nyitott 21-es azonosítóhalmaz változatlan.

Források: [Praktyczny Elektronik 6/99 – OSCYLO4 projekt](https://www.zanotowane.pl/1013/9334/); [Atmel WinCUPL 5.0 CUPL Programmers Reference Guide](https://www.scribd.com/document/264879735/CUPL-Reference), Device Selection, 140. oldal.


### Későbbi CUPL 4.0 példa – nem használható CUPL32-megfeleltetésként

Az *Elektronika Praktyczna* 1994/4. számának „Dekoder 12-znakowej klawiatury” cikke GAL20V8 és Signetics–Philips PLC20V8 fizikai eszközöket említ, és a PLC20V8-at a GAL20V8 funkcionális megfelelőjeként írja le. A cikkben közölt szimulációs kimenet fejlécében azonban a fájlútvonal kifejezetten `C:\\CUPL40\\KB_DEC.SI` (a PDF 65. oldalán), ezért ez a példa CUPL 4.0-hoz kötődik, nem a vizsgált CUPL 3.2-höz.

A cikk hasznos történeti adat a GAL20V8/PLC20V8 fizikai eszközök és a későbbi CUPL-verzió használata szempontjából, de nem bizonyítja, hogy a CUPL32 `f20v8`, `f20v8d` vagy `f20v8s` belső azonosító melyik gyártó termékére mutat. Nem emeltem át a CUPL32 bizonyított megfeleltetései közé, és a nyitott azonosítók száma nem változik.

Forrás: [Elektronika Praktyczna 4/94 – Dekoder 12-znakowej klawiatury](https://ep.com.pl/files/7306.pdf), különösen a 65. oldal (a szimulációs kimenet CUPL40 útvonala), valamint a 64–65. oldal (GAL20V8/PLC20V8 leírása).


### Signetics 1990: a CUPL-támogatás termékcsaládhoz kötött, nem általános

A Signetics 1990-es PLD Data Handbook 16. sorozatú **PLUS16XX** eszközök (PLUS16L8D/PLUS16R4D/PLUS16R6D/PLUS16R8D) programozási táblázatában a Logical Devices **CUPL Software Rev. 1.01 and later** szerepel. A 20. sorozatú **PLUS20XX** táblázat ugyanezt a CUPL-verziót nevezi meg. Ez gyártói bizonyíték arra, hogy ezekhez a PLUS-termékcsaládokhoz volt CUPL-támogatás.

A táblázat azonban nem a különálló **PLC16V8** vagy **PLC20V8** eszközökről szól, és nem említi a CUPL32 belső `f16v8`/`f20v8` azonosítókat. A hasonló 16V8/20V8 számvégződés és a közös gyártó nem elegendő a PLUS16XX/PLUS20XX termékek és a PLC16V8/PLC20V8 eszközök, illetve a CUPL32 F-tokenek összekapcsolásához. Ezért a hat F16V8/F20V8 módváltozat továbbra is nyitott; a forrás nem változtatja meg a bizonyított vagy jelölt megfeleltetések számát.

Forrás: [Signetics PLD Data Handbook 1990](https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf), PLUS16XX programozási táblázat, 59. oldal (a PDF-ben); PLUS20XX programozási táblázat, 114. oldal.


### Lattice GAL Data Book 1991 – CUPL-támogatás és a pontos GAL20V8 módnevek

A Lattice 1991-es GAL Data Book két, egymástól elkülönítendő adatot tartalmaz. A 7-1. oldali „Logic Compiler Support” mátrixban a Logical Devices / CUPL sor a GAL20V8A/B oszlop alatt is támogatást jelöl. A GAL20V8A/B adatlap „Compiler Support for OLMC” táblázata ugyanakkor a CUPL módneveket pontosan így adja meg: registered `G20V8MS`, complex `G20V8MA`, simple `G20V8AS`, auto-select `G20V8`.

Ez igazolja a Lattice GAL20V8A/B család korabeli CUPL-támogatását, de nem igazolja a CUPL32 `g20v8s` token és a Lattice simple mód közötti azonosságot: a gyártói táblázatban a simple mód `G20V8AS`, nem `G20V8S`. A 1999-es GAL20V8 + `Device g20v8s` példa sem nevezi meg a gyártót vagy a CUPL fordító pontos verzióját. A GAL20V8A/B ezért bekerült a külső jelöltjegyzékbe a `g20v8s` lehetséges megfeleltetéseként, de az A betű eltérése miatt továbbra sem bizonyított belsőazonosító-crosswalk.

Forrás: [Lattice GAL Data Book 1991](https://www.scribd.com/document/410716525/GAL-Databook-1991-pdf), GAL20V8A/B „Compiler Support for OLMC” táblázat, 2-27. oldal; „Logic Compiler Support”, 7-1. oldal.


### Philips 1993 PLUS16XX adatlap – explicit CUPL-támogatás, de nem PLC16V8-kereszttábla

A Philips Semiconductors 1993. szeptember 10-i PLUS16R8D termékadatlapja kifejezetten kijelenti, hogy a **PLUS16XX architektúrát** a Philips SNAP, az ABEL és a CUPL is támogatja. A dokumentált PLUS16XX család tagjai között PLUS16L8/PLUS16R8/PLUS16R6/PLUS16R4 szerepelnek.

Ez erősebb, elsődleges gyártói megerősítés a PLUS16XX CUPL-támogatására, de nem a különálló **PLC16V8** termékre vonatkozik. Nem nevezi meg a CUPL32 `f16v8` belső tokent sem. A PLUS16XX és PLC16V8 közötti családnév-/architektúra-hasonlóságból ezért nem készíthető belsőazonosító-megfeleltetés; az `f16v8`, `f16v8d` és `f16v8s` nyitott marad.

Forrás: [Philips Semiconductors PLUS16R8D/-7 termékadatlap, 1993. szeptember 10.](https://dtsheet.com/doc/203662/philips-plus16r8dn), 43. oldal, „Programming/Software Support”.


## Külön verzióhatár-találat: CUPL 3.2a – V750

Egy 1994-es szabadalomban tényleges **CUPL 3.2a** JEDEC-kimenet szerepel `Device v750`, `Library DLIB-h-25-2` fejléccel. A szabadalom U43-at watchdog PLD-ként azonosítja, a JEDEC fejléc pedig 24 lábat jelez (`*QP24`). Az Atmel gyártói alkalmazási jegyzete a CUPL `V750` device-nevet az **ATV750 DIP** fizikai típushoz rendeli; az ATV750 PLCC külön `V750LCC` néven szerepel. Az 1990-es Atmel adatkönyv szintén 24 DIP / 28 LCC lábszámot ad meg.

Ez a bizonyíték **CUPL 3.2a-ra és a DLIB-h-25-2 könyvtárra** vonatkozik. A `v750` nem található meg a jelenlegi, repóban lévő CUPL 3.2 csomag `0.LST`/ARC eszközlistájában, ezért nem került be a 310 soros CUPL 3.2 fő TSV-be, és nem módosítja annak teljességi számait. Külön 3.2a katalógus esetén a `v750 → Atmel ATV750 DIP (24 pin)` megfeleltetés felhasználható.

Források: [US5530483A – CUPL 3.2a JEDEC, Device v750](https://patents.justia.com/patent/5530483); [Atmel ATV750/ATV750B/ATF750C alkalmazási jegyzet, 1. táblázat](https://www.microchip.com/content/dam/mchp/documents/OTH/ApplicationNotes/ApplicationNotes/Atmel-0459-PLD-Using-ATV750-750B-ATF750C-ApplicationNote.pdf#page=1); [Atmel 1990 Data Book, ATV750 kiválasztási táblázat](https://www.bitsavers.org/components/atmel/_dataBooks/1990_Atmel_Data_Book.pdf#page=68).


### Kiegészítő kutatás: Harris–CUPL kapcsolat és a `p16p8h` jelöltek

A Dataquest 1987. áprilisi PLD-eszközszállítói táblázata a Harris Semiconductor számára a CUPL-t is felsorolja, PCAD Systems eszközszállítóval. A Harris 1989-es Products Guide a HPL-16LC8 és HPL-16RC8 termékeket dokumentálja, a B&C Microsystems 1992-es PROTÉUS-listája pedig a 16LC8L és 16RC8L modelleket is felsorolja. Ezek a források megerősítik a Harris–CUPL történeti kontextust és a két modell létezését, de egyik sem ad CUPL32-verziójú belső Device-tokenes megfeleltetést. Ezért a `p16p8h` → Harris 16LC8L/16RC8L kapcsolatok továbbra is külső jelöltek, nem bizonyított aliasok. Részletes forráskritika: a `KUTATASI_NAPLO.md` 41. fejezete.
