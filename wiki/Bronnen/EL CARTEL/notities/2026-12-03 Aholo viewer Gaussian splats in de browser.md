---
bron: https://www.youtube.com/watch?v=2t-PLeenqqA
datum: 2026-12-03
thema: 3D Gaussian Splatting in de browser
soort: tool
licentie: MIT (repo manycoretech/aholo-viewer, LICENSE-bestand vermeld op GitHub)
commercieel: ja volgens MIT; aparte licenties van splat-scans zelf apart nakijken
tags: [el-cartel, bron]
---

# Aholo Viewer, Gaussian splats in de browser

## Wat het is
Een open-source renderer voor 3D Gaussian Splats en meshes in de browser, van manycoretech. Het is een monorepo met een viewer en een eigen verwerkingstool, `packages/splat-transform`: een CLI en Node-API die scans omzet naar LOD-blokken die in stukken worden gestreamd ("Chunked Streaming LOD"), en die colliders van voxels kan maken. Op 03-12-2026 telde de repo ongeveer 1,1k sterren, 120 forks en 353 commits.

## Waarom waardevol
Een echte scan van een plek (straat, interieur, decor) wordt zo een 3D-ruimte waar je in de browser doorheen kunt lopen, zonder Unreal-build. Bruikbaar als previs of locatieverkenning, of als bijlage bij een pitch, waar een stilstaand beeld te weinig toont.

## Hoe te gebruiken (een lat, nooit namaken)
- Een lat voor een lokatiescan: kun je hem op een gewone laptop of gsm vloeiend bekijken? Het streamen per stuk is de maatstaf.
- Eerst een kleine proef met één eigen scan, zelf de fps meten, pas dan beslissen. Niets installeren zonder aparte opdracht.
- Vergelijk met minstens twee andere opties voor je kiest (bijvoorbeeld de splat-tools van PlayCanvas of de eigen splat-ondersteuning in Unreal), op prijs, licentie en een proef.

## Links
- Repo: https://github.com/manycoretech/aholo-viewer
- Video (gesponsord door Aholo): https://www.youtube.com/watch?v=2t-PLeenqqA

## Foto's
Geen.

## Onzeker
- De video is gesponsord door de maker zelf.
- "1 miljard splats" staat niet in de README. Die claim en de ~120 fps zijn niet nagegaan, en hangen sterk af van hardware en scan.
- "~500 sterren in een week" is niet na te gaan; nu staat de teller op ongeveer 1,1k.
- Niet nagegaan of `splat-transform` eigen werk is of afgeleid van een andere tool met dezelfde naam; check de licentiekoppen in die map voor gebruik.
- De datum van de laatste commit stond niet op de pagina.
