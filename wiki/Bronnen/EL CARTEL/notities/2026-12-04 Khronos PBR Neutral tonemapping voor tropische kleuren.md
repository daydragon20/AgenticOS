---
bron: https://github.com/KhronosGroup/ToneMapping/tree/main/PBR_Neutral
datum: 2026-12-04
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist (tonemapping)
soort: techniek (referentie-tonemapper met specificatie en uitleg)
licentie: Apache-2.0 voor de code (pbrNeutral.glsl, lut-writer.mjs), CC-BY-4.0 voor de README/specificatie; de repo heeft beide in LICENSES/
commercieel: ja
tags: [el-cartel, bron]
---

Samengevoegd: https://github.com/KhronosGroup/ToneMapping/tree/main/PBR_Neutral en https://modelviewer.dev/examples/tone-mapping (de uitleg van Emmett Lalish, waar de README zelf naar verwijst).

## Wat het is
Khronos PBR Neutral is een tonemapper die HDR-licht naar het scherm brengt zonder de tint te verschuiven en met zo weinig mogelijk verzadigingsverlies. De Khronos-repo geeft de wiskundige specificatie, een GLSL-functie van een paar regels, een OCIO-config met LUT voor Blender/Substance, en een script dat de inverse controleert. three.js heeft hem ingebouwd als `NeutralToneMapping` (constante 7 in `src/constants.js`, naast `ACESFilmicToneMapping` = 4 en `AgXToneMapping` = 6). De model-viewer-pagina legt met interactieve grafieken uit waarom hij bestaat en vergelijkt hem met ACES, AgX en anderen.

## Waarom waardevol voor EL CARTEL
- Een tropische archipel leeft van verzadigde kleuren: turkoois lagunewater, fel groen, felgele vracht. De model-viewer-uitleg zegt dat ACES precies daar verzadiging verliest (kanariegeel, fel groen en blauw worden onbereikbaar). Dat is een concrete reden om de tonemapper bewust te kiezen in plaats van de gewoonte ACES te volgen.
- De getallen staan in de specificatie: tot lineair 0,8 (sRGB 231) is de curve 1:1, daarboven begint de compressie; een vaste aftrek van 0,04 compenseert de Fresnel-reflectie van een diëlektricum met IOR 1,5; de desaturatiesnelheid is 0,15. Voor basiskleuren tussen 0,08 en 0,8 per kanaal komt de kleur onder wit licht exact terug op het scherm. Er is nergens tintverschuiving, en de functie is analytisch inverteerbaar.
- Kosten nul: het is één functie in de laatste pass, dus geen last voor een Intel-iGPU. Kiezen tussen Neutral, AgX en ACES is een instelling, geen bouwwerk.
- De OCIO-config laat een artiest in Blender dezelfde curve zien als het spel, zodat kleuren in de asset-keten niet verrassen.

## Hoe te gebruiken
Als meetlat en keuzepunt, niet als iets om te bouwen: zet in three.js `renderer.toneMapping` op `NeutralToneMapping`, `AgXToneMapping` en `ACESFilmicToneMapping` en vergelijk dezelfde lagune- en zonsondergangsshot naast elkaar (beeld naast referentiefoto). Let op wat Neutral bewust opgeeft: de uitleg zegt dat hij gemaakt is voor productweergave en heldere HDR-details agressief samendrukt. Een felle zon op het water of een zonsondergang kan dus vlakker ogen dan met AgX. Waarschijnlijk is de keuze per scène (dag versus schemering) of een afweging; dat moet een beeldtest uitwijzen. Code mag onder Apache-2.0 gebruikt worden, maar three.js heeft hem al, dus niets kopiëren.

## Links
- Repo en specificatie: https://github.com/KhronosGroup/ToneMapping/tree/main/PBR_Neutral
- Uitleg met vergelijking Neutral/ACES/AgX: https://modelviewer.dev/examples/tone-mapping
- three.js constanten: https://github.com/mrdoob/three.js/blob/dev/src/constants.js
- Verwant: [[2026-12-04 Ghost of Tsushima Purkinje-nachtkleur (Patry 2021)]], [[2026-12-03 vk_gltf_renderer referentie-pathtracer voor glTF]], [[2026-12-03 WaterThreeJS tropische ondiepte en kustschuim]]

## Onzeker
- De uitleg is gericht op e-commerce; over games zegt ze niets. Of Neutral of AgX beter past bij een open wereld met felle zon, is niet gemeten.
- De model-viewer-pagina heeft geen datum; ze verwijst naar een three.js-release van maart 2024, dus geschreven rond begin 2024.
- Repo: 120 sterren, laatste commit 06-10-2026 (alleen een CONTRIBUTING-bestand); de tonemapper zelf is sinds 2024 ongewijzigd, wat bij een specificatie normaal is.
