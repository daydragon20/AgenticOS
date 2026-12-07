---
bron: https://docs.mapbox.com/help/dive-deeper/optimize-map-label-placement
datum: 2026-12-04
thema: Kaart en minimap
soort: techniek
licentie: documentatie van Mapbox, geen licentie op de pagina; alleen de werkwijze gebruiken, geen tekst
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een helppagina van Mapbox (zonder datum) over hoe hun kaartrenderer labels plaatst zonder dat ze over elkaar vallen. Elk label krijgt een geordende lijst kandidaatposities rond zijn punt (boven, onder, links...); de renderer probeert ze op volgorde en verbergt het label als geen enkele past. Voorrang komt uit de laagvolgorde en uit een sorteersleutel per object.

## Waarom waardevol voor EL CARTEL
- Een eilandenkaart en minimap met namen van eilanden, havens, vuurtorens en missies loopt snel vol bij uitzoomen. Deze pagina geeft een kleine, bewezen regelset: botsingsdetectie standaard aan, meerdere kandidaatposities per label, vaste voorrang, en verbergen als het niet past.
- Na een zoomwijziging probeert een label eerst zijn vorige plek. Dat voorkomt dat namen springen tijdens het zoomen, een fout die in zelfgebouwde kaarten vaak opvalt.
- Een aparte keuze of een label andere labels mag blokkeren (`text-ignore-placement`) en of het zelf altijd zichtbaar blijft (`text-allow-overlap`): nuttig voor de speler-pijl en het actieve doel, die nooit mogen verdwijnen.
- Vult de bestaande kaartnotities aan: supercluster bundelt punten per zoomniveau, Pelorus dunt lagen uit per zoom; dit gaat over de plaatsing van de tekst zelf.

## Hoe te gebruiken
Als ontwerp voor ons eigen labelsysteem in three.js of op een 2D-canvas: per label een prioriteit, een lijst kandidaatposities, een eenvoudige rechthoek-botsingstest tegen al geplaatste labels (hoogste prioriteit eerst), en de vorige positie als eerste kandidaat. Geen code of tekst van Mapbox overnemen; Mapbox GL JS zelf heeft sinds versie 2 een eigen, niet-open licentie en is geen kandidaat om in te bouwen.

## Links
- Pagina: https://docs.mapbox.com/help/dive-deeper/optimize-map-label-placement
- Verwant: [[2026-12-03 supercluster kaartpunten per zoomniveau]], [[2026-12-03 Pelorus Nav zeekaart per zoomniveau]], [[2026-12-03 Gitlantis minimap en kompas]]

## Onzeker
- De pagina heeft geen datum en geen licentie.
- Hoe de botsingstest intern werkt (rasterindex, volgorde) staat er niet in; alleen het gedrag.
- MapLibre GL JS (open fork, BSD-3) heeft vermoedelijk dezelfde eigenschappen (`text-variable-anchor`, `symbol-sort-key`); niet nagekeken. Als we een open referentie-implementatie willen, is dat de plek om te kijken.
- De opmerking over de licentie van Mapbox GL JS v2 komt uit mijn eigen kennis, niet uit deze pagina.
