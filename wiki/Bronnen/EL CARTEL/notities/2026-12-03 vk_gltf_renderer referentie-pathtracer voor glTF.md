---
bron: https://github.com/nvpro-samples/vk_gltf_renderer
melding: https://x.com/doragonhanta/status/2128100748554846481
datum: 2026-12-03
thema: 5 assets en materialen keuren (glTF als waarheid naast three.js)
soort: tool (NVIDIA open-source Vulkan-pathtracer voor glTF) + documentatie
licentie: Apache-2.0 (GitHub-API)
commercieel: ja
tags: [el-cartel, bron]
---

# vk_gltf_renderer: een pathtracer als referentie voor glTF-materialen

## Wat het is
Een open-source sample van NVIDIA (sinds 2019, 481 sterren, laatste push 1 december 2026). Hij toont glTF 2.0-bestanden met een pathtracer op Vulkan, met PBR-materialen, AI-ontruising en een rasterizer om snel te bewerken. Versie 2026.12 (1 december) brengt:
- een nieuw materiaalmodel (BSDF) dat de glTF-specificatie volgt, met multi-scattering en conformiteitstests in `tests/bsdf`;
- een fix voor glasdispersie (glas was donker of gekleurd);
- huid met subsurface scattering zonder zichtbare facetten;
- `File > Render Image` en "render recipes": een configbestand met scène, omgeving en camera dat zonder venster gerenderd kan worden;
- nieuwe documentatie: een uitleg van de pathtracer en een implementatiegids voor Khronos-PBR.

## Waarom waardevol
EL CARTEL laadt GLB's in three.js. Ziet een model er verkeerd uit (te glanzend, glas zwart, metaal vlak), dan weet je niet of het aan het bestand ligt of aan de eigen shaders. Een renderer die de specificatie volgt en dat test, is dan de "juiste" weergave om naast te leggen. Met een recipe kan een script dat doen, zonder mens.

## Hoe te gebruiken (een lat, nooit namaken)
- **Belangrijk: draait niet op Nathans GPU.** De README vraagt minstens een RTX 20-serie; Nathans pc heeft een GTX 1080 Ti. De pathtracer is dus alleen bruikbaar op een andere machine.
- **Wat wel kan op de 1080 Ti:** de Khronos glTF Sample Viewer (Apache-2.0, WebGL, onderhouden, laatste push 2 december 2026) is de officiële referentieweergave van glTF in de browser. Lat: een nieuw asset ziet er in EL CARTEL ongeveer zo uit als in de Sample Viewer, onder dezelfde HDRI. Wijkt het sterk af, dan zoek je eerst in de eigen materiaalinstellingen.
- De implementatiegids voor Khronos-PBR en de uitleg van de pathtracer zijn leesmateriaal voor een agent die materialen in three.js aanpast.
- Niets gedownload of gedraaid.

## Links
- Repo: https://github.com/nvpro-samples/vk_gltf_renderer
- Release 2026.12: https://github.com/nvpro-samples/vk_gltf_renderer/releases/tag/v2026.12
- Khronos glTF Sample Viewer: https://github.com/KhronosGroup/glTF-Sample-Viewer
- Melding: https://x.com/doragonhanta/status/2128100748554846481
- Verwant: [[notities/2026-12-03 glTF Sample Assets testmodellen]], [[notities/2026-12-03 glTF-Validator als asset-poort]], [[notities/2026-12-03 Poly Haven]]

## Foto's
Geen.

## Onzeker
- De GPU-eis komt uit de README ("minimum RTX 20-serie"). Of er een trage terugvaloptie voor oudere kaarten bestaat, staat er niet. Niet getest.
- De precieze CLI-syntax voor het renderen zonder venster heb ik niet gezien; de README verwijst naar de gebruikersgids.
- Dat de Sample Viewer en three.js op hetzelfde beeld uitkomen, is niet gegarandeerd: belichting en tonemapping verschillen. Vergelijk dus met dezelfde HDRI en dezelfde tonemapping.
