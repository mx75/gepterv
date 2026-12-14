# CUPL 3.2 kutatási napló és nyomkövetés

Utolsó összesítés: 2026-12-14  
Repo: `mx75/gepterv`, ág: `main`  
Hatókör: kizárólag az `apps/CUPL.zip` állományból származó Logical Devices CUPL 3.2 DOS fejlesztőkörnyezet. Ez a napló a kutatási előzményeket és a már elvégzett ellenőrzéseket rögzíti, hogy a következő munkamenetek ne ismételjék meg ugyanazokat a köröket.

## 1. Rögzített szabályok

- Nem keverhető ide CUPL4, ABEL/ABEL-PLD, PALASM, WinCUPL vagy más fejlesztőkörnyezet.
- Csak olyan fizikai PLD/CPLD/programmable-logic eszköz vehető fel, amelyhez a vizsgált CUPL 3.2 ténylegesen képes JEDEC/JED kimenetet készíteni.
- A belső CUPL-azonosító és a fizikai/gyártói típusnév közötti kapcsolatot bizonyítani kell. A névhasonlóság, azonos architektúra, programozói támogatás vagy más fordító támogatási listája önmagában nem elegendő.
- A jelenlegi fázisban nem kutatunk pterm/fuse/fusemap/OLMC részleteket és rendelési kódokat.
- A PROM/EPROM/memória és TTL célok nem részei a PLD-listának.
- A már lezárt bináris- és archívumauditokat nem kell újra lefuttatni, kivéve, ha új ellentmondás merül fel.

## 2. A helyi CUPL 3.2 forrásanyag feldolgozása – LEZÁRVA

Forrás: `apps/CUPL.zip`, kibontott tartalom: `apps_extracted/CUPL/`. Az `apps/README.txt` a CUPL.zip-et CUPL 3.2-ként azonosítja.

### 2.1 Fő eszközlista

- A `0.LST` 326 sora 325 különböző belső azonosítót tartalmaz.
- A `p1016et6` ismétlődése azonos adatú duplikátum.
- A `virtual` nem fizikai cél.
- 14 `ra...` azonosító PROM-csoport; ezek kizárva.
- A fő fizikai PLD-lista így 310 egyedi belső azonosítót tartalmaz.
- A GitHubon lévő `catalogs/cupl32/tamogatott_eszközök.tsv` 311 sort tartalmaz fejlécestül, azaz 310 adatsort. A korábbi ellenőrzés szerint a 0.LST fizikai PLD-azonosítóit hiány és többlet nélkül fedi le.

### 2.2 ARC archívumok – teljesen kibontva és ellenőrizve

Mind a hét archívum kibontása saját LZW+RLE dekóderrel megtörtént; a kibontott méret és CRC16 egyezett az archívum fejlécével.

| Archívum | Módszer | Kibontott méret | CRC16 |
|---|---:|---:|---:|
| PLD20.ARC | 9 | 214161 | 3DAC |
| PLD24.ARC | 9 | 527607 | 41F1 |
| PLD28.ARC | 8 | 200447 | 48DF |
| PLD28SMT.ARC | 8 | 440448 | DC53 |
| PLD40.ARC | 8 | 215305 | 9A41 |
| PLD44SMT.ARC | 8 | 112601 | 7952 |
| PROMS.ARC | 8 | 27259 | E051 |

Az archívumokban 326 tokenelőfordulás, 325 különböző azonosító található; ez egyezik a 0.LST adataival. PROM és virtual kizárásával 310 fizikai PLD-cél marad. Ezt az auditot ne ismételjük meg.

### 2.3 JEDEC-kimenet

A `CQRG.DOC` (CUPL Quick Reference Guide) igazolja, hogy a `.JED` JEDEC download file, fuse-adatokkal és opcionális tesztvektorokkal. A CUPL 3.2 JED-kimeneti képessége igazolt.

### 2.4 CUPLC.EXE belső kereszttábla

- A `CUPLC.EXE` állományban 46 belső ID → kanonikus típusnév pár található, 45 különböző ID-vel; a `p32vx10` duplikált.
- Mind a 45 ID szerepel a 0.LST-ben és a fő TSV-ben.
- Ez közvetlen CUPL32-belső bizonyíték.
- Korábban javított fő TSV-nevek:
  - `p1020p8` → `PAL10H20P8`
  - `p1020g8` → `PAL10H20G8`
  - `p14r21` → `PMS14R21`
  - LCC-változataik ugyanígy javítva.
- A `p20s10` CUPLC alakja `PAL20s10`; a TSV-ben a nagybetűs `PAL20S10` csak írásmód-eltérés.
- `p1020eg8` és `p1020ev8` továbbra is nyitott névalak-kérdés; ne javítsuk bizonyíték nélkül.
- A többi CUPL futtathatóban nem találtunk hasonló szomszédos ID–név táblát. A CUPL.DL és CUPL.EXE nem szolgáltatott további nyomtatható gyártói alias-crosswalkot.

### 2.5 MCUPL.EXE gyártói/típus karakterláncai

- 375 gyártó/típus rekord, 327 különböző modellkarakterlánc található benne; a készlet PROM/EPROM/memória és nem-PLD sorokat is tartalmaz, ezért nem tekinthető 375 PLD-aliasnak.
- A struktúra gyártónév-mezőt és NUL-lal lezárt gyártói típusszöveget tartalmaz.
- A MCUPL tábla önmagában nem tartalmaz CUPL belső ID-t. A CUPLC 45 ID-s kereszttáblája horgonyként használható, de csak egyértelmű név/család egyezésnél.
- A 46 korábban nyitott ID célzott MCUPL-auditja lezárult; nem adott további egyértelmű kapcsolatot. A teljes MCUPL-auditot ne ismételjük meg.

## 3. GitHub-nyilvántartások

A következő fájlok a `catalogs/cupl32/` alatt tartalmazzák az eredményeket:

- `tamogatott_eszközök.tsv`: 310 fizikai PLD belső azonosító és minimális típus-/tokinformáció.
- `gyartoi_tipusnevek.tsv`: megerősített, CUPLC-belső crosswalkhoz kötött gyártói típusnevek.
- `gyartoi_tipusnevek_jeloltek.tsv`: MCUPL-alapú, még nem bizonyított jelöltek.
- `gyartoi_tipusnevek_kulso_bizonyitek.tsv`: külső dokumentumokkal megerősített kapcsolatok.
- `gyartoi_tipusnevek_kulso_jeloltek.tsv`: külső forrásokkal alátámasztott, de nem bizonyított jelöltek.
- `README.md`: módszertan, források, bizonyítási korlátok és állapot.

A legutóbbi összesített ellenőrzéskor:
- külső bizonyíték TSV: 42 adatsor / 29 különböző belső ID;
- külső jelölt TSV: 33 adatsor / 29 különböző belső ID;
- a bizonyított és jelölt fájl ID-halmazai átfedhetnek, mert egy belső ID több gyártói típussal/alternatívával is összefügghet;
- a README szerinti kezdeti 46-os nyitott csoportból 25 feloldott, 21 nyitott.

## 4. Külső kutatás – már ellenőrzött témák és lezárt következtetések

Az alábbiakban az eddig átnézett forráscsoportokat és a levont következtetéseket rögzítjük. A felsorolt források újrakeresése csak új, konkrét kérdés vagy ellentmondás esetén indokolt.

### 4.1 Signetics/Philips F-család: PLC16V8, PLC20V8, PLC22V8Z

- A Signetics 1989 PLD Data Manual a PLC16V8/PLC20V8 eszközöket és architektúrájukat dokumentálja, de a releváns részek AMAZE/SimPal fejlesztőeszközöket említenek, nem CUPL32-t.
- A Signetics AMAZE 1.7 DOS kézikönyve PAL-architektúrákat sorol fel, de nem CUPL.
- A Signetics 1990 PLD Data Handbook CUPL 1.01+ támogatást jelez bizonyos PLUS16XX/PLUS20XX családokhoz; ez nem azonos a külön PLC16V8/PLC20V8 családdal.
- A Philips PLUS16XX adatlap CUPL-támogatása szintén más termékcsaládra vonatkozik.
- A PLC22V8Z programozói listákban előfordulása nem compiler-támogatási bizonyíték.
- Következtetés: a `f16v8*`, `f20v8*`, `f22v8z*` belső ID-k és a PLC-családok kapcsolata nem bizonyított CUPL 3.2-re.

### 4.2 F405 / PLUS405

- A Philips PLUS405-55 és PLUS405-37/-45 adatlapok igazolják a fizikai termékeket, a 16×64×8 architektúrát és a CUPL-támogatást.
- A CUPL 3.2 `f405` belső azonosító és a PLUS405/PLS405 termék közötti közvetlen crosswalk azonban nem került elő.
- A CUPL 3.2-es `f405` sor architektúra-/lábszámadatai illeszkednek, de ez önmagában nem elég.
- Következtetés: `f405` erős jelölt marad, nem bizonyított.

### 4.3 GAL20V8 és `g20v8s`

- A Lattice GAL Data Book 1991 fejlesztőeszköz-táblázata már korábban ellenőrzésre került. A Logical Devices CUPL-t a GAL-eszközcsalád támogatói között sorolja fel. Ez a forrás már ismert; ne mutassuk be új felfedezésként.
- A gyártó dokumentált CUPL-módnevei: `G20V8MS` (registered), `G20V8MA` (complex), `G20V8AS` (simple), `G20V8` (auto). A `G20V8S` nem szerepel a felsorolásban.
- Egy 1999-es GAL20V8 projekt CUPL-forrásában szerepel `Device g20v8s`, de a fordítóverzió nem CUPL 3.2-ként azonosított.
- Az Atmel WinCUPL 5.0 kézikönyv ATF20V8B-hez kapcsolódó mnemonicokat mutat; ez másik fordítóverzió.
- Következtetés: `g20v8s` továbbra is nyitott/jelölt. A Lattice 1991-es táblázatát és a 1999-es példát ne keressük újra változatlan kérdéssel.

### 4.4 GAL16Z8

- SGS-Thomson 1988 GAL Programmable Logic Manual: GAL16Z8, 24 láb, CUPL V2.15 fejlesztőeszköz-támogatás.
- A CUPL32 0.LST három 24 lábú módazonosítót tartalmaz: `g16z8ma`, `g16z8ms`, `g16z8s`.
- A SGS gyártói dokumentum alapján a GAL16Z8 fizikai eszközcsalád megfeleltetése bizonyított.
- Lattice `ispGAL16Z8` alternatíva nem bizonyított, mert a Lattice dokumentált CUPL-mnemonicjai G16V8... alakúak, nem G16Z8...
- Következtetés: az SGS GAL16Z8 kapcsolat bizonyított; az ispGAL alternatíva csak jelölt.

### 4.5 VLSI P-család és Harris azonos device-file kódok

- A Data I/O 1991 Wall Chart oszlopai: ABEL-FPGA, ABEL, ABEL-PLD, PLDlink, PLDtest Plus. CUPL oszlop nincs; a `3.2` adat az ABEL-PLD-hez tartozik.
- A táblázat ugyanazokat a generikus device-file kódokat rendeli VLSI P-eszközökhöz és Harris 16LC8L/16RC8L/16RC4L/16RC6L/16RC8 eszközökhöz.
- Ez nem CUPL-bizonyíték és nem egyértelmű fizikai crosswalk.
- Egy 1987-es Dataquest táblázat VLSI Technology-hez nem CUPL-t, hanem más fejlesztőeszközöket sorol fel; ez korabeli negatív támpont, de nem bizonyítja a későbbi CUPL 3.2 hiányát.
- Következtetés: a VLSI P-család ID-k továbbra is nyitottak. Ne használjunk ABEL vagy programozói device-file listát CUPL32 crosswalkként.

### 4.6 PA7024 / ICT PEEL

- Az ICT PEEL dokumentáció a PA7024-höz külön CUPL-to-PEEL Advanced Fittert ír le, amely CUPL 4.4 vagy újabb verziót követel.
- A fitter a CUPL által előállított PLA-fájlból készít JEDEC-et; ez nem bizonyítja, hogy a CUPL 3.2 közvetlenül JED-et tudna készíteni a PA7024-hez.
- A PA7024 string-egyezés a CUPL belső `pa7024` tokennel önmagában elégtelen.
- Következtetés: `pa7024` nyitott marad; ICT/Gould AMI PA7024 nevek csak jelöltek.

### 4.7 EP312 / EP324

- Altera gyártói dokumentáció alapján korábban feloldott tételek. Ne nyissuk újra új bizonyíték nélkül.

### 4.8 F155 – újra ne kutassuk

- Lesley Bissland 1996-os Glasgow-i doktori értekezésének példája CUPL 3.2b JEDEC-fejlécet tartalmaz `Device f155` bejegyzéssel.
- A forrás megjegyzése: allowable target device types `PAL16R4, 82S155`.
- A Signetics 1981 Integrated Fuse Logic kézikönyve dokumentálja a 82S154–159 FPLS családot.
- Következtetés: `f155` → Signetics `82S155` bizonyított. A külső bizonyíték TSV-ben két gyártói típus sora maradt (PLS155 és 82S155).
- Ez lezárt tétel; ne ismételjük meg.

