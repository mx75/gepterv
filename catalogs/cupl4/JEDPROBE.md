# CUPL4 4.0a – JED eszközszintű előszűrés

## Futtatás

1. A fájlt másold a CUPL4 telepítési gyökérkönyvtárába, ahol a `CUPL.EXE`, a `CUPL.DL` és az `EXAMPLES\` könyvtár található.
2. DOS alatt futtasd: `JEDPROBE.BAT`.
3. Az eredményeket a `JEDTEST.LOG` és a `JEDRES\` könyvtár tartalmazza.

## Módszer

- A batch mind a 327 fizikai PLD-jelöltet megpróbálja lefordítani a CUPL4 saját példafájljainak egyikével.
- A 20 pin-es célokhoz az ADDER, a 24 pin-esekhez a COUNT8, a 28 pin-esekhez a CYP_CNT, a többi (40–100 pin, illetve LCC/PGA jelölésű) célhoz a COUNT13 példa szolgál sablonként.
- A parancssori célazonosító felülírja a példa `Device` fejlécét; a parancs a CUPL4 saját súgójában dokumentált `-j` JEDEC, `-l` listing és `-n` source-name opciókat használja.
- A JED és LST fájlok a célazonosítóval kerülnek a `JEDRES\` könyvtárba.
- A 40 pin feletti eszközök a 40 pin-es COUNT13 mintával csak előszűrésen mennek át; a sablon nem teljes pin-kiosztású teszt minden nagyobb célhoz.

## Az eredmények értelmezése

- **JED_FOUND:** pozitív bizonyíték, hogy a megadott CUPL4 környezet a célhoz JED fájlt hozott létre. A mentett LST-t is ellenőrizni kell, hogy ne maradjon benne végzetes hiba.
- **NO_JED_FILE + 0015cb:** a CUPL fitter kifejezetten közli, hogy az eszköz nincs teljesen támogatva.
- **NO_JED_FILE más hibával:** nem tekinthető automatikusan támogatáshiánynak; a minta pin-kiosztása vagy architektúrája lehet inkompatibilis. Ez feloldatlan eredmény.
- A script előszűrő, nem teljes körű végleges validátor: a különböző pin-kiosztású eszközöknél a sablonok miatt lehetnek hamis negatív eredmények.

## Fontos korlát

A jelenlegi elemző környezetben a 16 bites DOS-programok nem futtathatók. Ez a batch a CUPL4 eredeti DOS-környezetében történő futtatáshoz készült; a GitHub-katalógusban csak a teszteljárás és az eredményállományok előkészítését rögzíti.
