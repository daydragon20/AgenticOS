---
bron: https://github.com/isaac-mason/navcat
datum: 2026-12-04
thema: 4 Realistische mensen en menigtes op het web
soort: bibliotheek (navmesh bouwen en bevragen, crowd-API, three.js-hulpjes), zuiver JavaScript
licentie: MIT (LICENSE-bestand, copyright 2025 Isaac Mason)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
navcat is een navmesh-bibliotheek in gewoon JavaScript, zonder WebAssembly: een navmesh bouwen uit 3D-geometrie, paden zoeken, en via `navcat/blocks` een menigte-simulatie met uitwijken voor elkaar en voor muren. Er is een aparte ingang `navcat/three` met hulpjes en debugweergave voor three.js. Gecontroleerd op 4 december 2026: 311 sterren, niet gearchiveerd, npm-versie 0.4.1, laatste codecommits op 2 december 2026 (fixes in de three-hulpjes en de blocks).

Het is van dezelfde auteur als [[2026-12-03 recast-navigation-js navmesh en menigte-agents]]. Die notitie noemt navcat alleen als lichter alternatief. Deze notitie gaat over wat navcat **wel** kan en recast-navigation-js niet.

## Waarom waardevol voor EL CARTEL
Wat navcat toevoegt ten opzichte van de recast-notitie, volgens de vergelijking in de eigen README:
- **Off-mesh-verbindingen met animatiehaken in de crowd-API.** Een agent kan een sprong, een ladder of een overstap volgen, en jij beslist hoe hij die doorloopt (animatie afspelen, wachten, teleporteren). In een haven is dat precies wat je nodig hebt: van de kade op een boot stappen, een kadeladder op, over een loopplank. De recast-crowd heeft die haken niet.
- **Die verbindingen kun je tijdens het spel toevoegen en weghalen**, zonder tegels opnieuw te bouwen, en tussen willekeurige tegels. Een boot die aanmeert, krijgt een loopplank; vaart hij weg, dan verdwijnt die.
- **Eigen navmesh inladen.** Je kunt zelf gemaakte polygonen omzetten naar het navcat-formaat (er is een voorbeeld met een navmesh uit glTF). Dat past bij de keten Blender → glTF → [[2026-12-03 glTF-Validator als asset-poort]]: het loopvlak kan een gewone, gekeurde asset zijn.
- **De navmesh is gewone JSON**: opslaan, inladen en vergelijken in een test is eenvoudig (`JSON.stringify`). Geen `destroy()` en geen handmatig geheugenbeheer, wat een agent minder kansen geeft op lekken.
- **Zoekfilters zijn gewone JS-functies**: bijvoorbeeld "burgers mijden de afgezette kade" zonder kostentabellen.
- Geen WASM-start: de README noemt voor recast-navigation-js een asynchrone start van ongeveer 40 ms (gemeten op een M1 MacBook Pro).

## Hoe te gebruiken
- MIT: vrij te gebruiken, ook commercieel, met de copyrightregel. Als bibliotheek, en de crowd-code mag je volgens de README naar het eigen project kopiëren en aanpassen.
- Kies tussen de twee met een eigen meting, niet op de README. De eigen benchmarkrepo van de auteur geeft: bouwen 16,0 ms (navcat) tegen 6,4 ms (recast), één zoekvraag 0,018 ms tegen 0,008 ms. Recast is dus ruwweg twee keer sneller. Bak de navmesh per haven offline, dan telt het bouwverschil nauwelijks.
- Een eerlijke proef: één haven, dezelfde navmesh in beide, 50 agents, frametijd op een zwakke laptop, en de bundelgrootte na tree-shaking. Kies daarna één van de twee, niet allebei.
- Zoals bij recast: alleen voor lopen op oppervlakken, niet voor vliegtuigen of boten.

## Links
- Repo: https://github.com/isaac-mason/navcat
- Voorbeelden (crowd, stresstest, off-mesh-verbindingen, dynamische obstakels, navmesh uit glTF): https://navcat.dev/examples
- API-docs: https://navcat.dev/docs
- Benchmark tegen recast-navigation-js: https://github.com/isaac-mason/navcat-vs-recast-navigation-js-bench
- Verwant: [[2026-12-03 recast-navigation-js navmesh en menigte-agents]], [[2026-12-03 Yuka game-AI voor three.js]], [[2026-12-03 Horde octahedral impostor crowd]]

## Onzeker
- Niets uitgevoerd. De vergelijking komt van de auteur van beide bibliotheken; die is eerlijk over waar recast sneller is, maar blijft één bron.
- De benchmarkrepo heeft geen LICENSE-bestand, noemt geen hardware en is sinds november 2025 niet bijgewerkt. Navcat is sindsdien veranderd, dus de cijfers kunnen verouderd zijn.
- Versie 0.x: de API kan nog breken. Pin een versie.
- Hoeveel agents de crowd op een schoollaptop aankan, staat nergens. De stresstest-demo moet je zelf meten.
