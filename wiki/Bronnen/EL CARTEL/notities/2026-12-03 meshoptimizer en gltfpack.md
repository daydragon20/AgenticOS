---
bron: https://github.com/zeux/meshoptimizer
datum: 2026-12-03
thema: 9 Prestaties op zwakke laptops
soort: bibliotheek en commandoregeltool
licentie: MIT (LICENSE in de repo)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
meshoptimizer van Arseny Kapoulkine is de standaardbibliotheek om meshes kleiner en sneller te maken: vertexcache-optimalisatie, kwantisatie, vereenvoudiging voor LOD's en een eigen compressie. De bijbehorende tool `gltfpack` past dat allemaal in één stap toe op een glTF-bestand, voegt meshes samen om draw calls te sparen en kan textures naar KTX2 of WebP omzetten. Actief: laatste push 02-12-2026, release v1.3 op 25-09-2026, ruim 9.000 sterren.

## Waarom waardevol voor EL CARTEL
- Elk model (vliegtuig, steigers, huizen, palmen) moet klein binnenkomen en snel uitpakken op een schoollaptop. three.js ondersteunt de compressie sinds r122 via `GLTFLoader.setMeshoptDecoder`; de decoder zit al in three.js (`examples/jsm/libs/meshopt_decoder.module.js`).
- De README zegt dat de decoder op 3 tot 6 GB/s draait op moderne desktop-CPU's en dat Draco de volgorde van vertices verstoort en trager uitpakt. Snel uitpakken telt op een zwakke CPU bij het streamen van eilanden.
- `-si R` maakt een vereenvoudigde versie (verhouding R van de driehoeken) en `meshopt_simplify` geeft een foutmaat waarmee je de LOD-afstand kiest. Dat is de bouwsteen naast de al goedgekeurde impostors.
- Het samenvoegen van meshes past direct bij de notitie over WebGPURenderer die traag wordt bij veel losse meshes.

## Hoe te gebruiken
MIT: vrij te gebruiken, ook commercieel. Als vaste stap in de assetketen (bv. `gltfpack -cc -tc`), en eerst meten op een schoollaptop wat het oplevert. Kopieer de copyrightregel mee als de bibliotheek in het spel zit.

## Links
- Repo: https://github.com/zeux/meshoptimizer
- gltfpack-documentatie: https://github.com/zeux/meshoptimizer/blob/master/gltf/README.md
- glTF-extensie: EXT_meshopt_compression / KHR_meshopt_compression

## Onzeker
- De vergelijking met Draco is in de README kwalitatief; een eigen getal ("x keer sneller dan Draco") heb ik niet bij de bron gevonden. De oude gist uit 2019 die de zoeker las, is niet nagekeken.
- gltfpack ondersteunt Draco-invoer niet; bestaande Draco-bestanden moeten eerst terug.
- `-tc` (KTX2) vraagt een volledige build met Basis Universal; niet nagegaan of de npm-versie dat meelevert.
- Snelheden gelden voor desktop-CPU's; op een schoollaptop niet gemeten.
