---
bron: https://github.com/gkjohnson/three-mesh-bvh
datum: 2026-12-07
thema: 9 Prestaties op zwakke laptops
soort: bibliotheek (BVH voor raycasts en ruimtelijke vragen op three.js-meshes, plus WebGPU-compute)
licentie: MIT (LICENSE-bestand; package.json zegt ook MIT)
commercieel: ja (met copyrightregel)
tags: [el-cartel, bron]
---

## Wat het is
three-mesh-bvh van Garrett Johnson: een bounding volume hierarchy voor three.js-meshes, zodat raycasts, dichtstbijzijnde-punt-vragen en "raakt dit volume dat" (shapecast) niet langs elke driehoek hoeven. 3613 sterren, versie 0.10.0 van 24 november 2026, laatste commit 6 december 2026 (dependabot; de code-wijzigingen staan in de changelog), vereist three 0.159 of nieuwer. Er is een `benchmark/`-map met een eigen meetscript (`npm run benchmark`, plus `run-bench-compare.js` om twee versies te vergelijken). Het project heeft ook WebGPU-voorbeelden: SDF-generatie en een GPU-BVH voor padtracing.

## Waarom waardevol voor EL CARTEL
- Standaardgereedschap voor alles waar een straal of een volume tegen gerenderde geometrie moet: landen op een steiger of dek, botsing met hangars, boeien en rotsen, de camera die niet door een eiland gaat, richtstralen. Het hoogteraster van de zee en grote eilanden hoeven niet via BVH (een hoogtefunctie is goedkoper), maar de gemodelleerde objecten wel.
- Het bouwen kan buiten de hoofdtaak: `GenerateMeshBVHWorker` (en `ParallelMeshBVHWorker` met `SharedArrayBuffer`, valt terug op de gewone worker als dat ontbreekt). Dat voorkomt een schokje bij het laden van een grote mesh. Versie 0.10.0 heeft ook een terugval naar een voorgebundelde worker via blob-URL als de worker-module niet laadt (bv. vanaf een CDN).
- Voor onze wereldgrootte relevant: in 0.10.0 neemt `ndcToCameraRay` de camera-naar-wereld-matrix en de inverse projectie in plaats van de inverse model-view-projectie, zodat de straal nauwkeurig blijft als de camera ver van de oorsprong staat (changelog, in mijn woorden).
- `refit` past de grenzen aan als alleen de vertexposities veranderen (goedkoper dan opnieuw bouwen).

## Hoe te gebruiken
MIT: gebruiken mag, met de copyrightregel. Gebruik de eigenschap `firstHitOnly` op de raycaster waar het kan: de API-tekst zegt dat alleen de eerste treffer opleveren meestal veel sneller is dan alle treffers. Meetlat voor onze eigen botsingsmeshes: laat het meetscript van de repo of een eigen test draaien op onze echte vliegtuig- en havenmeshes op de zwakste laptop, en leg de uitkomst in de notities. Let op de grens uit de README: geometrie met morph targets of skinning kan niet rechtstreeks, en een groep per geometrie krijgt een eigen boomwortel.

## Links
- Repo: https://github.com/gkjohnson/three-mesh-bvh
- Voorbeelden: https://gkjohnson.github.io/three-mesh-bvh/raycast.html (gaf HTTP 200), ook `asyncGenerate.html`, `webgpu_sdfGeneration.html`
- Changelog: https://github.com/gkjohnson/three-mesh-bvh/blob/master/CHANGELOG.md
- Meetscript: https://github.com/gkjohnson/three-mesh-bvh/tree/master/benchmark

## Onzeker
- Gemeten winst: de repo bewaart geen uitkomsten. De README zegt alleen "500 rays against an 80,000 polygon model at 60fps" (zonder toestel, zonder datum); dat is een belofte bij een oude gif, geen meting. De changelog noemt winsten zonder opstelling: ongeveer 20% sneller raycasten in 0.7.4 (april 2024), tot ongeveer 10% sneller `bvhcast`, en meerdere keren sneller `BVHComputeData.update` op grote scènes in 0.10.0. Voor zwakke laptops is er dus niets bekend; eigen meting nodig.
- `ParallelMeshBVHWorker` met gedeeld geheugen vraagt in browsers meestal cross-origin-isolatie-headers (algemene kennis, niet in deze repo nagekeken).
- Het geheugengebruik van een BVH per mesh (`estimateMemoryInBytes` bestaat) is voor onze assets niet gemeten.
- De WebGPU-delen zijn door de changelog zelf als onstabiel aangeduid (de klasse-API kan nog veranderen).
- Overlap met de three.ez-notitie: die gaat over een dynamische BVH voor `BatchedMesh` (culling en raycast van instanties), niet over exacte raycasts op één gedetailleerde mesh.
