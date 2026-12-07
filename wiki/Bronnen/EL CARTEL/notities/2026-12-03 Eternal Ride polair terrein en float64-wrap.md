---
bron: https://discourse.threejs.org/t/eternal-ride-infinite-terrain-in-three-js-with-no-lod-no-seams/91868
datum: 2026-12-03
thema: 11 Indrukwekkende browsergames
soort: techniek
licentie: geen licentiebestand in de repo (README toont alleen een MIT-badge; de post noemt geen licentie)
commercieel: onbekend (code); techniek als idee vrij
tags: [el-cartel, bron]
---

## Wat het is
Een post op het three.js-forum (28 mei 2026) van red-reddington over "Eternal Ride": een motor die rijdt over oneindig terrein zonder LOD-naden. De demo is één HTML-bestand in de repo red-reddington/web-demos (map `eternal-ride`), gespiegeld van CodePen. De post legt de techniek uitgebreid uit.

## Waarom waardevol voor EL CARTEL
- Polair "waaier"-mesh: één wigvormig net rond de speler, in ringen en sectoren, met een machtscurve die punten dicht bij de speler samenbrengt en ver weg uitdunt. Dat is LOD zonder brokken en zonder naden, met constant geheugen (één geometrie). Bruikbaar als idee voor de oceaan rond de archipel, waar een vliegtuig tot aan de horizon kijkt.
- Float64-wrap: de CPU houdt de wereldpositie in float64 bij en geeft alleen een klein restje als uniform aan de GPU, zodat float32 niet gaat trillen. De post noemt dat float32 rond 1,2e7 eenheden meterprecisie verliest. Relevant zodra de wereld van EL CARTEL groot wordt (jitter van vliegtuig en camera ver van de oorsprong).
- Hoogte als functie die zowel in de shader als op de CPU draait, zodat botsing en beeld altijd overeenkomen.
- In de reacties wijst PavelBoytchev op een verwante aanpak met een Fermat-spiraal (continue LOD).

## Hoe te gebruiken
Alleen de techniek als meetlat en idee; de code niet kopiëren, want er staat geen licentiebestand in de repo. Voor eigen code: zelf schrijven op basis van de uitleg. Let op de grens: de aanpak vraagt periodieke, procedurele hoogte; onze eilanden zijn ontworpen, dus het past vooral voor zee en verre horizon, niet voor de eilanden zelf.

## Links
- Post: https://discourse.threejs.org/t/eternal-ride-infinite-terrain-in-three-js-with-no-lod-no-seams/91868
- Bron (één HTML-bestand): https://github.com/red-reddington/web-demos/tree/main/eternal-ride
- Demosite: https://red-reddington.github.io/web-demos/

## Onzeker
- Geen gemeten getallen in de post (geen fps, vertexaantal of zichtafstand), alleen "goede frametijden", ook op telefoons.
- Licentie onduidelijk: badge "MIT" in de README, maar geen LICENSE-bestand; vraag de maker voor je code overneemt.
- Repo: 8 sterren, laatste commit 25 september 2026.
