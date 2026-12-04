# ABEL5 PLD target- és rendelésikód-katalógus

Ez a könyvtár az `apps_extracted/ABEL/` alatt található ABEL5 fejlesztőkörnyezet statikus vizsgálatának eredményeit rögzíti.

## Dokumentumok

- [Katalógus és target-állapot](CATALOG.md) – az ABEL5 EDU által saját adatbázisban felsorolt eszközök, gyártói megfeleltetések, rendelési kódok és bizonytalanságok.
- [Targetkutatási státusz](TARGET_STATUS.md) – rövid nyilvántartás arról, mely targeteket dolgoztuk már fel, és mi maradt nyitva.
- [Bizonyítékjegyzék és handoff](EVIDENCE_HANDOFF.md) – belső fájlok, fordítási lánc, források, kizárások és nyitott ellenőrzések.

## Hatókör

Csak olyan fizikai PLD/CPLD eszközök kerülnek a megerősített ABEL5 targetlistába, amelyekhez az ABEL5 telepített környezetében konkrét targetrekord tartozik. Más ABEL-verziók targetjei, példákban előforduló, de ABEL5 EDU adatbázisában nem szereplő eszköznevek, illetve a FUSEASM/JEDSIM széles legacy stringlistái önmagukban nem elegendők a felvételhez.

A statikus forrásvizsgálat **nem azonos** a futtatott JEDEC-generálási próbával. Az ABEL5 runtime/JED teszt jelenleg nyitott.

## Állapot

A dokumentáció 2026-12-04-i kutatási állapotot rögzít. A bizonyítékok erősségét és a nyitott kérdéseket külön jelöljük; a bizonytalan rendelési kódokat nem emeljük megerősített státuszba.
