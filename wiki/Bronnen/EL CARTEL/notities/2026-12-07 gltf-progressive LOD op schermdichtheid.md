---
bron: https://github.com/needle-tools/gltf-progressive
datum: 2026-12-07
thema: 9 Prestaties op zwakke laptops
soort: bibliotheek (progressieve mesh- en textuur-LOD voor glTF in three.js)
licentie: MIT (LICENSE-bestand, "Copyright (c) 2026 Needle Tools", toegevoegd 14 april 2026; npm zegt ook MIT)
commercieel: ja voor de bibliotheek; de LOD-bestanden maken kan via Needle Cloud (hosting en pijplijn van Needle, voorwaarden en prijs niet nagekeken)
tags: [el-cartel, bron]
---

## Wat het is
`@needle-tools/gltf-progressive` (22 sterren, repo van Needle Tools): een loader-plugin voor `GLTFLoader` die een glTF eerst met de laagste mesh- en textuurniveaus laadt en later per mesh naar een hoger niveau schakelt. De standaardtak `main` staat op 14 april 2026; de actieve code staat op de takken `dev` en `release/*`: stabiele versie 3.6.2 (12 oktober 2026) en een canary 4.0.0 van 27 november 2026 op npm; de `dev`-tak heeft in november 2026 WebGPURenderer-ondersteuning (alpha, commitberichten van 17 november).

## Waarom waardevol voor EL CARTEL
- Het schakelcriterium is geen afstand maar schermdichtheid. Uit `src/lods.manager.ts` (gelezen): elk mesh-niveau heeft een `densities`-waarde per primitief; de manager deelt die door de schermdekking van het object, en neemt het eerste niveau waarvan het resultaat onder `targetTriangleDensity` blijft (standaard 200.000: de gewenste hoeveelheid driehoeken als het object het scherm vult). Voor texturen kiest hij op basis van de grootte in schermpixels. Dat past op ons probleem: dezelfde eiland- of havenmesh vanaf 2 km en vanaf 100 m, op een klein of groot scherm.
- Het zichtbare effect is "snel iets in beeld, daarna scherper", dus een kortere laadtijd naar de eerste vlucht. Er is een wachtrij voor gelijktijdige downloads (`maxConcurrentLoadingTasks`, standaard 50), een datasaver-modus, en automatische KTX2-, WebP-, Draco- en Meshopt-ondersteuning.
- Lage-poly-LOD's kunnen worden gebruikt voor raycasts (`useRaycastMeshes(true)`), wat past bij de BVH-notitie.
- Het extensieformaat `NEEDLE_progressive` is openbaar beschreven (`NEEDLE_progressive/README.md`): per mesh een lijst `lods` met `path`, optioneel `hash`, `densities`, `indexCount`, `vertexCount`; per textuur `lods` met `path`, `width`, `height`. Dat is een kant-en-klaar schema voor onze eigen asset-pijplijn, ook als we de bibliotheek zelf niet gebruiken.

## Hoe te gebruiken
MIT: gebruiken mag. Voor onze keten is de vraag waar de LOD-bestanden vandaan komen: de README wijst voor het genereren naar Needle Cloud of de Needle-integraties voor Unity en Blender (niet gratis nagekeken). Zelf bouwen kan met `gltfpack` en meshoptimizer (zie die notitie) plus een eigen script dat het schema schrijft, maar dat is werk. Als meetlat: laat een verse agent op de zwakste laptop de eerste-frame-tijd en het geheugen meten met en zonder LOD-variant, en vergelijk met de eigen LOD's per eiland.

## Links
- Repo: https://github.com/needle-tools/gltf-progressive
- npm: https://www.npmjs.com/package/@needle-tools/gltf-progressive
- Voorbeeld three.js: https://engine.needle.tools/demos/gltf-progressive/threejs/ (gaf HTTP 200)
- Schema: https://github.com/needle-tools/gltf-progressive/blob/main/NEEDLE_progressive/README.md
- Code: `src/lods.manager.ts` (regels rond 399 en 830 voor de dichtheidsregel)

## Onzeker
- De README zegt "blazingly fast" zonder één getal of toestel; er zijn geen metingen te vinden in de repo of de changelog. De winst voor ons is dus onbekend.
- De demo is niet door mij gedraaid.
- De `main`-tak is stil sinds april; wie de bibliotheek neemt, kiest tussen 3.6.2 (WebGLRenderer) en een alpha/canary van 4.0 (WebGPURenderer-werk). Een canary is niet voor productie.
- Zonder Needle Cloud moeten de LOD-bestanden zelf gemaakt worden; of de NEEDLE-extensie met een eigen pijplijn zonder haperingen werkt, is niet getest.
- 22 sterren: klein gebruikersaantal, dus weinig bekende randgevallen (bv. veel meshes tegelijk).
- De bron is een lead van de dirigent; de URL klopt (de repo bestaat onder `needle-tools/gltf-progressive`).
- Verschilt van de three.ez BatchedMesh-LOD en BundleGroup: die werken op instanties of renderbundels, deze werkt op glTF-assets met losse LOD-bestanden.
