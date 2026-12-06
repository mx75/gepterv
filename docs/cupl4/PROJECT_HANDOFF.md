# CUPL4 – projektátadás

## Lezárt munkaszakasz

A CUPL4 4.0a fejlesztőkörnyezet targetlistájának fizikai PLD-családok szerinti elsődleges rendezése elkészült.

- Repo: `mx75/gepterv`
- Branch: `main`
- Környezet: kizárólag `apps_extracted/CUPL4`
- Elsődleges lista: `apps_extracted/CUPL4/0DEV.LST`
- A lista 342 targetbejegyzést tartalmaz.
- 14 RA target a külön `PROMS.DL` PROM-könyvtárba tartozik, ezért nem PLD.
- 1 `virtual` target nem fizikai alkatrész.
- A PLD-katalógusban maradó fizikai PLD targetbejegyzések száma: 327.

Részletes családszintű összefoglaló: [TARGET_FAMILIES.md](TARGET_FAMILIES.md).

## Fontos értelmezési szabályok

- Egy targetbejegyzés nem feltétlenül egy külön szilíciumtípus.
- Az LCC/MLCC/SMT/PGA jelölésű bejegyzéseket külön targetként kell megőrizni, de családszinten a megfelelő alaptípushoz kapcsolódnak.
- A P-prefixű targetek nem alkotnak egyetlen homogén architektúrát.
- A G-jelű targetek GAL-családba tartoznak.
- Az F-jelű targetek külön PLD-csoportként maradnak meg, a gyártói megfeleltetés későbbi fázis.
- Az EP-jelű targetek EPLD-csoportot alkotnak.
- A P7C330/P7C331/P7C332 külön PLD-csoportként marad.
- A RA targeteket a PROM-könyvtár különíti el a PLD-ktől.
- A `virtual` nem fizikai eszköz.
- A CUPL-386-ra jellemző nagy PLD/FPGA példákat nem szabad a DOS-os CUPL4 targetlistájához hozzáadni.

## A CUPL4 kör lezárásának állapota

**Lezárva: targetek és fizikai PLD-családok azonosítása.**

Nem készült és nem is kellett ebben a fázisban:
- fuse-adatfeldolgozás;
- pterm-adatfeldolgozás;
- OLMC-adatfeldolgozás;
- gyártói rendelési kódok és tokozások kutatása.

## Következő közös projektfázis

Miután a repóban található összes fejlesztőkörnyezet targetlistája elkészült:
1. fuse/pterm/OLMC adatok feldolgozása;
2. csak ezt követően a konkrét gyártói rendelési kódok és tokozási változatok kutatása.

A következő fejlesztőkörnyezet saját projektjében kizárólag annak saját fájljait kell feldolgozni. A CUPL4 megállapításait át kell venni, de a CUPL4-et nem kell újranyitni, kivéve ha új, konkrét forrásellentmondás merül fel.
