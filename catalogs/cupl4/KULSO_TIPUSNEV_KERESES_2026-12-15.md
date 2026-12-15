# CUPL4 – külső típusnév-keresés, 2026-12-15

## Cél és besorolási szabály

A belső CUPL4 azonosítókból képzett gyártói típusnév-jelöltekre célzott külső keresés történt. A keresés a fizikai típusnév létezését, gyártói családját, architektúráját, lábszámát és – ha a forrás kifejezetten közli – a CUPL device name megfeleltetést ellenőrzi.

**Fontos:** a gyártói típusnév létezése vagy egy külső CUPL-név-megfeleltetés nem bizonyítja automatikusan a repo CUPL4 4.0a binárisainak JED-kimenetét. Ezért a jelöltek státusza nem lett automatikusan átminősítve, és a 326 soros fizikai főlista nem változott.

## Eddig megjelölt jelöltsorok

A `gyartoi_tipusnevek_jeloltek.tsv` 515 rekordjából 47 kapott `KÜLSŐ ELLENŐRZÉS (2026-12-15)` megjegyzést.

### Atmel – közvetlen gyártói CUPL Device Name megfeleltetés

- `v750` ↔ `ATV750`: Atmel AN0459, Table 1-1: ATV750 DIP → CUPL Device Name V750; ATV750 PLCC → V750LCC.
- `v2500` ↔ `ATV2500`: Atmel AN0458, Table 1: ATV2500 DIP → V2500; ATV2500 PLCC → V2500LCC.

Források:
- https://www.microchip.com/content/dam/mchp/documents/OTH/ApplicationNotes/ApplicationNotes/Atmel-0459-PLD-Using-ATV750-750B-ATF750C-ApplicationNote.pdf
- https://dtsheet.com/doc/1838468/view-detail-for-using-the-atv2500-and-atv2500b

Ezek közvetlen, gyártói CUPL Device Name kapcsolatok, de nem a repo saját CUPL4 4.0a binárisain végzett JED-próbák.

### Signetics – fizikai típusnév és architektúra megerősítése

A Signetics 1987 és 1989 PLD adatkönyvek megerősítik többek között a PLS103, PLS151, PLS155, PLS157, PLS159, PLS162 és PLS163 típusok létezését, architektúráját és lábszámát.

Források:
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1987_Signetics_pldData.pdf#page=16
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=14

Ez a gyártói típusok létezését igazolja. A CUPL4 belső azonosítóhoz való kapcsolat továbbra is családcsoport/prefix alapú jelölt, kivéve ahol külön CUPL-példa vagy átnevezési forrás van.

### MMI/AMD – PAL családnevek megerősítése

Az 1981 MMI PAL Handbook és MMI Bipolar LSI Data Book közvetlenül felsorol többek között PAL10H8, PAL10L8, PAL12H6, PAL12L6, PAL14H4, PAL14L4, PAL16C1, PAL16H2, PAL16L2, PAL16L6, PAL16L8, PAL16R4/R6/R8, PAL18L4, PAL20L2 és PAL20L10 típusokat.

Források:
- https://bitsavers.trailing-edge.com/components/mmi/_dataBooks/1981_MMI_PAL_Handbook_2ed.pdf#page=5
- https://bitsavers.trailing-edge.com/components/mmi/_dataBooks/1981_MMI_Biploar_LSI_Databook_4ed.pdf#page=5
- https://ftpmirror.your.org/pub/misc/bitsavers/components/mmi/_dataBooks/1981_MMI_Biploar_LSI_Databook_4ed.pdf#page=97

Az 1990 AMD PAL Device Data Book megerősíti többek között a PAL20R4/R6/R8, PAL20X4/X8/X10 és PAL24L10/R10 típusokat.

Források:
- https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf#page=42
- https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf#page=40

A PAL16P8/RP4/RP6/RP8, PAL20S10, PAL32R16 és PAL64R32 esetében a rendelkezésre álló 1985-ös MMI adatkönyv OCR-másolata gyengébb forrásminőségű; ezt a jelöltsorokban külön jeleztem.

Forrás:
- https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf

### Cypress – a típusjelölések létezése, de nem egyértelmű belső hozzárendelés

A CY10E301, CY10E302, CY100E301 és CY100E302 típusjelölések külső listában szerepelnek. A CUPL4 README többes név/mnemonic sora miatt a p16p8c/p16p4c hozzárendelés nem egyértelmű; ezt nem oldottam fel automatikusan.

Források:
- https://eur-lex.europa.eu/legal-content/EN-SL/TXT/?from=EN&uri=CELEX%3A31992R1626
- https://device-search.up.railway.app/ms?mfr=Cypress

## Jelenlegi számláló

- Külső kereséssel megjelölt jelöltsor: **47 / 515**.
- A 47 sorban külön maradt a gyártói típusnév létezése, a CUPL4 belső azonosítóhoz való kapcsolat és a tényleges CUPL4 4.0a JED-kimenet bizonyítottsága.
- A fizikai főlista továbbra is **326** soros; ebben a körben nem történt módosítás.

## Folytatás

A következő körben a még nem ellenőrzött jelölt típusnevekre kell célzottan keresni. A találat nélküli jelöltek nyitottak maradnak; gyártói név nem öröklődik át puszta prefixhasonlóságból.


## Második keresési kör – további PAL-jelöltek

A jelölttáblában további 12 sor kapott külső ellenőrzési megjegyzést:

- Egy 2002-es egyetemi műszaki jegyzet név szerint felsorolja a PAL10P8, PAL12P6, PAL14P4, PAL16P2, PAL18P4, PAL20P2, PAL20P8, PAL20RP4, PAL20RP6 és PAL20RP8 típusokat. Ez másodlagos műszaki forrás, nem gyártói adatlap; a gyártót és a CUPL4 belső kulcsot nem igazolja.
- A PADS Libraries Reference Guide 9.4 AMD Library táblázata felsorolja a PAL16HD8 és PAL16LD8 típusokat; az ICT PEEL Products Data Book szintén említi őket konverziós/kompatibilitási listában. Ez CAD- és konverziós dokumentációs megerősítés, nem közvetlen gyártói adatlap.

Források:
- https://cd.dgb.uanl.mx/bitstream/handle/201504211/4433/18052.pdf?isAllowed=y&sequence=1#page=43
- https://www.freecalypso.org/pub/CAD/PADS/pdfdocs/pads_libraries_ref.pdf#page=46
- https://ftpmirror.your.org/pub/misc/bitsavers/components/ict/1994_ICT_PEEL_Products_Data_Book.pdf#page=171

Az új körrel a megjelölt jelöltsorok száma **59 / 515**. A külső típusnév létezését továbbra is elkülönítjük a CUPL4 belső azonosítóhoz való pontos kapcsolattól és a CUPL4 4.0a JED-kimenet bizonyítékától.


## Harmadik keresési kör – Signetics gyártói adatkönyv

A 1989-es Signetics Application Specific Products / Programmable Logic adatkönyv további **17 jelöltsorhoz** adott közvetlen gyártói típusnév-megerősítést (14 különböző típusnév, több belső jelölt- és gyártói névvariáns sorában): PLS100, PLS101, PLS105, PLS153, PLHS153, PLS155, PLS161, PLS167, PLS168, PLS173, PLHS473, PLUS405, PLHS501 és PLHS502. A könyv terméktáblázata több típusnál architektúrát, lábszámot és termékcsaládot is közöl.

Források:
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=14
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=23
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=112

A gyártói adatkönyvi típusnév-létezés nem azonos a CUPL4 belső azonosító explicit alias-kulcsával, és nem bizonyít repo-specifikus CUPL4 4.0a JED-kimenetet. A jelöltek `kapcsolat_szintje` mezőjét ezért nem minősítettem át.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **76 / 515** (korábban 59 / 515).
- A megjelölés összesen **73 különböző belsőazonosító/típusnév párt** érint.
- A fizikai főlista továbbra is **326** soros; ebben a körben nem változott.


## Negyedik keresési kör – Lattice RAL és PAL-emulációs architektúrák

Az 1990-es Lattice GAL Data Book „Copying PAL Patterns into GAL Devices” fejezete szerint a GAL16V8A és GAL20V8A PAL-architektúrákat emulál; a táblázatok felsorolják az emulálható PAL-architektúrákat, és a PAL-minta átviteléhez a megfelelő RAL család/pinout-kód kiválasztását írják elő. Ennek alapján további **36 Lattice RAL jelöltsor** kapott külső ellenőrzési megjegyzést.

Forrás:
- https://ftpmirror.your.org/pub/misc/bitsavers/components/latticeSemiconductor/_dataBooks/1990_Lattice_GAL_Data_Book.pdf#page=157

Ez a forrás a RAL architektúra és PAL-emulációs funkció gyártói hátterét igazolja. Nem bizonyítja önmagában a CUPL4 4.0a binárisainak konkrét belső alias-kulcsát vagy JED-kimenetét.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **112 / 515**.
- A fizikai főlista továbbra is **326** soros; ebben a körben nem változott.


## Ötödik keresési kör – Fairchild FPLA

A Fairchild 1986 Memory Data Book közvetlen gyártói adatlapja megerősíti a **93Z458** és **93Z459** típusokat: mindkettő 16 × 48 × 8 szervezésű, 28 lábú bipoláris FPLA; a két változat a kimeneti fokozatban tér el. Két további jelöltsor kapott külső ellenőrzési megjegyzést.

Forrás:
- https://www.bitsavers.org/components/fairchild/_dataBooks/1986_Fairchild_Memory_Data_Book.pdf#page=194

A fizikai eszköz és a gyártói típusnév igazolt; a CUPL4 `f100` belső azonosítóhoz való pontos alias-kapcsolat továbbra is csak családcsoport-alapú jelölt.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **114 / 515**.
- A fizikai főlista továbbra is **326** soros; nem módosult.


## Hatodik keresési kör – TI PAL és ICT PEEL típusok

- A Texas Instruments PAL Programming Reference Guide további TIBPAL20L8, TIBPAL20R4/R6/R8, TIBPAL22V10 és TIBPAL22VP10 típusokat sorol fel; sebességváltozatokat, tokcsaládokat és pinout-családokat is megad. Hat jelöltsor kapott megjegyzést.
- Az ICT 1989 PEEL Software and Applications Handbook programozói támogatási táblázata PEEL153, PEEL173, PEEL253, PEEL273, PEEL18CV8, PEEL20CG10 és PEEL22CV10 típusokat sorol fel, család/pinout adatokkal. További 15 jelöltsor kapott megjegyzést.

Források:
- https://www.ti.com/lit/ug/szza050/szza050.pdf#page=2
- https://ftpmirror.your.org/pub/misc/bitsavers/components/ict/apeel/1989_ICT_PEEL_Software_and_Applications_Handbook.pdf#page=139
- https://ftpmirror.your.org/pub/misc/bitsavers/components/ict/1994_ICT_PEEL_Products_Data_Book.pdf#page=8

Ezek gyártói típusnév- és termékadat-megerősítések. Nem bizonyítják a CUPL4 belső alias-kulcsát vagy a repo 4.0a binárisainak JED-kimenetét; a jelöltek kapcsolatstátusza változatlan maradt.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **135 / 515**.
- A fizikai főlista továbbra is **326** soros; nem módosult.


## Hetedik keresési kör – Cypress PLD termékcsaládok

A Cypress 1988 és 1994 Programmable Logic Data Book terméktáblázatai további tíz jelöltsorhoz adtak gyártói megerősítést:

- A 16L8/16R4/16R6/16R8 architektúrákhoz PALC16L8/PALC16R4/PALC16R6/PALC16R8 termékcsaládot rendelnek.
- A 20G10 és 20RA10 szervezésekhez PLDC20G10 és PLDC20RA10 eszközöket sorolnak fel.
- A PALC22V10, CY7C330, CY7C331 és CY7C332 típusok is közvetlenül szerepelnek a terméktáblákban.

Források:
- https://www.bitsavers.org/components/cypress/_dataBooks/1988_Cypress_CMOS_Data_Book.pdf#page=21
- https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1994_Cypress_Programmable_Logic_Data_Book.pdf#page=16
- https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1994_Cypress_Programmable_Logic_Data_Book.pdf#page=33

A források a gyártói termékcsaládot és a fizikai PLD-létezést igazolják. Az architektúranév nem minden esetben azonos az order code-dal; CUPL4 belső alias-kulcsot és 4.0a JED-kimenetet ezek sem bizonyítanak.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **145 / 515**.
- A fizikai főlista továbbra is **326** soros; nem módosult.


## Nyolcadik keresési kör – Atmel / WinCUPL gyártói kereszttábla pontosítása

A WinCUPL 4.7b PLD Mnemonic/Manufacturer Cross Reference (1996) közvetlen gyártói táblázata név, tok, lábszám és ajánlott verziószint szerint adja meg az alábbi kapcsolatokat:

- ATF20V8B/L DIP → G20V8, PLCC → G20V8LCC; mindkettőnél 4.0a ajánlott verziószint, 24/28 láb és 64 pterm.
- ATF22V10B/L DIP → G22V10, PLCC → G22V10LCC; 2.11a ajánlott verziószint, 24/28 láb és 132 pterm.
- AT22V10/L DIP → P22V10, PLCC → P22V10LCC; 2.11a ajánlott verziószint.
- Az ATV2500 ↔ V2500/V2500LCC kapcsolatot az Atmel AN0458 és a kereszttábla is megerősíti; az ajánlott szint 4.0a.

Források:
- https://vthoroe.dk/Elektronik/GAL/wincupl%20devices.pdf#page=1
- https://dtsheet.com/doc/1838468/view-detail-for-using-the-atv2500-and-atv2500b

**Fontos különbség:** a táblázat a G22V10LCC és ATF22V10B/L kapcsolatot explicit módon igazolja, de 2.11a verziószintet rendel hozzá; ebből nem következik CUPL4 4.0a támogatás. Ezzel szemben a G20V8/G20V8LCC és ATF20V8B/L kapcsolatnál a gyártói kereszttábla 4.0a szintet jelöl. Egyik eset sem helyettesíti a repo saját 4.0a binárisaival végzett JED-próbát.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **149 / 515**.
- A fizikai főlista továbbra is **326** soros; nem módosult.


## Kilencedik keresési kör – Lattice GAL22V10

A Lattice 1991 GAL Data Book termékindexe közvetlenül felsorolja a GAL22V10/B típust 24 lábú E²CMOS Universal PLD-ként; a részletes adatlap a DIP és 28 lábú PLCC tokozást is bemutatja. Két jelöltsor kapott megjegyzést.

Forrás:
- https://bitsavers.trailing-edge.com/components/latticeSemiconductor/_dataBooks/1991_Lattice_GAL_Data_Book.pdf#page=73

Ez a gyártói dokumentum a fizikai GAL22V10/B típus és tokváltozatok létezését igazolja. A G22V10LCC compiler mnemonic Lattice-hez rendelését ez a konkrét adatlap nem mondja ki; a CUPL4 belső alias-kulcs és a repo 4.0a JED-kimenete továbbra sem tekinthető bizonyítottnak.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **151 / 515**.
- A fizikai főlista továbbra is **326** soros; nem módosult.


## Tizedik keresési kör – National Semiconductor PAL/GAL adatkönyv

A National Semiconductor 1990 Programmable Logic Devices Data Book and Design Guide további **30 jelöltsort** erősített meg közvetlen gyártói dokumentációval. A típusok között szerepelnek többek között PAL16C1/H2/L2/L6/L8/R4/R6/R8/RP4/RP6/RP8, PAL18L4, PAL20C1/L2/L8/L10/R4/R6/R8/X4/X8/X10/RA10, valamint GAL16V8, GAL20V8, GAL22V10, GAL20RA10 és GAL6001.

A gyártói adatkönyv termékindexe és család-adatlapjai a fizikai PLD-típusok létezését igazolják. A PAL20RA10 adatlap például 24 lábú DIP és 28 lábú PCC tokot közöl. Ez a bizonyíték nem azonos a CUPL4 belső mnemonic pontos alias-kulcsával vagy a repo 4.0a JED-kimenetével.

Forrás:
- https://bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=13

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **181 / 515**.
- A fizikai főlista továbbra is **326** soros; nem módosult.


## Tizenegyedik keresési kör – AMD PAL adatkönyv

Az AMD 1988 PAL Device Data Book programozógyártói eszköz-/szoftvertámogatási táblázata három további, a jelölttáblában AMD/MMI gyártóval szereplő típust erősített meg: **PAL16RA8, PAL22RX8 és PAL32VX10**. A táblázat ezeket a 20 vagy 24 lábú PAL-eszközcsaládok között sorolja fel, és ahol rendelkezésre áll, fejlesztőeszköz-verziót is közöl.

Forrás:
- https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf#page=118

Ez gyártói típusnév- és PLD-család-megerősítés, nem CUPL4 belső alias-kulcs vagy 4.0a JED-bizonyíték.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **184 / 515**.
- A fizikai főlista továbbra is **326** soros; nem módosult.


## Tizenkettedik keresési kör – Altera EP-sorozat

Az Altera 1988 User-Configurable Logic Data Book közvetlen gyártói indexe külön adatlapoldalt rendel az EP310, EP320, EP512, EP600, EP610, EP900, EP910 és EP1810 EPLD-típusokhoz. A Device Selector Guide több változatnál tokcsaládot és lábszámot is közöl. További **8 jelöltsor** kapott gyártói ellenőrzési megjegyzést.

Források:
- https://bitsavers.org/components/altera/_dataBooks/1988_Altera_Data_Book.pdf#page=14
- https://bitsavers.org/components/altera/_dataBooks/1988_Altera_Data_Book.pdf#page=15

## Tizenharmadik keresési kör – TI TIBPAL16 és Signetics 82S

- A Texas Instruments PAL Programming Reference Guide a TIBPAL16L8, TIBPAL16R4, TIBPAL16R6 és TIBPAL16R8 típusokat sebesség-, hőmérséklet-, tokozási és programozói pinout-adatokkal sorolja fel. Négy további sor kapott megjegyzést.
- A Signetics 1981 Integrated Fuse Logic adatkönyv közvetlenül leírja a 82S103, 82S151 és 82S153 eszközöket, logikai szervezéssel, kimeneti változattal és tokozással. Három további sor kapott megjegyzést.

Források:
- https://www.ti.com/lit/ug/szza050/szza050.pdf#page=1
- https://www.ti.com/product/TIBPAL16R8-7M
- https://www.bitsavers.org/components/signetics/_dataBooks/1981_Integrated_Fuse_Logic.pdf.pdf#page=16
- https://www.bitsavers.org/components/signetics/_dataBooks/1981_Integrated_Fuse_Logic.pdf.pdf#page=58
- https://www.bitsavers.org/components/signetics/_dataBooks/1981_Integrated_Fuse_Logic.pdf.pdf#page=64

Ezek a források a gyártói típusnév és a fizikai PLD-létezés megerősítésére alkalmasak. Nem bizonyítják a CUPL4 belső azonosító pontos alias-kulcsát vagy a repo 4.0a binárisainak JED-kimenetét; a kapcsolatstátuszokat nem minősítettem át.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **198 / 516**.
- Még nyitott sor: **318**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Tizennegyedik keresési kör – Harris HPL kereszttábla

A Harris 1984 Bipolar Digital Data Book „HPL Product Cross-Reference” és termékindex táblázatai további **4 jelöltsorhoz** adtak közvetlen gyártói megerősítést:

- `f153` – HPL77153
- `p16h8` – HPL16H8
- `p16p8` – HPL77216 és HPL16P8

A gyártói kereszttábla a HPL-77153 ↔ 82S153, HPL-77215 ↔ 16H8 és HPL-77216 ↔ 16P8 kapcsolatokat közli. A táblázat alternatív architektúra-nevei és a Harris saját HPL cikkszámai elkülönülnek; a hasonló, de nem pontos jelöléseket (például HPL82S153 vagy HPL16RC4) nem minősítettem automatikusan igazoltnak.

Források:
- https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_Bipolar.pdf#page=20
- https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_Bipolar.pdf#page=171

Ez elsődleges gyártói bizonyíték a típusnév és a PAL/FPLA család létezésére. Nem bizonyítja a CUPL4 belső alias-kulcsát vagy a repo 4.0a binárisainak JED-kimenetét.

## További vizsgálat és lezáratlan csoportok

- **Intel 5C/5AC:** az elérhető Minato programozói eszközlista felsorolja az 5C031/032/060/090/180 és 5AC312/324 típusokat, de ez nem Intel gyártói adatkönyv és nem CUPL4-eszközkapcsolat; ezért nem került új jelölés a TSV-be.
- **Cypress:** az 1994-es Cypress adatkönyv a PALC20 család 16L8/16R4/16R6/16R8 architektúráit igazolja, de a nyitott C12L10/C14L8/C16L6/C18L4/C20L2 és hasonló jelöltekhez nem ad elég pontos, egyedi típusnév-megfeleltetést. Ezek nyitva maradtak.
- **TI:** a most vizsgált nyitott jelöltekhez ebben a körben nem került elő kellően pontos, elsődleges gyártói típusnév-bizonyíték; változatlanul nyitottak.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **202 / 516**.
- Még nyitott sor: **314**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Tizenötödik keresési kör – Intel H-EPLD típusjegyzék

Az Intel 1989 Literature Order Guide külön gyártói adatlap-azonosítót rendel **8 nyitott jelöltsor** típusához:

- `ep300` – 5C031 — adatlap: 290154-001
- `ep312` – 5AC312 — adatlap: 290156-001
- `ep320` – 5C032 — adatlap: 290155-002
- `ep324` – 5AC324 — adatlap: 290160-001
- `ep600` – 5C060 — adatlap: 290104-005
- `ep900` – 5C090 — adatlap: 290104-005
- `ep1200` – 5C121 — adatlap: 290098-004
- `ep1800` – 5C180 — adatlap: 290111-004

Forrás: https://www.scribd.com/document/802320281/210621-032-Intel-Literature-Guide-Q1-89

A forrás az Intel saját irodalmi/kiadványjegyzéke, tehát a típusneveket és az önálló gyártói adatlapok létezését igazolja. Mivel ez nem maga a műszaki adatlap, a részletes architektúra- és tokadatokat, valamint a CUPL4 belső alias-kulcsát nem tekintem bizonyítottnak. A 85C508 jelöltet nem vettem ide: az nem szerepel ebben a felsorolásban.

## Cypress – fontos névhasználati különbség

A Cypress 1994 Programmable Logic Data Book közvetlenül megkülönbözteti a **PAL20** (PAL16L8/16R8/16R6/16R4, BiCMOS/fuse) és a **PALC20** (PALC16L8/16R8/16R6/16R4, CMOS EPROM) termékcsaládot. A „20” a családjelölés része, miközben a konkrét funkcionális eszköznév 16L8/16R8 stb.; ezért a nyitott `PALC20L8` jelöltet nem erősítettem meg automatikusan külön rendelési típusnévként. A Cypress belső család-/eszköznév összemosását el kell kerülni.

Források:
- https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1994_Cypress_Programmable_Logic_Data_Book.pdf#page=39
- https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1994_Cypress_Programmable_Logic_Data_Book.pdf#page=49

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **210 / 516**.
- Még nyitott sor: **306**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Tizenhatodik keresési kör – TI PAL16/PAL20 gyártói adatkönyvek

További **10 nyitott jelöltsor** kapott közvetlen gyártói forrásból típusnév-megerősítést:

- `p16h8` – TIBPAL16H8 (TI 1988 választóútmutató; a dokumentumszám mező TBA, ezért a típus létezése igazolt, de a teljes adatlap-hivatkozás még hiányzik)
- `p20l8` – TIBPAL20L8
- `p20l10` – TIBPAL20L10
- `p20sp8` – TIBPAL20SP8
- `p20x4` – TIBPAL20X4
- `p20x8` – TIBPAL20X8
- `p20x10` – TIBPAL20X10
- `p20r4` – TIBPAL20R4
- `p20r6` – TIBPAL20R6
- `p20r8` – TIBPAL20R8

Források:
- TI 1988 Programmable Logic Data Book, 02920: https://bitsavers.org/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf#page=108
- TI 1988 Programmable Logic Data Book, 03088: https://bitsavers.computerhistory.org/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf#page=160
- TI 1985/1987 D2920 adatlap: https://electronicsandbooks.com/edt/manual/Electronic%20Component%20Databook%20Datasheet/Brand/Texas%20Instruments/Data%20Book/1985%20Texas%20Instruments%20The%20TTL%20Data%20Book%20for%20Design%20Engineers%20Volume%203%20European%20Edition%203880780579%20%5B350%5D.pdf#page=95
- TI 1988 Semiconductor Products Circuit Design Tools and Support Master Selection Guide: https://www.bitsavers.org/components/ti/_dataBooks/1988_SSYC005A_TI_Semiconductor_Products_Circuit_Design_Tools_and_Support_Master_Selection_Guide.pdf#page=211

