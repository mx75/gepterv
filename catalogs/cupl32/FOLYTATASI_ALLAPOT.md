# CUPL 3.2 – folytatási állapotlap

**Befagyasztási státusz: 2026-12-14 – a kutatás felfüggesztve, nem véglegesen lezárva.**

Ez a dokumentum önálló, dátumozott pillanatfelvétel. A CUPL32 eszközlista és a hozzá tartozó táblázatok ettől a dokumentumtól független, külön fájlokban maradnak elérhetők. A későbbi összefésüléshez azokat változatlanul meg kell őrizni; ez az állapotlap nem helyettesíti és nem írja át őket.

## 1. Cél és munkakör

A feldolgozás kizárólag a repository `apps/CUPL.zip` állományából kibontott `apps_extracted/CUPL/` alatti eredeti **CUPL 3.2 DOS** fejlesztőkörnyezetre vonatkozik. A cél azoknak a fizikai PLD/CPLD/programmable-logic eszközöknek a rögzítése, amelyekre ez a környezet ténylegesen JEDEC/JED kimenetet tud készíteni.

A jelenlegi fázis tárgya:
- a CUPL belső eszközazonosítói;
- az ezekhez közvetlenül vagy kellő bizonyítékkal kapcsolható típusnevek;
- a forrásban explicit módon megadott tokozási információ.

**Most nem feladat:** pterm, fuse/fusemap, OLMC, belső logikai felépítés, illetve rendelési kód/OPN feldolgozása. Ezek csak az összes fejlesztőkörnyezet eszközlistájának feldolgozása után következhetnek.

Kizárások: PROM/EPROM, soros memória, TTL és a nem fizikai „virtual” célok. A tokozás nem következtethető ki pusztán a lábszámból; csak explicit tokjelölés vehető fel. A PAL/GAL elnevezés sem állapítható meg pusztán a belső azonosító első betűjéből.

## 2. A fő eszközlista önálló megőrzése

A fő lista önállóan használható és később más fejlesztőkörnyezetek listáival összefésülhető:

- **Fájl:** `catalogs/cupl32/tamogatott_eszközök.tsv`
- **Adat:** 310 fizikai célazonosító, 3 oszlop: belső azonosító, típus, tokozás.
- **SHA:** `787916a8584aec75c5276c5e6dac1e0a955f580b`
- **Közvetlen GitHub-elérés:** [tamogatott_eszközök.tsv](https://github.com/mx75/gepterv/blob/main/catalogs/cupl32/tamogatott_eszk%C3%B6z%C3%B6k.tsv)

A lista nem függ a gyártói aliasoktól, a bizonyítékfájloktól vagy ettől az állapotlaptól. A későbbi összefésülés alapjaként a 310 belső azonosítót kell megtartani; az alias- és bizonyítékfájlok külön rétegként kapcsolhatók hozzájuk. **A fő TSV-t nem szabad törölni, átnevezni vagy az állapotlapba beolvasztani.**

## 3. Rögzített eredmények és fájlállapotok

A hét ellenőrzött fájl állapota a befagyasztáskor:

| Fájl | Tartalom | Adatsor / azonosító | Git blob SHA |
|---|---|---:|---|
| `tamogatott_eszközök.tsv` | Fő, önálló céljegyzék | 310 sor / 310 ID | `787916a8584aec75c5276c5e6dac1e0a955f580b` |
| `gyartoi_tipusnevek.tsv` | CUPLC.EXE és MCUPL.EXE alapján közvetlenül megfeleltetett gyártói nevek | 182 sor / 45 ID | `3b3d8832f463467653d9f72831459b3f96a582e8` |
| `gyartoi_tipusnevek_jeloltek.tsv` | MCUPL-eredetű, belső közvetlen pár nélküli jelöltek | 171 sor / 115 ID | `c583f1559b3f2c138af8b1574202931367e0fe8a` |
| `gyartoi_tipusnevek_kulso_bizonyitek.tsv` | Külső dokumentummal bizonyított kapcsolatok | 42 sor / 29 ID | `4cf397e04668f526c1f8f20e84c4166fc5814707` |
| `gyartoi_tipusnevek_kulso_jeloltek.tsv` | Külső forrásokból származó, de nem bizonyított jelöltek | 33 sor / 29 ID | `c5473734014a13a387d19362361a00a2ec72c80c` |
| `README.md` | Módszertan, értelmezés, forrásösszefoglaló | dokumentáció | `662f03fc42dd50088b3e21adda72c19f544ee9ec` |
| `KUTATASI_NAPLO.md` | Részletes kutatási és ellenőrzési nyomkövetés, 40 fejezet | dokumentáció | `9d896be6058a2e15b839bf1540187024b824c112` |

A fenti SHA-k a befagyasztáskor visszaolvasott Git blob azonosítók. Ha a későbbi munka során valamelyik fájl változik, az új SHA-t és a változás okát külön rögzíteni kell; a táblázat itt a 2026-12-14-i állapotot őrzi.

### 3.1. Fő lista

A `0.LST` 326 előfordulást, 325 különböző belső azonosítót tartalmaz; a `p1016et6` ismétlődése azonos tartalmú. A hét ARC archívum teljes dekódolása és ellenőrzése a listával egyező eredményt adott. A `virtual` nem fizikai cél, 14 `ra...` PROM-azonosító kizárásra került. Így maradt 310 fizikai PLD-célazonosító.

A `CQRG.DOC` bizonyítja, hogy a CUPL a JEDEC download fájlt `.JED` kiterjesztéssel, fuse-adatokkal és opcionális tesztvektorokkal állítja elő.

### 3.2. Könyvtár és segédprogramok

A CBLD 3.2a a CUPL eszközkönyvtár-kezelő program. A `BUILD.BAT` a `CUPL.BLD`, a `BUILDSMT.BAT` az `SMT.BLD` könyvtárleírást használja. A CBLD kapcsolói között a `-b` build, a `-t` tartalomlista, a `-l` részletes lista, a `-e` érvényes kiterjesztések, a `-m` makrók/pin szerinti nézet, a `-u` könyvtárválasztás. A `-e` változó-feature lista, nem tokozásbővítmény. A belső pterm/OLMC irányú kapcsolók vizsgálata későbbi fázis.

A CUPLC.EXE 46 párrekordjából 45 különböző belső ID-hez készült közvetlen ID–típusnév crosswalk; a `p32vx10` duplikált rekord. A CUPLA/B/M/X programokban nem találtunk hasonló szomszédos ID–név táblát. A CUPL.DL belső azonosítókat tartalmaz, de olvasható aliasokat nem.

Az MCUPL.EXE-ből 375 gyártó/modell rekord és 327 különböző modellnév nyerhető ki; ezek nem mind PLD-k. Az MCUPL rekordok nem tartalmaznak közvetlen CUPL belső ID-t, ezért csak megfelelő CUPLC-horgonnyal vagy külön bizonyítékkal lehet megfeleltetni őket.

## 4. A 46 eredeti nyitott azonosító és a jelenlegi 21-es nyitott halmaz

Az eredeti, vizsgálatra kijelölt 46 azonosító:

`ep312`, `ep324`, `f100`, `f103`, `f151`, `f155`, `f157`, `f159`, `f161`, `f162`, `f163`, `f16v8`, `f16v8d`, `f16v8s`, `f179`, `f18v8z`, `f18v8zd`, `f18v8zs`, `f20v8`, `f20v8d`, `f20v8s`, `f22v8z`, `f22v8zd`, `f22v8zs`, `f405`, `g16v8ma`, `g16v8ms`, `g16v8s`, `g16z8ma`, `g16z8ms`, `g16z8s`, `g20v8ma`, `g20v8ms`, `g20v8s`, `p10p8v`, `p12p6v`, `p14p4v`, `p16p2v`, `p16p8h`, `p16p8v`, `p16rp4v`, `p16rp6v`, `p16rp8v`, `p64r32pga`, `pa7024`.

Ebből 25 azonosítóhoz született legalább egy bizonyított külső megfeleltetés; 21 maradt aktívan nyitott. A 21-es halmaz:

`f16v8`, `f16v8d`, `f16v8s`, `f20v8`, `f20v8d`, `f20v8s`, `f22v8z`, `f22v8zd`, `f22v8zs`, `f405`, `g20v8s`, `p10p8v`, `p12p6v`, `p14p4v`, `p16p2v`, `p16p8h`, `p16p8v`, `p16rp4v`, `p16rp6v`, `p16rp8v`, `pa7024`.

A 21 nyitottból 20-hoz tartozik legalább egy külső jelöltrekord; `p12p6v` az egyetlen jelölt nélküli azonosító. A jelölt megléte nem jelenti a megfeleltetés bizonyítottságát.

## 5. A 21 nyitott azonosító egyenkénti állapota

Az alábbiak a következő folytatás kiindulópontjai, nem új bizonyítások. A részletes keresési nyomokat a `KUTATASI_NAPLO.md` 27–40. fejezete tartalmazza; az egyes azonosítókhoz tartozó külső jelölteket a `gyartoi_tipusnevek_kulso_jeloltek.tsv` tárolja.

| Belső ID | Jelenlegi külső jelölt / eddigi eredmény | Miért nyitott? |
|---|---|---|
| `f16v8` | Philips/Signetics PLC16V8 | A Signetics 1989 kézikönyv az eszközt dokumentálja, de a vonatkozó részek AMAZE/SimPal környezethez tartoznak; CUPL32-token crosswalk nincs. |
| `f16v8d` | Philips/Signetics PLC16V8 | Ugyanaz a családszintű kapcsolat; a D módvégződés és a belső token pontos gyártói megfeleltetése nem igazolt. |
| `f16v8s` | Philips/Signetics PLC16V8 | Ugyanaz; a Signetics forrás nem bizonyít CUPL32-es belsőazonosító-kapcsolatot. |
| `f20v8` | Philips/Signetics PLC20V8 | A gyártói eszköz léte ismert, de a kézikönyvi compiler-hivatkozás nem CUPL32; exact token-crosswalk nincs. |
| `f20v8d` | Philips/Signetics PLC20V8 | A D módváltozat CUPL32-beli belső tokenje nincs gyártói forrással összekötve. |
| `f20v8s` | Philips/Signetics PLC20V8 | Az S módváltozat családszintű jelölt; közvetlen tokenbizonyíték nincs. |
| `f22v8z` | Philips/Signetics PLC22V8Z | A család dokumentált, de a talált programozói listák nem bizonyítják a CUPL32 belső tokent. |
| `f22v8zd` | Philips/Signetics PLC22V8Z | A D módvégződés és a belső token közötti kapcsolat nem igazolt. |
| `f22v8zs` | Philips/Signetics PLC22V8Z | Az S módváltozat családszintű jelölt; CUPL32 crosswalk nincs. |
| `f405` | Philips PLUS405; Signetics PLS405 | A PLUS405 adatlapok CUPL-támogatást is említenek, de nem mutatják a CUPL32 `f405` Device-tokenjét. A Philips 1996-os dokumentációja későbbi és nem oldja fel a tokenkapcsolatot. |
| `g20v8s` | Lattice GAL20V8A/B (jelölt) | A Lattice 1991-es táblázatban `G20V8AS` szerepel; ez nem azonos bizonyítottan a CUPL32 `g20v8s` tokennel. Az Atmel ATF20V8B-jelöltet a módnév-ellenőrzés miatt visszavontuk. |
| `p10p8v` | VLSI P10P8 | A Data I/O 1991 Wall Chart VLSI eszközként és device-file kódként mutatja a P10P8-at, de a forrás ABEL oszlopában szerepel a 3.2-es verzió; a CUPL32 belső token végén lévő `v` jelentése nem bizonyított. |
| `p12p6v` | **Nincs jelenlegi külső jelölt.** | Célzott `P12P6V`, `P12P6`, `Device p12p6v` keresések nem találtak CUPL 3.2/3.2a/3.2b forrást. Az általános PAL12P6 dokumentáció, a későbbi ABEL-eszközlista és a GAL16V8 PAL12P6-funkcionális emulációja nem CUPL32-bizonyíték. |
| `p14p4v` | VLSI P14P4 | A Data I/O 1991 táblázat VLSI P14P4 eszközt mutat, de nem CUPL32-tokenkapcsolatot; a `v` végződés értelmezése nyitott. |
| `p16p2v` | VLSI P16P2 | A Data I/O táblázat családszintű támpont, de ABEL-oszlopos verzióadat; CUPL32 crosswalk nincs. |
| `p16p8h` | Harris 16LC8L és 16RC8L | A Harris modellek családszintű jelöltek; a `p16p8h` belső token és a két gyártói típus kapcsolata nem bizonyított. |
| `p16p8v` | VLSI P16P8 | A Data I/O táblázat VLSI P16P8-at jelez, de nem ad CUPL32 belső token-kereszttáblát; a `v` végződés nyitott. |
| `p16rp4v` | VLSI P16RP4 | A Data I/O táblázatból származó VLSI-jelölt; a CUPL32-token és a device-file kód kapcsolata nincs bizonyítva. |
| `p16rp6v` | VLSI P16RP6 | Ugyanaz a bizonyítási hiány: gyártói családjelölt van, közvetlen CUPL32 crosswalk nincs. |
| `p16rp8v` | VLSI P16RP8 | Ugyanaz; a belső token végződése és a külső device-file kód kapcsolata nem igazolt. |
| `pa7024` | ICT PA7024 (verzióhoz kötött jelölt) | Az ICT CUPL-to-PEEL Advanced Fitter v2.0 PA7024/PA7128/PA7140 támogatása CUPL 4.4 vagy újabb környezethez tartozik; nem bizonyít CUPL32-támogatást. |

### 5.1. Különösen fontos verzióhatárok és visszavonások

- A Bissland 1996-os doktori értekezésben talált CUPL 3.2b JEDEC-fejléc `Device f155` értéket tartalmaz, és a szöveg a 82S155 típust nevezi meg. Ez az `f155`-öt bizonyította, de nem bizonyítja automatikusan a többi `f...` tokent.
- Az US Patent 5530483A CUPL 3.2a JEDEC-példája `p22v10` és `v750` célokat tartalmaz. A V750-höz talált Atmel dokumentumok külön, 3.2a verzióhatárhoz kötött eredmények; a V750 nem szerepel a 310-es fő listában szereplő belső azonosítóként, ezért nem szabad utólag belekeverni.
- Az ICT PA7024-es fitter és a SGS-Thomson GAL6001 példa későbbi CUPL 4.4+, illetve CUPL 4.0a verzióból származik; ezek nem CUPL32-bizonyítékok.
- A WinCUPL 5.0 dokumentáció, a későbbi ABEL-listák, illetve más fejlesztőkörnyezetek eszközlistái nem használhatók a CUPL32-es támogatás közvetlen bizonyítékaként.
- A Lattice 1991-es compiler-support mátrixa a GAL18V10, GAL20RA10, GAL22V10/B, GAL26CV12 és GAL6001 családok CUPL-támogatását jelzi. Ez a fő lista belső jelöltjeihez hasznos gyártói támpont, de önmagában nem belső token-crosswalk.
- A `g6001` → SGS-Thomson GAL6001 sor külön jelölt, mert a forrás CUPL 4.0a példa, nem a repo CUPL 3.2 környezete.
- A Signetics PLC16V8/PLC20V8/PLC22V8Z jelölteket nem szabad bizonyítottnak tekinteni: a talált kézikönyvi részek AMAZE/SimPal környezethez kötődnek.
- A Data I/O Wall Chart VLSI/Harris sorai jelöltek; a 3.2-es verzióhivatkozás ABEL oszlopban szerepel, ezért nem CUPL32-bizonyíték.
- Az Atmel F16V8/F20V8 jelöltek, valamint a `g20v8s` → ATF20V8B megfeleltetés visszavonásra került: a gyártói módnevek nem támasztják alá ezeket a kapcsolatokat.

## 6. Módszertani invariánsok a folytatáshoz

1. **A fő 310 soros TSV az önálló alaplista.** Az aliasok és a bizonyítékok hozzákapcsolható kiegészítő rétegek, nem a fő lista helyettesítői.
2. **Jelölt ≠ bizonyított.** Külső gyártói családtámogatás, hasonló név, azonos architektúra vagy más eszközön való funkcionális emuláció önmagában nem bizonyít CUPL32 belső ID–gyártói típus kapcsolatot.
3. **Verziók nem keverhetők.** CUPL 3.2, 3.2a, 3.2b, CUPL 4.0a, CUPL 4.4+ és WinCUPL 5.0 külön verzióhatárok. Későbbi verzióból származó találat legfeljebb külön jelölt vagy verzióközi megjegyzés lehet.
4. **Nincs találgatás a tokozásról.** Csak a forrás által explicit módon megadott DIP/PLCC/LCC/MLCC/PGA stb. jelölés vehető fel; a lábszám nem elég.
5. **Nincs most pterm/fuse/OLMC vagy OPN/order-code munka.** Ezek a későbbi, külön fázisok.
6. **Lezárt vizsgálatot nem kell újrakezdeni.** Csak új, konkrét, elsődleges és az adott verzióhoz releváns forrás indokolhat újranyitást.
7. **Más fejlesztőkörnyezet nem kerülhet a CUPL32-listába.** A CUPL4, ABEL, PALASM, LinCUPL stb. saját, külön munkafolyamat és külön eszközlista.

## 7. A kutatás folytatásának feltételei és irányai

A CUPL32-kutatás alapértelmezés szerint felfüggesztett. Folytatni akkor célszerű, ha a többi repositoryban lévő fejlesztőkörnyezet eszközlistája is feldolgozásra került, vagy külön kérés érkezik a CUPL32 nyitott tételeinek folytatására.

A folytatáskor kizárólag a 21 nyitott azonosítóra érdemes koncentrálni. Hasznos új bizonyíték lehet:
- az exact belső tokenre (`Device f16v8`, `Device p10p8v` stb.) hivatkozó, korabeli CUPL 3.2/3.2a/3.2b dokumentum;
- az eredeti archívumokhoz vagy könyvtárverziókhoz tartozó, verzióazonosítóval ellátott eszközkereszttábla;
- 1985–1993 közötti gyártói kézikönyv vagy fejlesztői kézikönyv, amely egyértelműen CUPL 3.2-höz rendeli a belső tokent és a fizikai típust;
- CUPL32-es JEDEC-fejléc, fordítási napló vagy projektpélda, amelyben a belső Device-azonosító és a fizikai gyártói típus együtt szerepel.

A korábban elvégzett exact-token kereséseket nem kell változatlan keresőkifejezésekkel ismételni. Új keresés csak új forrástípus, új archívum vagy új, ellenőrizhető nyom alapján indokolt.

## 8. Befagyasztási nyilatkozat

**2026-12-14-én a CUPL32 eszközlista és a kapcsolódó gyártói megfeleltetési rétegek pillanatfelvétele rögzítve. A kutatás felfüggesztve, nem véglegesen lezárva.**

A fő eszközlista és a kiegészítő táblák külön fájlokban, önállóan elérhetők maradnak. Későbbi összefésüléskor a 310-es fő lista változatlan azonosító-készlete szolgáljon alapul; a gyártói aliasok, bizonyított kapcsolatok és jelöltek külön rétegként kapcsolhatók hozzá. E dokumentum a folytatáshoz szükséges állapotot és a már elvégzett munka határait őrzi.