### 4.9 PAL22V10 – újra ne kutassuk

- 1994-es US5530483A szabadalmi példa CUPL 3.2a JEDEC-fejlécet tartalmaz `Device p22v10` bejegyzéssel.
- Ez a már ismert PAL22V10 kapcsolatot erősíti, nem új nyitott tételt old fel.

### 4.10 Egyéb kizárt vagy nem használható források

- CUPL Reference Guide Rev 10/23/12, WinCUPL 5.0/4.8a dokumentumok és példák: nem CUPL 3.2.
- 1994-es CUPL 4.2 Starter Kit és 1994-es CUPL 4.0 források: nem CUPL 3.2.
- PALexpert, PLDmaster és más különálló termékcsomagok általános támogatási listái: nem helyettesítik a vizsgált `apps/CUPL.zip` tényleges adatbázisát. A PALexpert-vonalat ne nyissuk meg újra, hacsak nincs konkrét, CUPL 3.2-re vonatkozó forrás.
- HILO/Xeltek és egyéb programozói listák: programozói támogatás, nem compiler/JED-támogatás.
- Xilinx ABEL Guide, ABEL-PLD, WinPLACE: scope-on kívüli.
- A 1993/11 Elektronika Praktyczna és 1996 Jameco termékcsomag-összehasonlításai a Starter Kit/PALexpert különbségét mutatják, nem oldanak fel CUPL 3.2 belső ID-t. Ne kezeljük őket a következő kutatási irányként.

## 5. A korábbi 46-os nyitott csoport állapota

Kezdeti 46 azonosító; a jelenlegi 21 nyitott tétel a következő:

```text
f16v8
f16v8d
f16v8s
f20v8
f20v8d
f20v8s
f22v8z
f22v8zd
f22v8zs
f405
g20v8s
p10p8v
p12p6v
p14p4v
p16p2v
p16p8h
p16p8v
p16rp4v
p16rp6v
p16rp8v
pa7024
```

A korábbi 46-os listából már bizonyítottan feloldott 25 ID-t a README és a külső bizonyíték TSV tartalmazza. A 21-es nyitott halmazt nem szabad önkényesen csökkenteni.

## 6. Legutóbbi ellenőrzési állapot

Dátum: 2026-12-14.

- Új keresési körök ellenőrizték a Lattice GAL20V8 módneveket, a Signetics/Philips F-család CUPL-támogatási állításait, a PLUS405 adatlapokat, a VLSI P-családhoz idézett Data I/O táblázatot, az ICT PA7024 fitter-verziókövetelményét és a korabeli JEDEC-példákat.
- Ezek közül több korábban már ismert forrás ismét előkerült; ismételt találat nem új bizonyíték.
- Új, közvetlen CUPL 3.2 belsőazonosító-megfeleltetés nem született.
- A legutóbbi állapot 25 feloldott / 21 nyitott.
- E napló létrehozása előtt az utolsó kutatási körök nem módosították a katalógus TSV-ket.

## 7. Kötelező munkamenet a folytatáshoz

1. Minden új keresés előtt ellenőrizd ezt a naplót és a `README.md` megfelelő szakaszát.
2. A már felsorolt forrásokat és negatív eredményeket ne keresd újra változatlan kérdéssel.
3. Csak konkrétan új forrást, új adatot vagy új közvetlen crosswalkot tekints előrelépésnek.
4. Minden jelöltnél külön rögzítsd: a forrás mely CUPL-verziót nevezi meg, szerepel-e a belső Device token, és igazolja-e a JED-kimeneti útvonalat.
5. Ha csak a fizikai eszköz létezése vagy más fejlesztőeszköz támogatása igazolt, a CUPL32-megfeleltetés maradjon nyitott.
6. Ha új bizonyíték születik, frissítsd a megfelelő TSV-t és a README-t, majd ellenőrizd a sorszámokat/egyedi ID-ket és a nyitott listát.
7. Ha nincs új bizonyíték, ne készíts üres tartalmi commitot. A naplóban csak akkor legyen új bejegyzés, ha ténylegesen új kutatási művelet vagy eredmény történt.
8. A következő kutatás kizárólag a 21 nyitott CUPL 3.2 ID-re irányuljon. Ne válts PALexpertre, CUPL4-re, ABEL-re vagy más termékre.

## 8. Megjegyzés a bizonyosságról

A napló az eddigi munkamenetekben rögzített eredményeket összesíti. A korábbi webes keresések teljes lekérdezéslistája és minden elutasított találat nem áll rendelkezésre teljes, géppel visszajátszható formában; ezért ez nem állítja, hogy minden egyes keresőkifejezés szó szerint archiválva van. A forráscsoportok, vizsgálati eredmények, kizárási okok és a jelenlegi nyitott halmaz viszont rögzítve vannak.


## 9. Kiegészítő keresési kör – 2026-12-14 (a napló létrehozása után)

### Keresések
Célzott webes keresések történtek a nyitott F- és VLSI-azonosítókra:
- `"CUPL 3.2" "f16v8" OR "f20v8" OR "f22v8z"`
- `"Device p10p8v" OR "Device p12p6v" OR "Device p14p4v" CUPL`
- `"Device p16p2v" OR "Device p16p8v" OR "Device p16rp4v" CUPL`
- `"Device f405" CUPL OR "Device g20v8s" CUPL`
- `"CUPL 3.2" VLSI PAL device JEDEC`
- Külön exact-token keresések: `f16v8d`, `f22v8zd`, `p16rp8v`, `p10p8v`, `p16p8h` CUPL-környezetben.

### Találatok és értékelés
- A célzott exact-token keresések nem adtak használható új találatot a fenti nyitott azonosítókhoz.
- Előkerült a CUPL Programmer's Reference Guide Rev. 10/23/12 „Sample PLD Files” része. Ez WinCUPL 5.0/2012-es referenciaanyag, ezért nem bizonyíték a DOS-os CUPL 3.2-re; a benne felsorolt PAL16RP4/GAL16V8 és más minták nem használhatók régi belső ID-k feloldására.
- Előkerült a Microchip/Atmel WinCUPL User's Manual, amely külön megnevezi a JED, ABS, LST, DOC és PLA kimeneteket. Ez Windows/WinCUPL dokumentáció, nem új CUPL 3.2-es bizonyíték; a JED-kimeneti képességet már a helyi CUPL32 CQRG.DOC igazolja, ezért nem ad új eredményt.
- Az 1990-es Xilinx Xcell Journal egyik cikke azt írja, hogy CUPL 3.2 vagy újabb PALASM2-formátumú fájlt tud előállítani Xilinx PDS2XNF bemenetként. Ez verzióhoz kötött CUPL 3.2 említés, de nem nevez meg egyetlen nyitott Device tokent vagy a hozzá tartozó fizikai eszközt; ezért nem old fel nyitott tételt.
- A PLUS16R8 Philips adatlap CUPL-támogatása ismét másik PLUS16XX termékcsaládra vonatkozik; már ismert korlátozás, új belső crosswalk nincs.

### Állapot
- Új bizonyított belső ID-megfeleltetés: nincs.
- Nyitott tételek: változatlanul 21.
- Katalógus TSV-k: nem módosultak.
- Ez a kiegészítés kizárólag a keresési nyomvonalat rögzíti; nem változtatja meg a bizonyítottsági állapotot.


## 10. Kiegészítő keresési kör – 2026-12-14 (második naplózott kör)

### Célzott keresések
- `"CUPL 3.2" "p16rp4v" OR "p16rp6v" OR "p16rp8v"`
- `"CUPL 3.2" "p10p8v" OR "p12p6v" OR "p14p4v" OR "p16p2v"`
- `"CUPL 3.2" "f16v8" OR "f20v8" OR "f22v8z" OR "f405"`
- `"Device p16rp4v" OR "Device p16rp6v" OR "Device p16rp8v"`
- `"Device f16v8" OR "Device f20v8" OR "Device f22v8z" OR "Device f405"`
- Kiegészítő lassú keresések: exact P-család tokenek + CUPL; exact F-család tokenek + CUPL; VLSI + CUPL 3.2 + PAL/JEDEC.

### Újra előkerült, de nem új megfeleltetés
A Computer History Museum Dataquest SUIS 1987. áprilisi, „CMOS Programmable Logic Devices: The Watchword is Alternatives” jelentésének 5–7. oldali Table 4 táblázata közvetlenül sorolja a korabeli eszközfejlesztői beszállítókat:
- Lattice Semiconductor — CUPL — PCAD Systems;
- Monolithic Memories — CUPL — PCAD Systems;
- Signetics — CUPL — PCAD Systems;
- Texas Instruments — CUPL — PCAD Systems;
- VLSI Technology sorában nincs CUPL; más eszközszállítók szerepelnek.
Forrás: Computer History Museum, Dataquest SUIS, 1987 április, PDF-ben a jelentés 5–7. oldala; stabil URL: `https://archive.computerhistory.org/resources/access/text/2013/04/102723435-05-01-acc.pdf#page=198`.
Ez gyártó–CAD eszköz beszállítói szintű iparági áttekintés, nem belső CUPL Device-token lista és nem a konkrét CUPL 3.2 telepítés verzióspecifikus támogatási táblázata. A VLSI-re vonatkozó negatív támpont már korábban ismert volt; a mostani megnyitás pontosította a jelentés táblázatsorait, de nem új feloldás.

### Kizárt találatok
- USC CUPL Programmer's Reference Guide: a talált JEDEC-példa fejlécében `CUPL 4.XX` szerepel, ezért nem használható CUPL 3.2-es bizonyítékként.
- Advanced PLD3 dokumentáció: a megjelenített példa ugyanazt a CUPL 4.XX-es fejlécet tartalmazza; kizárva.
- WinCUPL/modern CUPL útmutatók és modern implementációk (például GitHub-os CUPL compiler, webes PLD labor) a jelenlegi vagy későbbi mnemonic-szabályokat mutatják, nem a DOS-os CUPL 3.2 belső céladatbázisát.
- A találatokban előforduló „F405” drónvezérlő/STM32F405 megnevezések nem kapcsolódnak a CUPL `f405` belső azonosítóhoz; zajtalálatokként kizárva.

### Eredmény
- Új, közvetlen CUPL 3.2 `Device` token + fizikai típus crosswalk: nincs.
- A 21 nyitott azonosító változatlan.
- A katalógus TSV-k változatlanok; csak ez a kutatási napló kapott új keresési bejegyzést.



## 11. Kiegészítő kutatási kör – 2026-12-14 (korabeli kézikönyv- és szaklaparchívumok)

### Új keresési irány
A korábban használt exact-token lekérdezések változatlan ismétlése helyett korabeli forrásarchívumokban és gyártói kézikönyvekben kerestem:
- Logical Devices CUPL 3.2 DOS kézikönyvek és céladatbázisok;
- CUPL + VLSI/FPLS/PAL eszközök 1980-as/1990-es évekbeli szakirodalmi előfordulásai;
- a nyitott F- és VLSI-azonosítók más archívumokban, régi forráskódokban és szabadalmi példákban;
- PA7024-hez CUPL 3.2-es fitter/JEDEC útvonal.

### Újonnan megnyitott források és értékelésük

1. **AMD/MMI 1988 PAL Device Data Book**, CUPL-rész, 3-44 és következő oldalak.
   - Archív másolat: `https://archive.decromancer.ca/bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf`
   - A 3-44. oldal bemutatja a CUPL logikai leírási/fordítási szemléletét.
   - A következő példa „Allowable Target Device Types” listája: PAL16L8, 82S153, EP300.
   - A forrás nem nevezi meg a CUPL compiler verzióját, nem tartalmazza a vizsgált belső ID-ket (`f16v8*`, `f20v8*`, `f22v8z*`, `f405`, `g20v8s`, VLSI P-tokenek vagy `pa7024`), és nem kapcsolja ezeket a fizikai eszközökhöz.
   - A dokumentum általános CUPL-használati háttérforrás, nem verzióspecifikus CUPL 3.2 crosswalk; a 21 nyitott tételből egyet sem old fel.

2. **Electronics, 1990. december – Logical Devices CUPL hirdetés.**
   - Archív PDF: `https://www.worldradiohistory.com/Archive-Electronics/90s/90/Electronics-1990-12.pdf#page=77`
   - A hirdetés a CUPL PLD compiler MS-DOS, Apollo, Sun VAX és UNIX platformokon való elérhetőségét állítja.
   - Nem ad compiler-verziót, belső Device tokent, gyártói eszközlistát vagy konkrét JEDEC-mintát; ezért nem használható nyitott ID feloldására.

3. **Electronics, 1990. június és 1991. augusztus – korabeli CUPL hirdetések.**
   - A keresési találatok hasonló Logical Devices hirdetéseket mutattak.
   - Ezek általános termék-/platformhirdetések, nem verzióspecifikus eszközadatbázisok; a fenti 1990. decemberi példán túl nem adtak új bizonyítékot.

