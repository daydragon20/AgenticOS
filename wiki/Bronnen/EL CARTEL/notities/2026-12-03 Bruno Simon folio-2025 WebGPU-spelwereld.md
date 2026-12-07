---
bron: https://github.com/brunosimon/folio-2025
datum: 2026-12-03
thema: 11 Indrukwekkende browsergames
soort: open-source browsergame (portfolio als speelbare wereld)
licentie: code MIT (license.md); package.json zegt "ISC" maar het licentiebestand is MIT; muziek in static/sounds/musics CC0; overige geluiden en modellen zonder eigen licentie
commercieel: ja voor de code; geluidseffecten en modellen: nee/onbekend
tags: [el-cartel, bron]
---

## Wat het is
Het portfolio van Bruno Simon (bekend van three.js Journey) uit 2025: een kleine open wereld waarin je met een autootje rijdt, gebouwd met three.js WebGPU (`three/webgpu`, TSL) en Rapier voor de fysica. De volledige broncode staat open; 2.095 sterren, laatste commit op `main` 4 november 2026 (afhankelijkheden bijgewerkt, Rapier bewust niet "wegens een sleep-bug").

## Waarom waardevol voor EL CARTEL
- **Volgorde van de gameloop als lijst**: de README zet elk systeem in een genummerde stap met zijn afhankelijkheden (invoer, speler vóór fysica, fysica, voertuig na fysica, camera, dan dag/jaarcyclus, weer, wind, licht, gras, water, geluid, rendering, monitoring). Een duidelijke meetlat voor hoe je tientallen systemen in een vaste volgorde laat lopen zonder chaos.
- **Dag- en weercyclus als data**: `DayCycles.js` heeft vier presets (dag, schemer, nacht, dageraad) met lichtkleur, schaduwkleur, mistkleuren en mistafstanden, en een cyclus van 4 minuten met keyframes. Het weer leest de dag- en jaarcyclus, wind leest het weer, gras en bladeren lezen de wind.
- **Assetpijplijn**: Blender-export zonder compressie, daarna één script dat glb-texturen en losse texturen naar KTX2 (ETC1S) omzet en UI-beelden naar WebP, met glTF-Transform en KTX-Software.
- **Geluid**: Howler.js met groepen en "speel een willekeurige volgende, niet dezelfde"-logica tegen herhaling.
- Laat zien wat een ervaren three.js-maker vandaag als "best" in de browser neerzet, met WebGPU en een voertuig op Rapier.

## Hoe te gebruiken
Code (MIT) mag gelezen en, met de licentietekst, gebruikt worden; nuttigst als meetlat voor structuur (lusvolgorde, cycli als data, compressiescript). Niet overnemen: de stijl (gestileerd, pastel, cartoon) past niet bij een realistische tropische archipel, en de geluidseffecten in `static/sounds` hebben bestandsnamen van commerciële bibliotheken zonder licentie in de repo: niet gebruiken. Alleen de muziekmap heeft een CC0-bestand. Modellen in `static/` hebben geen aparte licentie; niet hergebruiken.

## Links
- Repo: https://github.com/brunosimon/folio-2025
- Live: https://bruno-simon.com
- Verwant in de notities: Rapier DynamicRayCastVehicleController, meshoptimizer en gltfpack, Slow Roads web.dev case study

## Onzeker
- De kwaliteitsregeling is eenvoudig: twee niveaus, gekozen op basis van de user-agent (mobiel = laag). Geen meting op zwakke laptops gevonden.
- Geen prestatiecijfers in de repo; de site niet zelf gemeten.
- Rapier is vastgezet op een oudere versie wegens een bug; welke precies, staat alleen in de commitboodschap.
