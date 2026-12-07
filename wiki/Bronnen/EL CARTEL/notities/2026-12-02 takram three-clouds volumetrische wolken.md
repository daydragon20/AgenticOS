---
bron: https://github.com/takram-design-engineering/three-geospatial/tree/main/packages/clouds
datum: 2026-12-02
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist in real-time
soort: bibliotheek
licentie: MIT (package.json `license: MIT`, repo-LICENSE: Copyright 2024 Shota Matsuda)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
`@takram/three-clouds`: volumetrische wolken met raymarching voor three.js (en react-three-fiber), onderdeel van `three-geospatial` (Takram, 1.799 sterren). Met Beer-schaduwkaarten, schaduw op voorwerpen, lichtstralen, mist, temporele upscaling en vier kwaliteitsniveaus (low, medium, high, ultra). Pakketversie 0.7.6; laatste release-commit 2026-05-06, repo-push 2026-05-27.

## Waarom waardevol voor EL CARTEL
- De README geeft gemeten cijfers voor temporele upscaling (het wolkenwerk wordt tot 1/16 teruggebracht): MacBook M3 Max op 4K: 92-95 fps tegen 31 zonder; iPad Pro M4 op medium: 60 fps; iPhone 13 op low: 36-53 fps. Dat is een echte maatstaf voor wat wolken op zwakkere hardware kosten.
- De presets laten zien wat je weglaat per niveau (vormdetail, lichtstralen, turbulentie, raymarching-nauwkeurigheid): een kant-en-klaar voorbeeld van een kwaliteitsladder.
- De auteurs noemen eerlijk de nadelen (ghosting en vlekken door dunne wolken, fouten bij vrijgekomen pixels): goed om te weten voor een vliegspel waar wolken snel voorbijkomen.
- Broncode in `packages/clouds/src` (o.a. `CloudsMaterial`, `qualityPresets`, `LocalWeather`, `bayer`) is leesbaar als meetlat voor eigen wolkenlaag boven de archipel.

## Hoe te gebruiken
MIT: mag in het spel, met behoud van licentietekst. Het draait via het `postprocessing`-pakket (GLSL, geen TSL/WebGPU in de README), dus controleer of dat past bij onze renderer voor je het inbouwt. Anders alleen als meetlat; de afstelling voor een tropische lucht is eigen werk. Let op: de demo-scènes gebruiken externe 3D-tegels (Tokio, Fuji, Londen) met eigen voorwaarden; die zijn niet onderdeel van de MIT-bibliotheek.

## Links
- Pakket: https://github.com/takram-design-engineering/three-geospatial/tree/main/packages/clouds
- Repo: https://github.com/takram-design-engineering/three-geospatial
- Storybook-demo (volgens README): takram-design-engineering.github.io/three-geospatial, verhaal `clouds-clouds--basic`

## Onzeker
- De prestatiecijfers zijn van de auteur zelf, voor versie 0.0.1 op de Tokio-scène, op sterke hardware (op 4K). Niet voor een zwakke laptop met geïntegreerde gpu.
- In de repo staat ook een map `storybook-webgpu`; of er een WebGPU/TSL-pad voor de wolken is, heb ik niet uitgezocht (README zegt dat het gepland is).
- Geen demo zelf gedraaid.
