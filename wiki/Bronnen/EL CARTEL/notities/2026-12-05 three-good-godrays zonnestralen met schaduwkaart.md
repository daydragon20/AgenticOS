---
bron: https://github.com/Ameobea/three-good-godrays
datum: 2026-12-05
thema: 7 Tropische eilanden, oceaan, wolken en mist (ook 9 prestaties)
soort: bibliotheek (npm-pakket three-good-godrays 0.12.2)
licentie: zlib-achtig (LICENSE zelf gelezen: © 2022 Casey Primozic, afgeleid van n8python/goodGodRays; vrij te gebruiken, ook commercieel, met drie voorwaarden)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een nabewerkingspass voor three.js (via de pmndrs `postprocessing`-bibliotheek) die zonnestralen tekent door per pixel langs de kijkstraal te marcheren en bij elke stap de schaduwkaart van een DirectionalLight of PointLight te bevragen. Licht dat tussen palmbladeren, een hangardeur of een wolkengat door valt, wordt zo een echte lichtbundel in de nevel. Actief: laatste codecommit 05-11-2026, versie 0.12.2 op npm (zelfde dag), 239 sterren, ongeveer 17.000 downloads per maand.

## Waarom waardevol voor EL CARTEL
- Vochtige tropische lucht bij zonsopgang en zonsondergang is precies waar lichtbundels het beeld maken: zon door palmen op het strand, door de spleten van een loods, door de propeller heen bij het taxiën. Deze pass werkt met de schaduwkaart die we toch al nodig hebben.
- Gemaakt voor zwakke hardware: de pass rendert standaard op halve resolutie (`resolutionScale` 0,5, ook 0,25 kan) en schaalt daarna diepte-bewust op, zodat randen scherp blijven. Er is een bilaterale vervaging om met minder stappen toe te kunnen (standaard 60) en een modus met adaptieve stappen (stapgrootte met min/max). Dat zijn precies de knoppen voor een kwaliteitsschaal per laptop.
- Gedocumenteerde valkuil die tijd bespaart: met `PCFShadowMap` kopieert de pass de diepte elke frame (hardwarevergelijking op de schaduwtextuur), met `PCFSoftShadowMap`, `BasicShadowMap` of `VSMShadowMap` niet.

## Hoe te gebruiken
De licentie staat gebruik in een verkocht spel toe; voorwaarden: de herkomst niet verkeerd voorstellen, aangepaste versies duidelijk zo markeren en de licentietekst laten staan in de broncode. Een vermelding in de aftiteling wordt gevraagd, niet geëist. Gebruik als pakket of als meetlat: dit is de kwaliteit en het kostenprofiel waaraan een eigen lichtbundel-oplossing zich moet meten. Eerst een proef op de zwakste doellaptop: halve resolutie, 30 tot 60 stappen, gemeten in ms per frame, naast een beeld zonder de pass.

## Links
- Repo: https://github.com/Ameobea/three-good-godrays
- Demo: https://three-good-godrays.ameo.design (gaf HTTP 200)
- npm: `three-good-godrays` (0.12.2, 05-11-2026)
- Oorsprong: https://github.com/n8python/goodGodRays
- Verwant: [[notities/2026-12-02 takram three-clouds volumetrische wolken]] (wolken zelf), [[notities/2026-12-04 takram three-atmosphere hemel en luchtperspectief]]

## Onzeker
- Alleen WebGL via pmndrs `postprocessing`; geen WebGPU/TSL-versie. Als EL CARTEL op WebGPURenderer gaat, past dit pakket niet (dan is het officiële three.js-voorbeeld voor volumetrisch licht in WebGPU de vergelijking).
- Getest voor three.js `>= 0.125 < 0.188`; three staat nu op 0.187, dus de volgende three-versie valt buiten het geteste bereik.
- Geen prestatiecijfers in de repo; kosten op een schoollaptop zijn niet gemeten. De straal komt uit één schaduwkaart: bundels door wolken werken alleen als de wolken ook in die schaduwkaart staan (bij raymarched wolken zoals takram is dat niet vanzelf zo).
- De demo niet zelf bekeken op zwakke hardware.
