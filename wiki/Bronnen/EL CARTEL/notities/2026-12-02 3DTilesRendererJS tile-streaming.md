---
bron: https://github.com/NASA-AMMOS/3DTilesRendererJS
datum: 2026-12-02
thema: 9 Prestaties op zwakke laptops
soort: bibliotheek
licentie: Apache-2.0 (gecontroleerd via gh; Copyright Caltech 2020; naam Caltech/JPL niet gebruiken voor reclame)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een renderer voor 3D Tiles in JavaScript met three.js (ook Babylon.js, PlayCanvas en react-three-fiber), onderhouden door NASA-AMMOS. 2.551 sterren, laatste push 2026-11-29, laatste release v0.5.4 (2026-11-03). Streamt een model als tegels met een detailniveau dat van de afstand afhangt.

## Waarom waardevol voor EL CARTEL
- Een echt, onderhouden voorbeeld van wereld-streaming: tegels laden en vervallen op basis van beeldfout, met een harde cachegrens (`lruCache`: `maxSize`/`maxBytesSize`). Is de cache vol, dan stopt het laden en blijven grovere tegels staan. Dat is het gedrag dat een zwakke laptop nodig heeft: geheugen begrenzen in plaats van stuk laten gaan.
- `errorTarget` (volgens de eigen `llms.txt`: standaard 16 pixels) is één knop voor detail tegen kosten. Handig als voorbeeld van één kwaliteitsregelaar in plaats van tientallen.
- Plugins voor fade-overgangen tussen detailniveaus, Deep Zoom, quantized-mesh terrein en GeoJSON laten zien hoe je een groot terrein kunt opdelen en lagen laten overlappen.
- Relevant als EL CARTEL ooit een grote, opgeslagen (niet procedurele) archipel moet streamen.

## Hoe te gebruiken
Apache-2.0: bibliotheek mag mee, met behoud van licentie en kennisgeving. De cachegrenzen en errorTarget-aanpak zijn goed als meetlat voor onze eigen wereld-streaming; ons eigen eilandenformaat is niet 3D Tiles, dus waarschijnlijk neem je alleen het idee over. Het is geen kant-en-klaar oplossing voor onze procedurele wereld.

## Links
- Repo: https://github.com/NASA-AMMOS/3DTilesRendererJS
- Voorbeelden (in de README): Dingo Gap Mars, Kitchen Sink, Fade Transition, Quantized Mesh, Load Region
- `llms.txt` in de repo: bevat de beschrijving van `errorTarget` en de cachegrenzen

## Onzeker
- De README geeft geen richtlijn voor zwakke hardware of een geheugenbudget; "prestaties op zwakke laptops" is mijn afleiding uit het cacheontwerp, niet een gemeten claim.
- Ondersteunde three.js-versie niet vastgesteld.
- Of dit bij een kleine, handgemaakte archipel zin heeft (tegen een eigen chunk-systeem) is een afweging; niet uitgeprobeerd.
- De standaardwaarde van `errorTarget` komt uit `llms.txt`, niet uit de gepubliceerde documentatie; niet in code gecontroleerd.
