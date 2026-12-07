---
bron: https://github.com/dgreenheck/tidewater
datum: 2026-12-03
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist in real-time
soort: speelbare browsergame met open broncode (meetlat)
licentie: MIT (LICENSE-bestand in de repo); assets apart: CC0 (Freesound, Poly Haven, ambientCG), MIT (Rocketbox)
commercieel: ja (code); per asset nakijken
tags: [el-cartel, bron]
---

## Wat het is
Tidewater van Dan Greenheck (ook de maker van EZ-Tree) is een vissersspel in de browser op een tropisch eiland, met een eigen kleine WebGPU-motor in WGSL, zonder framework. De repo-omschrijving zegt dat het met Opus 5.5 gebouwd is. Nagekeken op GitHub: MIT, 1523 sterren, niet gearchiveerd, geen fork, aangemaakt 23-09-2026, laatste push 25-09-2026; speelbaar op https://dgreenheck.github.io/tidewater/.

## Waarom waardevol voor EL CARTEL
- Het is vandaag waarschijnlijk de hoogste lat voor precies ons decor: oceaan met FFT in vier cascades (Tessendorf), schuim, witte koppen, brekende golven die afhangen van de diepte, een ondiepwatersimulatie voor het water dat op het strand oploopt, caustics, refractie van de zeebodem, een split-beeld boven en onder water, volumetrische cumulus en cirrus met wolkschaduwen, atmosfeer (Hillaire 2020), nevel boven zee, en vegetatie met impostors en LOD-overgangen met dithering.
- Het toont dat één AI-gestuurde bouw dit niveau haalt, en hoe: per systeem een map (`src/ocean`, `src/sky`, `src/post`), URL-schakelaars (`?noClouds`, `?noCaustics`, `?noSim`, `?noVeg`) om elk effect apart uit te zetten en te meten, en een headless rooktest (`npm test`).
- `docs/PORTING.md` beschrijft de omzetting van een three.js/TSL-versie naar ruwe WebGPU, met een tabel die elk three/TSL-begrip koppelt aan het eigen motorbegrip. Dat is nuttige kennis als EL CARTEL ooit TSL-effecten wil herschrijven of begrijpen.
- De assets zijn netjes verantwoord (CREDITS.md per map): dezelfde bronnen die wij al goedkeurden (Poly Haven, Rocketbox, CC0-geluid van Freesound).

## Hoe te gebruiken
Als meetlat: speel het, zet effecten met de URL-schakelaars één voor één uit en vergelijk beeld en framerate met ons eiland. Leg schermbeelden naast de onze. De code is MIT, dus een techniek (bv. de shore-sim of de brekende golven) bestuderen en een eigen versie in three.js/TSL schrijven mag, met de copyrightregel als er code overgaat. Niet namaken als geheel: het is ruwe WGSL zonder three.js, dus 1-op-1 overnemen past niet in onze motor.

## Links
- Repo: https://github.com/dgreenheck/tidewater
- Speelbaar: https://dgreenheck.github.io/tidewater/
- Porting-notities: https://github.com/dgreenheck/tidewater/blob/main/docs/PORTING.md
- Credits: https://github.com/dgreenheck/tidewater/blob/main/CREDITS.md

## Onzeker
- Prestaties: de README mikt op 60 fps op 2560x1267 op een Apple M5 Pro en schaalt de resolutie dynamisch omlaag; de eerste lading compileert honderden shaders (een minuut of meer). Op een schoollaptop met geïntegreerde GPU niet gemeten, en waarschijnlijk te zwaar zonder flinke verlaging.
- De three.js/TSL-versie staat niet op `main` (PORTING.md verwijst naar een lokale map die niet publiek is); er is wel een tak `perf-and-reflections`, niet bekeken.
- `public/clouds/LICENSING.md` zegt dat die bestanden niet onder de "Three.js Sky Pro"-licentie vallen; dat wijst erop dat de wolkencode of -data uit een betaald pakket komt. Voor de wolken de herkomst nakijken voor je iets overneemt.
- Alleen 3 dagen commits in deze repo (een in één keer geplaatste versie); of hij verder onderhouden wordt, is onbekend.
