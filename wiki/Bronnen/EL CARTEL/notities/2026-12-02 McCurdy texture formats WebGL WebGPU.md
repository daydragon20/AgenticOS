---
bron: https://www.donmccurdy.com/2024/02/11/web-texture-formats/
datum: 2026-12-02
thema: 9 Prestaties op zwakke laptops
soort: techniek
licentie: onbekend (blogartikel van Don McCurdy; geen licentie vermeld)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Artikel van Don McCurdy (onderhouder van glTF Transform en veel three.js-glTF-gereedschap), gepubliceerd 2024-02-11, over welk textuurformaat je kiest voor WebGL en WebGPU. Vergelijkt PNG/JPEG/WebP/AVIF (CPU-decodering, ongecomprimeerd naar de gpu), gpu-formaten (ETC, ASTC, BC, PVRTC) en KTX2 met Basis Universal (ETC1S of UASTC, tijdens het laden omgezet naar wat de gpu kan).

## Waarom waardevol voor EL CARTEL
- Concrete getallen: ongecomprimeerd = breedte x hoogte x 4 x 1,333 bytes met mipmaps; een textuur van 4096 x 4096 kost ongeveer 90 MB op de gpu, ongeacht de bestandsgrootte. Gpu-compressie geeft 4 tot 8 keer minder geheugen en snellere uploads.
- Heldere keuzeregels: eerste paint snel = WebP/AVIF; lange sessies met veel textuur = KTX2; ETC1S voor kleur, UASTC voor normal maps; HDR zo klein mogelijk.
- Praktisch voor three.js: `GLTFLoader` ondersteunt WebP en KTX2 via `KHR_texture_basisu`; `renderer.initTexture()` laat je op het laadscherm uploaden in plaats van pas bij de eerste render; `ImageBitmapLoader` haalt decodering van de hoofd-thread. Gereedschap: glTF Transform CLI.
- Precies wat een open wereld met veel eilanden op een zwakke laptop nodig heeft: gpu-geheugen is daar de eerste grens.

## Hoe te gebruiken
Een artikel met aanbevelingen. Eerst op onze eigen assets meten (gpu-geheugen, laadtijd, beeldkwaliteit) en dan beslissen; geen cijfers klakkeloos overnemen. Geen licentieprobleem: het is kennis.

## Links
- https://www.donmccurdy.com/2024/02/11/web-texture-formats/
- glTF Transform: https://gltf-transform.dev
- Khronos KTX-Software (toktx): https://github.com/KhronosGroup/KTX-Software

## Onzeker
- Van 2024: de ondersteuning van AVIF/WebP en WebGPU is sindsdien veranderd; de aanbevelingen niet nagelopen tegen de nieuwste browsers.
- De kwaliteit van ETC1S bij tropische kleurverlopen (banding) is niet gemeten.
- De verhouding "KTX2 voor lange sessies, WebP voor snelle start" is zijn oordeel, geen meting van ons.