A 20L8/R4/R6/R8 adatlap a 24/28 lábú kiviteleket is mutatja; a 20SP8 adatlap a termékterm-megosztó architektúrát és több tokozási lehetőséget dokumentálja. A 20L10/X4/X8/X10 családhoz a TI D2920 dokumentum konkrét típusneveket sorol fel. A 16H8 esetében a TI választóútmutató a típusnevet és 20 lábú kivitelt közli, de a hozzá rendelt dokumentumszám még TBA.

Ezek gyártói típusnév-bizonyítékok; nem jelentenek CUPL4 belső alias- vagy 4.0a JED-bizonyítékot.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **220 / 516**.
- Még nyitott sor: **296**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Tizenhetedik keresési kör – TI PAL16HD8/LD8 és Altera Classic névütközés

További **2 jelöltsor** kapott gyártói megerősítést:

- `p16hd8` – TIBPAL16HD8
- `p16ld8` – TIBPAL16LD8

A TI 1988 Standard TTL Logic Data Book funkcionális indexe mindkét típust külön sorban felsorolja, 20 lábú, 16 bemenetű eszközként; a HD8 aktív magas, az LD8 aktív alacsony kimenetű változat. A dokumentumszám mindkét sorban TBA, ezért a típusnév és a kivitel igazolt, de a teljes adatlap-hivatkozás még hiányzik.

Forrás: https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Standard_TTL_Logic_Data_Book.pdf#page=43

**EP-sorozat gyártói névütközés:** az Altera 1991 Data Book Classic EPLD családként sorolja az EP330, EP610, EP630, EP910 és EP1810 típusokat; ezzel párhuzamosan a TI saját 1989-es EP330 termék-előnézete is előkerült. Emiatt az EP-jelöltek gyártómezőjét nem írtam át automatikusan: a párhuzamos gyártói/forgalmazói névhasználatot külön kell tisztázni. Az Altera dokumentum a család létezését és az Altera-kapcsolatot igazolja, de a CUPL4 belső alias-kulcsát nem.

Források:
- https://bitsavers.trailing-edge.com/components/altera/_dataBooks/1991_Altera_Data_Book.pdf#page=13
- https://bitsavers.trailing-edge.com/components/altera/_dataBooks/1991_Altera_Data_Book.pdf#page=7
- TI EP330 termék-előnézet: https://device.report/m/7eccfd4f8a63177bc9aa8510ee8f21030c0d3c38b7971bc0430a5d81120a6368

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **222 / 516**.
- Még nyitott sor: **294**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Tizennyolcadik keresési kör – Cypress ECL 16P8/16P4

A Cypress 1990 BiCMOS/CMOS Data Book termékválasztója és eszközindexe alapján **6 további jelöltsor** kapott külső gyártói megjegyzést:

- `p16p8c` – 10E301 (a gyártói teljes alak: CY10E301)
- `p16p8clcc` – 10E301 (a gyártói teljes alak: CY10E301)
- `p16p4c` – 10E302 (a gyártói teljes alak: CY10E302)
- `p16p4clcc` – CY10E302
- `p16p4clcc` – 10E302 (a gyártói teljes alak: CY10E302)
- `p16p4clcc` – CY100E302

A gyártói adatkönyv a CY10E301/CY100E301 (16P8) és CY10E302/CY100E302 (16P4) eszközöket 24 lábú ECL PLD-ként sorolja fel. A „10E301/10E302” előtag nélküli rövid alak nem külön gyártói rendelési kód; ezt a TSV megjegyzése külön rögzíti.

Források:
- https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1990_Cypress_BiCMOS_CMOS_Data_Book.pdf#page=29
- https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1990_Cypress_BiCMOS_CMOS_Data_Book.pdf#page=11
- https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1989_CMOS_BiCMOS_Data_Book.pdf#page=21

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **228 / 516**.
- Még nyitott sor: **288**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Tizenkilencedik keresési kör – AMD 1988 PAL Device Handbook

Az AMD gyártói kézikönyvének termékáttekintő táblázata alapján **15 további jelöltsor** kapott megerősítést:

- `p12l10` – PAL12L10
- `p14l8` – PAL14L8
- `p20l8` – PAL20L8
- `p20xrp4` – AMPAL20XRP4
- `p20xrp6` – AMPAL20XRP6
- `p20xrp8` – AMPAL20XRP8
- `p20xrp10` – AMPAL20XRP10
- `p20ra10` – PAL20RA10
- `p20rs4` – PAL20RS4
- `p20rs8` – PAL20RS8
- `p20rs10` – PAL20RS10
- `p22xp10` – AMPAL22XP10
- `p6l16` – PAL6L16
- `p8l14` – PAL8L14
- `p23s8` – AMPAL23S8

Az 1988-as AMD PAL Device Handbook áttekintője a felsorolt típusokat név szerint, a 24 lábú PAL-eszközök között közli, több esetben technológiával, sebességgel és adatlapoldallal. Ez közvetlen gyártói kézikönyv-bizonyíték a típusnevekre és a PLD-családra.

Források:
- https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf#page=2
- https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf#page=34

A típusnév és a gyártói PLD-család megerősítése nem igazolja automatikusan a CUPL4 belső alias-kulcsát vagy a 4.0a JED-kimenetet.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **243 / 516**.
- Még nyitott sor: **273**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Huszadik keresési kör – National Semiconductor PAL gyártói kézikönyvek

A National Semiconductor 1986-os Programmable Logic Design Guide és 1990-es Programmable Logic Devices Data Book alapján **10 további jelöltsor** kapott megerősítést:

- `p10h8` – DMPAL10H8
- `p10l8` – DMPAL10L8
- `p12h6` – DMPAL12H6
- `p12l6` – DMPAL12L6
- `p14h4` – DMPAL14H4
- `p14l4` – DMPAL14L4
- `p1016p8` – PAL1016P8 és PAL10016P8
- `p1016rd8` – PAL1016RD8 és PAL10016RD8

A 1986-os National guide a DMPAL típusokat név szerint sorolja fel, a 10H8-hoz logikai jelképet és leírást is közöl. Az 1990-es gyártói adatkönyv a PAL1016P8/PAL10016P8 és PAL1016RD8/PAL10016RD8 típusokat a termékválasztóban szerepelteti, adatlapoldal-hivatkozással.

Források:
- https://ftpmirror.your.org/pub/misc/bitsavers/pdf/national/_dataBooks/1986_National_Programmable_Logic_Design_Guide.pdf#page=15
- https://bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=22

Nem jelöltem meg a hasonló, de nem pontos PAL1016LD/PAL1016LM és más variánsokat: ezekhez a most megnyitott elsődleges forrásokban nem volt elég közvetlen, típusonkénti bizonyíték. A gyártói típusnév megerősítése továbbra sem bizonyítja a CUPL4 belső alias-kulcsát vagy a 4.0a JED-kimenetet.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **253 / 516**.
- Még nyitott sor: **263**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Huszonegyedik keresési kör – Ricoh EPL termékcsalád

A Ricoh 1988 Electronic Devices Data Book gyártói EPL-táblázata **8 további jelöltsort** igazolt:

- `p10p8` – EPL10P8
- `p12p6` – EPL12P6
- `p14p4` – EPL14P4
- `p16p2` – EPL16P2
- `p16p8` – EPL16P8
- `p16rp4` – EPL16RP4
- `p16rp6` – EPL16RP6
- `p16rp8` – EPL16RP8

A Ricoh adatkönyv a GI/GII családot, a bemeneti/kimeneti és regiszter-konfigurációkat, a 20 DIP tokozást, valamint a PAL-kompatibilis funkciókat is megadja. A dokumentum a Ricoh saját fejlesztőeszközeit és külső programozókat is felsorolja, de ez nem CUPL4-kompatibilitási bizonyíték.

Forrás:
- https://bitsavers.trailing-edge.com/components/ricoh/1988_Ricoh_Electronic_Devices_Data_Book.pdf#page=10

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **261 / 516**.
- Még nyitott sor: **255**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Huszonkettedik keresési kör – Toshiba ZPLD és VLSI GAL

További **4 jelöltsor** kapott gyártói dokumentációs megjegyzést:

- `f9800` – TC9800P
- `f9800` – TC9801P
- `g16v8` – VP16V8E
- `g20v8` – VP20V8E

A Toshiba TC9800/01 dokumentumcsalád a két típust EEPROM-cellás CMOS PLD-ként azonosítja; a TC9800/01P csomagolási rajza 20 lábú DIP-t mutat. A VLSI Technology VP16V8E/VP20V8E GAL adatlap OCR-másolata a VP16V8E-t 20, a VP20V8E-t 24 lábú eszközként azonosítja, és a PAL-helyettesítő funkciót is leírja.

Források:
- Toshiba TC9800 sorozat adatlap- és termékdokumentumok (OCR-keresési index): https://www.datasheetarchive.com/?q=tc98
- VLSI Technology VP16V8E/VP20V8E gyártói adatlap OCR-index: https://www.datasheetarchive.com/?q=VP16V8E

Ezek a dokumentumok a típusneveket és a PLD/GAL jelleget erősítik meg; nem bizonyítják a CUPL4 belső alias-kulcsát vagy a 4.0a JED-kimenetet.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **265 / 516**.
- Még nyitott sor: **251**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Huszonharmadik keresési kör – TI EP sorozat

A Texas Instruments 1990 Programmable Logic Data Book alapján **5 további jelöltsor** kapott közvetlen gyártói megerősítést:

- `ep320` – EP330
- `ep600` – EP610
- `ep600` – EP630
- `ep900` – EP910
- `ep1800` – EP1810

A TI adatkönyv külön adatlapokat közöl az EP610 és EP630 16-macrocellás, az EP910 24-macrocellás és az EP1810 48-macrocellás EPLD-khez. Az EP610/EP630 esetében 24 lábú DIP és 28 lábú chip-carrier tokozást, az EP1810 esetében 68 lábú tokcsaládot is dokumentál. Az EP330 külön TI adatlapja szintén előkerült.

Források:
- https://www.bitsavers.org/components/ti/_dataBooks/1990_TI_Programmable_Logic_Data_Book.pdf#page=37
- https://www.bitsavers.org/components/ti/_dataBooks/1990_TI_Programmable_Logic_Data_Book.pdf#page=55
- https://www.bitsavers.org/components/ti/_dataBooks/1990_TI_Programmable_Logic_Data_Book.pdf#page=102
- https://device.report/m/7eccfd4f8a63177bc9aa8510ee8f21030c0d3c38b7971bc0430a5d81120a6368

**Gyártói névmegjegyzés:** az Altera 1991-es adatkönyve szintén a Classic EP családba sorolja az EP330/610/630/910/1810 neveket. A TI saját 1990-es adatkönyve azonban közvetlenül bizonyítja, hogy ezek a típusok TI termékdokumentációban is szerepelnek. A TSV gyártójelölt mezőjét ezért nem módosítottam; a két gyártói dokumentációs nyomot a napló együtt őrzi.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **270 / 516**.
- Még nyitott sor: **246**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Huszonnegyedik keresési kör – Signetics 1987 PLD Data Book

A Signetics 1987 Application Specific Products PLD Data Book további **4 jelöltsort** erősített meg közvetlenül:

- `f100` – PLS100
- `f173` – PLUS173
- `f473` – PLC473
- `f179` – PLS179

A gyártói termékcsalád-táblázat a típusokat architektúraosztállyal és konfigurációval közli. A hasonló 82S/PLS jelöléseket nem kezeltem automatikusan egyezőnek: csak a táblázatban pontosan szereplő név került megjelölésre.

Források:
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1987_Signetics_pldData.pdf#page=22
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1987_Signetics_pldData.pdf#page=16

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **274 / 516**.
- Még nyitott sor: **242**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Huszonötödik keresési kör – National ECL PAL regiszteres/latch változatok

A National 1986 Programmable Logic Design Guide ECL PAL termékválasztója alapján **6 további jelöltsor** kapott megerősítést:

- `p1016ld4` – PAL1016LD4 és PAL10016LD4
- `p1016ld8` – PAL1016LD8 és PAL10016LD8
- `p1016rd4` – PAL1016RD4 és PAL10016RD4

A gyártói táblázat ezeket a 10/10016 ECL PAL-család regiszteres/latch-es változataiként, 24 lábú eszközcsaládban és 6 ns-os sebességosztállyal sorolja fel. A PAL1016RM4/PAL10016RM4 jelöléseket nem vettem ide, mert a megtalált táblázat csak RM4A változatot tartalmaz.

Forrás:
- https://ftpmirror.your.org/pub/misc/bitsavers/pdf/national/_dataBooks/1986_National_Programmable_Logic_Design_Guide.pdf#page=7

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **280 / 516**.
- Még nyitott sor: **236**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Huszonhatodik keresési kör – Atmel és SEEQ

További **3 jelöltsor** kapott gyártói megerősítést vagy pontosító megjegyzést:

- Atmel `g16v8` – ATF16V8B/L: az ATF16V8B fizikai PLD-típust a Microchip/Atmel gyártói termékoldala és adatlapja igazolja. A „B/L” összevont jelölés azonban nem pontos rendelési kód; a gyártói adatlap B, BQ és BQL változatokat sorol.
- SEEQ `p20ra10` – 20RA10Z: a SEEQ 1988 Data Book 24 lábú aszinkron EEPLD-ként sorolja fel.
- SEEQ `p26v12` – 26V12H: a SEEQ 1988 Data Book 28 lábú versatile EEPLD-ként sorolja fel.

Források:
- https://www.microchip.com/en-us/product/atf16v8b
- https://media.digikey.com/pdf/Data%20Sheets/Atmel%20PDFs/ATF16V8B%2C%20BQ%2C%20BQL.pdf#page=1
- https://bitsavers.computerhistory.org/components/seeq/_dataBooks/1988_SEEQ_Data_Book.pdf#page=13

## Kiegészítő megfigyelés – Cypress architektúrakódok és SGS RAL

A Cypress 1994/1996 adatkönyvek szerint a PLDC20G10 egyetlen fizikai 24 lábú generic PLD, amely többek között 12L10, 14L8, 16L6, 18L4, 20L2, 20R4/R6/R8 és 20L8/20L10 logikai konfigurációkat helyettesíthet. Ezért a nyitott Cypress `C12L10`, `C14L8`, `C16L6`, `C18L4`, `C20L2`, `C20L10`, `C20R4/R6/R8` jelölteket nem szabad automatikusan külön fizikai gyártói rendelési kódnak tekinteni. Ezeknél a CUPL4 token és a Cypress fizikai eszköznév közötti kapcsolatot külön kell tisztázni.

Az SGS-Thomson 1988 GAL kézikönyv a RAL kódokat nem önálló fizikai eszközként, hanem a GAL16V8/GAL20V8 programozóoldali architektúra-/pin-kódjaként magyarázza: PAL-minta GAL-ba másolásakor a RAL-kód választja ki az OLMC konfigurációt. Emiatt a nyitott RAL jelöltek fizikai alkatrésznévként való értelmezése nem igazolt; a kódok architektúra-emulációs szerepét külön kell kezelni.

Források:
- https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1994_Cypress_Programmable_Logic_Data_Book.pdf#page=49
- https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1996_Cypress_Programmable_Logic_Data_Book.pdf#page=62
- https://ftpmirror.your.org/pub/misc/bitsavers/components/sgs/_dataBooks/1988_SGS-THOMSON_Programmable_Logic_Manual_GAL_Products_1st_Ed.pdf#page=174

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **283 / 516**.
- Még nyitott sor: **233**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Huszonhetedik keresési kör – TI PALR/PALT, PAD, FPGA és FPLA

A Texas Instruments gyártói adatkönyvei alapján **12 további jelöltsor** kapott megerősítést:

- `f529` – TIBFPGA529
- `f839` – TIFPLA839
- `p16n8` – TIBPAD16N8
- `p18n8` – TIBPAD18N8
- `p19l8r` – TIBPALR19L8
- `p19r4r` – TIBPALR19R4
- `p19r6r` – TIBPALR19R6
- `p19r8r` – TIBPALR19R8
- `p19l8t` – TIBPALT19L8
- `p19r4t` – TIBPALT19R4
- `p19r6t` – TIBPALT19R6
- `p19r8t` – TIBPALT19R8

A TI 1986 TTL Data Book a PALR19 regiszteres bemenetű és PALT19 latch-bemenetű családok mind a négy változatát dokumentálja. A TI 1988/1990 Programmable Logic Data Book külön adatlapot ad a PAD16N8 és PAD18N8 címd dekóderekhez. A TIFPGA529 8×8×8 gate array, a TIFPLA839 pedig 14×32×6 FPLA a TI 1985-ös adatkönyvében.

Források:
- https://bitsavers.computerhistory.org/components/ti/_dataBooks/1986_TI_The_TTL_Data_Book_Vol_4.pdf#page=150
- https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf#page=56
- https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1990_TI_Programmable_Logic_Data_Book.pdf#page=120
- https://electronicsandbooks.com/edt/manual/Electronic%20Component%20Databook%20Datasheet/Brand/Texas%20Instruments/Data%20Book/1985%20Texas%20Instruments%20The%20TTL%20Data%20Book%20for%20Design%20Engineers%20Volume%203%20European%20Edition%203880780579%20%5B350%5D.pdf#page=147

**Néveltérés nyitva hagyva:** a jelölttábla `TIBFPLS506` alakot tartalmaz, miközben a TI 1988 adatkönyvben a típus `TIBPLS506` (F nélkül) alakban szerepel. Ezt nem javítottam automatikusan, mert a CUPL4 tokenhez tartozó gyártói írásmódot külön kell tisztázni.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **295 / 516**.
- Még nyitott sor: **221**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Huszonnyolcadik keresési kör – TI sequencer, CMOS PAL és ECL PAL típusok

További **11 jelöltsor** kapott gyártói megerősítést vagy névalak-pontosítást:

- `f105` – TIB82S105
- `f167` – TIB82S167
- `f507` – TIBPSG507
- `f839` – TIFPLA840
- `p18v8` – TICPAL18V8
- `p1016p8` – TIEPAL10H16P8 és TIEPAL10016P8
- `p1016et6` – PAL10H16ET6, PAL10016ET6, PAL10H16TE6 és PAL10016TE6

A TI 1988 Programmable Logic Data Book külön adatlapokat közöl a TIB82S105B/167B sequencerekhez és a TIBPSG507C/M programozható szekvenciagenerátorhoz. A TIFPLA840 a 14×32×6 FPLA család nyitott kollektoros kimenetű tagja. A TICPAL18V8 Advanced EPIC CMOS Generic PAL, 20 lábú, 8 macrocellás eszköz. A TIEPAL ECL családnál a TI adatkönyv teljes, TIE prefixű típusneveket sorol fel; a CUPL4 jelölttábla négy rövid alakjából hiányzik a prefix, ezért ezt külön rögzítettem, nem kezeltem külön rendelési kódként.

Források:
- https://device.report/m/58f94626777034986ddfb15e213ec154fcaef06b6657a2ceea9b949709dbe61e
- https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf#page=193
- https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1990_TI_Programmable_Logic_Data_Book.pdf#page=11
- https://bitsavers.trailing-edge.com/components/ti/proLogic/TI_The_proLogic_Compiler_Users_Guide_V1.97_1989.pdf#page=91
- https://electronicsandbooks.com/edt/manual/Electronic%20Component%20Databook%20Datasheet/Brand/Texas%20Instruments/Data%20Book/1985%20Texas%20Instruments%20The%20TTL%20Data%20Book%20for%20Design%20Engineers%20Volume%203%20European%20Edition%203880780579%20%5B350%5D.pdf#page=147
- https://www.datasheetarchive.com/?q=TICPAL18V8

A TIBFPLS506 jelölt továbbra is nyitott: a TI dokumentáció a típust TIBPLS506 alakban írja, tehát a CUPL4 jelöltben szereplő F betűt nem tekintem bizonyítottnak. A TICPAL16RSP4/6/8 és TICPAL16SP8 jelöltekhez ebben a körben nem találtam pontos gyártói adatlapot.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **306 / 516**.
- Még nyitott sor: **210**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Huszonkilencedik keresési kör – Altera EP1210 és Intel 85C508

További **2 jelöltsor** kapott gyártói dokumentációs megerősítést:

- Altera `ep1200` – EP1210: a gyártói adatlap OCR-másolata 28 macrocellás, 1200+ kapus EPLD-ként azonosítja; a terméktörténeti forrás 40 lábú DIP és 44 lábú J-lead kiviteleket ad meg. Az EP1210 az EP1200 logikai funkcióinak kisebb CHMOS változata.
- Intel `pc508` – 85C508: az Intel 1989 Microcomputer Programmable Logic Handbook külön adatlapot indexel hozzá; az Intel 486 kézikönyv gyors CHMOS EPLD address decoder/latch eszközként hivatkozik rá.

Források:
- https://www.worldradiohistory.com/Archive-Electronics/80s/86/Electronics-1986-01-27.pdf#page=36
- https://www.datasheetarchive.com/?q=ep1210
- https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1989_Microcomputer_Programmable_Logic_Handbook.pdf#page=7
- https://www.ardent-tool.com/CPU/docs/Intel/486/manuals/240552-001.pdf#page=174

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **308 / 516**.
- Még nyitott sor: **208**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Harmincadik keresési kör – AMD 1990 PAL Device Data Book

Az AMD 1990 PAL Device Data Book termékáttekintője és alfanumerikus indexe alapján **12 további jelöltsor** kapott gyártói megerősítést:

- `f30s16` – PLS30S16
- `p18p8` – AMPAL18P8
- `p20c1` – PAL20C1
- `p20r4` – PALC20R4Z
- `p20r6` – PALC20R6Z
- `p20r8` – PALC20R8Z
- `p22p10a` – AMPAL22P10
- `p22v10` – AMPAL22V10 és PALCE22V10
- `p26v12` – PALCE26V12
- `g16v8` – PALCE16V8
- `g20v8` – PALCE20V8

Az AMD könyv a CMOS EE, TTL PAL, ECL PAL és sequencer termékcsaládokat külön választja, a típusokhoz adatlapoldalakat és lábszámokat is ad. A hasonló, de eltérő előtagú AMPAL/PALCE változatokat nem vontam össze automatikusan; csak a pontosan szereplő típusnév került megjelölésre.

Források:
- https://www.bitsavers.org/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf#page=3
- https://www.bitsavers.org/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf#page=14
- https://www.bitsavers.org/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf#page=40

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **320 / 516**.
- Még nyitott sor: **196**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Harmincegyedik keresési kör – Sprague PAL keresztazonosítás

A Lattice Semiconductor 1991 GAL Data Book saját GAL Product Line Cross Reference táblázata **6 Sprague típust** sorol fel név szerint:

- `p16l8` – SPL16LC8
- `p16r4` – SPL16RC4
- `p16r6` – SPL16RC6
- `p16r8` – SPL16RC8
- `p20l8` – SPL20LC8
- `p20x8` – SPL20XC8

Ez a Lattice saját gyártói dokumentumában szereplő keresztazonosítás, tehát a Sprague típusszámok létezését alátámasztja, de nem helyettesíti a Sprague saját adatlapját. A pontos elektromos jellemzők, tokozások és rendelési változatok ezért nyitottak maradnak.

Forrás:
- https://bitsavers.trailing-edge.com/components/latticeSemiconductor/_dataBooks/1991_Lattice_GAL_Data_Book.pdf#page=151

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **326 / 516**.
- Még nyitott sor: **190**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Harminckettedik keresési kör – Lattice GAL és ispGAL termékindex

A Lattice 1991 GAL Data Book saját termékindexe alapján **11 további jelöltsor** kapott megerősítést:

- `g18v10` – GAL18V10
- `g20ra10` – GAL20RA10
- `g26cv12` – GAL26CV12
- `g6001` – GAL6001
- `g16v8s` – ispGAL16Z8
- `g16v8ma/ms/as` – GAL16V8A/B
- `g20v8ma/ms/as` – GAL20V8A/B

A termékindex a GAL18V10, GAL20RA10, GAL26CV12, GAL6001 és ispGAL16Z8 eszközöknél pinszámot, sebességet, áramfelvételt és funkcionális besorolást is közöl. Az A/B suffix-családokat a termékindex külön GAL16V8 és GAL20V8 termékcsaládként sorolja fel. Ez elsődleges Lattice gyártói dokumentum.

Forrás:
- https://bitsavers.trailing-edge.com/components/latticeSemiconductor/_dataBooks/1991_Lattice_GAL_Data_Book.pdf#page=2

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **337 / 516**.
- Még nyitott sor: **179**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Harmincharmadik keresési kör – National DMPAL és PAL16P8V

További **3 jelöltsor** kapott megerősítést:

- `p12l10` – DMPAL12L10
- `p14l8` – DMPAL14L8
- `p16p8v` – PAL16P8V

A DMPAL12L10 és DMPAL14L8 a National Semiconductor PAL Series 24 saját adatlapjaiban szerepel. A PAL16P8V-t a National 20AP high-speed PAL sorozat adatlap-/termékindexe azonosítja; az eredeti gyártói adatlap teljes példányát még keresni kell, ezért ez a megjegyzés gyengébb bizonyító erejű.