### Kizárt / nem releváns találatok
- A CUPL Programmer's Reference Guide Rev. 10/23/12, valamint az Advanced PLD3 változata CUPL 4.XX mintát tartalmaz; nem használható a DOS-os CUPL 3.2 ID-k feloldására.
- A WinCUPL kézikönyvek 1996-os/Windows-kori mintái nem bizonyítják a CUPL 3.2-es támogatást.
- Az AMD FusionPLD katalógus „well over 2,000 devices” állítása későbbi/általános CUPL-adatbázisra vonatkozik; nem közöl CUPL 3.2 belső Device-token crosswalkot.
- A PA7024-hez előkerült CUPL-to-PEEL anyag továbbra is 4.5 vagy újabb CUPL-t követel; nem változtat a korábban dokumentált kizáráson.

### Eredmény
- Új, közvetlen CUPL 3.2 Device-token + fizikai típus crosswalk: nincs.
- Új, JED/JEDEC kimenetet és valamelyik 21 nyitott azonosítót együtt igazoló forrás: nincs.
- A 21 nyitott azonosító változatlan.
- A katalógus TSV-k és a README nem változtak; ez a kör csak a kutatási naplót egészíti ki.



## 12. Kiegészítő keresési kör – 2026-12-14 (pontos tokenek, szabadalmi és adatlaparchívumok)

### Új keresési műveletek
A 21 nyitott ID közül a közvetlenül kereshető csoportokra új, eltérő forrásirányú keresések történtek:
- `"Device f16v8"`, `"Device f20v8"`, `"Device f22v8z"`, `"Device f405"` kifejezések régi PLD/CUPL forráskód- és dokumentumkörnyezetben;
- `"Device p16p8v"`, `"Device p16rp6v"` és más VLSI P-tokenek CUPL-környezetben;
- Google Patents célzott lekérdezések a `f16v8`, `f20v8`, `f22v8z`, `p16rp6v`, `p16p8v`, `g20v8s` belső tokenekre és CUPL-re;
- Datasheet Archive alternatív indexében F16V8/F20V8/F22V8Z családnevek, CUPL és eszköztámogatási kifejezések.

### Találatok értékelése
- A pontos `Device f16v8/f20v8/f22v8z/f405` és VLSI P-token keresések nem adtak olyan régi forráskódot vagy kézikönyvet, amely a CUPL 3.2 verziót, a belső tokent és a fizikai típust együtt igazolná.
- A célzott Google Patents keresések nem adtak találatot a megadott nyitott tokenekre CUPL-környezetben.
- A Datasheet Archive F16V8 keresési eredményei főként későbbi Atmel WinCUPL dokumentációt, 1999/2000-es programozói támogatási listákat és modern ATF16V8/ATF20V8 eszközöket hoztak. Ezek programozói támogatási vagy WinCUPL-adatok, nem DOS CUPL 3.2 compiler-adatbázisok.
- Az adatbázisban megjelenő F16V8B/F16V8C szövegek egyes Atmel programozói listákban a programozható eszközök/programozó családnevek környezetében szerepelnek; nem igazolják a régi CUPL belső `f16v8` azonosítót.
- A keresési találatokban szereplő későbbi WinCUPL eszközök és programozói listák ezért kizárva; a korábbi jelöltek státusza nem változik.

### Eredmény
- Új közvetlen CUPL 3.2 crosswalk: nincs.
- Új, CUPL 3.2-höz kötött JED/JEDEC-bizonyíték valamelyik nyitott ID-hez: nincs.
- A nyitott halmaz továbbra is 21 ID.
- A katalógus TSV-k és README nem módosultak; ez a kör csak a keresési naplóba került.



## 13. Kiegészítő kutatási kör – 2026-12-14 (AMD FusionPLD-katalógus és régi PAL-kézikönyv)

### Új források

1. **AMD FusionPLD Catalog, Spring 1991**, CUPL-fejezet, 12. oldal.
   - Stabil archív URL: `https://bitsavers.org/components/amd/programmable_logic/1991_AMD_FusionPLD_Catalog.pdf#page=20`
   - A katalógus a Logical Devices CUPL aktuális verzióját kifejezetten **4.0**-ként adja meg.
   - A CUPL-rész JEDEC és több más kimeneti formátumot sorol fel, és „well over 2,000 devices” adatbázist említ.
   - Ez nem a jelenlegi DOS CUPL 3.2 környezet eszközlistája. A 2000+ eszközszámot nem szabad a CUPL 3.2-re visszavetíteni, és a katalógus nem közöl belső Device-token crosswalkot.
   - Értéke: verzióhatár és kontextus. 1991 tavaszán a katalógusban bemutatott CUPL már 4.0; a nagy, bővített eszközadatbázis állítása ezért nem használható a 3.2-es 21 nyitott ID feloldására.

2. **AMD/MMI PAL Device Data Book, 1988**, CUPL-fejezet, 3-43–3-47.
   - Stabil archív URL: `https://www.bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf#page=20`
   - A könyv a CUPL-t a Personal CAD Systems termékeként sorolja fel, és egy CUPL LDF-példában „Allowable Target Device Types: PAL16L8, 82S153, EP300” értékeket mutat.
   - A fejezet a J opciót JEDEC letölthető fájl előállításaként írja le.
   - A forrás nem adja meg a CUPL pontos verzióját, és a három bemutatott eszköz egyike sem szerepel a jelenlegi 21 nyitott azonosító között. A Device-tokenek sem a CUPL32 belső azonosítóinak alakjában szerepelnek.
   - Értéke: korabeli CUPL/JED háttér és egy régi target-példa; új CUPL 3.2 crosswalkot nem ad.

### Kiegészítő keresések és kizárások
- A Logical News hírlevélre, Logical Devices 1990–1991 támogatási közleményekre, valamint a PLC16V8/PLC20V8 CUPL-előfordulásokra irányuló új keresések nem adtak verzióspecifikus belső ID-kapcsolatot.
- A 1995-ös comp.arch.fpga bejegyzés a CUPL Professional Edition / Total Designer 4.6 verzióról szól; túl késői és más verzió, kizárva.
- Az 1991-es FusionPLD-katalógusban szereplő 4.0 verziót nem szabad összekeverni a vizsgált CUPL 3.2-vel.

### Eredmény
- Új közvetlen CUPL 3.2 belső Device-token + fizikai típus crosswalk: nincs.
- A 21 nyitott azonosító változatlan.
- A katalógus TSV-k és README nem módosultak; ez a kör kizárólag a kutatási naplót egészíti ki.



## 14. Kiegészítő keresési kör – 2026-12-14 (verzióhoz kötött minták és történeti CUPL-példák)

### Új keresések
- `"CUPL Version 3.2" PLD compiler 1990`
- `"CUPL 3.2" "device menu" PAL`
- `"CUPL 3.2" "Device" PAL22V10 1991`
- `"CUPL 3.2" "Device" GAL16V8 1991`
- `"CUPL 3.2" "Device" VLSI P16P8`
- Korabeli Logical Devices hirdetések, régi GAL/PAL fejlesztői táblázatok és a CUPL 4.XX mintapéldák dátum-/verziófejléceinek külön ellenőrzése.

### Találatok és bizonyító erő
- A 1991-es Lattice GAL adatlap másolatában újra látható a CUPL módnevek táblázata: a GAL16V8 egyszerű módjának dokumentált mnemonicja `G16V8S`, nem a GAL20V8-ra vonatkozó `g20v8s` kérdés közvetlen bizonyítéka. Ez a GAL16V8 adatlaprész már ismert családszintű információ; nem old fel új ID-t.
- A CUPL Programmer's Reference Guide mintái között talált 1991-es dátumú szimulációs kimenet fejlécében `CUPL Version 4.2a` szerepel. Ez a dokumentum nem CUPL 3.2; a mintában szereplő `g20v8a` ezért nem használható a CUPL32 `g20v8s` feloldására.
- A Logical Devices 1990/1991-es hirdetései csak általános CUPL-termék- és platformleírást adnak; belső Device-tokeneket és verziószámot nem.
- A 1991-es AMD FusionPLD-katalógusban rögzített CUPL 4.0 verzióhoz képest a fenti 4.2a mintafejléc későbbi kiadásra utal; egyik sem azonos a vizsgált CUPL 3.2-vel.
- A 1996-os WinCUPL 4.7a példák, a 2012-es Reference Guide és a modern nyílt forrású CUPL implementációk továbbra is kizártak.
- A keresések nem találtak CUPL 3.2 verziófejléccel együtt szereplő nyitott tokent a `f16v8*`, `f20v8*`, `f22v8z*`, `f405`, `g20v8s`, VLSI P-család vagy `pa7024` csoportból.

### Eredmény
- Új közvetlen CUPL 3.2 ID–fizikai típus crosswalk: nincs.
- A 21 nyitott azonosító változatlan.
- A katalógus TSV-k és README nem módosultak; ez a bejegyzés a keresési napló folytatása.



## 15. Kiegészítő keresési kör – 2026-12-14 (korabeli CUPL-oktatási anyagok és iparági áttekintés)

### Új források

1. **Digital Designing with Programmable Logic Devices**, 5. fejezet: „Programming PLD Circuits with CUPL”.
   - Elérhető szöveges másolat: `https://dokumen.pub/digital-designing-with-programmable-logic-devices-1nbsped-0133737217-9780133737219.html`
   - A fejezet CUPL-forrásmintát mutat `Device P16L8` deklarációval, és a Logical Devices CUPL adatkönyvére hivatkozik.
   - A könyvkiadásból a vizsgált CUPL DOS bináris verziója nem állapítható meg; a példa nem tartalmazza a 21 nyitott belső ID egyikét, és nem azonosítja a 0.LST tokenjeit.
   - Következtetés: általános CUPL-nyelvi/korabeli PAL-példa, nem CUPL 3.2 belső crosswalk.

2. **ITRN / IT Channel News, „Компилятор программируемой логики CUPL”**, 1996. január 30.
   - URL: `https://www.itrn.ru/review/detail.php?id=3679`
   - A cikk a CUPL DOS-változatát PC 386/486 platformra is felsorolja, és általánosan azt írja, hogy a csomagot külföldi PLD-gyártók támogatják.
   - Nem nevezi meg a compiler 3.2-es verzióját, nem sorol fel Device-tokeneket, és nem ad gyártói típus–belső azonosító megfeleltetést.
   - Következtetés: platform- és piaci háttéradat, nem használható a 21 nyitott ID feloldására.

### Ismét előkerült, de nem új bizonyíték
- A Lattice 1991 GAL Databook „Logic Compiler Support” táblázata ismét mutatja a Logical Devices CUPL támogatását a GAL-családoknál. Ez a családszintű támogatás már dokumentált a 4.3 szakaszban; a táblázat nem adja meg a CUPL belső mód-tokeneket, és nem bizonyítja külön a `g20v8s` kapcsolatot.
- A WinCUPL User's Manual 1996-os mintája `CUPL(WM) 4.7a` fejlécet tartalmaz, ezért nem használható CUPL 3.2 bizonyítékként.
- A Signetics 1989 Data I/O Device Programmer Reference Guide PLC16V8/PLC20V8 sorai programozói eszköztámogatást mutatnak, nem CUPL compiler támogatást; ezeket a korábbi kizárási szabály szerint nem tekintjük crosswalknak.

### Eredmény
- Új, közvetlen CUPL 3.2 belső Device-token + fizikai típus megfeleltetés: nincs.
- A 21 nyitott azonosító változatlan.
- A katalógus TSV-k és README nem módosultak; ez a kör csak a kutatási naplót egészíti ki.



## 16. Korabeli CUPL Starter Kit elsődleges szaklapforrásának ellenőrzése – 2026-12-14

### Elektor, 188. szám, 1994. február – CUPL 4.2 Starter Kit
- Elsődleges forrás: `https://www.ma62.fr/LIVRE_ELEKTOR/Elektor%20N%C2%B0188%20-%20F%C3%A9vrier%201994.pdf#page=45`
- A tartalomjegyzék kifejezetten „CUPL version 4.2” cikket jelez; a cikk maga is „CUPL version 4.2 — Starter Kit” címmel szerepel.
- A cikk szerint a csomag LDI diszkettát és 114 oldalas kézikönyvet tartalmaz, a PLUG.EXE pedig a JEDEC-generálás lépéseit szemlélteti.
- A Starter Kit kilenc alap PAL-típust támogat. A cikk nem sorolja fel a kilenc típust, és nem ad CUPL 3.2 Device-tokeneket.
- Következtetés: a forrás a CUPL 4.2 Starter Kit korabeli működését és JEDEC-folyamatát dokumentálja; a jelen katalógus CUPL 3.2 célazonosítóinak feloldására nem használható. A PALexpert/ST-CUPL/PLDmaster/TotalDesigner említések más termékek, nem kerülnek a CUPL32 kutatás scope-jába.

### A keresés során újra előkerült, már korábban naplózott adat
- A Praktyczny Elektronik 6/99 OSCYLO4 cikke ugyanabban a forrásban mutatja a `Device g20v8s` deklarációt és a GAL20V8 fizikai alkatrészt. Ez a korábbi jelöltadat ismételt előkerülése, nem új bizonyíték; a compiler verziója továbbra sincs megadva.
- A WinCUPL 5.0 Programmer's Reference Guide „Sample PLD Files” felsorolása 2012-es/WinCUPL 5.0 dokumentáció, nem CUPL 3.2.

