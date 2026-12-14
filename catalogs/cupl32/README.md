# CUPL 3.2 – támogatott eszközök

A lista kizárólag a repositoryban található `apps_extracted/CUPL/` könyvtár CUPL 3.2a adatbázisából készült.

## Elsődleges források

- `apps/CUPL.zip` – a tömörített CUPL 3.2 csomag.
- `apps_extracted/CUPL/CUPL.DL` – a CUPL eszközadatbázisa.
- `apps_extracted/CUPL/0.LST` – a CBLD által kiírt eszközjegyzék (Device, Rev, Pins, Fuses, Pterms).
- `apps_extracted/CUPL/BUILD.BAT`, `CUPL.BLD`, `BUILDSMT.BAT`, `SMT.BLD` – a könyvtár felépítésének forrásai.

## Lista értelmezése

- Egy sor egy egyedi CUPL belső eszközazonosítót jelent.
- A `p` kezdetű azonosítók típusneve PAL, a `g` kezdetűeké GAL előtaggal szerepel. A többi azonosítónál a forrásazonosító nagybetűs alakját használtam; ez nem gyártó- vagy rendelésikód-azonosítás.
- Az `lcc`, `mlcc` és `pga` végződésekből a csomagjelölést megtartottam, a `0.LST` lábszámával együtt.
- A többi eszköznél a `0.LST` csak a lábszámot adja meg; a tokformát nem. Ezért a tokozás mezőben „nincs megadva (N láb)” szerepel. DIP-tokot nem következtettem ki.
- A `virtual` bejegyzés kimaradt, mert nem fizikai programozható logikai eszköz.
- A `p1016et6` azonosító kétszer szerepel a nyers listában, azonos adatokkal; a végső jegyzékben egyszer szerepel.
- Fuse-, pterm- és OLMC-adatok, valamint rendelési kódok nem részei ennek a munkafázisnak.

## Kimenet

A `tamogatott_eszközök.tsv` 324 egyedi fizikai eszközazonosítót tartalmaz, három oszloppal: belső azonosító, típus, tokozás.
