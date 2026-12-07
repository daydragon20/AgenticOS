---
bron: https://gitlab.com/flightgear/fgdata/-/tree/next/Nasal/canvas
datum: 2026-12-05
thema: 1 Kaart en minimap
soort: open simulator (broncode van een kaartraamwerk)
licentie: GPL-2.0 (LICENSE.md in de wortel van fgdata nagekeken)
commercieel: nee (GPL-code mag niet in een gesloten spel; alleen de opbouw als meetlat)
tags: [el-cartel, bron]
---

## Wat het is
MapStructure is het raamwerk waarmee FlightGear bewegende kaarten in de cockpit tekent: de navigatieschermen van een Boeing, Airbus of Garmin G1000, maar ook de kaart in het menu. Het staat als Nasal-code in `fgdata` (`Nasal/canvas/MapStructure*` en `Nasal/canvas/map/`). De wiki gaf 403; ik heb de broncode via de GitLab-API gelezen. Het wordt nu actief herschreven: laatste commits 23 en 24 november 2026 ("Refactor and improve map controllers", MapStructure opgesplitst in losse klassebestanden).

## Waarom waardevol voor EL CARTEL
- Een duidelijke opbouw voor een cockpitkaart: elke soort ding op de kaart is een **laag** met twee helften. Een *lcontroller* zoekt wat er binnen bereik van het vliegtuig ligt (bv. `SEA.lcontroller.nas`: zoekopdracht `seaport`, standaard tot 500 zeemijl en hoogstens 50 items), en een *symbol*-bestand tekent één item. Daarnaast zijn er kaartcontrollers voor "waar staat de kaart": `AircraftPos.controller` (volgt het toestel) en `StaticPos.controller` (vaste plek). Zo blijft "wat tonen" los van "hoe tekenen".
- De lagenlijst is een kant-en-klare checklist voor wat een vrachtpiloot op zijn scherm wil: luchthavens (APT), landingsbanen, **watervliegvelden** (`RWY_SEA`, `TWR_SEA`, `SEA`), helipads, route en waypoints (RTE, WPT), het eigen spoor (TRK), koers (HDG), verkeer (TFC), weer (WXR), een raster (GRID) en een hoogteprofiel langs de route (`ALT-profile`, `RWY-profile`).
- Een **symbolencache** (`MapStructure/Cache/SymbolCache.nas`): elk symbool wordt één keer in een textuuratlas getekend, en de kaart toont alleen lichte beeldjes die naar een stukje van die atlas wijzen. De code zegt dat dit draw calls en CPU-werk flink verlaagt. Voor three.js betekent dat: kaartpictogrammen als één atlas plus instancing, niet één mesh of canvas per icoon.
- Dezelfde lagen krijgen per toesteltype een andere stijl (`VOR-airbus`, `VOR-g1000`, `navdisplay.styles.nas`). Bruikbaar als het spel later meerdere toestellen met elk hun eigen scherm krijgt.

## Hoe te gebruiken
GPL-2.0: geen regel code overnemen. Neem alleen de structuur als meetlat: (1) per kaartlaag een zoeker met een bereik en een maximum aantal items, (2) een aparte tekenfunctie per symbool, (3) één symbolenatlas, (4) een kaartcontroller die de kaart aan het toestel of aan een vaste plek hangt. Leg een eigen ontwerp van de cockpit-GPS hiernaast en kijk welke lagen ontbreken. De symbolen zelf (echte luchtvaartkaartsymbolen) hoeven niet in de stijl van het spel te passen.

## Links
- Broncode: https://gitlab.com/flightgear/fgdata/-/tree/next/Nasal/canvas (mappen `MapStructure/` en `map/`)
- Symbolencache: https://gitlab.com/flightgear/fgdata/-/blob/next/Nasal/canvas/MapStructure/Cache/SymbolCache.nas
- Wiki (gaf 403 aan WebFetch en curl): https://wiki.flightgear.org/Canvas_MapStructure
- Verwant: [[notities/2026-12-03 Gitlantis minimap en kompas]], [[notities/2026-12-03 Pelorus Nav zeekaart per zoomniveau]], [[notities/2026-12-03 supercluster kaartpunten per zoomniveau]], [[notities/2026-12-04 Mapbox labelplaatsing met kandidaatposities]]

## Onzeker
- Geen metingen: hoeveel de symbolencache in FlightGear echt scheelt, staat niet in de code.
- De wiki-uitleg kon ik niet lezen; de beschrijving komt uit de bestandsnamen, de kop van `MapStructure.nas`, `SEA.lcontroller.nas` en `SymbolCache.nas`.
- Het raamwerk wordt net herschreven (november 2026); bestandsnamen en paden kunnen nog verschuiven.