Források:
- https://www.alldatasheet.com/view_datasheet.jsp?Searchword=PAL1
- https://www.alldatasheet.com/view_datasheet.jsp?Searchword=L14&list=106&sField=1
- https://www.alldatasheet.jp/view.jsp?Searchword=PAL16P8

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **340 / 516**.
- Még nyitott sor: **176**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Harmincnegyedik keresési kör – Signetics PLUS/PLHS/PLC termékcsaládok

A Philips Components/Signetics 1990 Programmable Logic Devices Data Handbook alapján **10 további jelöltsor** kapott megerősítést:

- `p16l8` – PLHS16L8 (gyártói változatok: A/B)
- `p16r4` – PLUS16R4
- `p16r6` – PLUS16R6
- `p16r8` – PLUS16R8
- `p18p8` – PLHS18P8 (gyártói változatok: A/B)
- `p18v8` – PLC18V8Z
- `p20l8` – PLUS20L8
- `p20r4` – PLUS20R4
- `p20r6` – PLUS20R6
- `p20r8` – PLUS20R8

A gyártói kézikönyv a PLUS16 és PLUS20 sorozatoknál az architektúrát, regiszter-/kombinációs kimeneteket, 20/24 lábú tokokat és a DIP/PLCC rendelési suffixeket is közli. A PLHS16L8 és PLHS18P8 esetén A/B változatokat sorol fel. A PLC18V8Z a termékválasztóban 20 lábú eszközként szerepel.

Források:
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf#page=13
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf#page=62
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf#page=117
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf#page=118

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **350 / 516**.
- Még nyitott sor: **166**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Harmincötödik keresési kör – Harris CMOS PAL és 82S153 variáns

További **3 jelöltsor** kapott Harris gyártói dokumentációs megerősítést:

- `f153` – HPL82S153: a Harris 1984 Bipolar Data Book a típust teljesen `HPL-77153/82S153` alakban dokumentálja; a jelölttábla rövid alakja nem önálló rendelési kód.
- `p16r4` – HPL16RC4
- `p16r6` – HPL16RC6

A Harris 1984 CMOS Data Book a HPL16RC4/RC6/RC8 családot 20 lábú CMOS HPL PAL-ként közli, a regiszteres kimenetek számát típusonként megadva. A HPL82S153 esetében a Harris Bipolar Data Book 20 lábú, 18×42×10 PLA-ként ad funkcionális diagramot és programozási leírást.

Források:
- https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_CMOS.pdf#page=143
- https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_Bipolar.pdf#page=126
- https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_Bipolar.pdf#page=129

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **353 / 516**.
- Még nyitott sor: **163**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Harminchatodik keresési kör – Signetics PLUS153, PHD16 és PLC család

További **6 jelöltsor** kapott gyártói megerősítést:

- `f153` – PLUS153B/D: 18×42×10 FPLA, 20 lábú.
- `p16n8` – PHD16N8: a gyártói adatlap pontos típusa PHD16N8-5; 16×16×8 programmable high-speed decoder, 20 lábú.
- `f415` – PLC415: Philips Components-Signetics 1990 adatlap, 17×68×8 CMOS programmable logic sequencer.
- `f42va12` – PLC42VA12: Philips 1993 adatlap, 42×105×12 CMOS multi-function PLD; 24 lábú DIP és 28 lábú PLCC.
- `f16v8` – PLC16V8: Signetics 1989 Series 20 erasable/OTP PAL adatlap, 20 lábú.
- `f20v8` – PLC20V8: Signetics 1989 Series 24 erasable/OTP PAL adatlap, 24 lábú DIP/PLCC és kerámia ablakos kivitel.

Források:
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf#page=143
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf#page=72
- https://www.bitsavers.org/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=62
- https://www.bitsavers.org/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=102
- https://lb-pub.se.aws.datasheetarchive.com/?q=plc415
- https://dtsheet.com/doc/208211/philips-plc42va12

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **359 / 516**.
- Még nyitott sor: **157**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Harminchetedik keresési kör – Signetics 82S sequencerek és PLUS105

**7 jelöltsor** kapott külső megerősítést:

- `f155` és `p16r4` – 82S155
- `f157` – 82S157
- `f159` – 82S159
- `f167` – 82S167
- `f173` – 82S173
- `f105` – PLUS105

A Signetics 1981 Integrated Fuse Logic Data Book közvetlenül dokumentálja a 82S155/157/159 tri-state sequencer családot, 20 lábú slimline tokkal. A 82S167A esetében a TI 1985 adatlap kifejezetten a Signetics 82S167A-val való csereszabatosságot közli. A 82S173 történeti aliasát az ICT PEEL273 gyártói dokumentáció a korábbi 82S173 jelölésként adja meg. A PLUS105 a Signetics 1990 adatkönyvben 16×48×8 sequencer családként szerepel; konkrét rendelési változatai PLUS105-40/-55.

Források:
- https://www.bitsavers.org/components/signetics/_dataBooks/1981_Integrated_Fuse_Logic.pdf.pdf#page=76
- https://electronicsandbooks.com/edt/manual/Electronic%20Component%20Databook%20Datasheet/Brand/Texas%20Instruments/Data%20Book/1985%20Texas%20Instruments%20The%20TTL%20Data%20Book%20for%20Design%20Engineers%20Volume%203%20European%20Edition%203880780579%20%5B350%5D.pdf#page=161
- https://bitsavers.trailing-edge.com/components/ict/1990_ICT_CMOS_Programmable_Products.pdf#page=170
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf#page=198
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf#page=31

A 82S162/163, 82S161 és 82S168 jelöltek továbbra is nyitottak: a most talált programozóadapter-lista önmagában nem gyártói eszközadatlap, a közvetlen típusazonosító bizonyíték még hiányzik.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **366 / 516**.
- Még nyitott sor: **150**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Harmincnyolcadik keresési kör – TI PAL16 és PSG507 rövid névalak

További **5 jelöltsor** kapott megerősítést/pontosítást:

- `p16l8` – TIBPAL16L8
- `p16r4` – TIBPAL16R4
- `p16r6` – TIBPAL16R6
- `p16r8` – TIBPAL16R8
- `f507` – PSG507: a TI gyártói dokumentumok teljes alakja TIBPSG507C/M; a CUPL4 jelölt a TIB prefixet és a rendelési suffixet elhagyja.

A TI programozási útmutató a PAL16L8/R4/R6/R8 típusokat név szerint, a 20 lábú PAL16 családban sorolja fel. A TIBPSG507 a 13×80×8 programmable sequence generator család része.

Források:
- https://www.ti.com/lit/ug/szza050/szza050.pdf#page=1
- https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf#page=193

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **371 / 516**.
- Még nyitott sor: **145**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Harminckilencedik keresési kör – AMD PAL16H és CMOS PALCE/29M

További **6 jelöltsor** kapott gyártói megerősítést:

- `p16h8` – AMPAL16H8
- `p16hd8` – AMPAL16HD8
- `p16ld8` – AMPAL16LD8
- `p20ra10` – PALCE20RA10
- `p29m16` – AMPALC29M16
- `p29ma16` – AMPALC29MA16

A Harris 1984 Bipolar Data Book AMD-part cross-reference táblázata közvetlenül felsorolja az AmPAL16H8/HD8/LD8 típusokat, és a megfelelő HPL-77215/77318/77317 eszközökkel rendeli össze őket. Ez másik gyártó elsődleges dokumentumában szereplő keresztazonosítás. Az AMD 1988 PAL Device Data Book indexe az AmPALC29M16 és AmPALC29MA16 24 lábú E² CMOS eszközöket külön adatlapoldallal sorolja fel. A PALCE20RA10-hez a Lattice/Vantis gyártói adatlap 24 lábú aszinkron EE CMOS PAL-t és DIP/PLCC változatokat közöl.

Források:
- https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_Bipolar.pdf#page=17
- https://archive.decromancer.ca/bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf#page=13
- https://www.latticesemi.com/en/Support/MatureAndDiscontinuedDevices/PALPALCE
- https://dtsheet.com/doc/1281413/palce20ra10-family-data-sheet

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **377 / 516**.
- Még nyitott sor: **139**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Negyvenedik keresési kör – National ECL PAL suffix nélküli családnevek

**6 jelöltsor** kapott pontosító külső megjegyzést:

- `p1016p4` – PAL1016P4 és PAL10016P4
- `p1016c4` – PAL1016C4 és PAL10016C4
- `p1016pe8` – PAL10016PE8
- `p1016rm4` – PAL1016RM4 és PAL10016RM4

A National 1993 Programmable Logic Devices Data Book nem a suffix nélküli alakokat adja meg teljes rendelési kódként, hanem PAL1016P4A/PAL10016P4A, P4-2, C4-2, PE8-3 és RM4A változatokat sorol fel. A jelölt alakokat ezért csak család-/architektúra-rövidítésként tekintem megerősítettnek, nem teljes order code-ként.

Források:
- https://www.bitsavers.org/components/national/_dataBooks/1993_National_Programmable_Logic_Devices_Databook_and_Design_Guide.pdf#page=11
- https://bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=14

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **383 / 516**.
- Még nyitott sor: **133**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Negyvenegyedik keresési kör – AMD ECL PAL és MMI PROSE

További **9 jelöltsor** kapott gyártói megerősítést:

- `p1016et6` – AMPAL10H20EG8 és AMPAL10020EG8
- `p1016et6` – AMPAL10H20EV8 és AMPAL10020EV8
- `p14r21` – PMS14R21
- `p20rp4` – AMPAL20RP4
- `p20rp6` – AMPAL20RP6
- `p20rp8` – AMPAL20RP8
- `p20rp10a` – AMPAL20RP10

Az AMD ECL PAL adatlapcsalád az EG8 és EV8 eszközöket 8 macrocellás ECL PAL-ként, 24/28 lábú kivitelekkel dokumentálja. Az AMD 1988 PAL Device Data Book Programmer Reference Guide az AmPAL20RP4/6/8/10 családokat konkrét AUA/B suffixű rendelési változatokkal sorolja fel. A PMS14R21 az MMI PALASM 2 kézikönyvben PROSE sequencerként szerepel: 14 bemenet, 8 kimenet, 128 állapot, 24-pin DIP és 28-pin PLCC/LCC.

Források:
- https://www.datasheetarchive.com/?q=0020ev8
- https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf#page=111
- https://www.bitsavers.org/components/mmi/palasm_pleasm/PALASM_2_Software_Jul87.pdf#page=30
- https://device.report/m/1ca2d08993138223d7928ad2110741a14d0f89f2414f6871ef2ec5b4af9f04bc

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **392 / 516**.
- Még nyitott sor: **124**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Negyvenkettedik keresési kör – Fairchild 16P8B és 16RPxB

**3 további jelöltsor** kapott gyártói megerősítést:

- `p16p8` – F16P8
- `p16rp4` – F16RP4
- `p16rp6` – F16RP6

A Fairchild 1986 Memory Data Book TTL Programmable Logic fejezete a 16P8B, 16RP4B és 16RP6B típusokat név szerint felsorolja, 20 lábú DIP/ceramic és flat-pack kivitelekkel. A CUPL4 jelölttábla F-prefixe architektúra-mnemonikának tűnik; a gyártói alkatrészjelölés a 16P8B/16RPxB alak.

Forrás:
- https://www.rsp-italy.it/Electronics/Databooks/Fairchild/_contents/Fairchild%20Memory%20Data%20Book%201986.pdf#page=8

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **395 / 516**.
- Még nyitott sor: **121**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Negyvenharmadik keresési kör – VLSI VP EPLD típusok

**6 további jelöltsor** kapott keresztforrásos megerősítést:

- `p10p8` – VP10P8
- `p12p6` – VP12P6
- `p14p4` – VP14P4
- `p16p2` – VP16P2
- `p16rp4` – VP16RP4
- `p16rp6` – VP16RP6

Az 1989 IC Master VLSI Technology termékindexe mindegyik típust külön sorban felsorolja, a VLSI termékismertető oldalszámával. A Data I/O Model 60A programmer device list ugyanezeket VTI EPLD-ként, DIP tokozással és programozói algoritmus-azonosítóval közli. Két független másodlagos forrás támasztja alá a fizikai eszközök létezését; az eredeti VLSI adatlapokat még meg kell találni.

Források:
- https://manuals.plus/m/704d2034a34dd74d5be447def70a35de433b9583d1d6c9cc8e59732a0b06d406.pdf#page=176
- https://bitsavers.org/test_equipment/dataIO/unisite/Device_lists/MOD60A.pdf#page=24

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **401 / 516**.
- Még nyitott sor: **115**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Negyvennegyedik keresési kör – Cypress architektúrakódok és RAL-emulációs jelölések elkülönítése

Ez a kör **nem növelte** a gyártói típusnévvel megerősített sorok számát; viszont 86 jelöltsor értelmezését pontosította:

- **10 Cypress sor:** a Cypress 1994/1996 adatkönyvek a PLDC20G10-et egyetlen fizikai 24 lábú generic PLD-ként írják le, amely több PAL-architektúrát emulál. A C12L10/C14L8/C16L6/C18L4/C20L2/C20L10/C20R4/R6/R8 jelöltek ezért architektúra-kódnak tűnnek, nem külön Cypress order code-nak. A PALC20L8 jelölt is gyanús: a család PALC20, a konkrét funkcionális eszköznév PALC16L8.
- **76 RAL sor:** az SGS-Thomson 1988 GAL Programming Manual a RALxx kódokat GAL16V8/GAL20V8 programozóoldali PAL-emulációs architektúra-/pin-kódként magyarázza. Ezek nem önálló fizikai PLD alkatrésznevek; a fizikai eszköz a megfelelő GAL.

Források:
- https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1994_Cypress_Programmable_Logic_Data_Book.pdf#page=49
- https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1996_Cypress_Programmable_Logic_Data_Book.pdf#page=62
- https://ftpmirror.your.org/pub/misc/bitsavers/components/sgs/_dataBooks/1988_SGS-THOMSON_Programmable_Logic_Manual_GAL_Products_1st_Ed.pdf#page=174

Ezeket a sorokat nem számoltam gyártói fizikai típusnévként megerősítettnek, ezért a 401/516 számláló változatlan.

## Aktuális állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **401 / 516**.
- Még nyitott sor: **115**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Negyvenötödik keresési kör – Signetics 82S100/101/105

**3 további jelöltsor** kapott közvetlen gyártói megerősítést:

- `f100` – 82S100: 16×48×8 tri-state bipolar FPLA, 28 lábú DIP.
- `f100` – 82S101: 16×48×8 open-collector bipolar FPLA, 28 lábú DIP.
- `f105` – 82S105: 16×48×8 field-programmable logic sequencer.

A Signetics 1981 Integrated Fuse Logic Data Book külön adatlapokat és tartalomjegyzéki hivatkozást ad mindhárom típushoz.

Források:
- https://www.bitsavers.org/components/signetics/_dataBooks/1981_Integrated_Fuse_Logic.pdf.pdf#page=3
- https://www.bitsavers.org/components/signetics/_dataBooks/1981_Integrated_Fuse_Logic.pdf.pdf#page=23

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **404 / 516**.
- Még nyitott sor: **112**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Negyvenhatodik keresési kör – Lattice/SGS GAL16V8 és GAL20V8

**7 jelöltsor** kapott megerősítést:

- Lattice `GAL16V8`, `GAL16V8A`, `GAL20V8`, `GAL20V8A` – a Lattice 1989/1991 adatkönyvek saját fizikai GAL-eszközadatlapjai.
- SGS-Thomson `GAL16V8` és `GAL20V8` – a Lattice 1989 GAL Product Line Cross Reference táblázata SGS gyártói part numberként sorolja fel; ez másik PLD-gyártó elsődleges dokumentumában szereplő keresztazonosítás, nem SGS saját adatlap. A GAL16V8 duplikált belső jelöltsora is kapott megjegyzést.

A Lattice 1992 katonai rendelési táblázat a GAL16V8 20 lábú CERDIP/LCC, a GAL20V8 24 lábú CERDIP és 28 lábú LCC rendelési változatait, sebesség- és SMD-kódjait is közli.

Források:
- https://www.bitsavers.org/components/latticeSemiconductor/_dataBooks/1989_Lattice_GAL_Data_Book.pdf#page=43
- https://www.bitsavers.org/components/latticeSemiconductor/_dataBooks/1992_Lattice_GAL_Data_Book.pdf#page=181
- https://www.ampr.poznan.ws/users/sp3uqs/pdf/gal_cros.pdf#page=2

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **411 / 516**.
- Még nyitott sor: **105**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Negyvenhetedik keresési kör – National GAL16V8A/GAL20V8A

**2 további jelöltsor** kapott közvetlen gyártói megerősítést:

- National `GAL16V8A`: a National 1993 adatkönyv külön GAL16V8/A adatlapot ad, 20 lábú EE CMOS GAL-ként, DIP/PLCC rendelési suffixekkel.
- National `GAL20V8A`: a National 1993 adatkönyv külön GAL20V8A adatlapot ad, 24 lábú EE CMOS GAL-ként, 12/15 ns változatokkal és DIP/PLCC rendelési suffixekkel.

Források:
- https://www.bitsavers.org/components/national/_dataBooks/1993_National_Programmable_Logic_Devices_Databook_and_Design_Guide.pdf#page=41
- https://www.bitsavers.org/components/national/_dataBooks/1993_National_Programmable_Logic_Devices_Databook_and_Design_Guide.pdf#page=60
- https://www.bitsavers.org/components/national/_dataBooks/1993_National_Programmable_Logic_Devices_Databook_and_Design_Guide.pdf#page=61

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **413 / 516**.
- Még nyitott sor: **103**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Negyvennyolcadik keresési kör – SGS-Thomson GAL16Z8 és GAL6001

**2 további jelöltsor** kapott közvetlen gyártói megerősítést:

- `g16z8` – GAL16Z8: az SGS-Thomson 1988 GAL Products Manual külön adatlapot közöl; 24 lábú, 8 macrocellás, in-system reprogrammable E²CMOS GAL.
- `g6001` – GAL6001: az SGS-Thomson 1992 GAL Data Book a GAL6001S családot dokumentálja, 24 lábú PDIP és 28 lábú PLCC tokozással, 30/35 ns és half-power változatokkal. A GAL6001 a család rövid neve; teljes order code például GAL6001S-30HB1.

Források:
- https://bitsavers.trailing-edge.com/components/sgs/_dataBooks/1988_SGS-THOMSON_Programmable_Logic_Manual_GAL_Products_1st_Ed.pdf#page=56
- https://bitsavers.trailing-edge.com/components/sgs/_dataBooks/1992_SGS-THOMSON_GAL_Programmable_Logic_Devices_Databook_1st_Ed.pdf#page=28

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **415 / 516**.
- Még nyitott sor: **101**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Negyvenkilencedik keresési kör – Signetics N82S sequencer/FPLA család

**5 további jelöltsor** kapott megerősítést, és két gyártó-hozzárendelést pontosítottam:

- `f161` – 82S161: N82S161, 12×48×8 FPLA, 24 láb.
- `f162` – 82S162: N82S162, 16×5 FPLA, 24 láb.
- `f163` – 82S163: N82S163, 12×9 FPLA, 24 láb.
- `f105` – N82S105: 16×48×8 FPLS, 28 lábú műanyag DIP/PLCC.
- `f167` – N82S167: 14×48×6 FPLS, 24 lábú műanyag DIP.

A két N-prefixes jelöltsor korábbi „Texas Instr.” gyártójelöltjét **Signetics** értékre javítottam. A TI TIB82S105B/TIB82S167B külön, TI-prefixes másodforrású termékek; az N82S jelölés a Signetics/Philips családhoz tartozik.

Forrás:
- https://www.retronik.fr/DOCUMENTS/Composants/RTC/1986_RTC_Guide_Ingenieur.pdf#page=168

A N82S168 és N82S179 ugyanebben a táblázatban csillaggal, „in preparation” státusszal szerepel; ezért ezeket nem jelöltem gyártott fizikai eszközként megerősítettnek.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **420 / 516**.
- Még nyitott sor: **96**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Ötvenedik keresési kör – AMD PAL20S10, PAL23S8 és PALC18U8

**3 további jelöltsor** kapott megerősítést, és két gyártó-hozzárendelést javítottam:

- `f20s10` – PAL20S10: az AMD 1988 Programmer Reference Guide a shared-product-terms PAL20 család tagjaként sorolja fel.
- `p23s8` – PAL23S8: az AMD 1988 PAL Device Handbook külön adatlapot közöl; 20-pin PAL-based sequencer, 14 regiszter, 4 output macrocell és 6 buried state register.
- `p18u8` – PALC18U8: az ICT 1994 PEEL Products Data Book AMD cross-reference táblázata AMD eszközként sorolja fel, PEEL18CV8 funkcionális helyettesítéssel.

A PAL20S10 és PAL23S8 korábbi „nem megadott” gyártójelöltjét AMD/MMI-re javítottam. A PALC18U8 már AMD/MMI jelölés alatt szerepelt.

Források:
- https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf#page=101
- https://www.bitsavers.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf#page=159
- https://archive.decromancer.ca/bitsavers.org/components/ict/1994_ICT_PEEL_Products_Data_Book.pdf#page=19

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **423 / 516**.
- Még nyitott sor: **93**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Ötvenegyedik keresési kör – TI PAL rövidített jelöltek hozzárendelése

**3 további jelöltsor** kapott megerősítést, a gyártójelöltet Texas Instrumentsre javítottam:

- `p16h8` – PAL16H8 → TIBPAL16H8
- `p19l8r` – PAL19L8R → TIBPALR19L8
- `p19r6t` – PALT19R6 → TIBPALT19R6

A TI 1986/1988 adatkönyvek a teljes TIB-prefixes PAL16H8, PALR19L8 és PALT19R6 típusokat dokumentálják. A CUPL4 jelöltek rövidített/átírt családnevek, nem teljes gyártói rendelési kódok.

Források:
- https://www.ti.com/lit/ug/szza050/szza050.pdf#page=1
- https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1986_TI_The_TTL_Data_Book_Vol_4.pdf#page=150

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **426 / 516**.
- Még nyitott sor: **90**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Ötvenkettedik keresési kör – hiányzó gyártó-hozzárendelések pótlása

**4 jelöltsor** kapott megerősítést, és a hiányzó gyártójelöltet javítottam:

- `f330` – CY7C330 → Cypress: 28 lábú CMOS programmable synchronous state machine, 12 I/O macrocell, 256 product term.
- `ep600` – EP600 → Altera: 1988 Altera Data Book külön EPLD-típusként dokumentálja.
- `p20ra10` – PAL20RA10 → AMD/MMI: 24 lábú aszinkron PAL.
- `p20rs8` – PAL20RS8 → AMD/MMI: shared-product-terms PAL20 család.

Források:
- https://deramp.com/downloads/mfe_archive/050-Component%20Specifications/Cypress%20Semiconductor/1988_Cypress_CMOS_Data_Book.pdf#page=19
- https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1996_Cypress_Programmable_Logic_Data_Book.pdf#page=143
- https://bitsavers.org/components/altera/_dataBooks/1988_Altera_Data_Book.pdf#page=14
- https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf#page=101

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **430 / 516**.
- Még nyitott sor: **86**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Ötvenharmadik keresési kör – általános PAL22V10 gyártó-hozzárendelése

**1 további jelöltsor** kapott gyártói megerősítést:

- `p22v10` – PAL22V10 → AMD/MMI: az AMD gyártói PAL22V10 Family adatlapja a PAL22V10/A típust 24 lábú TTL versatile PAL-ként dokumentálja, 10 programozható macrocellel és 8–16 product term/kimenet szervezéssel. DIP, flatpack, PLCC és LCC kivitelek szerepelnek.

Források:
- https://www.tautec-electronics.de/Datenblaetter/Schaltkreise/PAL22V10.pdf#page=1
- https://datasheet.octopart.com/PAL22V10-7PC-AMD-datasheet-18512095.pdf#page=4

A PAL22V10 általános AMD/MMI családnévként került megjelölésre; a többi gyártó saját előtagos változatai külön jelöltsorok maradnak.

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **431 / 516**.
- Még nyitott sor: **85**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Ötvennegyedik keresési kör – általános PAL/GAL architektúra-mnemonikák

Ez a kör **nem növelte** a gyártói típusnévvel megerősített sorok számát; öt gyártó nélküli jelölt értelmezését pontosította:

- `PAL12P10`
- `PAL14P8`
- `PAL16P6`
- `GAL16V8`
- `GAL20V8`

Az Advanced PLD3/Protel dokumentáció kifejezetten kimondja, hogy a device mnemonic az architektúrát nevezi meg, nem magát az alkatrészt; egy mnemonic több gyártó fizikai eszközére is hivatkozhat. A PAL12P10/PAL14P8/PAL16P6 ezért általános PAL-architektúra-jelölésként, a GAL16V8/GAL20V8 pedig több gyártónál használt GAL-családnévként kezelendő. Egyik sem egyedi gyártói order code.

