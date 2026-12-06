# CUPL4 – fizikai PLD targetcsaládok

Állapot: lezárva a target-/családszintű feldolgozási körben  
Forrásverzió: CUPL 4.0a, 1990.10.19.  
Elsődleges targetjegyzék: [apps_extracted/CUPL4/0DEV.LST](../../apps_extracted/CUPL4/0DEV.LST)

## Hatókör és számlálás

A `0DEV.LST` 342 targetbejegyzést tartalmaz. Ezek közül 14 `RA...` bejegyzés a különálló `PROMS.DL` könyvtárhoz tartozik, egy `virtual` pedig virtuális target. Ezeket a fizikai PLD-listából kizárjuk. A jelen körben így **327 fizikai PLD targetbejegyzés** marad.

A darabszám targetbejegyzésekre vonatkozik, nem egyedi szilíciumtípusokra vagy rendelési kódokra. Az LCC/MLCC/SMT/PGA jelölésű targetek külön bejegyzések maradnak, de nem tekintjük őket önálló logikai családnak.

## Családszintű rendezés

### 1. PAL- és PAL-kompatibilis PLD-k – P-jelű targetek

Ide tartozik a CUPL4 által kezelt többféle PAL-architektúra, többek között:

- kisebb PAL-csoportok: P6L16, P8L14, P10H8/P10L8/P10P8, P12*, P14*, P16*, P18*
- 20 lábú és 24 lábú PAL-változatok: P19*, P20*
- nagyobb PAL-csoportok: P22*, P23S8, P24*, P26V12, P29*, P32*, P64R32
- speciális alcsaládok: P1012*, P1016*, P1020*, P7C330/P7C331/P7C332

A P-prefix önmagában nem jelent egyetlen közös architektúrát. A pontos PAL/PALCE/PALC és más architekturális megfeleltetés a későbbi architektúra-adatgyűjtési kör feladata.

### 2. GAL-család – G-jelű targetek

A CUPL4 listában szerepelnek többek között:

- G16V8 és változatai
- G18V10
- G16Z8 és változatai
- G20V8 és változatai
- G22V10
- G26CV12
- G6001

A suffixes és tokos variánsok külön targetként maradnak meg a nyers jegyzékben, de a családszintű áttekintésben az alaptípushoz kapcsolódnak.

### 3. F-jelű PLD targetek

A CUPL4 külön F-jelű eszközcsoportot tartalmaz:

- F100/F103/F105
- F151/F153/F155/F157/F159
- F161/F162/F163/F167/F168/F173/F179
- F253/F273/F405/F415/F473/F501/F502/F506/F507/F529/F839
- F16V8/F18V8Z/F20V8/F30K12/F30S16/F42VA12/F48N22/F9800

Ezek a CUPL4 PLD-könyvtárában szereplő fizikai PLD targetek. Az egyes F-jelölések gyártói és pontos architekturális megfeleltetését nem rögzítjük ebben a körben.

### 4. EP-jelű EPLD targetek

A listában szereplő EP-csoport:

- EP300, EP312, EP320
- EP324, EP600, EP900, EP1200, EP1800

A CUPL4 README az EP-csoportot Altera/Intel eszközpéldákkal is összekapcsolja. Az egyes fizikai típus- és rendelésikód-megfeleltetés későbbi feladat.

### 5. Egyéb, önálló PLD-családként megőrzendő targetek

- V750, V2500 – külön V-jelű PLD/EPLD-csoport. A Microchip/Atmel alkalmazási jegyzete a CUPL `V750` targetet az ATV750 eszközcsaládhoz rendeli.
- XL78C800
- PC224
- PLX448
- PLD9000
- P7C330/P7C331/P7C332 – külön Cypress PLD-csoport; a Cypress adatkönyv a CY7C331-et aszinkron regiszteres EPLD-ként dokumentálja. Nem olvasztjuk össze a hagyományos PAL-csoporttal.

A különleges targetek nem kerülnek automatikusan valamelyik általános PAL/GAL csoportba.

## Kizárások

### RA-csoport – nem része a fizikai PLD-katalógusnak

A következő 14 target a különálló `PROMS.DL` könyvtárban található:

`RA5P8, RA8P4, RA8P8, RA9P4, RA9P8, RA10P4, RA10P8, RA11P4, RA11P8, RA12P4, RA12P8, RA13P8, RA5P16, RA6P16`

A külön PROM-könyvtárba tartozás miatt ezeket nem soroljuk a PLD-családok közé. A PROM/memóriaeszközök külön katalógus-scope-ot igényelnének.

### Virtual

A `virtual` target nem fizikai alkatrész, ezért kizárt.

### CUPL-386-ra korlátozott eszközök

A CUPL4 `INFO.TXT` szerint a nagyobb PLD-k és FPGA-k – példaként MACH, Xilinx, Actel – a CUPL-386 támogatási körébe tartoznak. Ezeket nem vesszük fel a DOS-os CUPL4 fizikai targetlistájába, ha a CUPL4 saját targetjegyzéke nem tartalmazza őket.

## Külső gyártói megerősítések

- [Microchip/Atmel AN0459 – CUPL V750 target és ATV750 család](https://www.microchip.com/content/dam/mchp/documents/OTH/ApplicationNotes/ApplicationNotes/Atmel-0459-PLD-Using-ATV750-750B-ATF750C-ApplicationNote.pdf)
- [Cypress 1997 Programmable Logic Data Book – CY7C331](https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1997_Cypress_Programmable_Logic_Data_Book.pdf)

## Források

- [CUPL4 0DEV.LST – targetjegyzék](../../apps_extracted/CUPL4/0DEV.LST)
- [CUPL4 README – 4.0a kiadási jegyzetek és új eszközök](../../apps_extracted/CUPL4/README)
- [CUPL4 INFO.TXT – CUPL-386 és eszközkör](../../apps_extracted/CUPL4/INFO.TXT)
- [CUPL4 CUPL0.TXT – JEDEC kimeneti kapcsoló](../../apps_extracted/CUPL4/CUPL0.TXT)
- [CUPL4 PROMS.DL – külön PROM targetkönyvtár](../../apps_extracted/CUPL4/PROMS.DL)

## Későbbi munkafázisok – most nem részei ennek a lezárásnak

1. A családok architekturális részleteinek vizsgálata.
2. Pterm-, fuse- és OLMC-adatok összegyűjtése.
3. Konkrét gyártói rendelési kódok és tokozások kutatása.

Ezeket a fázisokat csak az összes GitHubon szereplő fejlesztőkörnyezet targetlistájának lezárása után kell megkezdeni.
