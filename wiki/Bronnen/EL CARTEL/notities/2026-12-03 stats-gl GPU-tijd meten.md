---
bron: https://github.com/RenaudRohlinger/stats-gl
datum: 2026-12-03
thema: 9 Prestaties op zwakke laptops
soort: bibliotheek (profiling)
licentie: MIT volgens package.json; geen LICENSE-bestand in de repo
commercieel: ja (met kanttekening)
tags: [el-cartel, bron]
---

## Wat het is
Een prestatiepaneel voor WebGL2 en WebGPU, van Renaud Rohlinger (pmndrs-kring), dat fps, CPU-tijd en GPU-tijd per frame toont. Het werkt met three.js (WebGLRenderer en WebGPURenderer), met kale WebGPU via timestamp-queries, in een Web Worker met OffscreenCanvas, en via `<StatsGl />` in drei. Versie 4.2.3, laatste push 10-07-2026, 288 sterren, met een livedemo.

## Waarom waardevol voor EL CARTEL
- Het oude `stats.js` toont alleen fps; op een schoollaptop wil je weten of de GPU (schaduwen, water, wolken) of de CPU (draw calls, fysica) de rem is. stats-gl splitst dat.
- GPU- en compute-tijd apart (`trackCPT`) helpt bij WebGPU-effecten zoals de al goedgekeurde wolken.
- Klein en bedoeld om aan en uit te zetten: past bij een verborgen debugpaneel en bij geautomatiseerde metingen van een kwaliteitsregelaar.

## Hoe te gebruiken
Als meetinstrument tijdens het bouwen en het testen op schoollaptops; niet nodig in de speelversie. Licentie: package.json en npm zeggen MIT, maar er is geen LICENSE-bestand met de volledige tekst; bij opname in het spel de bron noemen en de MIT-tekst zelf meeleveren.

## Links
- Repo: https://github.com/RenaudRohlinger/stats-gl
- Livedemo: https://stats.renaudrohlinger.com/ (gaf HTTP 200)
- npm: `stats-gl`

## Onzeker
- GPU-tijd vraagt een timer-query-extensie. Die ontbreekt vaak (Safari alleen met een vlag, volgens de README); of ze op Chromebooks en Intel-schoollaptops beschikbaar is, is niet getest. Dan valt het terug op CPU en fps.
- Geen LICENSE-bestand: juridisch is "MIT in package.json" gangbaar maar zwakker dan een licentiebestand.
- Vijf maanden geen push; voor een klein meethulpmiddel geen probleem, maar te volgen bij nieuwe three.js-versies.