Forrás:
- https://www.paperzz.com/doc/5629484/protel-98-%E5%BD%93%E6%99%82%E3%81%AE%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0
- https://www.paperzz.com/doc/6711309/advanced-pld3-%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%82%AC%E3%82%A4%E3%83%89%E3%83%BB%E8%A8%80%E8%AA%9E%E3%83%AA%E3%83%95%E3%82%A1%E3%83%AC%E3%83%B3%E3%82%B9

A megjegyzések a táblában szerepelnek, de nem számoltam őket gyártói fizikai típusnévként megerősített soroknak.

## Aktuális állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **431 / 516**.
- Még nyitott sor: **85**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Ötvenötödik keresési kör – TIBFPLS506 elírás javítása

**1 jelöltsor** kapott megerősítést, és a jelölt típusszámot javítottam:

- `f506` – TIBFPLS506 → **TIBPLS506**

A TI 1987 gyártói adatlap címe TIBPLS506M/C, 13×97×8 field-programmable logic sequencer. A TI 1989 proLogic Device Cross Reference ugyancsak TIBPLS506 alakot használ. A TIBFPLS506 alak egy másodlagos programozólistán szereplő torzult írásmód volt, ezért a TSV-ben a gyártói név szerepel.

Források:
- https://device.report/m/58f94626777034986ddfb15e213ec154fcaef06b6657a2ceea9b949709dbe61e
- https://bitsavers.trailing-edge.com/components/ti/proLogic/TI_The_proLogic_Compiler_Users_Guide_V1.97_1989.pdf#page=91

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **432 / 516**.
- Még nyitott sor: **84**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Ötvenhatodik keresési kör – Harris/Fairchild/SGS nyitott jelölések negatív ellenőrzése

Ez a kör **nem növelte** a megerősített sorok számát; 13 nyitott jelöltsor értelmezését pontosította:

- **Harris HPL20R4/R6/R8 (3 sor):** a Harris 1984 Bipolar Data Book a HPL-77210/16R4, HPL-77211/16R6 és HPL-77212/16R8 eszközöket dokumentálja, de HPL20R4/R6/R8 típust nem. Ezek fizikai Harris alkatrésznévként nem igazoltak.
- **Fairchild F16L8/F16R4/R6/R8 és F20P8/F20RP4/RP6/RP8 (8 sor):** a Fairchild adatkönyvek a 16L8/16R4/16R6/16R8 és 20P8/20RPx családneveket suffixes rendelési kódokkal közlik, de F-prefixes Fairchild OPN nem került elő. Az Advanced PLD mnemonic rendszerben az F prefix FPLA architektúraosztályt is jelöl, ezért a F16/F20 alakok nem tekinthetők automatikusan gyártói order code-nak.
- **SGS GAL16V8A/GAL20V8A (2 sor):** az SGS 1988 GAL Products Manual GAL16V8 és GAL20V8 alaptípusokat dokumentál, A-suffixes változatot nem; a Lattice 1991 cross-reference is csak az A nélküli SGS jelöléseket sorolja fel.

Források:
- https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_Bipolar.pdf#page=20
- https://www.rsp-italy.it/Electronics/Databooks/Fairchild/_contents/Fairchild%20Memory%20Data%20Book%201986.pdf#page=8
- https://bitsavers.trailing-edge.com/components/sgs/_dataBooks/1988_SGS-THOMSON_Programmable_Logic_Manual_GAL_Products_1st_Ed.pdf#page=15
- https://www.ampr.poznan.ws/users/sp3uqs/pdf/gal_cros.pdf#page=2
- https://www.paperzz.com/doc/6711309/advanced-pld3-%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%82%AC%E3%82%A4%E3%83%89%E3%83%BB%E8%A8%80%E8%AA%9E%E3%83%AA%E3%83%95%E3%82%A1%E3%83%AC%E3%83%B3%E3%82%B9

## Aktuális állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **432 / 516**.
- Még nyitott sor: **84**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Ötvenhetedik keresési kör – AMD ECL PAL és PAL22IP6 névkorrekció

**3 jelöltsor** kapott megerősítést, és a hibás „Am” előtagot javítottam:

- `p1016p8` – AMPAL10H20G8 → **PAL10H20G8**
- `p1016p8` – AMPAL10H20P8 → **PAL10H20P8**
- `p22ip6` – AMPAL22IP6 → **PAL22IP6**

Az AMD 1988 PAL Device Handbook az ECL kombinációs és latch-es eszközöket PAL10H20P8/PAL10H20G8 néven közli; az AMD 1990 alfanumerikus indexe a PAL22IP6-hoz külön 2-212 adatlapoldalt rendel. Ezeknél az „Am” prefix nem része a gyártói típusszámnak.

Források:
- https://bitsavers.computerhistory.org/components/amd/programmable_logic/1988_AMD_PAL_Device_Handbook.pdf#page=37
- https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf#page=14

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **435 / 516**.
- Még nyitott sor: **81**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Ötvennyolcadik keresési kör – TI RSP PAL család másodlagos katalógusbizonyítéka

**7 jelöltsor** kapott másodlagos forrásból típusnév-megerősítést:

- `p20rsp4` – TIBPAL20RSP4
- `p20rsp6` – TIBPAL20RSP6
- `p20rsp8` – TIBPAL20RSP8
- `p16rsp4` – TICPAL16RSP4
- `p16rsp6` – TICPAL16RSP6
- `p16rsp8` – TICPAL16RSP8
- `p16sp8` – TICPAL16SP8

A Protel 98 TI PLD eszközkatalógus mind a hét típust pontos névvel felsorolja a TI PLD családban. Ez a kereskedelmi CAD könyvtárban szereplő eszköznevek és fizikai PLD-jelöltek létezését alátámasztja, de TI elsődleges adatlapot és részletes elektromos/tokadatot még nem találtam. A TSV-ben ezért a bizonyító erő másodlagosként van megjelölve.

Forrás:
- https://www.paperzz.com/doc/5629484/protel-98-%E5%BD%93%E6%99%82%E3%81%AE%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **442 / 516**.
- Még nyitott sor: **74**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Ötvenkilencedik keresési kör – Protel 98 National/AMD nyitott típusok

**6 jelöltsor** kapott másodlagos EDA-könyvtárbeli megerősítést:

- National `87X839`
- National `87X840`
- National `PAL1016LM4`
- National `PAL10016LM4`
- National `PAL10020RP4`
- AMD/MMI `PLS30K12`

A Protel 98 PLD-könyvtára a fenti típusokat a megfelelő gyártói PLD-csoport alatt, pontos típusszámmal sorolja fel. Ez a kereskedelmi EDA könyvtárban való előfordulást igazolja, de az eredeti gyártói adatlapok még hiányoznak; a TSV ezt másodlagos bizonyítékként kezeli.

Forrás:
- https://www.paperzz.com/doc/5629484/protel-98-%E5%BD%93%E6%99%82%E3%81%AE%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **441 / 516**.
- Még nyitott sor: **75**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Hatvanadik keresési kör – National PAL16RA8 névkorrekció

- `p16ra8` – a National Semiconductor 1990 Programmable Logic Devices Data Book külön adatlapot közöl a **PAL16RA8** eszközről: 20 lábú TTL PAL, DIP és PCC tokozási lehetőséggel.
- A korábbi `DMPAL16RA8` jelölt előtagját a gyártói adatkönyv nem támasztja alá; a jelölttáblában **PAL16RA8** alakra javítottam.
- A típusnév és fizikai PLD-létezés gyártói forrással igazolt. A CUPL4 belső alias és a 4.0a JED-kimenet nincs ezzel bizonyítva.

Forrás:
- https://bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=148

A `p12p10` PAL12P10 jelöltet külön architektúra-mnemonika megjegyzéssel láttam el; nem számít egyedi gyártói típusszámnak.

## Frissített állapot

- Külső gyártói adatkönyvvel igazolt jelöltsor: **442 / 516**.
- A `g16z8` Lattice/GAL16Z8 és `p22cv10` AMD/AMPAL22CV10 jelöltek pontos gyártói alakja továbbra sem igazolt.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Hatvanadik keresési kör – Lattice GAL16Z8 keresztforrás

**1 további jelöltsor** kapott másodlagos megerősítést:

- Lattice `GAL16Z8`: a Protel 98 Lattice PLD-katalógusa a típust Lattice gyártói csoportban is felsorolja. Az SGS-Thomson 1988 gyártói adatkönyv közvetlenül igazolja a GAL16Z8 fizikai eszközt, de a Lattice másodforrás/gyártó-hozzárendeléshez elsődleges Lattice adatlap még nem került elő.

Források:
- https://www.paperzz.com/doc/5629484/protel-98-%E5%BD%93%E6%99%82%E3%81%AE%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0
- https://bitsavers.trailing-edge.com/components/sgs/_dataBooks/1988_SGS-THOMSON_Programmable_Logic_Manual_GAL_Products_1st_Ed.pdf#page=56

## Frissített állapot

- Külső ellenőrzési megjegyzéssel ellátott jelöltsor: **442 / 516**.
- Még nyitott sor: **74**.
- A fizikai főlista továbbra is **326** soros; nem módosult.

## Hatvanegyedik keresési kör – AMPAL22CV10 nyitott névütközés

Ez a kör **nem növelte** a gyártói típusnévvel megerősített sorok számát. Az egyetlen teljesen nyitott, eddig forrásjegyzet nélküli jelölt:

- `p22cv10` – AMPAL22CV10

Az AMD 1988/1990 PAL adatkönyvek az AmPAL22V10/PAL22V10, illetve PALCE22V10 típusokat sorolják fel, de AMPAL22CV10 alakot nem találtam. A „C” betű a Cypress PALC22V10 jelöléssel is összetéveszthető, de ez nem bizonyítja az AMD-jelöltet. A típust nem javítottam találomra; nyitva marad.

Források:
- https://www.bitsavers.org/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf#page=14
- https://www.paperzz.com/doc/5629484/protel-98-%E5%BD%93%E6%99%82%E3%81%AE%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0

## Aktuális állapot – utóellenőrzött számlálás

- Külső ellenőrzési megjegyzéssel ellátott sor: **456 / 516**.
- Külső kutatási/negatív megjegyzéssel ellátott sor: **108** (ez átfedhet az előző számmal).
- Olyan sor, amelyen még semmilyen külső kutatási megjegyzés nincs: **0**.
- A **60** nem megerősített sor között vannak negatív, architektúra-mnemonika, gyártói névütközés vagy elégtelen forrású jelöltek is; nem mind egyszerűen kutatatlan.
- A fő fizikai eszközlista továbbra is **326** soros; nem módosult.

## Hatvankettedik keresési kör – Signetics 82S168/179 átnevezési lánc

Ez a kör nem változtatta a megerősített számlálót. A két jelölt státuszát pontosítottam:

- `f168` – 82S168
- `f179` – 82S179

A Philips/Signetics 1986 útmutató az N82S168/N82S179 kódokat még „in preparation” státusszal jelölte. Az 1987-es Signetics part-numbering notice szerint az új rendszerben a régi 82 prefixet PL prefix váltja fel; az 1987/1989 PLD adatkönyvek a PLS168 és PLS179 eszközöket már tényleges termékként dokumentálják. Így a későbbi PLS168/PLS179 fizikai eszközök igazoltak, de a régi N82S168/N82S179 rendelési kód piaci megjelenése nem.

Források:
- https://bitsavers.trailing-edge.com/components/philips/_dataBooks/1987_IC13_Philips_Semi-Custom_PLD_Logic_Devices.pdf#page=27
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1987_Signetics_pldData.pdf#page=167
- https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=23

## Aktuális állapot

- Külső ellenőrzési megjegyzéssel ellátott sor: **442 / 516**.
- A fennmaradó **74 sor** között vannak olyan jelölések, amelyek csak régi/előzetes order code-ként, architektúra-mnemonikaként vagy nem megerősített gyártó-hozzárendelésként szerepelnek.
- A fő fizikai eszközlista továbbra is **326** soros; nem módosult.

## Hatvanharmadik keresési kör – SGS GAL16V8AS/GAL20V8AS pontosítás

**2 jelöltsor** pontos gyártói típusszámra javítva:

- SGS-Thomson `GAL16V8A` → **GAL16V8AS**
- SGS-Thomson `GAL20V8A` → **GAL20V8AS**

A SGS-Thomson 1992 GAL Data Book külön adatlapot ad mindkét AS eszközhöz. A GAL16V8AS 20 lábú PDIP/PLCC, a GAL20V8AS 24 lábú PDIP/28 lábú PLCC; a dokumentum a 10 ns high-speed változatokat és a rendelési suffixeket is közli. Az A suffix tehát nem önmagában a teljes SGS típusnév: a gyártói jelölés végén S is szerepel.

Források:
- https://bitsavers.org/components/sgs/_dataBooks/1992_SGS-THOMSON_GAL_Programmable_Logic_Devices_Databook_1st_Ed.pdf#page=30
- https://bitsavers.org/components/sgs/_dataBooks/1992_SGS-THOMSON_GAL_Programmable_Logic_Devices_Databook_1st_Ed.pdf#page=43
- https://bitsavers.org/components/sgs/_dataBooks/1992_SGS-THOMSON_GAL_Programmable_Logic_Devices_Databook_1st_Ed.pdf#page=44

## Hatvannégyedik keresési kör – National PAL1012C4A suffix-ellenőrzés

A külső ellenőrzési számláló nem változott. Két korábban jelölt típus rendelési suffixét pontosítottam:

- `PAL1012C4A`
- `PAL10012C4A`

A Stag Quasar Plus kompatibilitási listája az A suffixes alakokat támogatja, míg a Protel 98 National PLD-katalógusa csak PAL1012C4/PAL10012C4 alapneveket sorol fel, A nélkül. A gyártói rendelési kód A suffixes alakja ezért még nincs elsődleges National dokumentummal igazolva.

Források:
- https://www.paperzz.com/doc/5629484/protel-98-%E5%BD%93%E6%99%82%E3%81%AE%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0
- Stag Quasar Plus programozói támogatási lista (korábban rögzített kutatási forrás)

## Hatvanötödik keresési kör – National PAL12P10 fizikai alkatrész igazolása

**2 jelöltsor** kapott közvetlen gyártói megerősítést, és mindkét korábbi gyártójelöltet Nationalra javítottam:

- `p12p10` – PAL12P10 (korábbi jelöltek: gyártó nem megadott / AMD-MM)
- National Semiconductor PAL12P10: **Programmable Array Logic Series 24**, 24 lábú, külön gyártói adatlap.

Ez fontos pontosítás: a PAL12P10 általános architektúra-mnemonikaként is használható, de a National Semiconductor konkrét fizikai PAL12P10 alkatrésze is létezik. A CUPL4 tokenhez tartozó gyártói változatot és a JEDEC-kimenetet ettől még külön kell bizonyítani.

Forrás:
- https://www.alldatasheet.es/view_datasheet.jsp?Searchword=PAL12P10

## Hatvanhatodik keresési kör – PAL14P8/PAL16P6 emulációs státusz

A megerősített számláló nem változott. Két architektúra-jelölt értelmezését pontosítottam:

- `PAL14P8`
- `PAL16P6`

Az Elnec National Semiconductor programozólistája ezeket a konfigurációkat „GAL20V8 as PAL14P8” és „GAL20V8 as PAL16P6” alakban sorolja fel. Ez GAL20V8 fizikai eszközzel megvalósított PAL-architektúra-emulációt igazol, nem külön PAL14P8/PAL16P6 fizikai rendelési kódot.

Forrás:
- https://www.elnec.com/en/search/device-list/smartprog2/national%20semicond./

## Hatvanhetedik keresési kör – PAL16RA8 név és gyártóforrások

A külső ellenőrzési számláló nem változott. A National PAL16RA8 sor névkorrekcióját véglegesítettem:

- `p16ra8` – **PAL16RA8** (nem DMPAL16RA8)
- Gyártójelölt: National Semiconductor; az AMD 1990 adatkönyv szintén PAL16RA8 néven dokumentálja.

A National 1990 adatkönyv a PAL16RA8-at 20 lábú TTL PAL-ként, DIP/PCC tokozással, aszinkron set/reset és programozható clock/bypass funkciókkal írja le. Az AMD 1990 termékáttekintő ugyanezt a PAL16RA8 típust közli. A DMPAL előtag nem szerepel a gyártói típusszámban.

Források:
- https://bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=148
- https://bitsavers.trailing-edge.com/components/amd/programmable_logic/1990_AMD_PAL_Device_Data_Book_Bipolar_and_CMOS.pdf#page=32

## Hatvannyolcadik keresési kör – National GAL22V10 adatlaphivatkozás pontosítása

A külső ellenőrzési számláló nem változott. A National `g22v10` / GAL22V10 sor korábbi, általános PAL20RA10 tokpéldáját pontos, eszközspecifikus gyártói forrásra cseréltem.

A National 1993 Data Book GAL22V10 saját adatlapja közvetlenül közli: 24 lábú EE CMOS GAL, 10 OLMC, 8–16 product term/kimenet, GAL22V10-15/-20/-25/-30 sebességváltozatok, DIP és PLCC rendelési suffixek.

Forrás:
- https://www.bitsavers.org/components/national/_dataBooks/1993_National_Programmable_Logic_Devices_Databook_and_Design_Guide.pdf#page=113

## Hatvankilencedik keresési kör – Fairchild 16xB fizikai típusnevek

**4 jelöltsor** kapott gyártói megerősítést, a F-prefixes mnemonicokat tényleges Fairchild rendelési nevekre javítottam:

- `p16l8` – F16L8 → **16L8B**
- `p16r4` – F16R4 → **16R4B**
- `p16r6` – F16R6 → **16R6B**
- `p16r8` – F16R8 → **16R8B**

A Fairchild 1986 Memory & High Speed Logic adatlap mind a négy eszközt 20 lábú bipolar programmable logic array-ként dokumentálja; a 16L8B kombinációs, a 16R4B/R6B/R8B regiszteres változat. A CUPL4 F-prefixes alakja nem gyártói OPN.

Források:
- https://www.datasheetarchive.com/?q=16L8B
- https://www.datasheetarchive.com/?q=16R4B
- https://www.datasheetarchive.com/?q=16R6B
- https://www.datasheetarchive.com/?q=16R8B

## Hetvenedik keresési kör – National 20P8B és 20RPxB fizikai típusok

**4 jelöltsor** kapott National gyártói megerősítést, a F-prefixes jelölteket National PAL20B típusokra javítottam:

- `p20p8` – F20P8 → **PAL20P8B**
- `p20rp4` – F20RP4 → **PAL20RP4B**
- `p20rp6` – F20RP6 → **PAL20RP6B**
- `p20rp8` – F20RP8 → **PAL20RP8B**

A National 1990 Programmable Logic Data Book külön adatlapokat közöl a PAL20P8B és PAL20RP4B/RP6B/RP8B típusokhoz. A család 24 lábú DIP, a PAL20P8B változatoknál 28 lábú PLCC is szerepel. A korábbi F-prefixes alakokat nem tekintem Fairchild order code-nak; a gyártójelöltet Nationalra javítottam.

Források:
- https://bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=135
- https://ftpmirror.your.org/pub/misc/bitsavers/test_equipment/dataIO/wall_chart/1991_DIO_Wall_Chart.pdf#page=25

## Hetvenegyedik keresési kör – a fennmaradó 60 jelölt besorolása

A célzott keresések után a még nem gyártói típusszámmal megerősített **60 sor** már mind kapott külső kutatási megjegyzést; nincs teljesen érintetlen jelöltsor. A fennmaradó csoportok:

- **40 RAL sor:** GAL16V8/GAL20V8 PAL-emulációs architektúra-/pin-kódok, nem önálló fizikai alkatrészek.
- **10 Cypress sor:** a PLDC20G10 által emulált PAL-architektúra-kódok; nem külön Cypress order code-ok.
- **4 általános PAL/GAL architektúra-jelölés:** PAL14P8, PAL16P6, GAL16V8, GAL20V8; nem egyedi gyártói OPN.
- **3 Harris HPL20R4/R6/R8:** a Harris gyártói adatkönyvekben nem találtam ilyen fizikai típust; a dokumentált 16R4/16R6/16R8 eszközök mások.
- **2 Signetics N82S168/N82S179:** 1986-ban még „in preparation”; a későbbi PLS168/PLS179 létezik, de a régi N82S rendelési alak forgalomba kerülése nem bizonyított.
- **1 AMD/MMI AMPAL22CV10:** pontos gyártói adatlap vagy más megbízható típusforrás nem került elő; lehetséges PAL22V10/PALC22V10 névkeveredés, de nem javítottam találomra.

A Protel/EDA- és programozói listákból származó másodlagos megerősítéseket külön jelöltem; ezek nem azonos súlyúak a gyártói adatlapokkal. A fő fizikai eszközlista továbbra is 326 soros és változatlan.

## Végső ellenőrzés – 2026-12-15

A TSV friss fetch és újraszámlálás alapján:

- Összes jelöltsor: **516**
- Külső ellenőrzési megjegyzéssel ellátott sor: **456**
- Külső kutatási/negatív megjegyzéssel ellátott sor: **108** (átfedhet a 456-tal)
- Külső megjegyzés nélküli sor: **0**
- A még nem megerősített **60 sor** besorolása a 71. körben szerepel.
- A fizikai főlista továbbra is **326** soros; nem módosult.

A 456-os szám nem jelenti azt, hogy mind a 456 sor teljes gyártói order code vagy CUPL4 4.0a JED-támogatás szintjén bizonyított. A forrás erősségét, a névcsalád/OPN különbséget és az architektúra-mnemonika státuszt a TSV soronként rögzíti.

## Hetvenkettedik keresési kör – Ricoh EPL 20B gyártói suffix pontosítása

A megerősített számláló nem változott, de **8 Ricoh típusszámot** a teljes gyártói alakra javítottam:

- EPL10P8 → **EPL10P8B**
- EPL12P6 → **EPL12P6B**
- EPL14P4 → **EPL14P4B**
- EPL16P2 → **EPL16P2B**
- EPL16P8 → **EPL16P8B**
- EPL16RP4 → **EPL16RP4B**
- EPL16RP6 → **EPL16RP6B**
- EPL16RP8 → **EPL16RP8B**

A Ricoh 1988 Electronic Devices Data Book EPL 20B Series táblázata mind a nyolc B suffixes típust közvetlenül felsorolja. A termékcsalád 20 lábú műanyag DIP (one-shot) és ablakos kerámia DIP (reprogrammable) kivitelekkel készült; a P változatok kombinációs, az RP változatok regiszteres architektúrák.

Forrás:
- https://bitsavers.trailing-edge.com/components/ricoh/1988_Ricoh_Electronic_Devices_Data_Book.pdf#page=32

## Hetvenharmadik keresési kör – National PAL16RPxA pontos suffix

A külső ellenőrzési számláló nem változott. Három National típusjelöltet a teljes gyártói alakra javítottam:

- PAL16RP4 → **PAL16RP4A**
- PAL16RP6 → **PAL16RP6A**
- PAL16RP8 → **PAL16RP8A**

A National Semiconductor 1986 High Speed PAL Series 20AP gyártói adatlapcsaládja a PAL16RP4A/PAL16RP6A/PAL16RP8A típusokat dokumentálja; ezek 20 lábú, regiszteres, programozható polaritású PAL-eszközök. A suffix nélküli alak nem a National teljes rendelési neve.

Források:
- https://resources.ampheo.com/static/datasheets/advanced-micro-lites/pal16p8acnl.pdf#page=1
- https://www.datasheetarchive.com/?q=pal16rp

## Aktuális állapot – utolsó fetch alapján

- Összes jelöltsor: **516**
- Külső ellenőrzési megjegyzéssel ellátott sor: **456**
- Külső kutatási/negatív megjegyzéssel ellátott sor: **108** (átfedhet a 456-tal)
- Külső megjegyzés nélküli sor: **0**
- Még nem megerősített sor: **60**; ezek besorolása a 71. keresési körben szerepel.
- A CUPL4 fizikai főlista továbbra is **326** soros; változatlan.

A 456-os jelölés nem jelenti automatikusan, hogy mindegyik sor teljes gyártói order code vagy CUPL4 4.0a JED-támogatás szintjén bizonyított. A TSV külön kezeli a gyártói adatlapot, gyártói keresztazonosítást, másodlagos EDA/programozói listát, rövidített családnevet és architektúra-mnemonikát.

## Hetvennegyedik keresési kör – Harris HPL20R* és AMD AMPAL22CV10 újrakeresése

Újabb célzott kereséssel sem került elő gyártói adatlap vagy megbízható típusforrás az alábbi négy jelölthöz:

- Harris HPL20R4
- Harris HPL20R6
- Harris HPL20R8
- AMD/MMI AMPAL22CV10

