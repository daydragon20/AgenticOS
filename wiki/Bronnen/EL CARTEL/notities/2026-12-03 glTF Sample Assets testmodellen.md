---
bron: https://github.com/KhronosGroup/glTF-Sample-Assets
datum: 2026-12-03
thema: 5 Open asset-bibliotheken
soort: repo (testmodellen)
licentie: per model (o.a. CC-BY-4.0, CC0); REUSE.toml en map LICENSES in de repo
commercieel: ja (per model nakijken, meestal met naamsvermelding)
tags: [el-cartel, bron]
---

## Wat het is
De officiële verzameling testmodellen van de Khronos Group, de beheerder van het glTF-formaat. Elk model test iets specifieks: materialen (glas met transmissie en volume, clearcoat, sheen, anisotropie), animatie, skinning, morph targets, texturen en randgevallen. Elk model heeft een eigen README met licentie en credits. 1189 sterren, laatste push 29-11-2026.

## Waarom waardevol voor EL CARTEL
- Een vaste set om de eigen import- en renderketen te toetsen: ziet cockpitglas er goed uit (transmissie), glanst gelakte romp goed (clearcoat), klopt skinning na compressie? Met bekende modellen weet je wat het juiste beeld is.
- Geschikt als nulpaar en regressietest: render hetzelfde model voor en na een wijziging aan licht, tonemapping of compressie en vergelijk.
- Elk model heeft een link naar de officiële Sample Viewer: dat is de referentie waarnaast je de eigen render legt.

## Hoe te gebruiken
- Als testmateriaal en meetlat, niet als spelinhoud. GitHub toont geen licentie voor de repo omdat de licenties per model verschillen; altijd de README van het model lezen. Verwijderde of onduidelijke modellen zijn volgens de README er al uitgehaald.
- Alleen de enkele modellen ophalen die een bepaalde test nodig heeft, niet de hele repo (die is groot).
- Combineer met [[2026-12-03 glTF-Validator als asset-poort]] en [[2026-12-03 meshoptimizer en gltfpack]].

## Links
- Repo: https://github.com/KhronosGroup/glTF-Sample-Assets
- Volledige lijst: https://github.com/KhronosGroup/glTF-Sample-Assets/blob/main/Models/Models.md
- Showcase-lijst: Models/Models-showcase.md in de repo
- Sample Viewer: https://github.khronos.org/glTF-Sample-Viewer-Release/

## Onzeker
- Er is geen enkele LICENSE-file voor de hele repo; per model kan de licentie afwijken (sommige vragen naamsvermelding, enkele zijn van bedrijven zoals Wayfair). Voor testen maakt dat niet uit, voor opname in het spel wel.
- Welke modellen precies de meest relevante extensies voor EL CARTEL dekken, is niet uitgezocht.
