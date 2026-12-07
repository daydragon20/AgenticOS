---
bron: https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite
vondst: https://x.com/lyzzz97/status/2129759578246238487
datum: 2026-12-07
thema: 3D Gaussian Splatting in de browser
soort: tool (three.js-bibliotheek)
licentie: Apache-2.0 (volgens de GitHub-pagina en de aankondiging op het three.js-forum)
commercieel: ja (Apache-2.0); splat-scans zelf hebben hun eigen licentie
tags: [el-cartel, bron]
---

# Gaussian Splat Lite: splatrenderer voor three.js, WebGPU en WebGL2

## Wat het is
Een lichte open-source renderer voor Gaussian Splats in three.js, van William Liu. Een `SplatMesh` zet je in de scène als een gewoon object; een `GaussianSplatRenderer` sorteert en tekent. Volgens de forumaankondiging van 10-09-2026 (versie 1.0) en de repo:
- werkt met **WebGPU en WebGL2** (ook via de WebGL2-terugval van WebGPURenderer);
- **streaming LOD** op afstand van de camera met een instelbaar splatbudget, voor Spark RAD en Streamed SOG, met fade-in tussen niveaus;
- **dieptebuffer van de splats**, zodat gewone three.js-geometrie er correct voor of achter kan staan;
- formaten PLY, SPZ, SOG en RAD; kleur- en dekkingsbewerking per gebied; camera-relatief tekenen voor grote scènes.

Stand op 07-12-2026: Apache-2.0, 520 sterren, 61 forks, 353 commits, geen releases op GitHub, vereist three.js `>=0.187.0`. Online viewer en converter: https://gaussian-splat-lite.vercel.app/ .

## Waarom waardevol
Een gescande plek (een straat, een interieur, een decor) wordt een ruimte waar je in de browser doorheen kunt kijken. Voor EL CARTEL kan dat een previs of locatiestudie zijn, of een lat voor hoe zwaar zoiets is naast de gewone wereld. Het voegt iets toe aan [[notities/2026-12-03 Aholo viewer Gaussian splats in de browser]]: de **dieptetest tegen echte three.js-geometrie** (een auto of boot rijdt voor een gescande gevel) en de **WebGL2-terugval** voor zwakke laptops.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor een scanbeeld in de browser:** een scène met streaming-LOD en een vast splatbudget, gemeten in beelden per seconde op de zwakste doelmachine (Nathans laptop met Iris Xe), niet op de ontwikkelaarsmachine.
- **Lat voor de combinatie met de eigen wereld:** wordt een gewoon mesh juist verborgen of getoond door de splats? Dat is precies wat de dieptebuffer moet oplossen.
- **Vergelijk met drie opties vóór je kiest:** Aholo Viewer (MIT), de eigen `GaussianSplat`-addon van three.js (alleen WebGPURenderer) en Spark. Op licentie, WebGL2-steun en meting.
- Niets installeren vanuit deze notitie. Eén proef met één eigen scan is de eerste stap, en alleen als Nathan splats echt in het spel wil.

## Links
- Repo: https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite
- Aankondiging 1.0 (three.js-forum): https://discourse.threejs.org/t/gaussian-splat-lite-1-0-webgpu-streaming-lod-and-depth-rendering-for-three-js/94234
- Demo en converter: https://gaussian-splat-lite.vercel.app/examples/
- Spark 2.0 (ander project, ter vergelijking): https://sparkjs.dev/docs/new-features-2.0/
- Post waaruit de vondst kwam: https://x.com/lyzzz97/status/2129759578246238487 (gaf HTTP 402, niet zelf gelezen)
- Verwant: [[notities/2026-12-03 Aholo viewer Gaussian splats in de browser]]

## Foto's
Geen.

## Onzeker
- **De v2.0-beweringen van de post staan nergens waar ik kon kijken.** Procedurele splats, fysica per splat, portalen en een shader-modifier-API komen niet voor in de GitHub-pagina of in de forumaankondiging van 1.0, en de previewpagina `gaussian-splat-lite-preview.vercel.app/examples/` toonde "No matching examples". Het zijn dus alleen de woorden van de poster; of v2.0 bestaat en deze dingen kan, is niet aangetoond. Spark 2.0 (een ander project) heeft wel aanpasbare splat-shaders en experimentele portalen, dus de post kan dingen door elkaar halen.
- Geen enkel prestatiegetal: de aankondiging geeft er geen. Hoe snel dit loopt, is volledig onbekend tot een eigen meting.
- Datum van de laatste commit stond niet op de pagina; het onderhoud is onbekend.
- De repo-pagina en de aankondiging zijn gelezen; code niet, niets gedraaid.
- De poster (@lyzzz97) en de ontwikkelaar (WilliamLiu-1997) zijn niet bewezen dezelfde persoon.