A Harris adatkönyvek továbbra is a 16R4/16R6/16R8 HPL családot igazolják, nem a 20R4/20R6/20R8 alakokat. Az AMD 1988/1990 termékadatkönyvek a PAL22V10/AmPAL22V10 és PALCE22V10 típusokat dokumentálják, de AMPAL22CV10 alakot nem. A névkeveredés lehetőségét nem tekintem bizonyítéknak; mind a négy jelölt nyitott marad.

## Hetvenötödik keresési kör – RAL és Cypress generic architektúrák gyártói pontosítása

**RAL:** A Lattice Semiconductor 2002. februári alkalmazási jegyzete egyértelműen kimondja, hogy a RAL „mythical device”: nem külön fizikai alkatrész, hanem GAL16V8/GAL20V8 PAL-emulációs konfiguráció. Példa: RAL16L8 = GAL16V8 PAL16L8-ként konfigurálva. A 38 különböző RAL-jelölésnél ezért a RAL-t nem gyártói típusnévként, hanem emulációs architektúrakódként kell kezelni. A fizikai cél a GAL16V8 vagy GAL20V8; a konkrét CUPL4 belső alias és JED-kimenet külön kérdés.

**Cypress:** A PLDC20G10/PLDC20G10B gyártói adatlapja felsorolja a következő PAL-architektúrákat, amelyeket a 24 lábú generic eszköz megvalósíthat: 12L10, 14L8, 16L6, 18L4, 20L2, 20L8, 20L10, 20R4, 20R6, 20R8 (és 20V8). Ez a tíz CUPL4 jelöltsor nem tíz külön Cypress alkatrész; a PLDC20G10 által megvalósítható PAL-architektúrák. A p20g10 belső célhoz tartozó C20G10 jelölést nem keverem ezek közé: a fizikai eszköz neve PLDC20G10/PLDC20G10B.

Források:
- Lattice 2002, Copying PAL, EPLD and PEEL Patterns into GAL Devices: https://www.latticesemi.com/-/media/LatticeSemi/Documents/ApplicationNotes/AD/CopyingPALEPLDandPEELPatternsintoGALDevices.ashx?la=ja-JP
- Cypress PLDC20G10B/PLDC20G10 datasheet: https://www.teledynedefenseelectronics.com/e2vhrel/Signal%20Chain%20Datasheets/Documents/CYP_20G10_10B.pdf

## Hetvenhatodik keresési kör – Signetics 82S168/82S179 átnevezési lánc pontosítása

A két típusnév külső státuszát pontosítottam:

- 82S168 → PLS168; 12 × 48 × 8 FPLS.
- 82S179 → PLS179; 12 × 42 × 12 FPLS.

A Mullard/Signetics katalógus indexe a 82S168 és 82S179 alakot „Renumbered See PLS168/PLS179” megjegyzéssel látja el, a terméktáblázat pedig a PLS168 (82S168) és PLS179 (82S179) típusokat tényleges PLD-termékként sorolja fel. A külön /BLA katonai alakokat is felsorolja, de ezeknél a † jelölés „planned for introduction” státuszt jelent. Ezért a 82S/PLS típusnév-lánc igazolt; a korai 1986-os N82S168/N82S179 előtagos változat forgalomba kerülését továbbra sem állítom.

Forrás:
- Mullard/Signetics catalogue, Section Index and PLD Series 24: https://www.tvsat.com.pl/PDF/K/kat_mullard.pdf#page=83

## Hetvenhetedik keresési kör – Harris HPL20R4/R6/R8 negatív ellenőrzés

A Harris 1984 Bipolar Data Book HPL Product Line táblázata közvetlenül felsorolja:
- HPL-77210 / 16R4
- HPL-77211 / 16R6
- HPL-77212 / 16R8

A gyártói táblázatban HPL20R4, HPL20R6 vagy HPL20R8 nem szerepel. Ez megerősíti a korábbi negatív eredményt, de nem abszolút nemlétezési bizonyíték; a három jelöltet továbbra sem javítom találgatással.

Forrás:
- Harris 1984 Bipolar Data Book, HPL Product Line: https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_Bipolar.pdf#page=171

## Aktuális besorolási állapot

- A RAL-csoport: emulációs architektúrakód, nem fizikai alkatrész.
- A Cypress tíz PAL-architektúra-jelölése: a PLDC20G10 által megvalósítható funkciók, nem tíz külön fizikai Cypress OPN.
- A Signetics 82S168/82S179: a 82S/PLS névkapcsolat és a fizikai FPLS termékcsalád katalógusforrással igazolt; a korai N82S változat piaci státusza nem.
- A Harris HPL20R4/R6/R8: továbbra sem igazolt gyártói típusnév.
- Az AMD/MMI AMPAL22CV10: továbbra is nyitott névütközés; az AmPAL22V10 és Cypress PALC22V10 létezése nem bizonyítja ezt az alakot.

A fizikai CUPL4 főlista változatlanul **326 soros**. A külső típusnév-jelöltek táblájában továbbra is megkülönböztetem a fizikai rendelési nevet, a rövidített családnevet és az emulációs architektúrakódot.

## Hetvennyolcadik keresési kör – nyitott tételek újraszámlálása és lezárási határ

A 60-as csoportot a mostani külső bizonyítékok alapján újra besoroltam. A 60 nem 60 hiányzó kutatási sor volt; a tételek nagy része architektúra/emulációs kód, nem fizikai alkatrész.

**Újonnan egyértelműen besorolt:**
- **38 különböző RAL típusjelölés** (76 gyártó-/forrásjelölt sorban): a Lattice 2002 gyártói jegyzet szerint a RAL egy GAL-ba konfigurált PAL-emulációs mód, nem külön alkatrész.
- **10 Cypress architektúra-jelölés:** a Cypress PLDC20G10/20G10B gyártói adatlapja kifejezetten felsorolja ezeket a PAL-funkciókat. A fizikai eszköz a PLDC20G10/20G10B, nem tíz külön Cypress alkatrész.
- **4 általános PAL/GAL architektúra-jelölés:** továbbra sem egyedi gyártói OPN-ek; a PAL14P8/PAL16P6 GAL20V8 emulációs konfigurációként is megjelenik.
- **2 Signetics típusnév:** a 82S168/82S179 alakot a katalógus a PLS168/PLS179 névhez rendeli; a 24 lábú FPLS termékcsalád létezése igazolt. A korai N82S előtagú változat forgalomba kerülése továbbra sem bizonyított.

**Továbbra is nyitott pontos fizikai típusnév:**
- Harris HPL20R4
- Harris HPL20R6
- Harris HPL20R8
- AMD/MMI AMPAL22CV10

A Harris gyártói terméklistában a HPL-77210/16R4, HPL-77211/16R6 és HPL-77212/16R8 szerepel, a 20R4/20R6/20R8 nem. Az AMPAL22CV10 pontos alakra továbbra sincs megbízható forrás; nem helyettesítem be az AmPAL22V10 vagy PALC22V10 típussal.

**Újraszámlálás a friss TSV alapján:**
- Összes jelöltsor: **516**
- Külső ellenőrzési megjegyzéssel ellátott sor: **508**
- Külső kutatási/negatív megjegyzéssel ellátott sor: **108** (átfedés lehetséges)
- Külső megjegyzés nélküli sor: **0**
- Pontos fizikai gyártói típusnévként továbbra is nyitott jelölt: **4**
- Fizikai CUPL4 céllista: **326 sor**, változatlan.

A 508-as külső ellenőrzési szám nem 508 fizikai, teljes rendelési kódot jelent: az emulációs architektúra- és családneveket is tartalmazza. A fizikai típus, a családnév, a RAL/emulációs kód és a CUPL4 JED-támogatás külön státusz.

## Hetvenkilencedik keresési kör – AMPAL22CV10 névütközés pontosítása

A Cypress 1997 Programmable Logic Data Book gyártói kereszthivatkozó táblázata közvetlenül párosítja az AMD PAL22V10 változatokat a Cypress PALC22V10 változatokkal. A Cypress saját PALC22V10 adatlapja megerősíti, hogy a PALC22V10 valós fizikai CMOS PAL-eszköz, 24 lábú DIP/cerDIP és 28 lábú LCC/PLCC kivitelekkel.

Ez alátámasztja, hogy az AMPAL22CV10 jelölt valószínűleg két létező gyártói név összecsúszásából keletkezett:
- AMD: AmPAL22V10 / PAL22V10
- Cypress: PALC22V10

Az **AMPAL22CV10 pontos alakot** egyik gyártói forrás sem használja, ezért nem vettem fel igazolt fizikai típusnévként és nem javítottam automatikusan sem AmPAL22V10-re, sem PALC22V10-re. A CUPL4 `p22cv10` belső azonosító pontos célját külön kell megállapítani.

Források:
- Cypress 1997 Programmable Logic Data Book, AMD/Cypress product cross-reference: https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1997_Cypress_Programmable_Logic_Data_Book.pdf#page=46
- Cypress PALC22V10 manufacturer datasheet: https://www.elektronik.ropla.eu/pdf/stock/cyp/palc22v10_all.pdf

## Nyitott fizikai típusnév-kérdések – frissítve

- Harris HPL20R4
- Harris HPL20R6
- Harris HPL20R8
- AMD/MMI AMPAL22CV10 (valószínű összefűzött név, pontos alak nem igazolt)

A névkeveredés forrását sikerült azonosítani, de a CUPL4 p22cv10 tokenhez tartozó helyes gyártói eszköznév még nincs bizonyítva.

## Nyolcvanadik keresési kör – Harris 16RC és HPL20R jelöltek független keresztellenőrzése

Az 1991 Data I/O PLD Wall Chart Harris gyártó alatt a következő fizikai HPL eszközöket sorolja:
- 16LC8L
- 16RC4L
- 16RC6L
- 16RC8

Mindegyik 20 lábú DIP eszközként jelenik meg a programozói támogatási táblázatban. HPL20R4/HPL20R6/HPL20R8 nincs felsorolva. Ez független programozói keresztellenőrzés a Harris 16-os RC/LC családra; a gyártói 1984 terméklista mellett tovább erősíti, hogy a 20R jelöltek nem megalapozottak. Abszolút nemlétezési állítást továbbra sem teszek.

Forrás:
- Data I/O 1991 PLD Wall Chart, CMOS PLDs: https://ftpmirror.your.org/pub/misc/bitsavers/test_equipment/dataIO/wall_chart/1991_DIO_Wall_Chart.pdf#page=18

A három HPL20R jelöltet nem javítottam automatikusan 16RC-re: az eltérő architektúra miatt ez nem bizonyítható névazonosság.


## Nyolcvanegyedik keresési kör – p22cv10 gyártói típusnév feloldása

A CUPL4 saját fájljai alapján a korábbi AMD/MMI AMPAL22CV10 jelöltet nem lehetett gyártói típusnévként elfogadni. A belső 0DEV.LST a következő külön célokat tartalmazza:
- p22cv10 – 24 láb, belső device ID 5838, 132
- p22cv10z – 24 láb, belső device ID 5873, 132
- p22cv10lcc – 28 láb, belső device ID 5838, 132

A CUPL4 saját MCUPL.EXE Device Selection Guide listájában a p22cv10 család alatt ezek a gyártói sorok állnak:
- Gould PEEL22CV10
- ICT PEEL22CV10
- Gould PEEL22CV10Z
- ICT PEEL22CV10Z
- AMD/MMI AMPAL22CV10 (ezt a pontos alakot külső gyártói forrás nem támasztja alá)

Az ICT 1989-es PEEL Software and Applications Handbook 2-7. oldala a PEEL22CV10 és PEEL22CV10Z eszközöket célként sorolja fel, és kifejezetten kimondja, hogy a PAL22V10 JEDEC-fájlja kompatibilis a PEEL22CV10 eszközzel, ezért nem igényel fordítást. Ez erős külső bizonyíték a PEEL22CV10 fizikai eszközre és a PAL22V10 JEDEC-fájl kompatibilitására. A Z változat külön célként szerepel, ezért nem vonom össze automatikusan a két belső CUPL4 ID-t.

Következtetés:
- p22cv10 → PEEL22CV10 (Gould/ICT listázás; ICT gyártói JEDEC-kompatibilitási bizonyítékkal)
- p22cv10z → PEEL22CV10Z (Gould/ICT listázás; ICT kézikönyvben célként szerepel)
- AMPAL22CV10 → nem igazolt pontos gyártói típusnév; a CUPL4 nyers gyártói listájának hibás/összecsúszott bejegyzéseként kezelendő, nem önálló fizikai alkatrészként.
- A p22cv10lcc külön 28 lábú belső cél; a jelenlegi külső bizonyíték önmagában nem igazolja, hogy ez a PEEL22CV10 valamely konkrét LCC rendelési kódja.

Források:
- ICT 1989 PEEL Software and Applications Handbook, JEDEC File Translator 2.0: https://bitsavers.trailing-edge.com/components/ict/apeel/1989_ICT_PEEL_Software_and_Applications_Handbook.pdf#page=14
- ICT 1989 PEEL Software and Applications Handbook, Translate a PLD File to a PEEL Device: https://bitsavers.org/components/ict/apeel/1989_ICT_PEEL_Software_and_Applications_Handbook.pdf#page=30
- CUPL4 eredeti belső lista: apps_extracted/CUPL4/0DEV.LST
- CUPL4 eredeti MCUPL gyártói lista: catalogs/cupl4/mcupl_gyartoi_lista.tsv

A név szerinti nyitott jelöltek száma ezzel 4-ről 3-ra csökken. A három Harris HPL20R4/R6/R8 továbbra is nyitott/igazolatlan; a korábbi AMPAL22CV10 jelöltet nem tartom fenn fizikai alkatrészként. Ez nem jelenti azt, hogy a CUPL4 közvetlen JED-kimeneti támogatását már kipróbáltuk.


## Nyolcvankettedik keresési kör – Harris HPL20R4/R6/R8 pontos alakok újabb keresése

Újabb, külön-külön pontos kifejezéses keresés történt a HPL-77210 és HPL20R4, HPL20R6, HPL20R8 alakokra. Nem került elő új gyártói adatlap, katalógus vagy korabeli programozói dokumentum. A találat nélküli keresés önmagában nem bizonyít nemlétezést; a korábban feltárt 1984 Harris terméklista és az 1991 Data I/O keresztellenőrzés továbbra is az érdemi bizonyíték.

A három Harris jelöltet ezért továbbra is:
- nem igazolt fizikai gyártói típusnévként,
- nem javítva 16RC4/16RC6/16RC8-ra,
- nyitott, de jelenlegi bizonyíték alapján valószínűleg téves gyártói hozzárendelésként

tartom nyilván. A következő kutatási lépés csak új, elsődleges Harris vagy korabeli programozói forrás esetén indokolt; a már vizsgált 1984-es terméklista és 1991-es wall chart ismétlése nem hozna új bizonyítékot.


## Nyolcvanharmadik keresési kör – ICT gyártói adatkönyvvel megerősített névütközés

Az ICT 1990 CMOS Programmable Products Data Book PEEL22CV10 adatlapja elsődleges gyártói bizonyítékot ad:
- A PEEL22CV10 fizikai, CMOS EEPROM-alapú, újraprogramozható PLD.
- Az ICT kifejezetten teljes funkcionális és JEDEC-fájl kompatibilitást állít a **bipoláris AmPAL22V10** és a **CMOS PALC22V10** eszközökkel.
- A PEEL22CV10Z külön adatlapot kapott; az ICT leírja, hogy a kiterjesztett makrocella-konfigurációk használatához a Z eszközt kell kiválasztani.

Ez egyértelművé teszi a korábbi AMPAL22CV10 névütközés eredetét: a gyártói adatlap két külön nevet használ, AmPAL22V10 és PALC22V10. Az összefűzött AMPAL22CV10 alak nem szerepel, ezért nem tekintem fizikai alkatrésznek. A CUPL4 p22cv10 családhoz tartozó igazolt fizikai jelölt a PEEL22CV10; a p22cv10z célhoz a PEEL22CV10Z külön névként marad.

A p22cv10lcc belső azonosító 28 lábas változatának pontos rendelési/package megfeleltetését most sem állítom, mert ez már a későbbi tokozás-/order-code körbe tartozik.

Forrás:
- ICT 1990 CMOS Programmable Products Data Book, PEEL22CV10 adatlap: https://bitsavers.org/components/ict/1990_ICT_CMOS_Programmable_Products.pdf#page=101 (különösen a 5-22–5-26. oldalak)



## Nyolcvannégyedik keresési kör – Harris HPL20R4/R6/R8 jelöltek feloldása

A Harris-jelöltek vizsgálatánál kiderült, hogy a korábbi következtetés egy fontos különbséget nem választott szét: a **tok lábszámát** és a **PAL architektúra bemenetszámát**.

A CUPL4 MCUPL.EXE Device Selection Guide nyers listája a p20r4/p20r6/p20r8 csoportban valóban felsorolja:
- Harris HPL20R4
- Harris HPL20R6
- Harris HPL20R8

Ez azonban önmagában csak a CUPL4 nyers gyártói jelöltlistáját bizonyítja.

Az 1984-es Harris Bipolar Digital Data Book elsődleges gyártói dokumentációja a tényleges Harris regiszteres PLD-ket így azonosítja:
- HPL-77210 / 16R4
- HPL-77211 / 16R6
- HPL-77212 / 16R8

A Harris adatkönyv ezeket kifejezetten **20-pin** eszközöknek nevezi, de architektúrájuk 16R4/16R6/16R8. A termékcsaládfa, a gyártói keresztazonosító táblázat és a részletes adatlap egyaránt ezt a névformát használja. A 20 láb tehát a tok lábszáma, nem a 20R architektúra.

Ezzel szemben a 20R4/20R6/20R8 architektúra valós fizikai PLD-család más gyártóknál:
- Texas Instruments: SN54PL20R4/SN74PL20R4 stb.; az 1983-as TI adatkönyv 24 lábú fix-OR PAL-eszközként dokumentálja.
- Signetics: PL020R4-5 és PLUS20R4D/-7 családok; az 1991-es Signetics adatkönyv a Series 24 PAL-eszközök között sorolja fel.

Következtetés: a Harris HPL20R4/HPL20R6/HPL20R8 jelöltek **elvetett gyártói alias-kapcsolatok**. Nem tartom őket igazolt Harris fizikai típusnévnek, és nem javítom őket HPL-77210/16R4 stb. alakokra, mert az architektúrák nem azonosak. A tényleges Harris 20 lábú eszközök 16R architektúrájúak.

Források:
- Harris 1984 Bipolar Digital Data Book, HPL termékindex, családfa, keresztazonosító és adatlap: https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_Bipolar.pdf#page=161
- Texas Instruments 1983 Field-Programmable Logic Data Book, SN54PL20R4/SN74PL20R4: https://bitsavers.pdp-11.net/components/ti/_dataBooks/1983_TI_Field-Programmable_Logic_Data_Book.pdf#page=22
- Signetics 1991 Programmable Logic Devices Data Handbook, PL020R/PLUS20R sorozat: https://www.bitsavers.org/components/signetics/_dataBooks/1991_Signetics_IC13_PLD.pdf#page=143

A három Harris névjelöltet a továbbiakban nem tartom nyitott kutatási tételnek. A CUPL4 MCUPL nyers listájában szereplő sorok megmaradnak, de az értékelésük elvetett gyártói típusnév-hozzárendelés.


## Nyolcvanötödik keresési kör – nyitott gyártói típusnév-jelöltek állapotának ellenőrzése

A három Harris HPL20R jelölt elvetett alias-kapcsolatként került vissza a jelölttáblába, hogy a CUPL4 eredeti MCUPL-listájából származó nyers adat és az elvetés indoka később is visszakövethető legyen.

Ellenőrzött állapot:
- Típusnév-jelöltek: 516 adat sor.
- Harris HPL20R4/R6/R8: 3 sor, mindhárom ELVETETT_GYARTOI_ALIAS_JELOT státuszban.
- A korábban névütközéses AMPAL22CV10: továbbra is nem igazolt, hibás/összecsúszott listaelem; nem fizikai alkatrészként kezelve.
- A korábban nyitott, pontos fizikai gyártói típusnév-jelöltek közül jelenleg nincs olyan, amelyet továbbra is nyitottként tartok fenn.

Fontos határ: a jelölttáblában maradó 391 CSALADCSOPORT_PREFIX_ALAPU_JELOT sor nem 391 igazolt fizikai alkatrész és nem 391 új, nyitott rendelési kód. Ezek család-/architektúra-prefix alapján képzett gyártói névjelöltek; a konkrét gyártói eszközazonosság és a CUPL4 JED-kimeneti támogatás ettől külön kérdés. A jelenlegi kör a három Harris HPL20R téves gyártói hozzárendelését zárta le, nem minősítette át a teljes 516 soros jelölttáblát.

## Nyolcvanhatodik keresési kör – Cypress CY10/CY100 ECL-eszközök belső célhoz rendelése

A korábbi jelölttábla a p16p8c és p16p4c belső célok Cypress típusneveit a README többes név/mnemonic sora miatt bizonytalannak minősítette. A CUPL4 saját MCUPL.EXE Device Selection Guide nyers listájának célmezője azonban közvetlen, külön hozzárendelést ad:

- **p16p8c**: Cypress **CY10E301** (Guide 597-es bejegyzés) és **CY100E301** (598-as bejegyzés).
- **p16p4c**: Cypress **CY10E302** (Guide 587-es bejegyzés) és **CY100E302** (588-as bejegyzés).

A CUPL4 `0DEV.LST`/`PLD24.DL` eszközlistája a két 24 lábú belső célt külön sorban tartalmazza. Így a 301-es típusok a P16P8C, a 302-es típusok a P16P4C célhoz tartoznak; a négy teljes gyártói típusnév CUPL4 Guide szerinti cél-hozzárendelése egyértelmű. A korábbi README-alapú bizonytalan párosítási megjegyzést ezért felülbíráltam.

A rövid **10E301** és **10E302** alak nem önálló gyártói típusnév: a Guide teljes Cypress CY10/CY100 neveket használ. A rövid alakok a jelölttáblában auditnyomként maradnak, de `ELVETETT_NEM_TELJES_GYARTOI_TIPUSNEV` státuszt kaptak.

Fontos határ: a `p16p8clcc` és `p16p4clcc` 28 lábú belső változatok külön, `NINCS_MENU` státuszú célok. A 24 lábú alapcélokhoz rendelt CY10/CY100 neveket nem örökítettem át automatikusan ezekre a LCC célokra. A közvetlen CUPL4 4.0a JED-kimeneti próba továbbra sincs dokumentálva.

Források a repóban:
- `catalogs/cupl4/mcupl_gyartoi_lista.tsv`: Guide 587–588 és 597–598 bejegyzések.
- `catalogs/cupl4/tamogatott_eszközök.tsv`: `p16p4c` és `p16p8c` belső célok, 24 láb, `PLD24.DL`.
- `catalogs/cupl4/gyartoi_tipusnevek_jeloltek.tsv`: a négy teljes típusnév kifejezett cél-hozzárendelése; a két rövid alak elvetése.

## Nyolcvanhetedik keresési kör – p16p8 gyártói típusnevek feloldása

A CUPL4 MCUPL Guide a p16p8 belső célhoz közvetlenül rendeli az alábbi nyers neveket: AMD/MMI PAL16P8 (592), Fairchild F16P8 (593), Lattice RAL16P8 (594), National PAL16P8 (595), SGS-Thompson RAL16P8 (596), Harris HPL77216 (599), Harris HPL16P8 (600), Ricoh EPL16P8B (601).

Gyártói forrásokkal alátámasztott fizikai típusok:
- **MMI PAL16P8**: az 1985 MMI LSI Data Book 6. kiadása a 20-pin PAL/HAL család tagjaként sorolja fel; a Ricoh 1988 kompatibilitási táblája is MMI PAL16P8-at rendel az EPL16P8B-hez.
- **National PAL16P8**: a National 1986 PAL Series 20AP adatlapja közvetlenül dokumentálja.
- **Harris HPL-77216 / 16P8**: a Harris 1984 adatkönyv a HPL-77216 part numbert 16P8 alternatív architektúrával párosítja. A CUPL Guide HPL77216 és HPL16P8 bejegyzése ugyanarra a fizikai Harris termékre utal; a HPL16P8-at nem számolom külön rendelhető alkatrésznek.
- **Ricoh EPL16P8B**: a Ricoh 1988 gyártói adatkönyv külön Group II PLD-ként sorolja fel, 20 lábú DIP kivitelekkel.

**Fairchild F16P8**: a CUPL4 Guide közvetlenül a p16p8 célhoz rendeli, de a Fairchild 1986 adatkönyve a fizikai eszközt **16P8B** néven dokumentálja. A Guide F16P8 rövid alakja és a 16P8B közötti pontos gyártói névazonosságot nem bizonyítottam; nem normalizálom automatikusan.

A **Lattice/SGS RAL16P8** jelölések korábban igazolt PAL-emulációs konfigurációk, nem önálló fizikai alkatrészek; ezeket nem veszem fel a fizikai típusok közé.

