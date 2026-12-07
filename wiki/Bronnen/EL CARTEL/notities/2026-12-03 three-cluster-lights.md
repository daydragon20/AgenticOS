---
bron: https://github.com/JeffreyCastellano/three-cluster-lights
datum: 2026-12-03
thema: three.js lichten/nacht/clustered lighting
soort: bibliotheek
licentie: MIT (LICENSE-bestand gelezen; npm toont ook MIT)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een npm-bibliotheek (`three-cluster-lights`, versie 1.0.13) die clustered lighting toevoegt aan de klassieke `WebGLRenderer` van three.js. Het sorteren, animeren en de LOD-berekening van de lichten gebeurt in een klein WebAssembly-blok (C-bron meegeleverd, met SIMD-versie en JS-terugval); de shaders worden gepatcht. Ondersteunt punt-, spot- en rechthoeklichten, plus een experimenteel schaduwatlas. GitHub-metadata op 2026-12-03: 2 sterren, laatste push 2026-03-12, niet gearchiveerd.

## Waarom waardevol voor EL CARTEL
- Werkt zonder WebGPU: een tweede route voor "duizenden lampjes 's nachts" naast de officiële `ClusteredLighting`-addon, die `WebGPURenderer` vraagt (zie notitie "three.js ClusteredLighting addon").
- Brengt dingen mee die de addon niet noemt: een prestatiemeter (GPU-timer, FPS, CPU, geheugen), een `AdaptiveTileSpan` die de kwaliteit bijstelt naar een doel-FPS, animaties per licht (flikkeren, pulseren, cirkelen) en LOD per licht. Flikkerende fakkels en vuurtorenlicht liggen daar dichtbij.
- De README beschrijft de opzet genoeg om te zien welke knoppen een clustered systeem heeft (clusterraster in x, y, z, near en far), als vergelijking voor onze eigen keuze.

## Hoe te gebruiken
MIT: mag als bibliotheek in het spel, met behoud van de licentie. Het is een meetlat en een bouwsteen; de lichtverdeling en de sfeer van onze nacht blijven eigen werk. Eerst een proef in een kopie van de scène, niet meteen in de hoofdbouw.

## Links
- Repo: https://github.com/JeffreyCastellano/three-cluster-lights
- Demo (laadt via script): https://three-cluster-lights.netlify.app/
- npm: https://www.npmjs.com/package/three-cluster-lights

## Onzeker
- De claim "tot 32.000 lichten" staat in de beschrijving en de README, maar ik heb hem niet gemeten, en er is geen eigen benchmark in de repo gevonden. Op welke hardware en met welk beeld hij geldt, is onbekend.
- De demo was via mijn leesmiddel alleen als "Loading..." te zien; ik heb hem niet zien draaien.
- Peer-afhankelijkheid is three ^0.180.0, terwijl onze andere bronnen r187 noemen; of het met nieuwere versies werkt is niet nagegaan.
- Eén auteur, 2 sterren, onderhoud na maart 2026 onbekend. Schaduwen zijn zelf als experimenteel aangemerkt.
