# CUPL 3.2 – támogatott PLD-eszközök

A jegyzék kizárólag a repository `apps_extracted/CUPL/` könyvtárában található CUPL 3.2a anyagából készült.

## Elsődleges CUPL-források

- `apps/CUPL.zip` – a csomag azonosítása CUPL 3.2-ként.
- `apps_extracted/CUPL/CUPL.DL` – a CUPL 3.2 eszközadatbázisa.
- `apps_extracted/CUPL/0.LST` – a CBLD által kiírt eszközjegyzék (Device, Rev, Pins, Fuses, Pterms).
- `apps_extracted/CUPL/BUILD.BAT`, `CUPL.BLD`, `BUILDSMT.BAT`, `SMT.BLD` – az adatbázis felépítésének forrásai.
- `apps_extracted/CUPL/DOK/LEV2.CDT`, `LEV4.CDT` – a CUPL saját felhasználói útmutatójának eszköz- és családpéldái.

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