A p16p8 sorban a gyártói jelöltlista és a külső bizonyítéktábla frissült. A CUPL4 4.0a közvetlen JED-kimeneti próba egyik típusnál sincs dokumentálva.

Források:
- MMI 1985 LSI Data Book, 6th ed., p. 5-22: https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf
- National Semiconductor 1986 PAL Series 20AP: https://www.ndr-nkc.de/download/datenbl/pal16p8.pdf#page=1
- Harris 1984 Bipolar Digital Data Book, HPL product table: https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_Bipolar.pdf#page=171
- Ricoh 1988 Electronic Devices Data Book, EPL20B and compatibility table: https://bitsavers.trailing-edge.com/components/ricoh/1988_Ricoh_Electronic_Devices_Data_Book.pdf#page=33
- Fairchild 1986 Memory Data Book, TTL Programmable Logic index: https://www.bitsavers.org/components/fairchild/_dataBooks/1986_Fairchild_Memory_Data_Book.pdf#page=8

## Nyolcvannyolcadik keresési kör – p16l8 gyártói típusnevek feloldása

A CUPL4 MCUPL Guide a p16l8 belső célhoz közvetlenül rendeli: AMD/MMI PAL16L8 (570), Cypress C16L8 (571), Fairchild 16L8B (572), Lattice RAL16L8 (573), National PAL16L8 (574), Signetics PLHS16L8 (575), Sprague SPL16LC8 (576), Texas Instruments TIBPAL16L8 (577).

Gyártói forrásokkal alátámasztott fizikai eszközök és névkapcsolatok:
- **AMD/MMI PAL16L8**: az 1985 MMI LSI Data Book a 20-pin PAL/HAL családban sorolja fel; az AMD 1983 kézikönyv az AmPAL16L8 változatot is dokumentálja.
- **Cypress C16L8**: a CUPL4 Guide ezt a rövid alakot használja; a Cypress adatkönyvben a fizikai termék PALC16L8 néven szerepel a 16L8 architektúrához. A rövid és teljes név kapcsolata családszinten erős, de nem azonos alakú rendelési kód.
- **National PAL16L8**: a National 1990 gyártói adatkönyv Standard Series 20-pin Medium PAL eszközként, több sebesség-/teljesítményváltozattal dokumentálja.
- **Signetics PLHS16L8**: a gyártói adatkönyv a PLHS16L8A és PLHS16L8B 20 lábú, 16×64×8 eszközöket sorolja fel; a CUPL4 Guide suffix nélküli családnevet használ.
- **Sprague SPL16LC8**: a Lattice 1991 gyártói cross-reference táblája Sprague part numberként felsorolja; Sprague saját adatlapot ebben a körben nem találtam.
- **Texas Instruments TIBPAL16L8**: a TI hivatalos termékoldala és adatlapja igazolja a 20 lábú fizikai PLD-típust.

**Fairchild 16L8B**: a CUPL4 Guide explicit módon ezt a nevet rendeli a p16l8 célhoz. A most megtalált Fairchild 1986 adatlap viszont 16L8A-t dokumentál, nem 16L8B-t. A két suffixet nem mosom össze; a pontos 16L8B gyártói azonosság nyitott marad.

A **Lattice/SGS RAL16L8** korábban igazolt PAL-emulációs konfiguráció, nem önálló fizikai alkatrész; nem szerepel a fizikai cél gyártói eszközlistájában.

A `tamogatott_eszközök.tsv` p16l8 sora a tényleges CUPL4 Guide-sorokkal frissült; a korábbi `Fairchild:F16L8` hibás rövid alak helyett a Guide szerinti `Fairchild:16L8B` szerepel. A közvetlen CUPL4 4.0a JED-kimeneti próba továbbra sincs dokumentálva.

Források:
- MMI 1985 LSI Data Book, 6th ed.: https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf
- Cypress 1997 Programmable Logic Data Book, PALC16L8: https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1997_Cypress_Programmable_Logic_Data_Book.pdf#page=78
- Fairchild 1986 16L8A adatlap: https://tvsat.com.pl/PDF/1/16x4-6-8a_fai.pdf#page=1
- National 1990 Programmable Logic Devices Data Book, PAL16L8: https://bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=64
- Signetics 1989 PLD Data Book, PLHS16L8A/B: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=76
- TI TIBPAL16L8-15M official product page: https://www.ti.com/product/TIBPAL16L8-15M

## Nyolcvankilencedik keresési kör – p16r4/p16r6/p16r8 regiszteres család

A CUPL4 MCUPL Guide külön gyártói sorokat rendel a három 20 lábú célhoz:
- **p16r4**: AMD/MMI PAL16R4 (608), Cypress C16R4 (609), Fairchild F16R4 (610), National PAL16R4 (612), Signetics PLUS16R4 (613), Sprague SPL16RC4 (614), TI TIBPAL16R4 (615), Harris HPL16RC4 (636).
- **p16r6**: AMD/MMI PAL16R6 (616), Cypress C16R6 (617), Fairchild F16R6 (618), National PAL16R6 (620), Signetics PLUS16R6 (621), Sprague SPL16RC6 (622), TI TIBPAL16R6 (623), Harris HPL16RC6 (652).
- **p16r8**: AMD/MMI PAL16R8 (624), Cypress C16R8 (625), Fairchild F16R8 (626), National PAL16R8 (628), Signetics PLUS16R8 (629), Sprague SPL16RC8 (630), TI TIBPAL16R8 (631). A Harris HPL-16RC8 fizikai eszköz létezik, de a kinyert CUPL4 Guide-ban nincs hozzá p16r8-as Harris bejegyzés; alias-kapcsolatot nem következtettem.

A gyártói dokumentumok alátámasztják az AMD/MMI PAL16R4/R6/R8, Cypress PALC16R4/R6/R8, National PAL16R4/R6/R8, Signetics PLUS16R4/R6/R8, Harris HPL-16RC4/6/8 és TI TIBPAL16R4/R6/R8 fizikai családokat. A Cypress C16Rx a Guide rövid neve; a fizikai Cypress adatkönyvi típus PALC16Rx. A Fairchild Guide F16Rx jelöléseit nem normalizáltam automatikusan a külön jelölt 16RxB alakokra.

A Lattice RAL16Rx emulációs konfiguráció, nem külön fizikai alkatrész. A Sprague SPL16RCx típusneveket a gyártói cross-reference nyomvonal támasztja alá; Sprague saját részletes adatlapja ebben a körben nem került elő.

A jelölttábla és a három belső cél főlistája frissült. Közvetlen CUPL4 4.0a JED-kimeneti próba egyik eszköznél sincs dokumentálva.

Források:
- AMD PAL ordering/valid-combination table: https://docs.rs-online.com/ad8b/0900766b8002653d.pdf#page=6
- Cypress 1997 Programmable Logic Data Book: https://bitsavers.trailing-edge.com/components/cypress/_dataBooks/1997_Cypress_Programmable_Logic_Data_Book.pdf#page=78
- National 1990 PLD Data Book: https://bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=64
- Signetics 1990 PLD Data Handbook: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf#page=13
- Harris 1984 CMOS HPL Data Book: https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_CMOS.pdf#page=143
- TI 1988 Programmable Logic Data Book: https://device.report/m/58f94626777034986ddfb15e213ec154fcaef06b6657a2ceea9b949709dbe61e

## Kilencvenedik keresési kör – p16l6 fizikai gyártói típusnevek feloldása

A CUPL4 MCUPL.EXE Device Selection Guide öt bejegyzése a p16l6 csoportnál: AMD/MMI PAL16L6 (565), Cypress C16L6 (566), Lattice RAL16L6 (567), National PAL16L6 (568), SGS-Thompson RAL16L6 (569).

**Fizikai alkatrészként igazolt és a CUPL4 Guide által közvetlenül hozzárendelt típusok:**
- **AMD/MMI PAL16L6** – az 1981 MMI Bipolar LSI Data Book 4. kiadása a PAL Series 24 Part Number Selection táblában sorolja fel, és 24 lábú PAL16L6 logikadiagramot is közöl. A CUPL4 Guide 565. sora közvetlenül a p16l6 célhoz rendeli.
- **National PAL16L6** – a National 1986 Programmable Logic Design Guide a 24-Pin Small PAL (Standard Speed) csoportban sorolja fel, hat kombinációs kimenettel; külön PAL16L6 logikadiagramot is közöl. A CUPL4 Guide 568. sora közvetlen hozzárendelés.

**Elvetett fizikai alias-jelöltek:**
- **Cypress C16L6** – a CUPL4 Guide 566. sora tartalmazza, de a Cypress adatlap a 16L6-ot a PLDC20G10/PLDC20G10B 24 lábú generic PLD egyik megvalósítható PAL-architektúrájaként mutatja be. A C16L6 nem külön Cypress alkatrésznév; a PLDC20G10 külön fizikai eszköz.
- **Lattice RAL16L6** és **SGS-Thompson RAL16L6** – a RAL PAL-emulációs architektúra-/pinout-kód GAL16V8/GAL20V8 fizikai eszközökhöz, nem önálló alkatrész.

A **TI TIBPAL16L6** szintén létező, 24 lábú fizikai IMPACT PAL; a TI 1985 adatkönyve külön adatlapot közöl róla. A kinyert CUPL4 MCUPL Guide p16l6 bejegyzései között azonban nincs TI-sor, ezért ezt nem vettem fel CUPL4 gyártói aliasnak.

A `tamogatott_eszközök.tsv` p16l6 sorában így csak az AMD/MMI PAL16L6 és a National PAL16L6 maradt fizikai gyártói típusnévként. A belső cél 24 lábas. A teljes rendelési suffixek és a közvetlen CUPL4 4.0a JED-kimeneti próba nem része ennek a körnek.

Források:
- MMI 1981 Bipolar LSI Data Book, 4th ed., PAL Series 24: https://bitsavers.trailing-edge.com/components/mmi/_dataBooks/1981_MMI_Biploar_LSI_Databook_4ed.pdf#page=129
- National Semiconductor 1986 Programmable Logic Design Guide, PAL16L6 selection/logic diagram: https://ftpmirror.your.org/pub/misc/bitsavers/pdf/national/_dataBooks/1986_National_Programmable_Logic_Design_Guide.pdf#page=88
- Cypress PLDC20G10B/PLDC20G10 manufacturer datasheet: https://www.teledynedefenseelectronics.com/e2vhrel/Signal%20Chain%20Datasheets/Documents/CYP_20G10_10B.pdf#page=2
- TI 1985 TTL Data Book, TIBPAL16L6: https://electronicsandbooks.com/edt/manual/Electronic%20Component%20Databook%20Datasheet/Brand/Texas%20Instruments/Data%20Book/1985%20Texas%20Instruments%20The%20TTL%20Data%20Book%20for%20Design%20Engineers%20Volume%203%20European%20Edition%203880780579%20%5B350%5D.pdf#page=75

## Kilencvenegyedik keresési kör – p18l4 fizikai gyártói típusnevek feloldása

A CUPL4 MCUPL.EXE Device Selection Guide öt bejegyzése a p18l4 csoportnál: AMD/MMI PAL18L4 (664), Cypress C18L4 (665), Lattice RAL18L4 (666), National PAL18L4 (667), SGS-Thompson RAL18L4 (668).

**Fizikai alkatrészként igazolt és a CUPL4 Guide által közvetlenül hozzárendelt típusok:**
- **AMD/MMI PAL18L4** – az 1981 MMI PAL Handbook 2nd edition külön PAL18L4 logikadiagramot közöl; az 1981 MMI Bipolar LSI Data Book 4. kiadása a PAL Series 24 Part Number Selection táblában is felsorolja. A CUPL4 Guide 664. sora közvetlenül a p18l4 célhoz rendeli.
- **National PAL18L4** – a National 1990 Programmable Logic Devices Data Book and Design Guide a 24-Pin Small PAL családban sorolja fel, és a PAL18L4A változatot is indexeli. A típus 18 dedikált bemenetű és négy kombinációs kimenetű. A CUPL4 Guide 667. sora közvetlen hozzárendelés.

**Elvetett fizikai alias-jelöltek:**
- **Cypress C18L4** – a CUPL4 Guide 665. sora tartalmazza, de a Cypress adatlap a 18L4-et a PLDC20G10/PLDC20G10B 24 lábú generic PLD egyik megvalósítható PAL-architektúrájaként mutatja be. A C18L4 nem külön Cypress alkatrésznév; a PLDC20G10 külön fizikai eszköz.
- **Lattice RAL18L4** és **SGS-Thompson RAL18L4** – a RAL PAL-emulációs architektúra-/pinout-kód GAL16V8/GAL20V8 fizikai eszközökhöz, nem önálló alkatrész.

A `tamogatott_eszközök.tsv` p18l4 sora így csak az AMD/MMI PAL18L4 és a National PAL18L4 neveket tartalmazza fizikai gyártói típusnévként. A belső cél 24 lábas. A teljes rendelési suffixek és a közvetlen CUPL4 4.0a JED-kimeneti próba nem része ennek a körnek.

Források:
- MMI 1981 PAL Programmable Array Logic Handbook, 2nd ed.: https://bms.isjtr.ro/other/sos/MMI_PAL-Handbook_1981.pdf#page=39
- MMI 1981 Bipolar LSI Data Book, 4th ed.: https://bitsavers.trailing-edge.com/components/mmi/_dataBooks/1981_MMI_Biploar_LSI_Databook_4ed.pdf#page=129
- National Semiconductor 1990 Programmable Logic Devices Data Book and Design Guide: https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=20
- Cypress PLDC20G10B/PLDC20G10 manufacturer datasheet: https://www.teledynedefenseelectronics.com/e2vhrel/Signal%20Chain%20Datasheets/Documents/CYP_20G10_10B.pdf#page=2

## Kilencvenkettedik keresési kör – p20c1 és p20l2 fizikai gyártói típusnevek feloldása

**p20c1** – a CUPL4 MCUPL Guide két közvetlen gyártói hozzárendelést tartalmaz: AMD/MMI PAL20C1 (690) és National PAL20C1 (691). Az MMI 1981 gyártói adatkönyv mindkét típust a 24 lábú PAL Series 24 családban dokumentálja; a National 1990 adatkönyv a PAL20C1/PAL20C1A típusokat a 24-Pin Small PAL családba sorolja.

**p20l2** – a CUPL4 MCUPL Guide sorai: AMD/MMI PAL20L2 (694), Cypress C20L2 (695), Lattice RAL20L2 (696), National PAL20L2 (697), SGS-Thompson RAL20L2 (698). Fizikai eszközként az AMD/MMI PAL20L2 és a National PAL20L2 igazolt. Az MMI 1981 adatkönyv a PAL20L2-t a 24 lábú PAL Series 24 listában és logikadiagrammal dokumentálja; a National 1990 adatkönyv a PAL20L2/PAL20L2A változatokat a 24-Pin Small PAL családba sorolja.

**Elvetett fizikai alias-jelöltek p20l2-nél:** Cypress C20L2 – a 20L2 architektúrát a PLDC20G10/PLDC20G10B generic PLD valósítja meg, a C20L2 nem külön Cypress part number. Lattice RAL20L2 és SGS-Thompson RAL20L2 – PAL-emulációs konfigurációs kódok GAL16V8/GAL20V8 eszközökhöz, nem fizikai alkatrészek.

A két belső cél 24 lábú. A `tamogatott_eszközök.tsv` mindkét sorában csak az AMD/MMI és National fizikai PAL-nevek maradtak. A közvetlen CUPL4 4.0a JED-kimeneti próba nincs dokumentálva; teljes order-code variánsok most nem kerültek kibontásra.

Források:
- MMI 1981 Bipolar LSI Data Book, 4th ed., PAL Series 24: https://bitsavers.trailing-edge.com/components/mmi/_dataBooks/1981_MMI_Biploar_LSI_Databook_4ed.pdf#page=129
- National Semiconductor 1990 Programmable Logic Devices Data Book and Design Guide: https://www.bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=20
- Cypress PLDC20G10B/PLDC20G10 manufacturer datasheet: https://www.teledynedefenseelectronics.com/e2vhrel/Signal%20Chain%20Datasheets/Documents/CYP_20G10_10B.pdf#page=2

## Kilencvenharmadik keresési kör – p16h8/p16hd8/p16ld8 aktív magas/alacsony PAL-család

**p16h8** – a CUPL4 MCUPL Guide közvetlen hozzárendelései: AMD/MMI AmPAL16H8 (554), Harris HPL16H8 (555), Lattice RAL16H8 (556), SGS-Thompson RAL16H8 (557), TI TIBPAL16H8 (558). Fizikai eszközként az AMD AmPAL16H8, a Harris HPL-77215 /16H8 és a TI TIBPAL16H8 igazolt. A Harris 1984 gyártói cross-reference az AmPAL16H8/MMI PAL16H8 alakot a HPL-77215 /16H8 eszközhöz rendeli. A RAL16H8 nevek PAL-emulációs konfigurációk, nem fizikai alkatrészek.

**p16hd8** – a Guide közvetlenül AMD/MMI AmPAL16HD8 (559) és TI TIBPAL16HD8 (560) neveket rendel hozzá. Az AMD 1983 gyártói PAL Handbook a 20-Pin PAL Family táblában dokumentálja az AmPAL16HD8-at, nyolc aktív magas kimenettel. A TI 1988 termékválasztó TIBPAL16HD8-15/-25 változatokat sorol fel.

**p16ld8** – a Guide közvetlenül AMD/MMI AmPAL16LD8 (578) és TI TIBPAL16LD8 (579) neveket rendel hozzá. Az AMD 1983 gyártói PAL Handbook az AmPAL16LD8-at nyolc aktív alacsony kimenetű 20-Pin PAL-ként dokumentálja. A TI 1988 termékválasztó TIBPAL16LD8-15/-25 változatokat sorol fel.

A TI 1988 kiválasztó útmutató a HD8/LD8 típusoknál TBA irodalmi számot mutat; a termékcsaládok és a 20 lábú funkcionális besorolás a gyártói táblázatban szerepel, de részletes végleges adatlapot ebben a körben nem találtam. A külön PTOC.EXE-listában szereplő PAL16H8/PAL16HD8/PAL16LD8 neveket nem kevertem a CUPL4 MCUPL Guide közvetlen gyártói bejegyzéseivel.

A `tamogatott_eszközök.tsv` mindhárom cél sorában a fizikai gyártói aliasok maradtak. Mindhárom cél 20 lábú. Közvetlen CUPL4 4.0a JED-kimeneti próba nincs dokumentálva.

Források:
- AMD 1983 Programmable Array Logic Handbook, AMD PAL Family table: https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/programmable_logic/1983_AMD_Programmable_Array_Logic_Handbook.pdf#page=46
- AMD 1983 AmPAL16H8 logic diagram: https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/programmable_logic/1983_AMD_Programmable_Array_Logic_Handbook.pdf#page=54
- Harris 1984 Bipolar Digital Data Book, AMD/MMI cross-reference: https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_Bipolar.pdf#page=17
- TI 1988 Semiconductor Products Circuit Design Tools and Support Master Selection Guide: https://www.bitsavers.org/components/ti/_dataBooks/1988_SSYC005A_TI_Semiconductor_Products_Circuit_Design_Tools_and_Support_Master_Selection_Guide.pdf#page=211

## Kilencvennegyedik keresési kör – p10p8/p12p6/p14p4/p16p2 polaritásválasztható család

A CUPL4 MCUPL Guide négy csoporthoz VLSI VP és Ricoh EPL neveket rendel:
- **p10p8**: VLSI VP10P8 (451), Ricoh EPL10P8 (452). Fizikai gyártói típus: VP10P8, illetve Ricoh EPL10P8B.
- **p12p6**: VLSI VP12P6 (513), Ricoh EPL12P6 (514). Fizikai gyártói típus: VP12P6, illetve Ricoh EPL12P6B.
- **p14p4**: VLSI VP14P4 (534), Ricoh EPL14P4 (535). Fizikai gyártói típus: VP14P4, illetve Ricoh EPL14P4B.
- **p16p2**: VLSI VP16P2 (585), Ricoh EPL16P2 (586). Fizikai gyártói típus: VP16P2, illetve Ricoh EPL16P2B.

A Ricoh 1988 Electronic Devices Data Book elsődleges gyártói forrásként a négy EPL20B terméket 20 lábú CMOS EPL eszközként dokumentálja, egyedi pinout- és logikadiagramokkal. Az 1990 Super-EX programmer listája az A és B variánsokat is felsorolja.

A VLSI VP10P8/VP12P6/VP14P4/VP16P2 neveket az 1989 IC Master VLSI termékindexe külön termékként listázza; a Data I/O Unisite Model 60A eszközlistája VTI VP néven EPLD-ként, DIP tokozással és V05 programozó-revízióval sorolja fel. VLSI saját részletes adatlapot ebben a körben nem találtam, ezért ezt a bizonyítékszintet külön jelöltem.

A csoportokban szereplő Lattice/National/SGS RAL jelölések PAL-emulációs konfigurációs kódok, nem fizikai alkatrészek; mind a 12 RAL jelölt elvetett alias-státuszt kapott. A PTOC.EXE által felsorolt PAL10P8/PAL12P6/PAL14P4/PAL16P2 típusnevek külön segédprogramból származnak, nem CUPL4 MCUPL-hozzárendelések.

A négy belső cél a `tamogatott_eszközök.tsv` fájlban csak a VLSI VP és Ricoh EPL fizikai típusnevekkel szerepel. A belső eszközök 20 lábúak. Közvetlen CUPL4 4.0a JED-kimeneti próba nincs dokumentálva.

Források:
- Ricoh 1988 Electronic Devices Data Book, CMOS EPL 20B: https://bitsavers.trailing-edge.com/components/ricoh/1988_Ricoh_Electronic_Devices_Data_Book.pdf#page=33
- Ricoh 1990 Super-EX programmer device list: https://www.oldcomputers.es/wp-content/uploads/Super-EX-Programmer-Programming-device-list-0ct-15-1990p.pdf#page=36
- IC Master 1989 VLSI Technology product index: https://manuals.plus/m/704d2034a34dd74d5be447def70a35de433b9583d1d6c9cc8e59732a0b06d406.pdf#page=176
- Data I/O Unisite Model 60A device list: https://bitsavers.org/test_equipment/dataIO/unisite/Device_lists/MOD60A.pdf#page=24

## Kilencvenötödik keresési kör – p12p10 gyártói típusnév és attribúció audit

A CUPL4 MCUPL Guide 515. sora **AMD/MMI PAL12P10** nevet rendel a p12p10 célhoz. Ezt a gyártói attribúciót nem sikerült megerősíteni: az MMI 1981 Bipolar LSI Data Book PAL Series 24 listájában nincs PAL12P10 találat, és az AMD 1983 PAL Family táblája sem sorolja fel ezt a típust. A Guide-bejegyzést ezért megőriztem, de a fizikai AMD/MMI alkatrésznév nincs igazolva.

Két másik gyártó fizikai, azonos architektúrájú típusa előkerült:
- **National PAL12P10** – a National saját Series 24 adatlapjegyzéke PAL12P10 és több csomag-/rendelési változat nevét sorolja fel. A fizikai National típus igazolt, de a CUPL4 MCUPL Guide nem tartalmaz külön National PAL12P10 sort; alternatív architektúra-jelöltként szerepel.
- **Texas Instruments TIBPAL12P10** – a TI 1985 TTL Data Book 12 bemenetű, 10 kimenetű, polaritásválasztható IMPACT PAL-ként dokumentálja, 24-pin DIP és 28-pin chip-carrier csomagrajzzal. A dokumentum PRODUCT PREVIEW státuszú, ezért a tényleges gyártási/forgalmazási státusz kevésbé bizonyos. A CUPL4 Guide-ban nincs külön TI sor; alternatív architektúra-jelölt.

A `tamogatott_eszközök.tsv` p12p10 sora különválasztja a két alternatív fizikai gyártói típust az ellenőrizetlen AMD/MMI Guide-attribúciótól. A belső cél 24 lábú. Közvetlen CUPL4 4.0a JED-kimeneti próba nincs dokumentálva.

Források:
- National Semiconductor PAL12P10 Series 24 datasheet index: https://www.alldatasheet.es/view_datasheet.jsp?Searchword=AL12P&sField=1
- TI 1985 TTL Data Book, TIBPAL12H10/L10/P10: https://electronicsandbooks.com/edt/manual/Electronic%20Component%20Databook%20Datasheet/Brand/Texas%20Instruments/Data%20Book/1985%20Texas%20Instruments%20The%20TTL%20Data%20Book%20for%20Design%20Engineers%20Volume%203%20European%20Edition%203880780579%20%5B350%5D.pdf#page=71
- MMI 1981 Bipolar LSI Data Book PAL Series 24 (PAL12P10 exact-name search: no hit): https://bitsavers.trailing-edge.com/components/mmi/_dataBooks/1981_MMI_Biploar_LSI_Databook_4ed.pdf#page=129
- AMD 1983 PAL Family table: https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/programmable_logic/1983_AMD_Programmable_Array_Logic_Handbook.pdf#page=46

