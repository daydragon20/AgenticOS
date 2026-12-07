---
bron: https://discourse.threejs.org/t/clustered-rendering-on-webgpu/81042
datum: 2026-12-02
thema: three.js duizenden lichten/nacht/clustered lighting
soort: techniek
licentie: onbekend (forumpost; geen code of licentie gepubliceerd)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een showcase-thread op het three.js-forum (auteur Usnul, 10 april 2025, aanvullingen 15 april en 20 juni 2025) over de clustered renderer van zijn eigen WebGPU-engine "Shade". Hij deelt de lichten op de GPU, snoeit ze eerst weg en toont een tabel met gemeten tijden; de renderer is deferred (behalve transparante delen).

## Waarom waardevol voor EL CARTEL
- Geeft een richtcijfer voor wat haalbaar is. Zelf gemeten in Sponza, volgens de eerste post: bij 1024 lichten kost het indelen van de lichten in clusters (binning) ongeveer 0,46 ms en shading ongeveer 0,32 ms, tegen ongeveer 5,42 ms zonder clusters. Bij 16.384 lichten: binning 2,85 ms, shading 0,40 ms, tegen 54,9 ms zonder clusters. De schrijver zegt dat boven ongeveer 64.000 lichten verdere optimalisatie nodig is.
- Als tegenpool voor de officiële `ClusteredLighting`-addon: als onze eigen meting van de addon veel slechter uitkomt dan deze cijfers, weten we dat er nog winst te halen valt (andere clustergrootte, culling).
- De juni-demo (kaarsen, fakkels, lantaarns, ongeveer 130 lichten) toont het soort scène dat bij een nachtelijk dorp past: ongeveer 96 fps tegen ongeveer 24 fps in standaard three.js, met CSM, SSR, SSAO, bloom en TAA aan.

## Hoe te gebruiken
Alleen als meetlat en richtcijfer; geen code of licentie, dus niets over te nemen. De cijfers zijn van één auteur en niet herhaald door anderen. Gebruik ze om een eigen proefmeting naast te leggen, niet als belofte.

## Links
- Thread: https://discourse.threejs.org/t/clustered-rendering-on-webgpu/81042
- Genoemd in de thread: Tojis WebGPU-demo https://github.com/toji/webgpu-clustered-shading (zelf als te oud en zonder licentie afgekeurd)
- Officiële addon waarmee te vergelijken: zie notitie "three.js ClusteredLighting addon"

## Onzeker
- De hardware van de benchmarktabel staat er niet bij. De RTX 4090 in de thread hoort bij Tojis vergelijking (ongeveer 50 fps lus tegen ongeveer 240 fps geclusterd), niet bij de tabel. De PIX-meting noemt Windows 11, Chrome Canary 137.
- Er is geen broncode en geen live-link naar deze renderer in de thread gezien; niet reproduceerbaar.
- De thread noemt de officiële three.js-addon niet (die kwam in 2026); de cijfers zijn dus niet tegen de addon gemeten.
- Deferred renderer en forward+ meten iets anders; de cijfers zijn niet een-op-een te vergelijken.
- Vergelijking "zonder clusters" gaat om een naïeve lus; hoe goed die was, is niet nagegaan.
