---
bron: https://github.com/aimpowerment/ComfyUI-PBR-Material-Generator
aanvulling: https://x.com/dextune/status/2129410247769162134 (post van DEXTUNE, 06-12-2026, gelezen via api.fxtwitter.com)
datum: 2026-12-06
thema: PBR-materialen uit één afbeelding
soort: ComfyUI custom node (Python/torch + Three.js-voorbeeld)
licentie: Apache-2.0 (LICENSE gelezen; naamsvermelding en NOTICE-eisen bij verspreiden); Three.js r170 en fflate 0.8.2 zijn MIT (THIRD-PARTY-LICENSES.txt, niet zelf gelezen)
commercieel: ja (code en de gemaakte maps van je eigen afbeelding; de afbeelding zelf moet jij mogen gebruiken)
tags: [el-cartel, bron]
---

## Wat het is
Een node voor ComfyUI die uit één afbeelding zes kaarten maakt: albedo, diepte, normal, roughness, metalness en AO. De maker noemt het "AI-free". Dat klopt, ik heb `pbr_material_node.py` gelezen (ongeveer 450 regels): alles is eenvoudige rekenwerk in torch.
- Hoogte/diepte is gewoon de helderheid van de pixel (0,2126 R + 0,7152 G + 0,0722 B).
- Normal: kleurverloop (Sobel-achtig) op die diepte plus een zwak kleurverloop op de helderheid.
- Roughness: afgeleid van de diepte (standaard omgekeerd).
- Metalness: helderheid boven een drempel, minder bij sterke kleur; standaard 0, dus zwart.
- AO: het verschil tussen de diepte en een uitgesmeerde diepte (twee schalen).
- Albedo: de afbeelding zelf, met optioneel een eenvoudige schaduwverwijdering (standaard uit).
Er zijn geen modeldownloads en geen netwerkaanroepen; `requirements.txt` is `torch`, `numpy`, `Pillow`. Daarbij komt een Three.js-voorbeeld om het materiaal op meshes te bekijken (licht, tegelen, losse kaarten, eigen HDR/EXR) en een export als GLB of OBJ.

Gecontroleerd (GitHub API, 06-12-2026): 64 sterren, aangemaakt 22-11-2026, laatste push dezelfde dag, 0 open issues, Apache-2.0. Een jong project van één maker.

## Waarom waardevol
Het is een snelle noodoplossing voor een textuur die geen PBR-set heeft, bijvoorbeeld een met FLUX gemaakte of zelf geschilderde plaat voor een bord, muur of kistdeksel. Het eerlijke nadeel: "helderheid als hoogte" is een benadering. Een foto met ingebakken schaduw of kleurverschil krijgt valse diepte, en metalness uit helderheid is een gok. Echte kaarten (ambientCG, Poly Haven, Physically Based) zijn beter waar ze bestaan.

## Hoe te gebruiken (een lat, nooit namaken)
- **Eerst echte PBR-sets**: [[2026-12-02 ambientCG]] en [[2026-12-02 Poly Haven]] zijn CC0 en zijn gemeten of volledig procedureel gemaakt. Deze node alleen voor wat daar niet bestaat.
- Als lat: de formules (helderheid → diepte → normal/AO) zijn zo kort dat een agent ze in een eigen kleine Python- of Blender-stap kan zetten, zonder ComfyUI. Dat geeft ook controle over het resultaat. Eigen code schrijven met de Apache-2.0-vermelding als de formules ergens letterlijk overgenomen worden.
- Keur het resultaat altijd naast een referentie: render het materiaal in de eigen scène (met een lamp van opzij, zodat diepte zichtbaar wordt) naast een echte ambientCG-textuur van dezelfde soort. Geen goedkeuring op "de kaarten zijn er".
- Niets installeren zonder dat Nathan ComfyUI al gebruikt. Wil hij het toch proberen: eerst `web/three_bundle.min.js` en de scripts nalezen (ik las alleen de Python-node); de node schrijft bij het importeren zelf `pbr_preview.js` en `viewer.html` weg.

## Links
- Repo: https://github.com/aimpowerment/ComfyUI-PBR-Material-Generator
- Post: https://x.com/dextune/status/2129410247769162134
- Verwant: [[2026-12-03 Physically Based API materiaalwaarden]], [[2026-12-03 Effekseer en Material Maker uit tien game-repos]]

## Foto's
De post heeft één afbeelding (https://x.com/dextune/status/2129410247769162134/photo/1); die staat niet in `kijkers/beelden`.

## Onzeker
- Niet gedraaid en niets gemeten: hoe goed de kaarten er in een echte scène uitzien is ONBEVESTIGD.
- "Ultra-fast" is de uitdrukking van de maker; er zijn geen tijden gegeven.
- De README stelt "100 % offline" (Three.js lokaal gebundeld); niet getest.
- Het gebundelde `three_bundle.min.js` en de viewer-bestanden zijn niet gelezen.
- Pas drie weken oud; de README is in zes talen en niet overal even volledig.