## Kilencvenhatodik keresési kör – p20p8 és a csak-RAL P-célok tisztázása

**p20p8** – a CUPL4 MCUPL Guide közvetlen bejegyzései: Fairchild F20P8 (714), Lattice RAL20P8 (715), SGS-Thompson RAL20P8 (716). A Fairchild F20P8 Guide-hozzárendelése explicit, de külső Fairchild gyártói adatlapot vagy elsődleges termékkatalógust nem találtam; fizikai alkatrészként ezért még nem igazolt. A Lattice/SGS RAL20P8 emulációs konfigurációs kód, nem fizikai alkatrész.

A National PAL20P8B ezzel szemben elsődleges National gyártói adatkönyvben dokumentált, 24 lábú Polarity PAL Series-B eszköz. Az architektúrája a p20p8 célhoz illeszkedik, de a CUPL4 MCUPL Guide nem ad külön National PAL20P8B sort; ezért alternatív architektúra-jelölt, nem explicit Guide-alias.

**p14p8, p16p6, p18p4 és p20p2** – a kinyert CUPL4 MCUPL Guide mindegyikhez csak Lattice/National/SGS RAL jelöléseket tartalmaz. Ezek a RAL-kódok PAL-emulációs konfigurációk GAL16V8/GAL20V8 eszközökhöz, nem önálló fizikai alkatrészek. A külön PTOC.EXE listában szereplő PAL14P8/PAL16P6/PAL18P4/PAL20P2 nevek nem CUPL4 MCUPL gyártói aliasok. E négy CUPL4 belső célhoz jelenleg nincs igazolt fizikai gyártói típusnév.

A p14p8/p16p6/p18p4/p20p2 csoportok összesen 12 RAL jelöltje, valamint a p20p8 két RAL jelöltje elvetett fizikai alias státuszt kapott. A p20p8 sorban a National PAL20P8B alternatív architektúra-jelöltként szerepel, a Fairchild F20P8 pedig explicit Guide-jelöltként maradt, külső fizikai megerősítés nélkül.

Források:
- National Semiconductor 1990 Programmable Logic Devices Data Book, PAL20P8B: https://bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=135
- National Semiconductor 1986 Programmable Logic Design Guide, PAL20P8B selection table: https://www.bitsavers.org/components/national/_dataBooks/1986_National_Programmable_Logic_Design_Guide.pdf#page=6
- Lattice RAL PAL-emulation application note: https://www.latticesemi.com/-/media/LatticeSemi/Documents/ApplicationNotes/AD/CopyingPALEPLDandPEELPatternsintoGALDevices.ashx?la=ja-JP

## Kilencvenhetedik keresési kör – p20s10/p20rs8 shared-product-terms család

**p20s10** – a CUPL4 MCUPL Guide 717. sora AMD/MMI PAL20S10 nevet rendel a belső célhoz. Az 1985 MMI LSI Data Book 6. kiadása a PAL20S10-et 20 bemenetű, 10 kimenetű shared-product-terms PAL-ként dokumentálja 24/28 lábú csomagopciókkal. Az AMD 1988 PAL Device Data Book Programmer Reference Guide a PAL20S10-et külön Shared Product Terms családként sorolja fel, Data I/O programozói kóddal.

**p20rs8** – a CUPL4 MCUPL Guide 785. sora AMD/MMI PAL20RS8 nevet rendel a belső célhoz. Az 1985 MMI adatkönyv a PAL20RS8-at 20 bemenetű, 8 regiszteres kimenetű shared-product-terms PAL-ként dokumentálja 24/28 lábú csomagopciókkal. Az AMD 1988 programmer reference ezt a típust is felsorolja programozható termékként.

Mindkét típus fizikai MMI/AMD PAL-eszköz, és a CUPL4 MCUPL Guide belső célhoz rendelése közvetlen. A teljes rendelési suffixek és a CUPL4 4.0a közvetlen JED-kimeneti próba továbbra sincs dokumentálva.

Források:
- MMI 1985 LSI Data Book, 6th ed., PAL/HAL chart: https://ru.scribd.com/document/436562427/1985-MMI-LSI-Databook-6ed-pdf
- AMD 1988 PAL Device Data Book, Programmer Reference Guide (Data I/O): https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf#page=105

## Kilencvennyolcadik keresési kör – p23s8 és Atmel V750/V2500 kereszthivatkozások

**p23s8** – a CUPL4 MCUPL Guide 813. sora AMD/MMI AMPAL23S8 nevet rendel a belső célhoz. Az AMD 1988 PAL Device Data Book az AmPAL23S8-20 és AmPAL23S8-25 típusokat a TTUCMOS AmPAL családban dokumentálja. A típus 20 lábú PAL-alapú sequencer: 14 regiszter, 4 kimeneti makrocella és 6 belső állapotregiszter. Az AMD programmer reference is felsorolja programozható eszközként.

**v2500** – az Atmel AN0458 Table 1 közvetlenül megfelelteti az ATV2500 DIP tokot a CUPL Device Name V2500 névvel, a PLCC tokot pedig V2500LCC-vel. A CUPL4 MCUPL Guide 320. sora is Atmel ATV2500-at rendel a v2500 belső célhoz.

**v750** – az Atmel AN0459 Table 1 közvetlenül megfelelteti az ATV750 DIP tokot a CUPL Device Name V750 névvel, a PLCC tokot pedig V750LCC-vel. A CUPL4 MCUPL Guide 319. sora Atmel ATV750-at rendel a v750 célhoz.

Mindhárom gyártói típusnév és a CUPL4 cél-hozzárendelés alátámasztott. Az Atmel kereszthivatkozás gyártói CUPL-név-megfeleltetés, de nem bizonyít repo-specifikus CUPL4 4.0a JED-futtatást. Az AmPAL23S8 speed suffixek és az Atmel package-specific ordering suffixek a későbbi order-code körre maradnak.

Források:
- AMD 1988 PAL Device Data Book, AmPAL23S8: https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf#page=169
- Atmel AN0458, ATV2500 ↔ V2500/V2500LCC: https://ww1.microchip.com/downloads/en/Appnotes/doc0458.pdf
- Atmel AN0459, ATV750 ↔ V750/V750LCC: https://ww1.microchip.com/downloads/en/Appnotes/doc0459.pdf

## Kilencvenkilencedik keresési kör – ep600 Altera/Intel/TI/AMD kompatibilitási csoport

A CUPL4 MCUPL Guide az ep600 belső célcsoporthoz a következő sorokat rendeli: Altera EP600 (300), EP610 (301), EP630 (302), AMD/MMI PALCE630 (303), Intel 5C060 (304), Intel 85C060 (305), TI EP610 (306), TI EP630 (307).

**Gyártói forrással igazolt fizikai eszközök:**
- **Altera EP600/EP610/EP630** – az Altera 1990 adatkönyve az EP600 sorozatot 16-makrocellás EPLD-családként dokumentálja; EP610/EP610A/EP630 JEDEC-fájl-kompatibilis családtagok. A termékindex az EP600, EP610 és EP630 neveket külön is felsorolja.
- **Intel 5C060** – az Intel 1989 kézikönyv 600 kapus, 16 makrocellás, 24-pin DIP/28-pin carrier H-EPLD-ként dokumentálja, és kifejezetten 100%-os EP600-kompatibilitást állít.
- **Intel 85C060** – az Intel PLD610/85C060 adatlap funkció-, pin- és JEDEC-kompatibilitást állít EP600, EP610, EP610A, EP630, PALCE610 és 5C060 eszközökkel.
- **Texas Instruments EP610/EP630** – a TI 1989/1990 gyártói adatkönyve mindkettőt fizikai, 16-makrocellás EPLD-ként dokumentálja 24-pin DIP/28-pin carrier csomagokkal. Az EP630 részletes adatlapja PRODUCT PREVIEW státuszú.

**AMD PALCE610** – a gyártói adatlap szerint funkcionálisan és fusemap szinten egyenértékű az Altera EP610-zel. Ez alternatív, kompatibilitásalapú jelölt, mert a CUPL4 MCUPL Guide nem sorolja fel külön PALCE610 néven.

**AMD PALCE630** – a CUPL4 Guide 303. sora ezt a pontos alakot tartalmazza, de az AMD 1993 PAL Device Handbook és a PALCE család gyártói adatlapjai PALCE610 típust dokumentálnak, PALCE630-at nem találtam. A PALCE610-et nem nevezem át PALCE630-ra; a Guide PALCE630 jelölése elvetett/ellenőrizetlen alias marad.

A `tamogatott_eszközök.tsv` ep600 sora a gyártói bizonyítékokkal alátámasztott fizikai neveket tartalmazza. A CUPL4 4.0a közvetlen JED-kimeneti próba egyik gyártói típusnál sincs dokumentálva.

Források:
- Altera 1990 Data Book, EP600 Series EPLDs: https://bitsavers.org/components/altera/_dataBooks/1990_Altera_Data_Book.pdf#page=65
- Intel 1989 Microcomputer Programmable Logic Handbook, 5C060: https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1989_Microcomputer_Programmable_Logic_Handbook.pdf#page=49
- Intel PLD610/85C060 compatibility datasheet: https://www.datasheetarchive.com/?q=85c060
- TI 1990 Programmable Logic Data Book, EP610/EP630: https://www.bitsavers.org/components/ti/_dataBooks/1990_TI_Programmable_Logic_Data_Book.pdf#page=54
- AMD PALCE610 family datasheet: https://datasheet.octopart.com/PALCE610H-25JC-AMD-datasheet-182223508.pdf#page=1

## Századik keresési kör – ep300/ep310/5C031 20-pin EPLD-csoport

A CUPL4 MCUPL Guide három közvetlen bejegyzése: Altera EP300 (289), Altera EP310 (290), Intel 5C031 (291), mind az ep300 belső célcsoportban.

- **Altera EP300** – az eredeti 300 kapus Altera EPLD; az 1986-os Altera termékprofil fizikai 20-pin eszközként sorolja fel. A CUPL4 Guide 289. sora közvetlen hozzárendelés.
- **Altera EP310** – az Altera 1988 gyártói adatkönyve 8-makrocellás, 20-pin EPLD-ként dokumentálja, legfeljebb 18 bemenettel és 8 kimenettel. A Guide 290. sora közvetlen hozzárendelés.
- **Intel 5C031** – az Intel 1989 gyártói kézikönyv 300 kapus, 8-makrocellás, 20-pin H-EPLD-ként dokumentálja, és kifejezetten 100%-os kompatibilitást állít az Altera EP310-zel. A Guide 291. sora közvetlen hozzárendelés.

Fontos különbség: az Intel 5C031 és az Altera EP310 kompatibilitása gyártói állítással igazolt. Az Altera EP300 korábbi eszköz; nem következtetek automatikusan EP300↔EP310 JEDEC-azonosságra pusztán a közös CUPL4 belső célcsoportból.

A `tamogatott_eszközök.tsv` ep300 sora mindhárom nevet tartalmazza, a kompatibilitási korlátozással együtt. Közvetlen CUPL4 4.0a JED-próba nincs dokumentálva.

Források:
- Altera 1988 Data Book, EP310: https://www.rsp-italy.it/Electronics/Databooks/Altera/_contents/Altera%20Data%20Book%201988.pdf#page=81
- Altera 1986 product profile / EP300 listing: https://archive.computerhistory.org/resources/access/text/2013/04/102723191-05-01-acc.pdf#page=90
- Intel 1988/1989 Programmable Logic Handbook, 5C031: https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1988_Intel_Programmable_Logic_Handbook.pdf#page=29

## Százegyedik keresési kör – ep312/ep320/ep324 Altera–Intel–TI EPLD-családok

**ep312** – a CUPL4 MCUPL Guide Altera EP512 (292) és Intel 5AC312 (293) neveket rendel a célhoz. Az Altera EP512 12-makrocellás EPLD, 10 dedikált bemenettel, 12 I/O makrocellával, 24-pin DIP és 28-pin PLCC csomaggal. Az Intel 5AC312 szintén 12-makrocellás, 24-pin DIP/28-pin PLCC CHMOS EPLD, programozható bemeneti latch/register/flow-through szerkezetekkel és term-allokációval. A Guide közös célcsoportja és a hasonló architektúra igazolt; közvetlen EP512↔5AC312 JEDEC-egyezőségi állítást nem találtam.

**ep320** – a CUPL4 Guide: Altera EP320 (294), EP330 (295), Intel 5C032 (296), Intel 85C220 (297), TI EP330 (298). Az Altera EP320/EP330 fizikai 20-pin, 8-makrocellás EPLD-k. Az Intel 5C032 100%-ban kompatibilis az EP320-zal. Az Intel 85C220 20-pin 8-makrocellás eszköz, amelyet az Intel az EP320/EP330/5C032 nagysebességű upgrade-jeként dokumentál; ezt nem nevezem 100%-os JEDEC-kompatibilitásnak. A TI EP330 20-pin 8-makrocellás, aktív magas/alacsony és kombinációs/regiszteres működésre konfigurálható EPLD.

**ep324** – a CUPL4 Guide Intel 5AC324 (299) típust rendel a célhoz. Az Intel 1989 gyártói kézikönyv a 5AC324-et 24-makrocellás, 1-mikronos CHMOS EPLD-ként dokumentálja, 40-pin és 44-pin PLCC csomagvariánsokkal.

A három belső cél gyártói típusnevei és a Guide-hozzárendelések frissültek. A közös belső célcsoportot nem használom automatikusan bizonyítékként minden eszköz közötti JEDEC-kompatibilitásra; ahol a gyártó konkrét kompatibilitást állít, azt külön megjelöltem. Közvetlen CUPL4 4.0a JED-kimeneti próba nincs dokumentálva.

Források:
- Altera 1988 Data Book, EP512: https://bitsavers.trailing-edge.com/components/altera/_dataBooks/1988_Altera_Data_Book.pdf#page=56
- Intel 1989 Microcomputer Programmable Logic Handbook, 5AC312/5AC324: https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1989_Microcomputer_Programmable_Logic_Handbook.pdf#page=117
- Altera 1991 Data Book, EP330: https://bitsavers.trailing-edge.com/components/altera/_dataBooks/1991_Altera_Data_Book.pdf#page=49
- Intel 1989 Microcomputer Programmable Logic Handbook, 5C032: https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1989_Microcomputer_Programmable_Logic_Handbook.pdf#page=36
- Intel 1993 85C220/85C224 datasheet: https://www.cpu-galaxy.at/CPU/Ram%20Rom%20Eprom/Other_Intel_chips/other_intel-Dateien/D85C224-66.pdf#page=1
- TI 1990 Programmable Logic Data Book, EP330: https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1990_TI_Programmable_Logic_Data_Book.pdf#page=24

## Százkettedik keresési kör – ep900/ep1200/ep1800 nagyobb Altera EPLD-családok

**ep900** – a CUPL4 MCUPL Guide: Altera EP900 (308), EP910 (309), Intel 5C090 (310), Intel 85C090 (311), TI EP910 (312). Az Altera EP900 pin-compatible az EP910-zel; mindkettő 24-makrocellás, 40-pin DIP/44-pin J-lead EPLD. Az Intel 5C090 100%-ban kompatibilis EP900-zal. Az Intel 85C090 function/pin/JEDEC-compatible EP900/EP910/EP910A/5C090 eszközökkel. A TI EP910 szintén fizikai, 24-makrocellás 40/44-pin EPLD.

**ep1200** – a CUPL4 Guide: Altera EP1200 (313), EP1210 (314), Intel 5C121 (315). Az Altera 1988 adatkönyv a PLE3-12 master programozó közvetlenül támogatott eszközei között sorolja fel EP1200 és EP1210 DIP típusokat; a készülék 40-pin foglalatot és EP1210-hez J-lead adaptert dokumentál. Az Intel 5C121 1200-gate, 28-makrocellás, 40-lead CHMOS EPLD, teljesen kompatibilis az EP1210-zel. Az EP1200 részletes datasheet-adatát ebben a körben nem találtam, de a fizikai termék és a gyártói programozó támogatása igazolt.

**ep1800** – a CUPL4 Guide: Altera EP1800 (316), EP1810 (317), Intel 5C180 (318), TI EP1810 (319). Az Altera EP1800 az EP1810 pin-compatible változata; mindkettő 48-makrocellás, 68-pin EPLD. Az Intel 5C180 100%-ban kompatibilis EP1800-zal, 68-pin J-lead/PGA csomagokkal. A TI EP1810 külön fizikai, 48-makrocellás, 68-pin EPLD.

A három belső cél gyártói nevei és a gyártói kompatibilitási állítások frissültek. Az EP1200 részletes gyártói adatlapja továbbra is hiányzó bizonyíték, de Altera saját programozó-kézikönyve közvetlen EP1200 támogatást dokumentál. Közvetlen CUPL4 4.0a JED-kimeneti próba nincs dokumentálva.

Források:
- Altera 1988 User-Configurable Logic Data Book, EP900/EP910 and EP1800/EP1810: https://bitsavers.trailing-edge.com/components/altera/_dataBooks/1988_Altera_Data_Book.pdf#page=24
- Intel 1989 Microcomputer Programmable Logic Handbook, 5C090/5C121/5C180: https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1989_Microcomputer_Programmable_Logic_Handbook.pdf#page=72
- Intel PLD910/85C090 compatibility datasheet: https://lb-pub.se.aws.datasheetarchive.com/?q=npld
- TI 1990 Programmable Logic Data Book, EP910/EP1810: https://bitsavers.org/components/ti/_dataBooks/1990_TI_Programmable_Logic_Data_Book.pdf#page=42

## Századik harmadik keresési kör – GAL16V8/GAL20V8/GAL22V10/GAL6001 és LCC célok

**g16v8 (20 pin)** – a Lattice 1991 GAL Data Book a GAL16V8-at kifejezetten CUPL G16V8-hoz rendeli; az Atmel 1996 WinCUPL cross-reference az ATF16V8B/L DIP/PLCC eszközöket G16V8-hoz, 4.0a ajánlott verzióval köti. A National 1993 adatkönyv fizikai GAL16V8/A eszközöket dokumentál. A VLSI 1986 termékprofil a 20-pin VP16V8E GAL-t nevezi meg. Az AMD PALCE16V8 fizikai, GAL16V8-architektúrájú alternatíva. Az SGS 1992 adatkönyv a fizikai GAL16V8AS típust igazolja; a CUPL4 Guide suffix nélküli GAL16V8/GAL16V8A alakját nem írom át automatikusan AS-re.

**g20v8 (24 pin)** – a Lattice GAL Data Book CUPL G20V8 megfeleltetést ad; az Atmel ATF20V8B/L eszközökre a WinCUPL cross-reference 4.0a ajánlott verziót ad G20V8-hoz. A National 1993 adatkönyv GAL20V8/A/QS eszközöket, az SGS 1992 adatkönyv GAL20V8AS-t, a VLSI 1986 profil VP20V8E-t dokumentál. Az AMD PALCE20V8 külön fizikai, alternatív 20V8 családtípus.

**g20v8lcc (28 pin)** – ez a PLD28SMT.DL package-specifikus belső cél a g20v8 szülőhöz. Az Atmel cross-reference az ATF20V8B/L PLCC változatot kifejezetten G20V8LCC-ként, 28 lábbal és 4.0a ajánlott verzióval sorolja fel. A Lattice, National és SGS gyártói adatkönyvek 28-lead PLCC GAL20V8 családtagokat is dokumentálnak.

**g22v10 (24 pin) és g22v10lcc (28 pin)** – a Lattice 1991 és National 1993 adatkönyvek fizikai GAL22V10 eszközöket és DIP/PLCC csomagokat dokumentálnak. Az Atmel cross-reference ATF22V10B/L DIP/PLCC eszközöket G22V10/G22V10LCC mnemonicokhoz rendeli, de a javasolt compiler-verzió 2.11a, nem 4.0a. Ezért az Atmel alkatrész fizikai és cross-reference bizonyítéka megvan, de CUPL4 4.0a támogatást nem állítok.

**g6001 (24 pin)** – a Lattice 1991 compiler support matrix GAL6001 CUPL-támogatást sorol fel; a National 1993 adatkönyv fizikai GAL6001-et dokumentál; az SGS 1992 adatkönyv a GAL6001S suffixes fizikai változatot mutatja 24-pin PDIP és 28-pin PLCC csomagokkal. A CUPL4 Guide suffix nélküli SGS GAL6001 neve külön jelölt marad.

A csomag-specifikus `g20v8lcc` és `g22v10lcc` célokat nem olvasztottam vissza a DIP-alapazonosítóba. A gyártói cross-reference verzióajánlását külön kezeltem: az ATF16V8B/L és ATF20V8B/L 4.0a ajánlású, az ATF22V10B/L viszont csak 2.11a ajánlású. Egyiknél sem bizonyított a repo CUPL4 4.0a bináris közvetlen JED-futtatása.

Források:
- Lattice 1991 GAL Data Book: https://bitsavers.trailing-edge.com/components/latticeSemiconductor/_dataBooks/1991_Lattice_GAL_Data_Book.pdf
- National 1993 Programmable Logic Devices Data Book: https://bitsavers.trailing-edge.com/components/national/_dataBooks/1993_National_Programmable_Logic_Devices_Databook_and_Design_Guide.pdf
- SGS-Thomson 1992 GAL Data Book: https://bitsavers.trailing-edge.com/components/sgs/_dataBooks/1992_SGS-THOMSON_GAL_Programmable_Logic_Devices_Databook_1st_Ed.pdf
- VLSI 1986 product profile: https://archive.computerhistory.org/resources/access/text/2013/04/102723181-05-01-acc.pdf#page=407
- AMD 1993 PAL Device Handbook: https://bitsavers.org/components/amd/_dataBooks/1993_AMD_PAL_Device_Handbook.pdf
- Atmel WinCUPL 4.7b PLD Mnemonic/Manufacturer Cross Reference: https://vthoroe.dk/Elektronik/GAL/wincupl%20devices.pdf

## Száznegyedik keresési kör – f153/f173 FPLA gyártói típusnevek

**f153 (20 pin)** – a CUPL4 MCUPL Guide 342–349 bejegyzései: Gould/ICT PEEL153, Harris HPL77153/HPL82S153, Signetics 82S153, PLS153, PLHS153 és PLUS153B/D.

- **ICT/Gould PEEL153**: az ICT 1990 gyártói adatkönyve a PEEL153-at a Signetics PLS153 drop-in replacementjeként írja le, kifejezett pin- és JEDEC-file-kompatibilitással. A Gould és ICT megnevezés ugyanazon PEEL termékcsaládra utal.
- **Signetics 82S153/PLS153**: a Signetics katalógus a 82S153 korábbi számozást PLS153-ra vezeti át; a gyártói terméktábla 18×42×10, 20-pin FPLA-ként sorolja fel.
- **Signetics PLHS153 és PLUS153B/D**: a 1989 gyártói adatkönyv mindet a 18×42×10, 20-pin FPLA családban sorolja fel.
- **Harris HPL-77153**: a Harris 1984 adatkönyv HPL-77153 / 82S153 közös adatlapot mutat. A Harris fizikai típus a HPL-77153; a 82S153 a kereszthivatkozott Signetics típus. A Guide HPL82S153 alakját elvetettem, mert külön Harris alkatrésznévként nincs alátámasztva.

**f173 (24 pin)** – a CUPL4 MCUPL Guide 352–356 bejegyzései: Gould/ICT PEEL173, Signetics 82S173, PLS173 és PLUS173.

- **ICT/Gould PEEL173**: az ICT 1990 adatkönyv a PLS173 drop-in replacementjeként, pin- és JEDEC-file-kompatibilis 24-pin eszközként dokumentálja.
- **Signetics 82S173/PLS173**: a Signetics/Mullard katalógus a 82S173 típust PLS173-ra renumberelt névként kezeli; a Signetics 1989 terméktáblázat 22×42×10, 24-pin FPLA-ként sorolja fel.
- **Signetics PLUS173**: a Guide suffix nélküli családnevet használ, a gyártói terméktáblázat viszont a PLUS173B és PLUS173D fizikai variánsokat nevezi meg. A két suffixes fizikai jelölt külön sorban került be; a suffix nélküli alakot nem tekintem teljes rendelési kódnak.

A két belső cél főlistája frissült. A Harris HPL82S153 Guide-jelölést elvetettem; a PEEL153/173 JEDEC-kompatibilitási állítása gyártói dokumentumból származik, de ez önmagában nem repo-specifikus CUPL4 4.0a futtatási próba.

Források:
- ICT 1990 CMOS Programmable Products, PEEL153/PEEL173: https://bitsavers.org/components/ict/1990_ICT_CMOS_Programmable_Products.pdf
- Signetics 1989 PLD Data Book: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf
- Harris 1984 Bipolar Data Book, HPL-77153/82S153: https://bitsavers.trailing-edge.com/components/harris/_dataBooks/1984_Harris_Bipolar.pdf#page=173
- Signetics/Mullard 1991 catalogue, renumbered 82S153/82S173: https://tvsat.com.pl/PDF/K/kat_mullard.pdf#page=83

