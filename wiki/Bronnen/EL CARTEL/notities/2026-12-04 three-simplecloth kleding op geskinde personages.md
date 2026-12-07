---
bron: https://github.com/bandinopla/three-simplecloth
datum: 2026-12-04
thema: 4 Realistische mensen en menigtes op het web (kleding die beweegt)
soort: bibliotheek met demo (npm `three-simplecloth`, WebGPU-compute)
licentie: MIT (LICENSE-bestand)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een three.js-module die delen van een geskinde mesh (een jurk, een hemd, een sjaal) laat bewegen als doek, berekend met compute-shaders op de WebGPU-renderer. Je schildert in Blender met vertexkleur rood waar het doek los mag komen; de module mengt dan tussen gewone skinning en doeksimulatie, met bolvormige botsers die aan botten hangen, wind, zwaartekracht en "magneten" om het doek vast te pakken. Ze bouwt voort op het officiële `webgpu_compute_cloth`-voorbeeld van three.js. De maker noemt het zelf doek dat beweegt "kind of".

Gecontroleerd op 4 december 2026: 65 sterren, laatste code-commit 20 februari 2026 (mobiele fixes, catwalk-demo), npm 0.0.6, peer `three` ^0.182. De demo laadt (HTTP 200).

## Waarom waardevol voor EL CARTEL
- Tropische kleding is los en licht: linnen hemden, jurken, sjaals, vlaggen op een uniform. Stijve kleding op een realistisch personage valt op; dit laat zien wat er in de browser haalbaar is voor de speler of een hoofdpersonage in een tussenscène.
- De werkwijze (doekzone als vertexkleur-masker, botsers als bollen per bot) is een praktische pijplijn met Blender, die past bij onze rolverdeling: het voorwerp in Blender, het gedrag in code.
- Aanvulling op de FORCE-notitie (losse doeken en touwen op de GPU): dit gaat specifiek over kleding op een bewegend skelet.

## Hoe te gebruiken
- Meetlat: hoe ziet een wapperend hemd eruit in onze wind, en wat kost het per personage in ms GPU-tijd (meten met stats-gl)? Alleen voor enkele personages dichtbij, nooit voor een menigte.
- MIT: code mag gebruikt worden met de copyrightregel. Werkt alleen met de WebGPURenderer.
- Doek als aparte geskinde mesh onder hetzelfde skelet houden, zoals de README aanraadt, zodat niet het hele lichaam meegerekend wordt.

## Links
- Repo: https://github.com/bandinopla/three-simplecloth
- Demo: https://bandinopla.github.io/three-simplecloth/
- Uitleg van de maker (Medium): https://medium.com/@pablobandinopla/simple-cloth-simulation-with-three-js-and-compute-shaders-on-skeletal-animated-meshes-acb679a70d9f
- Basis: https://github.com/mrdoob/three.js/blob/dev/examples/webgpu_compute_cloth.html
- Verwant: [[2026-12-03 FORCE GPU-natuurkunde voor doek en touwen]], [[2026-12-03 stats-gl GPU-tijd meten]], [[2026-12-03 WebGPURenderer trager bij veel meshes]]

## Onzeker
- Geen getallen voor rekentijd of aantal hoekpunten; niet zelf gemeten.
- Alleen bolvormige botsers: doek kan door armen of benen prikken die slecht door bollen gedekt zijn.
- Klein project van één maker, sinds februari 2026 stil; versie 0.0.x. Eerder leesvoorbeeld dan afhankelijkheid.
- Het Medium-artikel heb ik niet geopend.
