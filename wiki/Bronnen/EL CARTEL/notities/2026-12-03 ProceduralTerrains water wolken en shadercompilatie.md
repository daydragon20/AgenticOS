---
bron: https://github.com/ZyFou/ProceduralTerrains
datum: 2026-12-03
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist in real-time
soort: three.js-bibliotheek (npm) en terreinstudio
licentie: MIT (LICENSE-bestand in de repo, ook op npm)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Procedural Terrains is een terreinstudio in React + Vite + three.js (WebGL2) met een losse three.js-bibliotheek op npm (`procedural-terrains`, versie 2.1.0, gewijzigd 24-11-2026). Het genereert terrein op de GPU en heeft water (o.a. realistisch en volumetrisch, met absorptie op diepte, refractie, kustschuim, caustics en onderwaterbeeld) en geraymarchte volumetrische wolken met wolkschaduwen. Nagekeken: 752 sterren, geen fork, laatste push 24-11-2026.

## Waarom waardevol voor EL CARTEL
- Het draait in onze eigen stack (three.js, WebGL2) en de bibliotheek gebruikt je eigen scène, renderer en lus; het water en de wolken zijn dus direct te proberen naast ons eiland.
- De wolken hebben expliciete kwaliteitsbudgetten: aantal raymarch-stappen (8 tot 128, standaard 24), lichtstappen, octaven, en een `cloudRenderScale` (0,25 tot 1; aangeraden start 0,5) met dieptebewuste opschaling. Precies de knoppen die een zwakke laptop nodig heeft.
- `docs/PERFORMANCE.md` is een eerlijk verslag van een echt probleem: de bevriezing bij het opstarten komt van ANGLE, dat GLSL synchroon naar HLSL vertaalt op Windows/Chrome, ook met `KHR_parallel_shader_compile`. Hun oplossing: één materiaal per frame compileren, het water pas na het eerste beeld compileren, de bake-resolutie per GPU-klasse (1024/1536/2048) kiezen, en automatisch een kwaliteitsstap omlaag als een frame boven ongeveer 45 ms blijft. Dat geldt rechtstreeks voor onze laadtijd.
- `docs/WATER-BASELINES.md` beschrijft vaste testscènes (o.a. "Shallow Tropical Coast") met een PNG plus JSON (fps, CPU- en GPU-tijd, draw calls) per GPU: een goed model voor onze eigen beeld-en-meetpoort.

## Hoe te gebruiken
MIT: de bibliotheek mag in het spel, met de copyrightregel. Eerst als meetlat: water en wolken in een proef naast ons eiland zetten en op een schoollaptop meten. De werkwijze uit PERFORMANCE.md (gespreid compileren, uitgestelde shaders, automatische kwaliteitsstap) overnemen als aanpak, niet als code kopiëren.

## Links
- Repo: https://github.com/ZyFou/ProceduralTerrains
- Site: https://procedural-terrains.com
- npm: https://www.npmjs.com/package/procedural-terrains
- Prestaties: https://github.com/ZyFou/ProceduralTerrains/blob/main/docs/PERFORMANCE.md
- Wolken-API: https://github.com/ZyFou/ProceduralTerrains/blob/main/docs/clouds.md
- Water-baselines: https://github.com/ZyFou/ProceduralTerrains/blob/main/docs/WATER-BASELINES.md

## Onzeker
- Geen gepubliceerde meetresultaten: de baseline-docs noemen een RTX 5060 Ti en een Quadro P2200, maar geven geen getallen; op een geïntegreerde GPU niets bekend.
- WebGL2, niet WebGPU; of het met de WebGPURenderer van three.js samengaat, niet nagegaan.
- De beeldkwaliteit van het water naast Tidewater of WaterThreeJS niet zelf vergeleken; de studio is een terreintool, geen spel.
- De repo bevat ook een eigen API-server met accounts; voor ons alleen de npm-bibliotheek relevant.
