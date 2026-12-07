---
bron: https://github.com/axieyangb/world-explorer
datum: 2026-12-03
thema: three.js lichten/nacht/clustered lighting
soort: voorbeeld
licentie: code MIT (LICENSE gelezen); kaartbestanden in data/ zijn OpenStreetMap onder ODbL; foto's en gevelbeelden komen deels van Wikimedia Commons (licentie per beeld niet nagegaan)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een open-wereld in de browser die echte kaartdata (OpenStreetMap-tegels en hoogtedata) tot een draaiende planeet maakt, met rijden, lopen, vliegen en varen, gebouwd op three.js r161 (meegeleverd bestand heeft REVISION 161). Jong en groot: repo aangemaakt 2026-10-25, 338 commits, laatste push 2026-11-25, 12 sterren, MIT. De README is reclameachtig; waardevol is de code, niet de beloftes.

## Waarom waardevol voor EL CARTEL
- `src/features/night_lights.js`: nachtverlichting zonder één three.js-licht per lamp. Elk frame (op telefoons om het andere frame) worden lichtvlekken in een kleine rendertarget getekend, die zo'n 0,9 tot 1,3 km rond de camera dekt (kleiner op telefoons). Straatlampen hergebruiken de instances die er al zijn, winkelramen, koplampen, achterlichten en stoplichten komen erbij. De grondmaterialen lezen die kaart en tellen er licht bij op, verder weg valt een gemiddelde gloed in. Dat is een lichte werkwijze voor veel lampjes op een eilandenwereld waar de grond de meeste verlichting krijgt.
- `src/features/quality.js`: een frametijd-regelaar met drie niveaus. Boven ongeveer 17,8 ms gemiddeld (onder ~56 fps) gedurende 0,85 s gaat de renderresolutie en de detailafstand stap voor stap omlaag; onder 14,8 ms gedurende 3 s weer omhoog. Telefoons starten op Laag. De getallen zijn concreet en kunnen als startpunt voor onze meting dienen.
- Daarnaast een wereldkaartvenster (`src/map_modal.js`, toets M) om te teleporteren, relevant voor thema 1.

## Hoe te gebruiken
MIT voor de code: lezen en hergebruiken mag met behoud van de licentie. Hier is het een meetlat: leg hun lichtkaart naast wat wij met clustered lighting of lampsprites doen, en leg hun regelaardrempels naast onze eigen metingen. Niet namaken: de lichtkaart is voor een stad op de grond ontworpen, wij vliegen over water en eilanden. Gegevens uit `data/` en beelden hebben eigen voorwaarden (ODbL, Commons) en gaan niet mee.

## Links
- Repo: https://github.com/axieyangb/world-explorer
- Demo: https://axieyangb.github.io/world-explorer/
- Nachtlichten: https://github.com/axieyangb/world-explorer/blob/main/src/features/night_lights.js
- Regelaar: https://github.com/axieyangb/world-explorer/blob/main/src/features/quality.js

## Onzeker
- Ik heb de demo niet gespeeld en geen eigen frametijd gemeten; de "60 fps" in de README is een eigen claim.
- De meeste claims in de README (599 klassen, 42 gevellagen, 15-hoeks lidar, enzovoort) heb ik niet nagelopen. Het ziet eruit als snel, groot en waarschijnlijk door een AI ondersteund gebouwd werk: veel functies, weinig onafhankelijke toetsing.
- Eén auteur, vijf weken oud, 12 sterren; of het onderhouden blijft is onbekend.
- Het is een enkel groot bestand plus honderden modules; de leesbaarheid buiten de twee genoemde bestanden is niet beoordeeld.
