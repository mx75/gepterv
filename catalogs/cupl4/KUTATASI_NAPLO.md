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
