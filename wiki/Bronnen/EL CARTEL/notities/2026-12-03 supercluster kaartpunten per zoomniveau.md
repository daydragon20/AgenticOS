---
bron: https://github.com/mapbox/supercluster
datum: 2026-12-03
thema: 1 Kaart en minimap
soort: bibliotheek
licentie: ISC (LICENSE-bestand gelezen, ook in package.json)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een kleine JavaScript-bibliotheek (versie 9.1.0) die een lijst punten per zoomniveau tot clusters samenvoegt, gemaakt voor Mapbox GL JS. Je laadt de punten één keer in (de index is daarna onveranderlijk), en vraagt `getClusters(bbox, zoom)` voor wat zichtbaar is, `getLeaves` voor de punten in een cluster en `getClusterExpansionZoom` voor het zoomniveau waarop een cluster uiteenvalt. Draait in de browser en in Node, met één afhankelijkheid (`kdbush`). GitHub op 2026-12-03: ongeveer 2,4k sterren, niet gearchiveerd, laatste commit op `main` 2026-09-03.

## Waarom waardevol voor EL CARTEL
- Een tweedimensionale kaart met veel punten (eilanden, haventjes, missies, vondsten) wordt onleesbaar bij uitzoomen. Dit is de bewezen manier om dat te ontstoppen: punten die te dicht op elkaar zitten worden één marker met een getal, en vallen uiteen bij inzoomen.
- Instelbaar: `radius` (standaard 40 px), `minPoints` (2), `minZoom`/`maxZoom` (0 tot 16), en `map`/`reduce` om per cluster iets op te tellen (bijvoorbeeld "3 missies, 1 hoofdmissie"). Dat laatste is nuttig om een cluster als de belangrijkste soort in te kleuren.
- De repo bevat een demo en een benchmarkscript, dus een keurder kan het zelf narekenen.
- Aanvullend op de notitie "Far Cry 5 kaart icon foreshadowing" en "Exploration by Design icon soup": die zeggen dát je iconen moet ontstoppen, dit levert het gereedschap.

## Hoe te gebruiken
ISC: als bibliotheek opnemen mag, ook commercieel, met de licentieregel erbij. Het is een bouwsteen, geen kaartontwerp. Eerst bepalen of het aantal punten dat nodig vindt: bij een tiental markers is clusteren overbodig en verwarrend.

## Links
- Repo: https://github.com/mapbox/supercluster
- Demo: map `demo/` in de repo
- Benchmark: `bench.js` in de repo

## Onzeker
- De API rekent met lengte- en breedtegraden (bbox in graden, GeoJSON-punten). Voor spelcoördinaten moet een bouwer die omzetten naar een nepprojectie; hoe goed de straal van 40 px daarna in een eigen minimap werkt, is niet geprobeerd.
- De README geeft geen eigen cijfers, alleen een demobeeld met 6 miljoen punten in Leaflet; de snelheid is dus niet door mij gemeten.
- Clusteren is voor een eilandenwereld met een gering aantal punten waarschijnlijk niet nodig; waarde pas als de kaart echt veel markers krijgt (bijvoorbeeld dynamische verkeerspunten).
- De index is onveranderlijk: bewegende punten (andere vliegtuigen, boten) moeten telkens opnieuw geladen worden, en dat kost tijd per beeld.
