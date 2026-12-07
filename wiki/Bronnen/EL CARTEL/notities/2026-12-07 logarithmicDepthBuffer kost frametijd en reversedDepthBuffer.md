---
bron: https://discourse.threejs.org/t/beware-of-logarithmic-depth-buffer-it-can-degrade-scene-performance/88495
datum: 2026-12-07
thema: 8 Vliegen en landen voelt echt (camera, diepte tot de horizon)
soort: meting op het forum plus primaire bronnen (three.js-issue, pull requests en docs)
licentie: three.js is MIT; de forumpost heeft geen licentie (alleen feiten gebruikt, niets overgenomen)
commercieel: ja (three.js zelf); de forumcijfers zijn alleen een meetpunt
tags: [el-cartel, bron]
---

## Wat het is
Een forumdraad van 5 december 2025 (gebruiker torrent): met `logarithmicDepthBuffer` aan zakte een terreinscène van ongeveer 65 naar ongeveer 35 fps. De oorzaak is bekend: een logaritmische diepte schrijft de diepte zelf in de fragmentshader (`gl_FragDepth` in GLSL, `frag_depth` in WGSL), en dat schakelt de vroege diepteproef (early-Z) uit. De draad adviseert reversed depth als alternatief. Ik heb de gelinkte bronnen geopend: het advies is intussen in three.js gelanded en de draad is op dat punt achterhaald.

## Waarom waardevol voor EL CARTEL
Een vliegtuig dat laag over zee naar een horizon van tientallen kilometers kijkt, heeft een groot near/far-verhouding nodig (z-fighting op water en verre eilanden). Tot nu was de gangbare noodgreep `logarithmicDepthBuffer: true`. De cijfers hieronder zeggen dat die greep op elk tekenwerk met veel overlap (bladeren, palmen, water, wolken) kan kosten, en er is nu een betere optie.

Gemeten (forumpost, door de schrijver, schermafbeeldingen bij het bericht):
- Terrein met duizenden bladsprites in `InstancedMesh`: ongeveer 65 fps met log-diepte uit, ongeveer 35 fps aan. Schrijver spreekt van bijna de helft; mijn rekensom: (65 - 35) / 65 is ongeveer 46%. In frametijd (mijn omrekening, zoals reageerder grml aanraadt): ongeveer 15,4 ms naar 28,6 ms, dus ongeveer 13 ms extra per beeld. Resolutie, GPU, three.js-versie ontbreken; de schrijver gebruikt beide renderers maar zegt niet welke bij deze meting hoorde.
- Mugen87 (three.js-onderhouder) bevestigt in een andere draad (3 nov 2025) dat log-diepte early-Z uitzet in WebGPU en dat reversed depth dat niet doet.

Primaire bronnen, nagelopen op 7 december 2026:
- three.js-docs, `WebGLRenderer`: `logarithmicDepthBuffer` gebruikt `gl_FragDepth`, "disables the Early Fragment Test optimization" en wordt genegeerd als reversed depth aanstaat; `reversedDepthBuffer` vereist de extensie `EXT_clip_control` en wordt in de docs zelf als sneller en nauwkeuriger dan log-diepte omschreven.
- Issue mrdoob/three.js #31998 (gesloten 21 jan 2026): Mugen87 meldt dat schaduwen na de laatste PR's werken en dat de meeste voorbeelden en addons werken, met de planning om het later naar WebGPURenderer over te zetten.
- WebGPURenderer: PR #32967 (samengevoegd 9 feb 2026) voegt basisondersteuning voor reversed depth toe, #33184 (samengevoegd 16 mrt 2026) gebruikt `depth32float` bij reversed depth, en #35276 (samengevoegd 30 okt 2026) laat log-diepte vallen zodra reversed depth aanstaat, met de motivering dat float-diepte al bijna logaritmische precisie geeft. `Renderer.js` op de `dev`-tak heeft de optie `reversedDepthBuffer`; release r187 is van 30 okt 2026 (of #35276 erin zit, heb ik niet nagegaan: PR 03:10 UTC, release 08:03 UTC).
- Release-notities r183 en r184 noemen de reversed-depth-fixes (schaduwbias, puntlichtschaduw, polygon offset).

## Hoe te gebruiken
Een instelling, geen code: `new WebGLRenderer({ reversedDepthBuffer: true })` (of de WebGPURenderer-optie met dezelfde naam) in plaats van `logarithmicDepthBuffer`, en near/far zo kiezen dat het bereik past. Meet vóór en na met stats-gl op een zwakke laptop. Controleer `renderer.capabilities.reversedDepthBuffer` bij het opstarten: staat die op false (geen `EXT_clip_control`), val dan terug op een grotere `near` of op log-diepte. Eigen shaders die de diepte lezen (waterdiepte, schuim, mist uit de dieptebuffer) moeten bij reversed depth gecontroleerd worden: Mugen87 schrijft dat helpers als `perspectiveDepthToViewZ()` een aparte implementatie nodig hebben.

## Links
- Forumdraad: https://discourse.threejs.org/t/beware-of-logarithmic-depth-buffer-it-can-degrade-scene-performance/88495
- Vervolgdraad met onderhouder: https://discourse.threejs.org/t/does-three-js-webgpu-support-reverse-z-buffer/87687
- Issue: https://github.com/mrdoob/three.js/issues/31998
- PR's: https://github.com/mrdoob/three.js/pull/32967, /33184, /35276
- Docs: https://threejs.org/docs/#WebGLRenderer (opties `logarithmicDepthBuffer`, `reversedDepthBuffer`)

## Onzeker
- De 65 en 35 fps zijn één meting van één schrijver, zonder GPU of resolutie, op een scène met veel overdraw. Hoe groot de straf in onze scène is, weten we pas na een eigen meting.
- Of `EXT_clip_control` breed genoeg beschikbaar is op schoollaptops en Safari: niet nagegaan.
- WebGPURenderer: de basisondersteuning staat er, maar de bevinding "de meeste dingen werken" komt van de WebGL-kant; combinaties met onze eigen nodes, schaduwen en post-effecten zijn niet getest.
- Of r187 al #35276 bevat: niet vastgesteld.
- Een kandidaat-draad over "floating origin" (camera en vlottende oorsprong, 2023-2024) is afgewezen: geen cijfers, en de ene techniek die erin staat (camera in de oorsprong, wereld verschuiven) staat al bij de Eternal Ride-notitie.
