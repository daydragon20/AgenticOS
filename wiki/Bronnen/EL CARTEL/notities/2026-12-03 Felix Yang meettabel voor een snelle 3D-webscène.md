---
bron: https://x.com/gofelixpy/status/2128535051159867853
site: https://felixpy.com
datum: 2026-12-03
thema: 9 Prestaties op zwakke laptops (een meettabel voor voor en na)
soort: meting van de maker (post met video, geen code en geen verslag)
licentie: geen; er is geen code, alleen cijfers en een portfoliosite
commercieel: niet van toepassing (alleen het idee)
tags: [el-cartel, bron]
---

# Felix Yang: een meettabel voor een snelle 3D-webscène

## Wat het is
Felix Yang (@gofelixpy, 145 volgers) heeft een interactieve 3D-portfoliosite, "Felix Studio". Hij liet een AI-model (in de post "Gemini Neon") de site sneller maken en zette de cijfers voor en na in een post. Alle verlichting en schaduwen zijn volgens hem in realtime, zonder gebakken lightmaps.

| Wat | Voor | Na |
|---|---|---|
| Fps op native 4K | 64 | 144 (de grens van zijn scherm) |
| P95-frametijd | 27,6 ms | 7,0 ms |
| Laden met een lege cache | 9,7 s | ± 3,5 s |
| Wachten op shadercompilatie | 4,45 s | 172 ms |
| Draw calls | 1.188 | 499 |
| Driehoeken | 1,73 M | 632 k |
| Videogeheugen voor texturen | | ± 384 MB minder (-75 %) |

De ingrepen volgens de post:
- **Licht:** area lights met LTC in de plaats van zware anti-aliasing (MSAA op 4K) en ambient occlusion (GTAO).
- **Laden:** parallel voorladen, Brotli-compressie op het hoogste niveau, bestanden van hetzelfde domein via de edge.
- **Shaders:** compileren terwijl de bestanden nog binnenkomen, niet erna.
- **Assets:** KTX2-texturen, Meshopt-compressie en normalen als Int16.
- **Geometrie:** culling in vier zones en batching.

De post citeert een post van @poteto met "waanzinnige" opdrachten voor agents, zoals "maak dit 100x sneller".

## Waarom waardevol
- **De tabel is de les, niet de trucs.** Zeven getallen die samen zeggen of een webscène snel is: P95-frametijd (niet alleen gemiddelde fps), laadtijd met een lege cache, wachten op shaders, draw calls, driehoeken en videogeheugen. Elk getal hoort bij één soort ingreep. Zo zie je wat werkte.
- **Alle ingrepen bestaan echt in three.js** (nagekeken in de docs):
  - `renderer.compileAsync(scene, camera)` compileert shaders vooraf met de extensie `KHR_parallel_shader_compile`, zodat de eerste frames niet haperen. Zie ook [[notities/2026-12-03 ProceduralTerrains water wolken en shadercompilatie]].
  - `RectAreaLight` gebruikt LTC (met `RectAreaLightUniformsLib` voor WebGL of `RectAreaLightTexturesLib` voor WebGPU). Maar volgens de docs werpt hij **geen schaduwen** en werkt hij alleen op PBR-materialen.
  - KTX2 en Meshopt staan al in [[notities/2026-12-02 McCurdy texture formats WebGL WebGPU]] en [[notities/2026-12-03 meshoptimizer en gltfpack]].
- **Het is een agent die de winst haalde.** Dat past bij [[notities/2026-12-03 Osmani ambitie is het knelpunt van je agent]]: een groot meetbaar doel ("2x sneller") plus een tabel waaraan de agent zichzelf toetst.

## Hoe te gebruiken (een lat, nooit namaken)
- **Neem de tabel over als vaste prestatiecheck voor EL CARTEL.** Eerst een basismeting van de huidige build op een schoollaptop, met dezelfde zeven getallen, en pas dan ingrepen. Een prestatiebrief voor een agent bevat de tabel en de doelen, nooit de lijst trucs.
- **Meet P95, niet alleen het gemiddelde.** Haperingen zitten in de staart. Gebruik [[notities/2026-12-03 stats-gl GPU-tijd meten]] voor GPU-tijd per frame.
- **Laadtijd altijd met een lege cache** en de shaderwachttijd apart meten.
- **Area lights alleen waar geen schaduw nodig is** (lichtbak, raam, neonbord). Voor de zon en schaduwen blijven de bestaande notities gelden.
- Zijn site is een kleine scène (één studio), EL CARTEL is een open wereld. Zijn eindgetallen zijn dus geen doel, alleen het soort winst per ingreep.

## Links
- Post: https://x.com/gofelixpy/status/2128535051159867853
- Site: https://felixpy.com
- three.js `compileAsync`: https://threejs.org/docs/pages/WebGLRenderer.html
- three.js `RectAreaLight`: https://threejs.org/docs/pages/RectAreaLight.html
- Verwant: [[notities/2026-12-02 Codrops Sixty Frames for the Record]], [[notities/2026-12-03 WebGPURenderer trager bij veel meshes]], [[notities/2026-12-02 Slow Roads web.dev case study]], [[notities/2026-12-03 Low Sun 60 fps op iPhone met instancing en SDF]]

## Foto's
Geen. (De post heeft een video van 15 s; niet bekeken.)

## Onzeker
- **Alle cijfers zijn van de maker zelf.** Er is geen verslag, geen code en geen meetmethode: welke gpu, welke browser, hoe vaak gemeten, en of "voor" en "na" er even goed uitzien.
- Van 64 naar 144 fps is deels een andere beeldkwaliteit: MSAA en GTAO weghalen maakt het beeld ook anders. Dat is geen gratis winst.
- "Gemini Neon" ken ik niet als modelnaam en heb ik niet nagekeken.
- Of de site three.js gebruikt, heb ik niet vastgesteld: de pagina gaf alleen een titel terug.
- "Culling in vier zones" en "same-origin edge" worden niet uitgelegd.