### Célzott keresések eredménye
- Új keresési változatokkal ellenőrizve: `f16v8`, `f20v8`, `f22v8z` módváltozatai, `g20v8s`, `f405`, valamint a VLSI P-család (`p10p8v`, `p12p6v`, `p14p4v`, `p16p2v`, `p16p8v`, `p16rp4v`).
- A találatok között nem került elő olyan korabeli forrás, amely egyszerre megadná a CUPL 3.2 verziót, a belső Device tokent és a fizikai gyártói típust.
- Új közvetlen megfeleltetés nincs; a 21 nyitott azonosító változatlan. A katalógus TSV-k és README nem módosultak.



## 17. CBLD-eszközkönyvtár és korabeli GAL-példák – 2026-12-14

### 1987 Radio-Electronics: CBLD
- Forrás: *Radio-Electronics*, 1987. március, CUPL ismertető.
- URL: `https://electronicsandbooks.com/edt/manual/Magazine/R/Radio%20Electronics%20US/198703%20%5B124%5D.pdf#page=30`
- A cikk a DOS-os P-CAD CUPL-t ismerteti, és külön megnevezi a CBLD programot, amely a device-specification könyvtár karbantartására és felépítésére szolgál.
- Ez megerősíti, hogy a CUPL cél-eszközállománya szerkeszthető/kiterjeszthető könyvtárként létezett; a cikk viszont nem ad könyvtárfájlt, eszközlistát, belső Device-tokeneket vagy compiler-verziót.
- Következtetés: a CBLD a jövőbeni elsődleges kutatási irány egyik lehetséges kulcsa, de a 21 nyitott tétel egyikét sem oldja fel.

### 1988 SGS-Thomson GAL kézikönyv – CUPL/JEDEC példa
- Forrás: *1988 SGS-Thomson Programmable Logic Manual, GAL Products*, GAL Device Applications.
- URL: `https://bitsavers.org/components/sgs/_dataBooks/1988_SGS-THOMSON_Programmable_Logic_Manual_GAL_Products_1st_Ed.pdf#page=102`
- A kézikönyv a GAL16V8 példát CUPL-lel és ABEL-lel is lefordítja; a CUPL-rész JEDEC fájlt mutat, a bemeneti példában `Available Target Device Types: G16V8` szerepel.
- A forrás nem közöl CUPL verziót, és a G16V8 család nem új nyitott tétel. Ez független, korabeli CUPL/GAL/JEDEC kontextus, nem a CUPL32 belső ID-k új crosswalkja.

### Újra előkerült, de verzió miatt kizárt anyagok
- Az Oakland University WinCUPL-példájában a JEDEC fejléc `4.0a`, `Device g16v8s`, 1991. július 18-i létrehozással. Ez nem CUPL 3.2; a G16V8 család ráadásul már nem tartozik a 21 nyitott azonosítóhoz.
- A 1996/1997-es CUPL Users Guide és a WinCUPL 4.7a/4.8a dokumentumok CBLD-használatot írnak le, de verziójuk későbbi, ezért nem vetíthetők vissza a CUPL32 könyvtárára.
- A 1991-es Lattice GAL támogatási táblázat ismételt találata nem új bizonyíték; a korábbi naplóbejegyzésekben már szerepel.

### Eredmény és folytatási nyom
- Új, közvetlen CUPL 3.2 Device-token ↔ fizikai gyártói típus megfeleltetés: nincs.
- A nyitott azonosítók száma változatlanul 21.
- A fő katalógus és a jelölt/bizonyított TSV-k nem változtak.
- Új kutatási nyom: a CBLD program és az eredeti CUPL device-library állomány/építési folyamat megszerzése. Csak az eredeti CUPL 3.2 csomaghoz köthető fájl vagy dokumentáció lehet döntő; a későbbi 4.x/WinCUPL library nem helyettesíti.



## 18. CBLD könyvtárkezelés – 1996-os verzióhatár és régi DOS-csomag – 2026-12-14

### 1996-os CUPL ismertető – CBLD és 5000+ eszköz
- Forrás: Всеволод Разевиг, „Компилятор программируемой логики CUPL”, IT Week, 1996. január 30.
- URL: `https://www.itweek.ru/themes/detail.php?ID=80227`
- A cikk a CUPL DOS-os PC 386/486 változatát is felsorolja, és azt írja, hogy a CUPL eszközkönyvtára több mint 5000 CMOS PAL, PROM, IFL, FPGA, ERASIC, GAL, EPLD, EEPLD, PEEL, FPLA és LCA típust tartalmaz; a CBLD segédprogrammal saját könyvtárak hozhatók létre.
- A cikk szerzője kifejezetten a Logical Devices új verzióit ismerte meg, de nem adja meg a DOS compiler pontos verziószámát, és nem közli az 5000+ eszköz tételes listáját.
- Következtetés: a 5000+ eszközszámot nem szabad a helyi CUPL 3.2 telepítésre vetíteni. A forrás csak azt bizonyítja, hogy a későbbi 1996-os CUPL-csomagokban is létezett CBLD-vel bővíthető könyvtár.

### CBLD parancssori lekérdezés – verziókorlát
- A WinCUPL User's Manual későbbi dokumentációja a `CBLD -e` kapcsolót említi a device-specifikus változó-kiterjesztések listázására, és a CBLD-t nevezi meg a device-lista lekérdezésére.
- Ez a Windows/Atmel dokumentáció nem bizonyítja, hogy ugyanaz a kapcsoló vagy teljes parancssor a CUPL 3.2 DOS-os CBLD-ben is létezett; a CUPL32-re nem alkalmazzuk ellenőrzés nélkül.
- A későbbi CUPL Error Reference a könyvtár verzióazonosító és interfész-kompatibilitási hibáit részletezi. Ez alátámasztja, hogy a compiler és a device library verziópárja kötött, ezért más verziójú könyvtárból nem lehet biztonságosan visszakövetkeztetni a CUPL 3.2 eszközkészletére.

### Eredmény
- Új közvetlen CUPL 3.2 belső Device-token ↔ fizikai gyártói típus megfeleltetés: nincs.
- A nyitott azonosítók száma változatlanul 21.
- A fő katalógus és a proof/candidate TSV-k nem változtak.
- A következő elsődleges cél továbbra is az eredeti CUPL 3.2-höz tartozó CBLD és annak saját device-library állománya; a 4.x/WinCUPL library nem helyettesítő forrás.

## 19. CBLD/CUPL.DL célzott keresés – régi P-CAD és nyilvános forráskód-tárak – 2026-12-14

### Keresési irány
- A korábbi általános CBLD-keresések után külön célzott keresés történt a régi P-CAD/PC-CUPL csomagokra, a DOS-os `CBLD` programnévre, a `CUPLM.EXE` és `CUPL.DL` fájlnevekre, valamint a `DLIB-h-25` könyvtárrevízióra.
- A GitHub fájlkeresésben külön vizsgálva volt: `CBLD`, `CUPL DLIB`, `CUPL 3.2`, `Logical Devices CUPL`, `g20v8s`, `CUPLM.EXE`, `CUPL.DL`, `DLIB-h-25`, `PC-CUPL`.
- A nyilvános archívumkeresés a régi P-CAD/PC-CUPL lemezképek és a Logical Devices DOS csomagok irányára is kiterjedt.

### Találatok és kizárásuk
- A Computer History Museum Dataquest-archívumában található PC-CUPL ismertető a P-CAD korai PLD-tervező csomagját írja le: CUPL, PC-CAPS netlist interfész és PLD-szimbólumkönyvtár. A kapcsolódó PAL Starter Kit négy TI PLD-re korlátozott szoftvercsomagként szerepel. Ez történeti P-CAD-termék, de nem bizonyítja, hogy azonos a vizsgált Logical Devices CUPL 3.2 binárisával, és nem ad Device-token listát.
- Forrás: Computer History Museum, Dataquest CAD/CAM Industry Service Newsletters, 1983–1986 archívum, PC-CUPL bejegyzés.
- URL: `https://archive.computerhistory.org/resources/access/text/2013/04/102723438-05-01-acc.pdf#page=34`
- A GitHub-keresés egy nyilvános, CUPL 5.0a-hoz tartozó eszközkönyvtár-listát talált. A banner kifejezetten `CBLD(PM): CUPL Device Library Management Program, Version 5.0a`, a könyvtár pedig `CUPL.DL rev: DLIB-h`. Ez későbbi verzió, nem CUPL 3.2; a fájl tartalmát és eszközlistáját nem vetítjük vissza a jelenlegi katalógusra.
- Találat: `peterzieba/5Vpld`, `device-library/README.md`. A GitHub-találat a CBLD 5.0a fejlécét és a DLIB-h revíziót mutatta.
- A további GitHub-találatokban szintén WinCUPL 4.x/5.x `CUPL.DL` hivatkozások, illetve 5.0a JEDEC-fájlok szerepeltek; CUPL 3.2 bináris, könyvtár vagy közvetlen Device-token ↔ gyártói típus kapcsolat nem került elő.
- A `CUPLM.EXE` és a `DLIB-h-25` kifejezésekre nem került elő releváns nyilvános fájltalálat. Emiatt a helyi CUPL32 csomag `CUPLM.EXE` programját nem azonosítjuk automatikusan a korai cikkben említett `CBLD`-vel; ehhez saját bináris-/dokumentációs bizonyíték kell.

### Eredmény
- Új, közvetlen CUPL 3.2 Device-token ↔ fizikai gyártói típus megfeleltetés: nincs.
- A nyitott azonosítók száma változatlanul 21.
- A fő katalógus, a bizonyított külső megfeleltetések és a jelölt TSV-k nem változtak.
- Az eredeti CUPL 3.2 CBLD/device-library megszerzése továbbra is nyitott kutatási irány; a 5.0a DLIB-h könyvtár nem helyettesítő forrás.

## 20. Régi DOS-szoftver-archívumok és korai CUPL-változatok ellenőrzése – 2026-12-14

### Archívumok
- Külön keresés történt a WinWorld, VETUSWARE, Internet Archive, Bitsavers és régi DOS-lemezkép-gyűjtemények irányában a Logical Devices CUPL DOS-változatára, a PC-CUPL-re és a CBLD-re.
- A VETUSWARE találatai között PALASM2 2.23, National Semiconductor OPAL 1.02/OPALjr 2.01 és WinCUPL 5.30.4 szerepelt, de Logical Devices CUPL 3.2 DOS-csomag vagy CBLD-lemezkép nem került elő.
- A Bitsavers P-CAD-archívumában talált korai PC-CAD kézikönyvek és komponenskönyvtár-dokumentumok nem tartalmaztak CUPL 3.2 telepítőlemezt vagy CBLD-eszközkönyvtárat.
- A Bitsaversen megtalált 1986-os AMD Programmable Logic Handbook az AmCUPL-t Personal CAD Systems által fejlesztett, AMD-specifikus, MS-DOS-os floppycsomagként írja le; külön megemlíti, hogy a teljes CUPL-re lehetett frissíteni. Ez a korai AmCUPL/PC-CAD termékvonal, nem bizonyíték a vizsgált Logical Devices CUPL 3.2 telepítésre.
- A Bitsaversen megtalált 1986-os National Programmable Logic Design Guide a korai „CUPL by Assisted Technology” terméket ismerteti. Ez szintén korai terméktörténeti forrás, nem a helyi Logical Devices CUPL 3.2 binárisainak vagy eszközkönyvtárának közvetlen bizonyítéka.
- A VETUSWARE/WinWorld/Internet Archive keresési eredményekből nem került elő olyan lemezkép, amelynek tartalmát CUPL 3.2-ként lehetne azonosítani.

### Források
- AMD, 1986 Programmable Logic Handbook/Data Book, AmCUPL fejezet: `https://bitsavers.org/components/amd/programmable_logic/1986_AMD_Programmable_Logic_Handbook_Data_Book.pdf#page=104`
- National Semiconductor, 1986 Programmable Logic Design Guide, CUPL by Assisted Technology: `https://www.bitsavers.org/components/national/_dataBooks/1986_National_Programmable_Logic_Design_Guide.pdf#page=137`
- VETUSWARE DOS szoftverjegyzékek: PALASM2, OPAL/OPALjr és WinCUPL találatok; Logical Devices CUPL 3.2 nem került elő.

### Eredmény
- Új, közvetlen CUPL 3.2 Device-token ↔ fizikai gyártói típus megfeleltetés: nincs.
- A nyitott azonosítók száma változatlanul 21.
- A fő katalógus, a bizonyított külső megfeleltetések és a jelölt TSV-k nem változtak.
- A korai P-CAD/AmCUPL és Assisted Technology CUPL termékeket nem keverjük a jelenlegi Logical Devices CUPL 3.2 célkörnyezetével.

## 21. CUPL.DL bináris könyvtárstruktúra közvetlen dekódolása és WinCUPL 5.0a összevetés – 2026-12-14

### A helyi CUPL32 CUPL.DL közvetlen bináris ellenőrzése
- A GitHubon tárolt `apps_extracted/CUPL/CUPL.DL` bináris fájlt base64 formában lekértem, és közvetlenül dekódoltam. Nem a későbbi LinCUPL könyvtárolvasóját futtattam rá: annak 5.0a formátumparaméterei eltérnek a régi fájltól.
- A helyi fájl mérete 1 686 234 bájt.
- A fejléc:
  - magic: `0xD431`
  - access key: `0x0019`
  - könyvtárnév: `cupl`
  - revíziószöveg: `DLIB-h`
  - leírás: `Copyright (C) 1983,1989 Logical Devices, Inc.`
