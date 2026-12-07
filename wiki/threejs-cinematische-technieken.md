---
aliases: ["Three.js cinematische technieken"]
tags: [tornyol, threejs, film]
---

# Three.js cinematische technieken

De technieken achter [[Tornyol Cinematic]] (Three.js r185, WebGL2), met waarom ze gekozen zijn.
Onderzoek 26-09-2026: shoreline/swash-technieken (Cyanilux shoreline breakdown, WebGPU ocean-repo's),
single-pass bokeh DOF (Dennis Gustafsson / Voxagon "Bokeh depth of field in a single pass").

## Camera en diepte
- **Omgekeerde float-diepte** (`reversedDepthBuffer: true` + `DepthTexture(FloatType)`): één camera van 3 mm tot
  30 km zonder z-fighting. Valkuil: Three.js keert dan de render-lijsten om → eigen sorteerfuncties.
- **Letterbox 2,2:1** in de renderresolutie zelf: identieke kadrering op elk scherm en 15 % minder pixels.
- **Twee klokken** (filmtijd T voor camera's, verhaaltijd s voor alles wat beweegt, s getabelleerd) → slow motion
  met doorbewegende camera, en exact terugzoeken.
- **Regisseur**: elk shot een functie van T die de deterministische wereld leest; shots mengen positie, doel, lens,
  focus (log-schaal) in plaats van harde cuts.

## Hemel en atmosfeer
- Single-scattering atmosfeer (Rayleigh + Mie + ozon) **één keer gebakken** in HDR-texturen; wolken live in de hemel
  met dezelfde functie als in de bake, zodat reflecties, mist en hemel altijd overeenkomen.
- Mist als **hoogte-mist + moerasnevel**, met als inscatter de horizonkleur van de hemel in dezelfde richting
  → zee en hemel smelten aan de horizon samen. Globaal via vervangen `fog_*` shaderchunks.
- Omgevings-IBL (PMREM) uit dezelfde bake; zon-lichtkleur uit dezelfde transmittantie-integraal (JS-tweeling).

## Water
- **Twee passes** over het ondoorzichtige beeld: MULTIPLY (transmissie per kleurkanaal → turquoise boven wit zand,
  marine op diepte) en ADDITIVE (reflectie, inscatter, schuim, zonne-glitter, mist). Geen extra scene-kopie nodig.
- Oceaan: Gerstner-swell + chop met voetafdruk-afhankelijke fade (anti-aliasing), plus een **analytisch
  kustmodel** in (x langs de kust, d afstand tot de waterlijn, t): shoaling-brekers met asymmetrisch profiel, een
  swash-laag die het strand op- en afloopt, nat zand dat pas opdroogt als het water weg is, glazige film na de
  backwash, schuimlijn op de maximale reikwijdte. Dezelfde GLSL in water- én zandshader.
- Moeraswater: stil, tannine-donker, eendenkroos, ringen van rotorwind en druppels.
- Eén **gespiegelde render** op y = 0 voedt zee én moeras (zeespiegel = moeraswaterpeil).

## Vegetatie
- Planten uit krommen, strips en buizen (geen billboards), 3 LOD's per soort, varianten per soort.
- **Ecologische zonering** via gecachte velden (afstand-tot-water met chamfer-transformatie, corridor-afstand).
- **Chunk-LOD-instancing**: per chunk van 12 m frustum-test en LOD-keuze, matrices per frame gekopieerd in
  per-(variant, LOD) InstancedMeshes. Wind + rotorwind in wereldruimte ná de instance-transform; schaduw-materiaal
  met dezelfde vertex-code.

## Held-assets
- Voorwerpen in **Blender** (headless Python, `blender -b -P script.py -- out.glb`), materialen in Three.js op
  materiaalnaam. Maten uit een meetblad, niet uit het hoofd — zie [[Tornyol drone referentie]].
- **Rotor-bewegingsonscherpte** fysisch: hoekuitsmering = toerental × sluitertijd × timeScale. Op volle snelheid een
  schijf, in 1 % slow motion scherpe bladen met korte bogen. Muggenvleugels idem (350 Hz).

## Post
Half-resolutie bokeh-DOF met tegel-max CoC (alleen samplen waar onscherpte is) · camera-motion-blur via
diepte-reprojectie + "rigid movers" (drone, mug) · god rays radiaal naar de zon · bloom-mipketen met Karis-filter ·
AgX-tonemapping met teal/oranje split-toning, vignet, korrel, chromatische aberratie.

## Zie ook
[[Werkwijze visuele QA]] · [[ECLIPSE webgame]]