## Százötödik keresési kör – f253/f273/f473 fizikai FPLA/CPLD típusok és f529 bizonytalanság

**f253 (20 pin)** – a CUPL4 MCUPL Guide Gould PEEL253 (357) és ICT PEEL253 (358) neveket sorol fel. Az AMI/GOULD 1993 gyártói adatlap a PEEL253-at CMOS EEPROM FPLA-ként dokumentálja; a Data I/O programozólista PEEL253-30/-35 eszközöket 20-pin DIP-ként sorol fel. A gyártói adatlap a Signetics PLS153 superset replacementjeként írja le, de ez önmagában nem bizonyít közvetlen JEDEC-kompatibilitást.

**f273 (24 pin)** – a CUPL4 Guide Gould PEEL273 (359) és ICT PEEL273 (360) neveket sorol fel. Az AMI/GOULD 1993 gyártói adatlap fizikai CMOS EEPROM FPLA-ként dokumentálja; a Data I/O programozólista PEEL273-30/-35/-40 változatokat 24-pin DIP-ként sorol fel.

**f473 (24 pin)** – a CUPL4 Guide Signetics PLC473 (361) és PLHS473 (362) neveket sorolja fel. A Signetics 1989 adatkönyv a PLC473-60 suffixes, 20×24×11 erasable/OTP PLA-t dokumentálja. A Signetics 1990 adatkönyv a PLHS473-at 20×24×11 FPLA-ként sorolja fel, 24-pin DIP és 28-pin PLCC csomaggal. A suffix nélküli PLC473 Guide-alakot családjelölésként tartom meg; a fizikai típusnév PLC473-60.

**f529 / TIBFPGA529** – a Guide 332. sora tartalmazza ezt a TI nevet, de nem ad explicit belső ID-kulcsot. A Protel 98 harmadik féltől származó TI PLD-listája felsorolja, viszont TI gyártói adatlapot vagy korabeli programozói eszközlistát nem találtam. A fizikai architektúra, a lábszám és a CUPL4 f529 kapcsolat nyitott; nem sorolom a megerősített fizikai aliasok közé.

A f253/f273/f473 célok gyártói jelöltlistája frissült; f529 továbbra is ellenőrizetlen jelölt. Közvetlen CUPL4 4.0a JED-kimeneti próba egyik eszköznél sincs dokumentálva.

Források:
- AMI/GOULD PEEL253 datasheet index: https://www.datasheetarchive.com/?q=PEEL253
- AMI/GOULD PEEL273 datasheet index: https://www.datasheetarchive.com/?q=PEEL273
- Data I/O device database, PEEL253/PEEL273 package entries: https://device-search.up.railway.app/ms?mfr=AMI%28GOULD%29
- Signetics 1989 PLD Data Book, PLC473-60: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=194
- Signetics 1990 PLD Data Handbook, PLHS473: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf#page=178
- Protel 98 TI PLD list (secondary TIBFPGA529 hit): https://www.paperzz.com/doc/5629484/protel-98-%E5%BD%93%E6%99%82%E3%81%AE%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0

## Százhatodik keresési kör – f839 / TIFPLA839 gyártói ellenőrzés

A CUPL4 belső `f839` cél a `0DEV.LST` és `PLD24.DL` alapján 24 lábú, külön MCUPL menübejegyzés nélkül. A TI 1985 TTL Data Book gyártói adatlapja fizikai **TIFPLA839** típust dokumentál 14×32×6 FPLA-architektúrával. A Guide a TIFPLA839-et az F839/840 családkörnyezetben sorolja fel, ezért a típus fizikai létezése igazolt, de a pontos CUPL4 alias-kulcs nem explicit.

A **National 87X839** alakot csak a Protel 98 másodlagos PLD-katalógusban találtam; National elsődleges adatlapot vagy termékadatkönyvi bejegyzést nem. Nem minősítem igazolt fizikai eszköznek. A **87X840/TIFPLA840** Guide-sorok F839/840 családkontextusok, nem külön f839 aliasok.

A f839 cél gyártói típusnév-jelölt mezőjében jelenleg csak a fizikai TI TIFPLA839 marad; a National 87X839 ellenőrizetlen jelöltként külön megőrzött auditnyom.

Források:
- TI 1985 TTL Data Book, TIFPLA839: https://electronicsandbooks.com/edt/manual/Electronic%20Component%20Databook%20Datasheet/Brand/Texas%20Instruments/Data%20Book/1985%20Texas%20Instruments%20The%20TTL%20Data%20Book%20for%20Design%20Engineers%20Volume%203%20European%20Edition%203880780579%20%5B350%5D.pdf#page=147
- Protel 98 secondary catalogue listing for 87X839: https://www.paperzz.com/doc/5629484/protel-98-%E5%BD%93%E6%99%82%E3%81%AE%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0

## Százhétedik keresési kör – f105/f155/f167/f168 Signetics FPLS célok

**f105 (28 pin)** – a Signetics 1991 katalógus a 82S105 típust PLS105-ra renumberelt névként dokumentálja. A Signetics 1989/1990 gyártói adatkönyvek a PLS105/A és PLUS105-45 16×48×8 FPLS/programmable logic sequencer eszközöket sorolják fel. A CUPL4 Guide PLUS105 alakja családjelölés; a fizikailag dokumentált PLUS-változat PLUS105-45. Az AMD/MMI PLS105, N82S105 és TIB82S105 jelölésekhez nem találtam egyező gyártói adatlapot; nem kezelem őket megerősített alias-ként.

**f155 (20 pin)** – a CUPL4 WAITGEN.PLD és WGTTL.PLD példák az f155 tervhez megengedett célként nevezik meg a Signetics 82S155 és a National PAL16R4 típusokat. A Signetics 1991 katalógus a 82S155 típust PLS155-ra renumbereli. A National 1990 adatkönyv a PAL16R4-et fizikai 20-pin Medium PAL-ként dokumentálja. Ez tervpélda-alapú, közvetlen CUPL4 target bizonyíték, nem külön JED-fájl próba.

**f167 (24 pin)** – a Signetics 1991 katalógus 82S167 → PLS167 renumberinget dokumentál, a Signetics 1989 adatkönyv a PLS167 fizikai FPLS-típust sorolja fel. Az AMD/MMI PLS167, N82S167 és TIB82S167 jelölésekhez nem találtam egyező gyártói adatlapot; ezek továbbra is csak jelöltek.

**f168 (24 pin)** – a Signetics 1991 katalógus 82S168 → PLS168 renumberinget dokumentál, a Signetics 1989 adatkönyv a PLS168 fizikai FPLS-eszközt sorolja fel. Az AMD/MMI PLS168 jelöléshez nincs külön MMI/AMD gyártói adatlap ebben a körben.

A négy cél gyártói alias mezője a gyártói forrással vagy közvetlen CUPL4 példával alátámasztott típusokra szűkült. A hiányzó AMD/MMI, National-prefix és TI-prefix jelölések az auditnyomban megmaradnak, de nem számítanak megerősített fizikai aliasnak. Közvetlen CUPL4 4.0a JED-próba nincs dokumentálva.

Források:
- Signetics/Mullard 1991 renumbering catalogue: https://tvsat.com.pl/PDF/K/kat_mullard.pdf#page=83
- Signetics 1989 PLD Data Book: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf
- Signetics 1990 PLD Data Handbook, PLUS105-45: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf#page=57
- National 1990 PLD Data Book, PAL16R4: https://bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=64
- TI proLogic 1.97 cross-reference, TIB82S105B → A105B: https://bitsavers.trailing-edge.com/components/ti/proLogic/TI_The_proLogic_Compiler_Users_Guide_V1.97_1989.pdf#page=90

## Száznyolcadik keresési kör – f506/f507 TI sequencer eszközök

**f506 (24 pin)** – a TI 1988 Programmable Logic Data Book gyártói adatlapja a TIBPLS506M/C eszközt 13×97×8 field-programmable logic sequencerként dokumentálja, 16 bites belső állapotregiszterekkel és 8 kimeneti regiszterrel. A csomagrajz JT DIP, illetve FK/FN chip-carrier változatokat mutat. A datasheet PRODUCT PREVIEW státuszú; a TI proLogic 1.97 külön compilerben A506 néven hivatkozza, ami fizikai eszközazonosítás, nem CUPL4 alias-bizonyíték.

**f507 (24 pin)** – a TI 1988 adatkönyv a TIBPSG507M/C eszközt 13×80×8 programmable sequence generatorként dokumentálja, 6 bites belső bináris számlálóval és 8 bites állapotregiszterrel, JT DIP és NT/FK chip-carrier csomagokkal. A datasheet PRODUCT PREVIEW státuszú. A CUPL4 eredeti REFRESH.PLD példája közvetlenül megengedi a TI PSG507 célnevet F507 eszközhöz; a gyártói suffixes alkatrésznév TIBPSG507.

A két TI eszköz fizikai PLD-létezése és fő architektúrája gyártói adatkönyvvel igazolt. Az f507 esetében közvetlen CUPL4 tervpélda is van; ez azonban nem külön JED-kimeneti teszt a repo CUPL4 4.0a binárisával.

Források:
- TI 1988 Programmable Logic Data Book, TIBPLS506: https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf#page=192
- TI 1988 Programmable Logic Data Book, TIBPSG507: https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1988_TI_Programmable_Logic_Data_Book.pdf#page=200
- TI proLogic 1.97 Device Cross Reference: https://bitsavers.trailing-edge.com/components/ti/proLogic/TI_The_proLogic_Compiler_Users_Guide_V1.97_1989.pdf#page=91
- CUPL4 REFRESH.PLD PSG507 example: https://bitsavers.trailing-edge.com/components/ti/proLogic/TI_The_proLogic_Compiler_Users_Guide_V1.97_1989.pdf#page=80

## Százkilencedik keresési kör – f405/f415 Signetics Series 28 sequencerek

**f405 (28 pin)** – a Signetics 1990 PLD Data Handbook a PLUS405-37/-45 és PLUS405-55 eszközöket 16×64×8 programmable logic sequencerként dokumentálja a Series 28 családban. A Guide suffix nélküli PLUS405 nevet használ; a fizikai speed-változatok suffixeit nem bontom tovább a mostani típusnév-fázisban.

**f415 (28 pin)** – a Signetics 1990 adatkönyv a PLC415-16 eszközt 17×68×8 CMOS programmable logic sequencerként, 16 MHz-es változatként dokumentálja. A katonai termékkatalógus PLC415/BXA és PLC415/BXAOT alakokat is felsorol. A CUPL4 Guide suffix nélküli PLC415 családnevet használ.

Mindkét típus fizikai Signetics Series 28 sequencer, 28-pin csomagcsaláddal. A teljes speed- és package-suffixek az order-code fázisra maradnak. Közvetlen CUPL4 4.0a JED-kimeneti próba nincs dokumentálva.

Források:
- Signetics 1990 PLD Data Handbook, PLUS405-37/-45/-55: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf#page=329
- Signetics 1990 PLD Data Handbook, PLC415-16: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1990_Signetics_PLD_Data_Handbook.pdf#page=275
- Signetics 1991 Military Products Volume 2, PLC415/BXA/BXAOT: https://archive.decromancer.ca/bitsavers.org/components/signetics/_dataBooks/1990_Signetics_Military_Products_Volume_2.pdf#page=14

## Száztizedik keresési kör – f501/f502 Signetics PML eszközök

**f501** – a Philips Components/Signetics eredeti PLHS501 adatlapja Programmable Macro Logic (PML) eszközként azonosítja a fizikai típust. A CUPL4 `0DEV.LST` az f501 belső célt 52 lábúként adja meg, PLD40.DL definícióval. A gyártói típusnév fizikai létezése igazolt; a pontos package drawing/order suffix ebben a körben nem került elő.

**f502** – a Philips Components/Signetics 1990. január 9-i 853-1405 termékspecifikáció a PLHS502-t Programmable Macro Logic (PML) eszközként dokumentálja. A CUPL4 `0DEV.LST` az f502 belső célt 64 lábúként adja meg, szintén PLD40.DL definícióval. A fizikai típusnév igazolt; a pontos gyártói csomagrajz/suffix nem került elő.

Mindkét eszköz PML, nem szokásos FPLA; a katalógusban külön architektúraként kell megtartani. A CUPL4 Guide/0DEV.LST soronkénti alias-kulcs és a repo CUPL4 4.0a közvetlen JED-kimeneti próba nincs dokumentálva.

Források:
- Signetics PLHS501 original manufacturer datasheet index: https://www.datasheetarchive.com/?q=PLHS501
- Signetics PLHS502 Document 853-1405, Product Specification: https://www.datasheetarchive.com/?q=PLHS502

## Száztizenegyedik keresési kör – f30s16/f42va12/f16v8/f20v8/p18v8, valamint f30k12 nyitott státusza

**f30s16 (28 pin)** – az AMD 1991 FusionPLD katalógus a PLS30S16-40 típust fizikai PLS sequencerként dokumentálja 28P/J csomagokkal, 12–17 bemenettel, 8–12 makrokimenettel, 4–12 belső regiszterrel és 64 termmel. A CUPL4 belső f30s16 cél 28 lábú; a Guide családkontextust ad.

**f30k12 (28 pin)** – a PLS30K12 alakot csak Protel 98 másodlagos AMD/MMI PLD-katalógusban találtam. Az AMD 1991 FusionPLD katalógus a PLS30S16-40 típust dokumentálja, de PLS30K12-t nem. Gyártói adatlap, architektúra és package nincs igazolva; fizikai aliasnak nem tekintem.

**f42va12 (24 pin)** – a Philips/Signetics 1993 gyártói adatlap a PLC42VA12-t 42×105×12 CMOS multi-function PLD-ként, 10 regiszterrel dokumentálja. Csomagok: 24-pin kerámia DIP ablakos (újraprogramozható), 24-pin műanyag DIP OTP és 28-pin PLCC OTP.

**f16v8 (20 pin)** – a Signetics 1989 adatlap a PLC16V8-at 20-pin erasable/OTP PAL-type eszközként dokumentálja, 20-pin DIP OTP és PLCC csomagokkal.

**f20v8 (24 pin)** – a Signetics 1989 adatlap a PLC20V8-at 24-pin CMOS PLD-ként dokumentálja, 14 bemenettel, 72 AND kapuval és 8 OMC-vel; a gyártó 100%-os funkcionális Series 24 PAL-helyettesítést állít.

**p18v8 (20 pin)** – a Signetics PLC18V8Z35/ZI 18 bemenetű, 8 I/O makrocellás, közel nulla standby fogyasztású 20-pin universal PAL. A TI TICPAL18V8-25C/-30M 20-pin Advanced EPIC CMOS Generic PAL, 8 output macrocellel. Mindkét fizikai gyártói család igazolt.

A f30k12 nyitott maradt; a többi felsorolt cél fizikai gyártói típusnév-jelöltekkel frissült. A közvetlen CUPL4 4.0a JED-kimeneti próba egyik eszköznél sincs dokumentálva.

Források:
- AMD 1991 FusionPLD Catalog, PLS30S16-40: https://bitsavers.org/components/amd/programmable_logic/1991_AMD_FusionPLD_Catalog.pdf#page=96
- Philips/Signetics PLC42VA12 1993 datasheet: https://dtsheet.com/doc/208211/philips-plc42va12a
- Signetics 1989 PLC16V8 datasheet: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=61
- Signetics 1989 PLC20V8 datasheet: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1989_Signetics_PLD.pdf#page=99
- Signetics 1991 PLC18V8Z datasheet: https://bitsavers.trailing-edge.com/components/signetics/_dataBooks/1991_Signetics_IC13_PLD.pdf#page=100
- TI 1987 TICPAL18V8 datasheet: https://www.datasheetarchive.com/?q=TICPAL18V8
- Protel 98 PLS30K12 secondary listing: https://www.paperzz.com/doc/5629484/protel-98-%E5%BD%93%E6%99%82%E3%81%AE%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0

## Száztizenkettedik keresési kör – f9800 Toshiba TC9800P

A Toshiba gyártói adatlap a TC9800P/TC9800FW családot EEPROM-cellás CMOS programozható logikai eszközként dokumentálja, zero-standby működéssel és széles tápfeszültség-tartománnyal. A BPM programozói eszközadatbázis a TC9800P-t 20-pin DIP PLD-ként listázza; a CUPL4 `0DEV.LST` f9800 belső célja szintén 20 lábú.

A fizikai Toshiba TC9800P típus és a 20-pin DIP csomag igazolt. A pontos fuse-architektúra méretei és a repo CUPL4 4.0a közvetlen JED-kimeneti próba nem igazolt.

Források:
- Toshiba TC9800P/TC9800FW manufacturer datasheet index: https://www.datasheetarchive.com/?q=tc9800
- BPM programmer device database, TC9800P DIP20: https://device-search.up.railway.app/ds?device=Toshiba+TC9800P+DIP%2820%29

## Száztizenharmadik keresési kör – g16z8 és g20ra10 gyártói eszközök

**g16z8 (24 pin)** – az SGS-Thomson 1988 GAL kézikönyv a GAL16Z8-at 24-pin 300-mil DIP, in-system re-programmable GAL-ként dokumentálja, nyolc output logic macrocellel és 20-pin PAL eszközök teljes function/fuse-map/parametric emulációs kompatibilitásával; a datasheet PRODUCT PREVIEW státuszú. A Lattice 1991 adatkönyv a fizikai `ispGAL16Z8` alakot dokumentálja 24 lábbal. A CUPL4 Guide Lattice jelölése `GAL16Z8`, a prefixet nem törlöm automatikusan.

**g20ra10 (24 pin)** – a National 1993 gyártói adatkönyv a GAL20RA10-et 24-pin E2CMOS aszinkron PLD-ként dokumentálja, 10 dedikált bemenettel, 10 programozható I/O makrocellával és aszinkron reset/preset funkcióval. Csomagjai 24-pin DIP és 28-lead PLCC.

A két cél fizikai gyártói nevei és package-családjai igazoltak; a g16z8 SGS adatlap PRODUCT PREVIEW státuszát külön megtartottam. Közvetlen CUPL4 4.0a JED-kimeneti próba nincs dokumentálva.

Források:
- SGS-Thomson 1988 GAL Product Manual, GAL16Z8: https://bitsavers.trailing-edge.com/components/sgs/_dataBooks/1988_SGS-THOMSON_Programmable_Logic_Manual_GAL_Products_1st_Ed.pdf#page=56
- Lattice 1991 GAL Data Book, ispGAL16Z8: https://bitsavers.trailing-edge.com/components/latticeSemiconductor/_dataBooks/1991_Lattice_GAL_Data_Book.pdf#page=121
- National 1993 PLD Data Book, GAL20RA10: https://bitsavers.org/components/national/_dataBooks/1993_National_Programmable_Logic_Devices_Databook_and_Design_Guide.pdf#page=127

## Száztizennegyedik keresési kör – p10h8/p10l8 PAL és RAL szétválasztás

**p10h8 (20 pin)** – az AMD 1988 PAL Device Data Book a PAL10H8/-2 típust fizikai, 20-pin kombinációs PAL-ként dokumentálja. A National 1985 Programmable Logic Design Guide szintén dokumentálja a 20-pin PAL10H8-at; a National DMPAL10H8/A/A2 order-name alakot a korabeli Super-EX programozói lista és disztribútori adatbázis támasztja alá.

**p10l8 (20 pin)** – az AMD 1988 adatkönyv a PAL10L8/-2 típust fizikai 20-pin kombinációs PAL-ként sorolja fel. A National 1985 útmutató dokumentálja a PAL10L8-at; a DMPAL10L8/A/A2 alakot a korabeli programozói lista és disztribútori adatbázis támasztja alá.

A Lattice és SGS **RAL10H8/RAL10L8** jelöléseket elvetettem fizikai alkatrészként: a Lattice 2002-es alkalmazási jegyzete szerint a RAL jelölések mítikus PAL-emulációs eszközök, amelyeket GAL16V8 konfigurációval valósítanak meg. Ezeket csak történeti compiler/emulációs jelölésként őrzöm meg, nem fizikai alias-ként.

Források:
- AMD 1988 PAL Device Data Book: https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf#page=114
- National 1985 Programmable Logic Design Guide: https://archive.decromancer.ca/bitsavers.org/components/national/_dataBooks/1985_National_Programmable_Logic_Design_Guide.pdf#page=68
- Super-EX 1990 programmer device list, National DMPAL10H8/L8: https://www.oldcomputers.es/wp-content/uploads/Super-EX-Programmer-Programming-device-list-0ct-15-1990p.pdf#page=34
- Lattice 2002 RAL mythical-device application note: https://www.latticesemi.com/-/media/LatticeSemi/Documents/ApplicationNotes/AD/CopyingPALEPLDandPEELPatternsintoGALDevices.ashx?la=ja-JP

## Száztizenötödik keresési kör – p12/p14/p16 Small PAL és RAL emulációk

A következő hét belső cél mind 20-pin Small PAL architektúra:
- **p12h6 / p12l6** – AMD PAL12H6/PAL12L6 és National DMPAL12H6/DMPAL12L6. A National 1990 adatkönyv a PAL12H6/L6 fizikai eszközöket dokumentálja; a DMPAL12H6/A/A2 és DMPAL12L6/A/A2 pontos névcsaládot a korabeli Super-EX programozói lista is felsorolja.
- **p14h4 / p14l4** – AMD PAL14H4/PAL14L4 és National PAL14H4/PAL14L4 fizikai eszközök. A CUPL4 Guide DMPAL14H4/DMPAL14L4 alakját nem igazolja külön National gyártói forrás; a DMPAL prefix nyitott marad, nem normalizáltam PAL-ra.
- **p16h2 / p16l2 / p16c1** – AMD és National PAL16H2/PAL16L2/PAL16C1 fizikai, 20-pin Small PAL eszközök.

A Lattice/SGS RAL12H6/L6, RAL14H4/L4 és RAL16H2/L2/C1 alakok nem fizikai alkatrészek: a Lattice 2002-es alkalmazási jegyzete szerint a RAL jelölések mítikus PAL-emulációs konfigurációk, amelyeket GAL16V8-on valósítanak meg. Ezeket a fizikai alias-listából kivettem, de az auditnyom megmarad.

A hét belső cél fizikai PAL-alias mezője frissült; a DMPAL14H4/L4 prefix továbbra is nyitott névvariáns, nem igazolt pontos gyártói alak. Közvetlen CUPL4 4.0a JED-próba nincs dokumentálva.

Források:
- AMD 1988 PAL Device Data Book: https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf#page=114
- National 1990 Programmable Logic Devices Data Book, product selection guide: https://bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=19
- National 1990 Small PAL family pin diagrams: https://bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf#page=44
- Super-EX 1990 programmer list, DMPAL12H6/L6: https://www.oldcomputers.es/wp-content/uploads/Super-EX-Programmer-Programming-device-list-0ct-15-1990p.pdf#page=34
- Lattice 2002 RAL emulation application note: https://www.latticesemi.com/-/media/LatticeSemi/Documents/ApplicationNotes/AD/CopyingPALEPLDandPEELPatternsintoGALDevices.ashx?la=ja-JP

## Száztizenhatodik keresési kör – p12l10/p14l8 PAL és Cypress-jelöltek

**p12l10 (24 pin)** – az AMD 1988 és National 1990 gyártói adatkönyvek fizikai PAL12L10 eszközöket dokumentálnak. A CUPL4 Guide National DMPAL12L10 alakját használja, de a DMPAL prefix nem került elő National gyártói terméktáblában vagy korabeli programozói listában; külön, nem igazolt jelölt marad. A Protel 98 harmadik féltől származó PLD-katalógus Cypress PALC12L10 típust is felsorol, de Cypress elsődleges adatlapot nem találtam.

**p14l8 (24 pin)** – az AMD 1988 és National 1990 adatkönyvek fizikai PAL14L8 eszközöket dokumentálnak. A CUPL4 Guide National DMPAL14L8 alakját használja, de a DMPAL prefix gyártói megerősítése hiányzik. A Protel 98 katalógus Cypress PALC14L8 típust is felsorol; elsődleges Cypress adatlap nélkül ez csak másodlagos jelölt. A RAL14L8 továbbra is PAL-emulációs jelölés, nem fizikai alkatrész.

A két belső cél fizikai AMD/National PAL-alias mezője frissült; a Cypress típusok és a National DMPAL prefixek külön bizonytalansági megjegyzéssel maradnak.

Források:
- AMD 1988 PAL Device Data Book: https://ftpmirror.your.org/pub/misc/bitsavers/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf
- National 1990 Programmable Logic Devices Data Book: https://bitsavers.org/components/national/_dataBooks/1990_National_Programmable_Logic_Devices_Data_Book_and_Design_Guide.pdf
- Protel 98 third-party device catalogue, Cypress PALC12L10/PALC14L8: https://www.paperzz.com/doc/5629484/protel-98-%E5%BD%93%E6%99%82%E3%81%AE%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0