- A régi könyvtárban 350 darab, 24 bájtos címtárhely van; a címtár a 199 bájtos fejléc után kezdődik, az adatblokk kezdete 8599 bájt. A régi bejegyzésben a név 16 bájt, az aktív jelző a 17. bájt, a képméret 16 bites mező a 18. bájttól, a képadat abszolút fájleltolása pedig 32 bites mező a 20. bájttól.
- A 350 címtárhelyből 326 aktív; ezek 325 különböző eszközazonosítót adnak. Az egyetlen ismételt azonosító `p1016et6`, azonos tartalmú bejegyzéssel.
- Ez pontosan egyezik a korábban `0.LST`-ből és az ARC archívumokból felépített eredménnyel: 326 előfordulás, 325 egyedi azonosító. A 21 jelenleg nyitott azonosító mindegyike szerepel a tényleges CUPL32 `CUPL.DL` címtárában.
- Következtetés: a 0.LST/ARC-lista és a tényleges CUPL32 bináris eszközkönyvtár egymástól függetlenül, pontosan megerősíti ugyanazt a 325-ös azonosítóhalmazt. Ez a könyvtár jelenlétét/támogatását igazolja, de önmagában nem ad gyártói rendelési kódot vagy aliasnevet.

### A későbbi WinCUPL 5.0a könyvtár – csak verzióközi kontroll
- A LinCUPL nyilvános forráskódja a saját `devices/cupl/manifest.json` fájljában egy 624 bejegyzéses, későbbi `cupl.dl` katalógus forrás-SHA256 értékét és címtárpozícióit rögzíti: `3e196c45c1dc55c902a89619f823664201bfe1fe8db2b903be183d233ce02e49`.
- A projekt `wincupl-extract-data` segédprogramjának leírása a hivatalos Microchip/Atmel WinCUPL 5.0a telepítőből történő kinyerést nevezi meg; a `make_lincupl_dl.cmake` pedig a későbbi `Atmel.dl` és `cupl.dl` könyvtárak CBLD-vel történő összeépítését dokumentálja.
- A 21 nyitott CUPL32-azonosító közül 17 megtalálható ebben a 5.0a katalógusban. Négy hiányzik: `f22v8z`, `f22v8zd`, `f22v8zs`, `pa7024`.
- A későbbi könyvtárban a `f16v8`/ `f20v8` tokenek PLC16V8/PLC20V8 családként, a `g20v8s` GAL20V8 simple módnévként jelennek meg; a `f405` belső családbesorolása IFL. A VLSI P-tokenek PAL-családként szerepelnek, de a katalógus nem nevez meg hozzájuk gyártót.
- Ez a 5.0a adatbázis hasznos verzióközi nyom, de nem CUPL32-bizonyíték. A bináris formátumok is különböznek: a helyi 1989-es könyvtár access key értéke `0x19`, címtárbejegyzése 24 bájtos; a LinCUPL 5.0a olvasója `0x28` kulcsot és 26 bájtos, 1000 bejegyzéses címtárat vár. A két könyvtár nem csereszabatos, és a későbbi mappingeket nem emeljük át bizonyított CUPL32 megfeleltetésként.
- A helyi CUPL32 `CUPL.DL` SHA256 értéke: `884320dfaa2a3579729dc192264fe8371e1418ec000e477aee45c7fbd39dbbe7`; ez nem egyezik a későbbi WinCUPL 5.0a katalógus forrás-SHA256 értékével.

### Eredmény
- Új, közvetlen CUPL 3.2 Device-token ↔ fizikai gyártói típus megfeleltetés: nincs.
- A nyitott azonosítók száma változatlanul 21.
- A fő katalógus, a bizonyított külső megfeleltetések és a jelölt TSV-k nem változtak.
- Új, lezárt belső ellenőrzés: a CUPL32 tényleges `CUPL.DL` címtára pontosan 326 aktív bejegyzést / 325 egyedi azonosítót tartalmaz, és a 21 nyitott azonosító mind benne van.

## 22. Az eredeti CBLD 3.2a program előkerült a CUPL32-csomagból – 2026-12-14

### Közvetlen helyi bizonyíték
- A teljes GitHub-könyvtárlista ellenőrzésekor előkerült az eddig külön nem kiemelt `apps_extracted/CUPL/CBLD.EXE` állomány.
- Méret: 31 520 bájt; Git blob SHA: `10c5267a345e13e7ae7f0e8906dc202a69416741`.
- A DOS MZ bináris karakterlánc-táblája tartalmazza a teljes programazonosítót: `CBLD CUPL Device Library Management Program 3.2a`, továbbá a `Copyright (C) 1983,1989 Logical Devices, Inc.` megjelölést.
- A bináris súgószövege:
  - `-b`: generate library using build file
  - `-e`: list valid extensions
  - `-l`: list long contents of library
  - `-m`: list allowable macros by pin
  - `-t`: list contents of library
  - `-u`: use specified library for listings
