---
bron: https://web.dev/case-studies/slow-roads
datum: 2026-12-02
thema: 9 Prestaties op zwakke laptops
soort: voorbeeld
licentie: onbekend (web.dev-artikel; web.dev-tekst staat doorgaans onder CC BY 4.0, niet op deze pagina gecontroleerd)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een case study op web.dev, geschreven door Anslo, de maker van Slow Roads: een rustig browserspel met eindeloos procedureel gegenereerd landschap en een auto die je laat rijden. De tekst beschrijft hoe de motor rond gameplay is gebouwd en hoe de prestaties zijn bewaakt. Het is een WebGL-toepassing met eigen shaders en een eigen, minimale fysica-engine; de tekst zegt niet dat three.js het fundament is.

## Waarom waardevol voor EL CARTEL
- Echte cijfers uit een draaiend browserspel: slechts 52% van de spelers haalt boven 55 fps (doel 60), vooral op lichte apparaten zonder gpu of met uitgeschakelde hardwareversnelling; de eerste omgeving duurt gemiddeld 3,2 seconden; ruim 60% laadt in minder dan ongeveer 3 seconden en meer dan 97% binnen 10; WebP-beelden halveerden de bundel.
- Technieken die direct passen bij een vliegspel boven een eilandenwereld: een "LOD-corridor" (hoog detail alleen langs het pad waar de speler komt, ver weg veel lager), werk over meerdere frames spreiden door het pad ver vooruit te genereren en chunks te cachen, en voorgealloceerd, hergebruikt geheugen plus object-pooling om garbage collection te beperken.
- Meet ook per kijkafstand- en detailinstelling hoeveel fps spelers halen; dat is een manier om kwaliteitsniveaus te kiezen op data in plaats van gevoel.

## Hoe te gebruiken
Kennis en meetlat: neem de technieken en het meten over, niet de code (er is geen code). Let op dat een vliegspel geen vaste "corridor" heeft zoals een weg: bij ons is het een zone rond de vliegroute en de camera. Eigen telemetrie (fps per instelling) kan alleen met toestemming van spelers en zonder persoonsgegevens.

## Links
- https://web.dev/case-studies/slow-roads
- Het spel zelf: https://slowroads.io (niet door mij gedraaid)

## Onzeker
- Op de pagina staat geen publicatiedatum; ik kon die niet bij de bron vaststellen. Het spel is een bekende klassieker onder browserspellen, maar of het artikel nog actueel is op huidige browsers, is niet gemeten.
- De 52%-cijfer is volgens de auteur vertekend door spelers zonder hardwareversnelling.
- Het artikel noemt three.js alleen als voorbeeld van een bibliotheek; welke bibliotheek de game gebruikt is dus niet bevestigd.
- Een deel van de genoemde plannen (web workers, WASM, WebGPU) is niet nagegaan of ze later zijn gedaan.
