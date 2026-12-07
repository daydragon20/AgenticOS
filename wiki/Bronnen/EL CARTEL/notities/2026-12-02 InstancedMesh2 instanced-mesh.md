---
bron: https://github.com/agargaro/instanced-mesh
datum: 2026-12-02
thema: Realistische mensen en menigtes op het web
soort: bibliotheek
licentie: MIT (gecontroleerd via gh repo view en het LICENSE-veld van de repo)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
`@three.ez/instanced-mesh` (klasse `InstancedMesh2`) is een uitbreiding op de gewone three.js `InstancedMesh`. Het voegt per-instance frustum culling toe (met een dynamische BVH), sorteren, zichtbaarheid en doorzichtigheid per instance, eigen uniforms per instance, LOD en schaduw-LOD, en geskinde instances (`initSkeleton` plus `setBonesAt`). De repo is van juni 2024, heeft 489 sterren, de laatste commits zijn van 5 en 6 oktober 2026 (CPU-benchmarks, echte WebGL-browsertests), package-versie 0.3.16, en vraagt three.js >= 0.186.

## Waarom waardevol voor EL CARTEL
- Een archipel vol palmen, struiken en huisjes is precies het geval waarin duizenden instances van boven bijna allemaal buiten beeld of ver weg zijn. Per-instance culling en LOD zijn daar de kern. De eigen demo "1kk static trees" (een miljoen bomen) is een concrete maat om tegenaan te meten.
- Voor menigtes in een haven of dorp: de demo "Skinning 3k instances" laat geanimeerde figuren als instances zien, met LOD erbij. Dat is het enige echt geanimeerde-menigte-voorbeeld in deze zoektocht dat een repo, een licentie en recente onderhoud heeft.
- De repo heeft een map `benchmarks`, een `llms.txt` en tests; dat is een bruikbaar voorbeeld van hoe je prestatieclaims hard maakt.

## Hoe te gebruiken
MIT: als npm-afhankelijkheid te gebruiken, ook commercieel, met behoud van de copyrightregel in de licentie. Het is een bouwsteen, geen vervanging van een eigen oordeel: eerst een eigen meting op de doelhardware (de zwakke laptops uit thema 9) voor we erop vertrouwen. Het is een meetlat voor "wat kan met instancing", niet iets om na te bouwen. Niets geïnstalleerd of uitgevoerd tijdens deze keuring.

## Links
- Repo: https://github.com/agargaro/instanced-mesh
- Docs en voorbeelden: https://agargaro.github.io/instanced-mesh/
- Demo skinning (3k instances): https://stackblitz.com/edit/three-ezinstancedmesh2-skinning?file=src%2Fmain.ts&embed=1&hideDevTools=1&view=preview
- Demo LOD: https://stackblitz.com/edit/three-ezinstancedmesh2-instancedmeshlod?file=src%2Fmain.ts&embed=1&hideDevTools=1&view=preview
- Demo 1kk bomen: https://stackblitz.com/edit/three-ezinstancedmesh2-1kk-static-trees?file=src%2Fmain.ts&embed=1&hideDevTools=1&view=preview

## Onzeker
- Ik heb geen demo gedraaid, dus geen eigen cijfers over beeldsnelheid of hoeveel geanimeerde figuren echt haalbaar zijn.
- De README noemt geen WebGPU en geen GPU-culling; of het onder een WebGPU-renderer even goed werkt, staat er niet.
- Hoe duur het skinnen per instance is (CPU of GPU, hoeveel botten) heb ik niet uitgezocht.
- De laatste GitHub-release (r3) is van maart 2025, terwijl de package-versie en de commits verder zijn; welke versie je op npm krijgt, moet je nakijken.
- Een duidelijke "dit is een mens"-pijplijn (avatars met LOD naar instances) zit er niet in; dat moet je zelf aan elkaar zetten.