- A `0.LST` fejlécében ugyanaz a CBLD 3.2a programnév, verzió és szerzői jogi megjelölés szerepel. Ez a fájl a könyvtár tartalomjegyzékének kimenete.
- A `CUPLM.EXE` nem a CBLD átnevezett változata: az LDI 1998-as CUPL Users Guide a CUPL modulok között külön sorolja a CUPLM-et, és kifejezetten „CUPL Logic Minimizer”-ként definiálja; a CUPLC a „CUPL Design Fitter”. A helyi csomagban a `CBLD.EXE` és `CUPLM.EXE` két külön állomány, eltérő szereppel. Forrás: [LDI CUPL Users Guide, 1998, System Overview, 12–13. oldal](https://www.qsl.net/bh1phl/a/cupl_for_gal16v8/CUPL_USERS_GUIDE.pdf#page=14).
- A `BUILD.BAT` több helyen közvetlenül `CBLD -B CUPL.BLD` parancsot futtat. A `CUPL.BLD` a `TEMP1.DL` és `TEMP2.DL` forráskönyvtárak összes bejegyzését a `TEMP3.DL` célkönyvtárba másolja; a `BUILDSMT.BAT` a két SMT-archívumot illeszti hozzá.
- Ez közvetlenül bizonyítja, hogy az eredeti CBLD 3.2a program a vizsgált CUPL32-csomag része; nem kell külső CBLD-lemezképet keresni a program azonosításához.

### Következő, korlátozott vizsgálati lehetőségek
- A `-t` listázás eredménye már rendelkezésre áll `0.LST` néven; a tényleges `CUPL.DL` címtár közvetlen dekódolása ezt 326 aktív bejegyzéssel és 325 egyedi azonosítóval függetlenül megerősítette.
- A `-e` kapcsoló nem tokozási kiterjesztéseket listáz: a későbbi WinCUPL kézikönyv 2.2.3 fejezete szerint az adott eszközhöz használható változó-kiterjesztéseket (például flip-flop- és output-enable funkciókat). Ez OLMC-/makrócellaszintű téma, ezért a jelenlegi fázisban ezt sem futtatjuk és nem dolgozzuk fel. Forrás: [Microchip/Atmel WinCUPL User’s Manual, 2.2.3](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/UserGuides/doc0737.pdf#page=15).
- A `-l` részletes könyvtárlista és a `-m` lábankénti makrólista pterm-/OLMC-/belső szerkezeti irányba vezet; ezeket a jelenlegi fázisban nem futtatjuk és nem dolgozzuk fel.
- A külső CBLD 5.0a forráskód-tár továbbra is csak későbbi verziójú összehasonlító anyag; az eredeti 3.2a program most már helyben megvan.

### Eredmény
- Az eredeti CBLD 3.2a program megtalálva és verziója közvetlenül igazolva.
- A CUPL32 könyvtárépítő lánc (ARC → CBLD → CUPL.DL) a saját BAT/BLD fájlokkal dokumentált.
- A 21 külső gyártói megfeleltetési nyitott azonosító változatlan; ez a felfedezés a forráskörnyezetet és a további vizsgálati lehetőségeket tisztázza, nem új alias-megfeleltetés.

## 23. 1991 Philips/Signetics PLD Data Handbook – PLC16V8/PLC20V8/PLC22V8Z névellenőrzés – 2026-12-14

- A Bitsaversen elérhető teljes 1991-es Philips Components–Signetics PLD Data Handbook szövegében külön keresést végeztem a `PLC16V8`, `PLC20V8` és `22V8Z` nevekre.
- Egyik megnevezésre sem volt találat. A kézikönyv tartalomjegyzéke és termékfejezetei ugyanakkor részletesen felsorolják a PLUS16XX/PLUS20XX PAL-családokat, a PLC18V8Z-t, a PLS/PLUS szekvencereket, köztük a PLUS405-öt, valamint több más PAL/PLA terméket.
- A kézikönyv külön termékfejezeteiben explicit CUPL-támogatást nevez meg a PLHS16L8A/B, PLUS16XX, PHD16N8-5, PLHS18P8A/B, PLC18V8Z, 10H20EV8/10020EV8, PLQ20XX és PLS153/A családokra. Ez azt mutatja, hogy a gyártó konkrét architektúrákhoz rendelte a CUPL-támogatást; a támogatást nem lehet automatikusan átvinni más, hasonló nevű termékekre.
- A PLUS405 szerepel a termékjegyzékben és saját adatlapfejezetben, de ebben az 1991-es kézikönyvben nem találtam hozzá ugyanolyan explicit CUPL-szoftvertámogatási mondatot. A PLUS405 CUPL-támogatását a korábban dokumentált 1993-as és 1996-os termékspecifikációk igazolják; ezek továbbra sem kötik közvetlenül a CUPL32 `f405` belső tokent a PLUS405-höz. A kézikönyvben és a kapcsolódó keresési eredményekben a pontos `Device f405` tokenre sem találtam példát.
- A PLC18V8Z külön szerepel, és a kézikönyv a PLUS16XX és PLQ20XX családokhoz explicit CUPL-szoftvertámogatást is közöl; ez nem vihető át automatikusan a PLC16V8/PLC20V8/PLC22V8Z családokra.
- Forrás: [Philips Components–Signetics, Programmable Logic Devices Data Handbook, 1991](https://www.bitsavers.org/components/signetics/_dataBooks/1991_Signetics_IC13_PLD.pdf), különösen a termékjegyzék és a PAL-típusú eszközök fejezetei.
- Eredmény: a 1991-es kézikönyv nem ad új közvetlen CUPL32 belsőtoken-megfeleltetést. Az `f16v8`, `f20v8` és `f22v8z` csoportok továbbra is nyitottak; a korábbi Signetics/Philips családjelöltek nem lépnek át bizonyított státuszba.

## 24. CUPL mnemonic-prefix táblázat – családkód, nem gyártókód – 2026-12-14

- A korábban már hivatkozott LDI CUPL Programmer's Reference Guide (Rev. 10/23/12) 2.1. táblázatát külön ellenőriztem. A táblázat a prefixeket eszközcsaládokhoz rendeli:
  - `EP`: EPLD;
  - `G`: GAL;
  - `F`: FPLA, FPGA, FPLS vagy FPSG;
  - `P`: PAL, általános PLD vagy PEEL;
  - `PLD`: pseudo logical device;
  - `RA`: bipolar PROM.
- A kézikönyv példái szerint `P10L8` a PAL10L8, `F100` pedig a Signetics 82S100 eszköz mnemonicja. A prefix tehát nem gyártóazonosító; ugyanaz az F/P prefix több eltérő architektúra-családot fed le.
- Forrás: [LDI CUPL Programmer's Reference Guide, Table 2.1](https://ece-classes.usc.edu/ee459/library/documents/CUPL_Reference.pdf#page=81), Rev. 10/23/12.
- Ez későbbi CUPL-dokumentáció, nem közvetlen CUPL32-megfeleltetés. A jelenlegi 21 nyitott azonosító esetében továbbra sem szabad pusztán az `f` vagy `p` prefixből gyártót következtetni. A VLSI/Harris/Signetics jelöltek státusza nem változik.

## 25. A DOK/PLUG „Programmable Logic User's Guide” tartalmának ellenőrzése – 2026-12-14

- A `apps_extracted/CUPL/DOK/README` szerint a `PLUG` program egy külön, DOS 2.0+ környezetben futó „Programmable Logic User's Guide” interaktív nézője. A könyvtár `PLUG.EXE` és `SDS.EXE` fájljai azonos méretű, külön adatfájlokat (`.CDT` és `.COD`) megnyitó segédprogramok.
- A `LEV1.CDT`–`LEV5.CDT`, `MAIN.CDT` és `SDS.CDT` tartalmak karakterlánc-szintű vizsgálatakor általános PLD-oktatási témák, eszközválasztási fejezetek és példák kerültek elő. Példák: PAL20R8, PAL22V10, PAL20RS8, GAL20V8 és EP600; a dokumentum a Signetics AMAZE szoftver nevét is említi.
- A dokumentum nem a CUPL 3.2 eszközkönyvtárának listája, nem tartalmazza a 21 nyitott CUPL32 belső azonosító pontos Device-token ↔ gyártói típus kapcsolatát, és nem azonosít fordítóverziót a példákhoz.
- Az `SDS.CDT` egyes karakterláncai között szerepel a „Device selection: P16R4 12 Inputs?” kérdés, de a fájl tartalma nem alkot megbízható gyártói kereszttáblát; a `SDS.EXE` saját `SDS.COD`/`SDS.CDT` adatfájlokat váró külön segédprogram.
- Eredmény: a DOK/PLUG anyag általános oktatási dokumentáció, nem használható a CUPL32 gyártói aliasok bizonyítására. A 21 nyitott azonosító és a katalógus státusza változatlan.

## 26. MCUPL.CFG és a DPxx funkciókódok ellenőrzése – 2026-12-14

- A `apps_extracted/CUPL/MCUPL.CFG` fájl tartalmát külön ellenőriztem. A fájl gépazonosítót, könyvtárútvonalat, munkakönyvtárat, szövegszerkesztőt, menüszíneket és F6–F9 funkcióbillentyű-hozzárendeléseket tartalmaz.
- A példák: `DP67 → P16L8`, `DP71 → P16R4`, `DP72 → P16R6`, `DP73 → P16R8`. Ezek a MCUPL menüjében eszközválasztó funkciókódok; nem gyártói rendelési kódok.
- A fájlban szereplő `d:\apps\CUPL\LIB\`, `d:\work\z180brd` és `c:\system\edit.exe` útvonalak helyi gép-/felhasználói konfigurációra utalnak, ezért a fájlt nem kezeljük eredeti gyártói eszközkereszttáblaként.
- A `MCUPL.EXE` binárisban a `DP67`/ `DP71` alakok nyomtatható karakterláncként nem találhatók meg; a négy példából nem rekonstruálható a teljes menükód–eszközlista kapcsolat.
- Eredmény: nincs új belső ID ↔ gyártói típus megfeleltetés; a 21 nyitott azonosító változatlan.


## 27. Új exact-token keresési kör – nyitott CUPL32-azonosítók – 2026-12-14

### Keresések
- Exact "Device f16v8" és "Device f20v8" keresés CUPL 3.2/3.2a/3.2b verziójelöléssel.
- Exact "Device f22v8z", "Device f405", "Device g20v8s" és a nyitott VLSI P-család tokenjeinek keresése CUPL/JEDEC környezetben.
- Külön exact-token keresések: p10p8v, p12p6v, p14p4v, p16p2v, p16p8h, p16p8v, p16rp4v, p16rp6v, p16rp8v.

### Találatok és értékelésük
- Újra előkerült egy 1999-es GAL20V8-terv, amelyben a forrás "Device g20v8s" sort tartalmaz. A dokumentum a fizikai GAL20V8 eszközt is megnevezi, de a használt CUPL fordító verzióját nem azonosítja CUPL 3.2-ként. Ezért nem közvetlen bizonyíték a régi DOS-os CUPL32 belső adatbázisára, és nem oldja fel a g20v8s tételt. Forrás: https://www.zanotowane.pl/1013/9334/.
- Az ICT 1994 PEEL Products Data Book PA7024-táblázata ismét előkerült. A PA7024 mellett feltüntetett CUPL 4.2 támogatás külön ICT CUPL-to-PEEL fittert igényel; a fitter dokumentációja CUPL 4.4 vagy újabb verziót követel. Ez megerősíti a korábban rögzített verziókorlátot, nem bizonyít CUPL 3.2-es JED-útvonalat. Források: https://archive.decromancer.ca/bitsavers.org/components/ict/1994_ICT_PEEL_Products_Data_Book.pdf#page=120 és https://ftpmirror.your.org/pub/misc/bitsavers/components/ict/1994_ICT_PEEL_Products_Data_Book.pdf#page=114.
- A többi exact-token keresés nem adott használható, verzióspecifikus CUPL32 Device-token ↔ fizikai gyártói típus kapcsolatot.
- Kiegészítő GitHub-kódkeresés történt mind a 15 nyitott Device-tokenre. A találatok kizárólag egy modern, már korábban hatókörön kívülre tett implementáció saját eszközleíró fájljai voltak; független, korabeli CUPL32-forráskód, 3.2-es JED-példa vagy régi gyártói crosswalk nem került elő. A modern projekt adatait nem használtam fel és nem emeltem át a CUPL32-katalógusba.
- A korábbi naplóban már szereplő 1999-es GAL20V8-példa és PA7024 fitter-korlát ismételt előkerülése nem új megfeleltetés; a korábbi következtetéseket nem változtatja meg.
- Külön, szűkített keresés történt a CUPL 3.2b verziójelölés és a 15 nyitott Device-token együttes előfordulására, valamint a Logical Devices 1989 körüli DOS-könyvtárának korabeli leírásaira. Nem került elő új CUPL 3.2b JEDEC-példa vagy token-crosswalk. A kereső által felhozott CUPL Programmer's Reference Guide Rev. 10/23/12 példái Version 4.XX/1990-es fejlécűek, a későbbi általános termékismertető pedig nem adja meg a 21 nyitott token egyikének fizikai típusát; mindkettő alkalmatlan új CUPL32-megfeleltetésre.

### Eredmény
- Új, közvetlen CUPL 3.2 Device-token ↔ fizikai gyártói típus megfeleltetés: nincs.
- Nyitott azonosítók: változatlanul 21.
- A fő katalógus, a bizonyított külső megfeleltetések és a jelölt TSV-k nem változtak.
- Ez a bejegyzés a keresési nyomvonalat egészíti ki; nem módosítja a bizonyítottsági állapotot.


## 28. CUPL 3.2a JEDEC-ben előforduló V750 cél – verzióhatár ellenőrzése – 2026-12-14

### Közvetlen CUPL-bizonyíték
- Az 1994. október 11-i US5530483A szabadalom U43 watchdog PLD-jének tényleges JEDEC-kimenetét közli.
- A JEDEC fejléc: `CUPL 3.2a Serial# MD-32A-6506`, `Device v750`, `Library DLIB-h-25-2`; a fejlécet közvetlenül követi a JEDEC fuse-adat (`*QP24`, `*QF14394`).
- A szabadalom szövege U43-at kifejezetten watchdog PLD-ként azonosítja. Ez tehát nem pusztán forráskód-példa, hanem valós CUPL 3.2a JED-kimenet.
- Forrás: https://patents.justia.com/patent/5530483 (Description, U43 watchdog PLD; a releváns rész a 170–184. sor körül).

### Fizikai típusazonosítás
- Az Atmel gyártói alkalmazási jegyzete a CUPL device-neveket közvetlenül összerendeli a fizikai típussal:
  - `V750` → `ATV750 DIP`
  - `V750LCC` → `ATV750 PLCC`
  - `V750B` → `ATV750B DIP`
  - `V750BLCC` → `ATV750B PLCC`
- A szabadalmi JEDEC `Device v750` tokenje és az Atmel-táblázat `V750` CUPL neve azonos (kis-/nagybetű eltérés figyelmen kívül hagyásával). Így a CUPL 3.2a JEDEC-példa fizikai típusa: **Atmel ATV750 DIP, 24 láb**.
- A 24 lábat a JEDEC `*QP24` mezője és az Atmel 1990-es adatkönyvének ATV750 kiválasztási táblája is megerősíti; az adatkönyv 24 DIP és 28 LCC kivitelt különböztet meg.
- Források:
  - Atmel, *Using the ATV750, ATV750B, and ATF750C Erasable Programmable Logic Device*, Table 1-1: https://www.microchip.com/content/dam/mchp/documents/OTH/ApplicationNotes/ApplicationNotes/Atmel-0459-PLD-Using-ATV750-750B-ATF750C-ApplicationNote.pdf#page=1
  - Atmel, *1990 Atmel Data Book*, ATV750 selection guide: https://www.bitsavers.org/components/atmel/_dataBooks/1990_Atmel_Data_Book.pdf#page=68

### Hatókör és katalóguskezelés
- A `v750` nem szerepel a jelenlegi CUPL 3.2 csomag `0.LST` állományának 325 egyedi belső azonosítója között, és a hét mellékelt ARC-könyvtár 326 tokenelőfordulása között sem.
- A bizonyíték egy külön, későbbi/eltérő `CUPL 3.2a` futásból és `DLIB-h-25-2` könyvtárból származik. Ezért a `v750` fontos, verzióhatárt jelző külső találat, de **nem szabad hozzáadni a jelenlegi CUPL 3.2 csomag 310 soros fő TSV-jéhez**, és nem szabad a 0.LST/ARC teljességi számokat módosítani.
- Ez a találat nem old fel a korábbi 21 nyitott azonosítóból egyet sem; az eredeti 21-es nyitott halmaz változatlan.
- A CUPL 3.2a-bizonyítékot külön kell kezelni a csomagolt CUPL 3.2 tartalmától. Ha később külön 3.2a/3.2b katalógus készül, a `v750 → ATV750 DIP` megfeleltetés átvehető oda, a forrásokkal együtt.


## 29. CUPL 3.2a/3.2b JEDEC-fejlécek további keresése – 2026-12-14

- A CUPL 3.2a + Device + Library fejlécű, nyilvánosan indexelt JEDEC-példákra irányuló keresés ismert találatai: `p22v10` (US5530483A, DLIB-h-25-17) és `v750` (ugyanazon szabadalom watchdog PLD-je, DLIB-h-25-2). A p22v10 már szerepel a jelenlegi CUPL32 katalógusban; a v750 külön 3.2a-verzióhatár-találatként dokumentálva a 28. fejezetben.
- A CUPL 3.2b keresés ismert JEDEC-példája `f155`, amelyet a 23. fejezetben rögzített bizonyíték alapján már feloldottunk 82S155-re.
- A keresés nem adott további, a jelenlegi 21 nyitott azonosító egyikét feloldó, verzióspecifikus JEDEC-fejlécet, és nem adott új, a csomagolt CUPL 3.2 `0.LST`/ARC listájából hiányzó fizikai PLD-tokent sem.
- A 3.2a `v750` találat nem módosítja a 310-es fő eszközlistát vagy a 21 nyitott tételt; külön verzióágként kezelendő.



## 30. A G20V8S Atmel-jelölt visszavonása gyártói módnév-ellenőrzés alapján – 2026-12-14

### Újraellenőrzött jelölt
- A külső jelöltek TSV korábbi sora a CUPL32 `g20v8s` azonosítót az Atmel `ATF20V8B` típusához rendelte jelöltként. A sor két, egymástól független, de verziószempontból nem megfelelő forrásra támaszkodott: a *Praktyczny Elektronik* 1999. júniusi GAL20V8-tervében szerepel a `Device g20v8s`, de a gyártó és a CUPL fordítóverzió nincs megadva; az Atmel WinCUPL 5.0 kézikönyv pedig későbbi szoftververzió.
- Az Atmel saját ATF20V8B adatlapjának „Compiler Mode Selection” táblázata a CUPL-módneveket pontosan így adja meg: `G20V8MS` (Registered), `G20V8MA` (Complex), `G20V8` (Simple), `G20V8A` (Auto Select). `G20V8S` nem szerepel benne.
- Következésképpen a `g20v8s` → Atmel `ATF20V8B` jelöltet visszavontam. Nem helyettesítettem más Atmel-típussal, és a `g20v8s` belső azonosító továbbra is nyitott maradt.
- A Lattice GAL20V8 1991-es táblázata szintén `G20V8AS` alakot ad Simple módra, nem `G20V8S`-t. A 1999-es EPE-példa önmagában csak azt igazolja, hogy a token egy GAL20V8-as tervben előfordult; nem azonosítja a gyártót vagy a CUPL-verziót.
- Források:
  - Atmel, *ATF20V8B(Q)(L) High-performance EE PLD*, „Compiler Mode Selection”, 6. oldal: https://pf.unikeyic.com/datasheet/0c/17/88d6/0c/13066a92fb843411314386065d2dc1bb.pdf#page=7
  - *Praktyczny Elektronik* 6/99, OSCYLO4 projekt: https://www.zanotowane.pl/1013/9334/
  - Lattice, *1991 GAL Data Book*, GAL20V8 compiler support: https://bitsavers.trailing-edge.com/components/latticeSemiconductor/_dataBooks/1991_Lattice_GAL_Data_Book.pdf#page=27

### Hatás a katalógusra
- A `gyartoi_tipusnevek_kulso_jeloltek.tsv` fájlból eltávolítottam a nem kellően alátámasztott Atmel-sort.
- Az állomány most 26 jelöltsort és 23 különböző belső azonosítót tartalmaz.
- A README jelöltszámait és a `g20v8s` értékelését ehhez igazítottam.
- A bizonyított megfeleltetések száma, a fő 310 soros eszközlista és a 21-es nyitott azonosítóhalmaz nem változott.

### A többi nyitott token
- A jelen kutatási kör exact-token keresései a nyitott F16V8/F20V8/F22V8Z családokra, a VLSI P-családra, az `f405` és `pa7024` tokenekre nem adtak új, verzióspecifikus CUPL 3.2/3.2a/3.2b belső Device-token ↔ fizikai gyártói típus megfeleltetést.
- A keresésekben felbukkanó CUPL 4.0a/4.2/4.4+/WinCUPL 5.0 dokumentumokat nem használtam fel a CUPL32 bizonyítékainak bővítésére. A PA7024-hez szükséges külön fitter CUPL 4.4+ verziókorlátja változatlanul kizárja a CUPL 3.2 JED-támogatás bizonyítását.
- A 21 nyitott azonosító változatlan; a negatív eredmény nem indokolja a fő eszközlista módosítását.



## 31. Patent- és gyártó-specifikus exact-token ellenőrzés – 2026-12-14

- A fennmaradó tokenekre külön CUPL 3.2a/3.2b JEDEC-fejléc keresés történt:
  - `Device f405`
  - `Device f16v8`, `Device f20v8`
  - `Device p16rp4v`, `Device p16rp8v`
  - `Device f22v8z`, `Device g20v8s`
  - `Device p10p8v`, `Device p14p4v`
- Ezekre a pontos token + CUPL 3.2 verziójelölés kombinációkra a keresés nem adott indexelt találatot. Ez negatív keresési eredmény, nem bizonyíték arra, hogy ilyen régi JED vagy terv soha nem létezett.
- Külön gyártó-specifikus keresés történt a VLSI P-család és a Harris 16LC8L/16RC8L eszközök lehetséges CUPL-mnemonicjaira:
  - `P10P8V`, `P16RP4V`, `P16RP8V`
  - `P16P8H`
- Nem került elő olyan gyártói dokumentum, amely a CUPL32 belső tokenek valamelyikét közvetlenül egy VLSI vagy Harris rendelhető típushoz kötné. A korábban ismert Data I/O device-file kódok továbbra sem használhatók ilyen kapcsolat bizonyítékaként, mert nem CUPL32-azonosítók és több gyártói eszköz is osztozik rajtuk.
- A kutatási kör nem eredményezett új megfeleltetést. A 21 nyitott azonosító, a 310 soros fő eszközlista és a 26 soros külső jelöltjegyzék változatlan.



## 32. Második exact-token keresési kör – VLSI/Harris és FxxV8 család – 2026-12-14

### Vizsgált belső tokenek
- F-család: `f16v8`, `f16v8d`, `f16v8s`, `f20v8`, `f20v8d`, `f20v8s`, `f22v8z`, `f22v8zd`, `f22v8zs`.
- VLSI/Harris P-család: `p10p8v`, `p12p6v`, `p14p4v`, `p16p2v`, `p16p8h`, `p16p8v`, `p16rp4v`, `p16rp6v`, `p16rp8v`.
- Külön exact-token kombinációk: `"Device f405" CUPL JEDEC`, `"Device f16v8" CUPL JEDEC`, `"Device f20v8" CUPL JEDEC`, `"Device f22v8z" CUPL`, `"Device p16rp4v" CUPL`, `"Device p16rp6v" CUPL`, `"Device p16rp8v" CUPL`, `"Device p10p8v" CUPL`, `"Device p14p4v" CUPL`, `"Device p16p8h" CUPL`.
- A keresések nem adtak olyan indexelt, verzióhoz köthető CUPL 3.2/3.2a/3.2b forrást, amely a fenti belső Device-tokenek bármelyikét közvetlenül gyártói fizikai típusnévhez kapcsolná.
- A nyers eszköznév-keresések sem adtak új gyártói crosswalkot. A P-családra vonatkozó korábbi Data I/O device-file egyezések nem változtak: több gyártói típus használhat azonos device-file kódot, és a táblázat nem CUPL32-eszközlista.

### Verzióhatár és kizárások
- A keresési találatok között szereplő CUPL 4.XX/4.8a kézikönyvi példákat nem vettem át CUPL32-bizonyítékként.
- Az ICT CUPL-to-PEEL kézikönyv a PA7024/PA7128/PA7140 PEEL Array támogatásához CUPL 4.4 vagy újabb verziót ír elő; a fitter a CUPL compiler által előállított Berkeley Espresso PLA fájlból készít JEDEC-fájlt. Ez a különálló fitteres munkafolyamat nem igazolja a repo CUPL 3.2 `pa7024` belső azonosítójának JED-képességét.
- A 2026-os, böngészőben futó PLD/CUPL demonstrációban megjelenő `g20v8s` támogatási leírás modern eszközből származik; nem használtam fel régi CUPL32-es megfeleltetésként.
- A 2012-es PALASM-eszközlista a PAL16RP4/6/8 fizikai típusneveket sorolja fel, de nem kapcsolja őket a CUPL32 `p16rp4v`/ `p16rp6v`/ `p16rp8v` tokenekhez, ezért nem bizonyíték.

### Eredmény
- Új bizonyított megfeleltetés: nincs.
- Új jelölt: nincs.
- A 21 nyitott azonosító és a 310 soros alapjegyzék változatlan.



## 33. 1996-os CUPL-témájú doktori értekezés tokenellenőrzése – 2026-12-14

- Lesley Bissland 1996-os Glasgow-i doktori értekezésének teljes, indexelt PDF-szövegében külön ellenőriztem a nyitott CUPL32-tokenek előfordulását: `Device f405`, `Device f16v8`, `Device p16rp4v`, `Device g20v8s`, valamint `ATF20V8`.
- A keresések egyikére sem volt szöveges találat. Az értekezés CUPL-fejezete tartalmaz CUPL-forrás- és JEDEC-példákat, köztük CUPL 3.2b `f155` példát, de a most vizsgált nyitott tokenek egyikét sem oldja fel.
- A dokumentum más részeiben szereplő `G16V8`, `P16L8`, `P16P8`, `EP300` és `82S153` típusok általános példák; nem kapcsolhatók át a CUPL32 nyitott belső ID-kre.
- Ez a keresés nem ad új megfeleltetést, és nem módosítja a 21-es nyitott halmazt.
- Forrás: Lesley Bissland, *Hardware and Software Aspects of Parallel Computing*, University of Glasgow PhD thesis, 1996, CUPL programming language fejezet: https://citeseerx.ist.psu.edu/document?doi=e1a8e138e049033fdc898f3de1ecbd03e3358385&repid=rep1&type=pdf



## 34. Korai CUPL-támogatási forrás – AMD/MMI 1988 PAL Device Data Book – 2026-12-14

- Az AMD/MMI 1988-as *PAL Device Data Book* 3. fejezetében külön CUPL-fejezet szerepel (3-43-tól). A fejezetben közölt Assisted Technology/CUPL példaprogramok „Allowable Target Device Types” megjegyzései több konkrét PLD-típust neveznek meg:
  - MEMDEC: `PAL16L8`, `82S153`, `PAL16P8`.
  - RFSHCNT: `PAL16R6`, `82S157`.
- Ez elsődleges, korabeli bizonyíték arra, hogy a CUPL-t már az 1980-as évek közepén PLD-tervezésre használták, és az említett célmegnevezések szerepeltek CUPL-tervpéldákban. A könyv nem ad CUPL 3.2 verziószámot, a bemutatott forrásrészletekben nincs olyan belső `Device` token, amely a jelen katalógus nyitott azonosítóival közvetlenül összekapcsolható lenne.
- Emiatt a `PAL16P8` nem lett automatikusan a CUPL32 `p16p8v` aliasává téve; a név hasonlósága nem bizonyít belső ID-egyezést. A `82S157` külön, a CUPL32 saját `DECADE.PLD` példájából már bizonyítottan a `f157` aliasa, tehát ez a kézikönyv nem új feloldás.
- A könyv 1988-as AMD/MMI szoftvertámogatási táblázata külön felsorolja a PALASM 2, PLPL és CUPL tervezőeszközöket, de az AMD/MMI saját PAL-családjainál a támogatási táblázat PALASM 2/PLPL támogatást ad meg; ez a gyártói szoftvertámogatási táblázat nem bizonyítja és nem is cáfolja a harmadik féltől származó CUPL 3.2 későbbi támogatását.
- Forrás: AMD/MMI, *1988 PAL Device Data Book*, „Design Software for Programmable Logic” és „CUPL”, 3-1–3-56. oldal: https://bitsavers.org/components/amd/_dataBooks/1988_AMD_PAL_Device_Data_Book.pdf#page=20
- Következtetés: történeti és családszintű támpont, de **nem** közvetlen CUPL32 belső azonosító–gyártói típus megfeleltetés. A 21 nyitott ID és a fő katalógus változatlan.



## 35. National Semiconductor 1986 CUPL-termékleírás – általános támogatási állítás, nem token-crosswalk – 2026-12-14

- A National Semiconductor 1986-os *Programmable Logic Design Guide* 6.3 „Other Software” fejezete külön bemutatja az „CUPL by Assisted Technology” terméket.
- A leírás univerzális, többgyártós PLD-eszközként hirdeti a CUPL-t: a szöveg szerint minden programozhatólogika-gyártó termékeit támogatja, nem csak PAL-okat, hanem más PLD-eszközöket is. A fejezet JEDEC letöltőfájlt, PALASM→CUPL fordítót és bővíthető device library-t is említ.
- A forrás nem ad belső CUPL Device-tokeneket, konkrét gyártói eszközlistát vagy 3.2-es verziószámot. A dokumentum 1986-os, a repo környezet pedig a későbbi Logical Devices CUPL 3.2 csomag. Ezért a „minden gyártó” állítás nem használható a nyitott 21 azonosító feloldására, és nem bizonyítja, hogy minden felsorolt architektúra a CUPL32 adott könyvtárverziójában JED-kimenettel elérhető.
- A CUPL 4.x kézikönyvekben található későbbi `p16rp4` Device-példát sem vetítettem vissza a CUPL32 `p16rp4v` tokenjére: a név és a dokumentált verzió eltér.
- Forrás: National Semiconductor, *Programmable Logic Design Guide*, 1986, 6.3 „Other Software”, 112–115. oldal: https://www.bitsavers.org/components/national/_dataBooks/1986_National_Programmable_Logic_Design_Guide.pdf#page=135
- Következtetés: a dokumentum a korai CUPL univerzális termékpozicionálását és JEDEC-kimenetét igazolja, de a jelen katalógusban nincs új bizonyított vagy jelölt belső ID–gyártói típus kapcsolat. A 21 nyitott azonosító változatlan.



## 36. Gyártói archívumok és korabeli CUPL-említések záró exact-token ellenőrzése – 2026-12-14

- A Philips/Signetics `f405`/PLUS405 lehetséges megfeleltetésére külön exact-token keresés történt: `f405`, `F405`, `Device F405`, `F405 PLUS405 CUPL`. Nem került elő olyan korabeli forrás, amely a CUPL32 belső `f405` azonosítót közvetlenül a PLUS405 vagy PLS405 típushoz rendeli. A PLUS405 architektúra és CUPL-szoftvertámogatás korábbi adatlapjai továbbra is csak a már dokumentált erős jelölt státuszt támasztják alá.
- A Philips/Signetics F16V8/F20V8/F22V8Z családra, valamint a VLSI/Harris `P16P8V`, `P16RP4V`, `P16RP6V`, `P16RP8V`, `P16P8H` tokenekre új, pontos névkeresés történt. Nem találtam közvetlen CUPL 3.2/3.2a/3.2b Device-tokenes JEDEC-példát vagy gyártói crosswalkot.
- A kereső által felhozott 2012-es CUPL Reference Guide `p16rp4` példája CUPL 4.XX/WinCUPL dokumentációból származik, és a belső tokenből hiányzik a CUPL32-listában szereplő `v` végződés. Nem vettem át a CUPL32 `p16rp4v` megfeleltetésére.
- A kereső által felhozott 1986-os National Semiconductor CUPL ismertető és az 1988-as AMD/MMI CUPL-fejezet korai, általános CUPL-támogatást és néhány „Allowable Target Device Types” megjegyzést mutat, de egyik sem közöl CUPL32-verziójú belső Device-tokeneket a most nyitott azonosítókhoz.
- Új bizonyított megfeleltetés: nincs. Új, érdemi jelölt: nincs. A 21 nyitott azonosító és a 310 soros alaplista változatlan.

## 37. Lattice GAL20V8 simple mód – a G20V8AS és a CUPL32 g20v8s eltérésének újraértékelése – 2026-12-14

- A Lattice 1991-es *GAL Data Book* 2-27. oldalán a GAL20V8A/B „Compiler Support for OLMC” táblázata a CUPL módneveket név szerint sorolja fel: Registered = `G20V8MS`, Complex = `G20V8MA`, Simple = `G20V8AS`, Auto = `G20V8`.
- Ugyanez a gyártói adatkönyv a 7-1. oldali „Logic Compiler Support” mátrixban a Logical Devices / CUPL sort a GAL20V8A/B családnál támogatottnak jelöli. A fizikai típuscsalád és a CUPL compiler támogatása tehát elsődleges Lattice-forrásból igazolt.
- A CUPL32 saját `0.LST` belső azonosítója azonban `g20v8s`, nem `g20v8as`. A gyártói táblázatban az A betű a Simple mód megnevezésének része; a CUPL32 belső azonosítóban ez a betű hiányzik. A két név közötti eltérést nem normalizálom automatikusan.
- A GAL20V8A/B ezért mostantól felkerül a külső jelöltjegyzékbe a `g20v8s` lehetséges gyártói típusaként. Ez új, forrással alátámasztott jelölt, de **nem** közvetlen CUPL32 belsőazonosító-crosswalk és nem bizonyított megfeleltetés.
- A korábban vizsgált Atmel ATF20V8B-jelölt továbbra is visszavont: az Atmel saját módlistája más neveket ad meg, és nem szerepel benne `G20V8S`. A Lattice-jelölt ettől független, eltérő gyártói dokumentumon alapul.
- Forrás: Lattice Semiconductor, *1991 GAL Data Book*, GAL20V8A/B „Compiler Support for OLMC”, 2-27. oldal, valamint „Logic Compiler Support”, 7-1. oldal: https://www.scribd.com/document/410716525/GAL-Databook-1991-pdf (a gyártói eredetű adatkönyv 1991-es kiadása a dokumentum címlapján és impresszumában szerepel).

### Állapotváltozás
- Külső jelöltjegyzék: 27 adatsor / 24 belső azonosító (korábban 26 / 23).
- A kezdeti 46-os nyitott csoportból továbbra is 21 azonosító marad nyitott; a `g20v8s` jelölt státusza nem jelenti a kérdés lezárását.
- Bizonyított külső megfeleltetések: változatlanul 42 adatsor / 29 belső azonosító.
- A 310 soros fő eszközlista és a bizonyított aliasjegyzék nem változik.

## 38. Lattice 1991 GAL-fejlesztőeszköz mátrix – további CUPL-családjelöltek – 2026-12-14

- A Lattice 1991-es *GAL Data Book* 7-1. oldalán a „Logic Compiler Support” mátrix a Logical Devices / CUPL sort a következő GAL-eszközoszlopok mindegyikénél támogatottnak jelöli: GAL16V8A/B, GAL20V8A/B, GAL18V10, GAL22V10/B, GAL26CV12, GAL20RA10 és GAL6001.
- A GAL20V8A/B támogatás és a pontos CUPL módnevek külön már dokumentálva vannak a 37. fejezetben. A GAL16V8 család több pontos CUPL-módnévvel szerepel a bizonyított fájlban. A mostani mátrix viszont további CUPL32-listában szereplő belső tokenekhez ad családszintű, gyártói támogatási támpontot:
  - `g18v10` → Lattice GAL18V10;
  - `g20ra10` → Lattice GAL20RA10;
  - `g22v10` → Lattice GAL22V10/B;
  - `g26cv12` → Lattice GAL26CV12;
  - `g6001` → Lattice GAL6001.
- Mind az öt belső token szerepel a CUPL32 0.LST-ben, és a fő TSV-ben fizikai PLD-célként van nyilvántartva. A gyártói mátrix azonban nem írja ki a CUPL által használt belső Device-tokeneket, ezért a típusazonos architektúra- és családnév-egyezés nem teljes crosswalk. Az öt kapcsolat csak külső jelöltként került be; a bizonyított fájl és a fő 310 soros TSV nem változik.
- A táblázat 1991. májusi támogatási állapotot jelöl, de nem nevezi meg a Logical Devices CUPL pontos verzióját. Ezért a forrás a CUPL-gyártói családtámogatást igazolja, nem önmagában a jelen csomagolt CUPL 3.2 verzió konkrét belső tokenjeinek elfogadását.
- Forrás: Lattice Semiconductor, *1991 GAL Data Book*, „Logic Compiler Support (as of May 1991)”, 7-1. oldal: https://www.scribd.com/document/410716525/GAL-Databook-1991-pdf .

### Állapotváltozás
- Külső jelöltjegyzék: 32 adatsor / 29 belső azonosító (a 37. fejezet utáni 27 / 24 állapothoz képest +5 sor / +5 ID).
- A kezdeti 46-os nyitott csoport továbbra is 21 azonosítót tartalmaz; az itt felsorolt öt token nem része ennek a 46-os csoportnak, hanem a fő 310-es listában már szereplő, korábban is családszintű belső jelöltekkel rendelkező GAL-célokhoz ad új külső gyártói támpontot.
- Külső bizonyított megfeleltetések: változatlanul 42 adatsor / 29 belső azonosító.
- A fő eszközlista továbbra is 310 soros.

## 39. SGS-Thomson GAL6001 példa – CUPL 4.0a verzióhatár – 2026-12-14

- Az SGS-Thomson 1992-es *GAL Programmable Logic Devices Databook* első kiadásának 126. oldalán GAL6001 programozási példa szerepel. A dokumentáció fejlécében a compiler verziója `CUPL 4.0a Serial# ST-15000002`, a célmező `Device g6001`, a gyártómező pedig `SGS-THOMSON Microelectronics`.
- Ez közvetlen kapcsolatot mutat a `g6001` Device-token, az SGS-Thomson gyártó és a GAL6001 fizikai eszköz között, de **CUPL 4.0a** környezetben. A jelen vizsgálat tárgya a repo CUPL 3.2 csomagja; a későbbi verziójú példa nem bizonyítja automatikusan, hogy a CUPL 3.2 azonos tokenje ugyanezt a gyártói eszközt jelenti vagy arra JED-kimenetet készít.
- A `g6001` belső azonosítóhoz már felvett Lattice GAL6001 családjelölt mellé ezért külön SGS-Thomson GAL6001 jelöltet is rögzítettem. Ez a második gyártói kapcsolat külön, későbbi CUPL-verzióból származik; nem kerül a bizonyított fájlba.
- A Lattice 1991-es GAL-adatkönyve külön, 1991-es compiler-support mátrixban Logical Devices CUPL-t jelez a GAL6001-nél, de nem ad belső G6001 token-crosswalkot. A két gyártói dokumentum együtt is csak jelölt szinten hagyja a CUPL32 `g6001` → GAL6001 kapcsolatot.
- Forrás: SGS-Thomson, *GAL Programmable Logic Devices Databook*, 1st Edition, 1992, „Programming the GAL6001”, 126. oldal: https://bitsavers.trailing-edge.com/components/sgs/_dataBooks/1992_SGS-THOMSON_GAL_Programmable_Logic_Devices_Databook_1st_Ed.pdf#page=127 .

### Állapotváltozás
- Külső jelöltjegyzék: 33 adatsor / 29 belső azonosító (a 38. fejezet utáni 32 / 29 állapothoz képest +1 alternatív gyártói sor).
- A kezdeti 46-os nyitott csoportból továbbra is 21 azonosító marad nyitott.
- Külső bizonyított megfeleltetések: változatlanul 42 adatsor / 29 belső azonosító.
- A fő eszközlista továbbra is 310 soros.

## 40. A hiányzó külső jelölt: p12p6v célzott forrásellenőrzése – 2026-12-14

- A 21 nyitott azonosító külső jelöltjegyzékének lefedettség-ellenőrzésekor a `p12p6v` volt az egyetlen olyan ID, amelyhez nem tartozott külső jelölt sor. Ezért külön, csak erre a tokenre irányuló kutatási kör történt.
- A pontos `P12P6V`, `P12P6` és `Device p12p6v` keresések nem adtak olyan korabeli CUPL 3.2/3.2a/3.2b dokumentumot, amely a belső tokent gyártói típushoz kapcsolná.
- A keresés talált általános `PAL12P6` család-előfordulásokat, illetve későbbi ABEL-eszközlistát, amelyben a `P12P6` szerepel. Ezek nem CUPL32-források, nem tartalmazzák a CUPL32 belső `p12p6v` tokent, és a záró `v` jelentését sem magyarázzák. A GAL16V8 programozói listákban szereplő „PAL12P6 emuláció” szintén architektúra-kompatibilitás, nem CUPL32-eszköznév-megfeleltetés.
- A korábbi Data I/O 1991 Wall Chart vizsgálat a VLSI P-család több más tagjánál talált azonos device-file kódokat, de a jelen keresési körben nem került elő olyan P12P6-bejegyzés, amely a `p12p6v` tokent VLSI-hez vagy más gyártóhoz kötné. A hasonló név és a 20 lábas architektúra önmagában nem elegendő jelölt felvételéhez.
- Következtetés: a `p12p6v` továbbra is nyitott, és a külső jelöltjegyzékben nem kapott gyártó/típus sort. Ez szándékos forráskritikai döntés; a hiányzó megfeleltetést nem pótoltam találgatással.
- A keresési kör nem módosítja a 310 soros fő eszközlistát, a 42 soros bizonyított külső fájlt vagy a 33 soros külső jelöltfájlt. A kezdeti 46-os nyitott csoport változatlanul 21 azonosítót tartalmaz.
- Kiegészítő, nem CUPL32-bizonyítékként kezelt találatok: ABEL 6.2 (1996) Device Support List – `P12P6`; *Computer Craft*, 1993. június, „PAL & GAL Devices” – GAL16V8 mint PAL12P6 funkcionális helyettesítő; ezek a források csak azt szemléltetik, hogy a PAL12P6 architektúra létezett és más eszközök emulálhatták, nem oldják fel a CUPL32 belső tokent.


## 41. Harris CUPL-eszközkapcsolat és a P16P8H-jelölt újraértékelése – 2026-12-14

### Újonnan azonosított korabeli források

A Computer History Museum Dataquest-archívumában található, 1987. áprilisi SUIS hírlevél „Programmable Logic Device Toolmaker Suppliers” táblázata a Harris Semiconductor sort kifejezetten így adja meg: HELP – Harris; ABEL – Data I/O; **CUPL – PCAD Systems**; VDS160 – Valley Data Sciences. Ez új, korabeli, gyártó–fejlesztőrendszer kapcsolatot igazol: a Harris PLD-termékekhez a CUPL is támogatott fejlesztőeszköz volt, a PCAD Systems közreműködésével. A táblázat azonban nem nevezi meg a CUPL verzióját, nem sorolja fel a támogatott konkrét Harris típusokat, és nem közöl CUPL Device-tokeneket.

A Harris 1989-es *Products Guide* „CMOS Programmable Logic” része a HPL-16LC8 és HPL-16RC8 termékeket saját CMOS programozható logikai eszközként dokumentálja. A 16LC8-at 16L8, a 16RC8-at 16R8 architektúraként írja le. Ez megerősíti, hogy a Harris általános CUPL-támogatása és a jelöltként vizsgált 16LC8/16RC8 termékcsalád időben és gyártói szempontból összetartozó kontextusban létezett. A guide nem bizonyítja, hogy a CUPL 3.2 ezeket a modelleket támogatta, és nem kapcsolja őket a belső `p16p8h` tokenhez.

A B&C Microsystems 1992. július 20-i PROTÉUS 2.1f támogatási listája külön felsorolja a Harris 16LC8, 16LC8L, 16RC8 és 16RC8L modelleket. Ez programozói támogatási adat, nem compiler-bizonyíték; ugyanakkor megerősíti a két L-végű fizikai modell létezését. A Data I/O 1991-es Wall Chart korábban rögzített P16P8 device-file kódja továbbra sem azonos a CUPL32 belső azonosítójával.

### Értékelés a `p16p8h` tételre

- A Harris mint PLD-gyártó és a CUPL mint támogatott fejlesztőrendszer közötti kapcsolat 1987-ből igazolt.
- A Harris HPL-16LC8 és HPL-16RC8 termékcsalád 1989-ből igazolt.
- A 16LC8L és 16RC8L konkrét modellek 1992-es programozói támogatási listában szerepelnek.
- A CUPL32 `p16p8h` belső azonosító és a Harris 16LC8L/16RC8L közötti közvetlen kapcsolat továbbra sincs bizonyítva. A 1987-es táblázat nem nevez meg verziót vagy konkrét eszközt; a 1989-es Harris guide nem ad CUPL-tokeneket; a 1992-es lista programozói, nem fordítói támogatást rögzít.

Következésképpen a két Harris modell a külső jelöltfájlban marad. A jelöltek forrásjegyzéke és magyarázata bővült, de **új bizonyított megfeleltetés nem született; a nyitott azonosítók száma 21 marad**. A 310 soros fő eszközlista és annak fájlja változatlan.

### Források
- Computer History Museum, Dataquest, *Semiconductor User Information Service*, 1987. április, Table 4 „Programmable Logic Device Toolmaker Suppliers”, Harris Semiconductor sor: https://archive.computerhistory.org/resources/access/text/2013/04/102723435-05-01-acc.pdf (a dokumentum 5–6. nyomtatott oldala; PDF-ben a 199. oldal környéke).
- Harris Semiconductor, *A Short-Form Reference to Harris Semiconductor Products Guide ’89*, „CMOS Programmable Logic”, HPL-16LC8 és HPL-16RC8: https://ftpmirror.your.org/pub/misc/bitsavers/components/harris/1989_Harris_Products_Guide_89.pdf
- B&C Microsystems, *PROTÉUS Supported Programmable Devices*, 1992-07-20, Harris PALC-lista: https://manuals.plus/m/396fee0b0c545d6e7f4064292987ff76f51e58c1356ec967c43bcc8280f6fecc.pdf
- Data I/O, *1991 Wall Chart*, CMOS PLDs, 18. oldal – a P16P8 device-file kód és Harris modellek korábban rögzített, de nem CUPL32-tokenes kapcsolata.
