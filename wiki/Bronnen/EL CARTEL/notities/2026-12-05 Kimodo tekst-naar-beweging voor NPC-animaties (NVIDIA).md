---
bron: https://github.com/nv-tlabs/kimodo
datum: 2026-12-05
thema: 4 Realistische mensen en menigtes op het web
soort: model + code (offline animatiegenerator)
licentie: code Apache-2.0 (LICENSE nagekeken); SOMA- en G1-gewichten NVIDIA Open Model License (tekst gelezen, versie 24-10-2025); SMPL-X-gewichten NVIDIA R&D-licentie (niet commercieel); tekst-encoder Meta-Llama-3-8B-Instruct (gated, Llama 3-licentie)
commercieel: ja (SOMA-variant), nee (SMPL-X-variant)
tags: [el-cartel, bron]
---

## Wat het is
Kimodo is een diffusiemodel van NVIDIA dat menselijke beweging maakt uit een tekstzin, eventueel vastgezet met keyframes, posities van handen en voeten, een 2D-pad of waypoints. Getraind op 700 uur studio-mocap (Bones Rigplay 1), uitgebracht 16-03-2026, 4.503 sterren; laatste code-commit 15-10-2026 (v1.2-modellen, benchmarkfix). Er is een lokale webdemo en een CLI.

## Waarom waardevol voor EL CARTEL
- Een menigte op een markt, kade of landingsbaan heeft tientallen verschillende korte bewegingen nodig (kisten sjouwen, wijzen, leunen, wegrennen voor een laag overvliegend toestel). Kimodo maakt die offline uit tekst, met een pad als beperking: "loopt langs deze lijn naar de steiger" kan rechtstreeks als 2D-waypoints.
- Uitvoer voor het SOMA-skelet (77 gewrichten) kan als **BVH** (CLI-vlag `--bvh`, of in de demo onder Exports). Dat is het bruikbare pad naar three.js: BVH → retargeting naar het eigen rig → GLB-clip. Zie [[notities/2026-12-04 upf-gti retargeting en IK-solvers voor three.js]].
- Voetcontacten zitten per frame in de NPZ (hiel en teen links en rechts) en er is nabewerking tegen glijdende voeten. Handig om voet-IK te voeden, zie [[notities/2026-12-04 three-player-controller voet-IK met voorspelde voetplaatsing]].
- De meegeleverde benchmark (op BONES-SEED) is een meetlat als later een ander bewegingsmodel wordt vergeleken.

## Hoe te gebruiken
- Alleen als **gereedschap op de bouw-pc**, nooit in de browser: de uitvoer (BVH-clips) gaat het spel in, het model niet. NVIDIA claimt geen eigendom van uitvoer.
- Kies de **SOMA-modellen** (standaard `Kimodo-SOMA-RP-v1.2`). De SMPL-X-variant valt onder een R&D-licentie en is niet commercieel: niet gebruiken.
- De NVIDIA Open Model License laat commercieel gebruik, aanpassen en verspreiden toe. Voorwaarden: bij verspreiding van het model zelf de licentie en een Notice-regel meegeven; rechten vervallen als je de veiligheidsvangrails omzeilt of NVIDIA aanklaagt over het model; NVIDIA mag de licentie later bijwerken.
- **Poort voor Nathan:** de tekst-encoder is het gated model `meta-llama/Meta-Llama-3-8B-Instruct`. Dat vraagt een Hugging Face-account met toegang en een token. Account aanmaken of toegang vragen beslist Nathan, niet een agent.
- Hardware: ~17 GB VRAM op GPU; met `TEXT_ENCODER_DEVICE=cpu` minder dan 3 GB, trager. Meld een run aan bij de Wachter (klasse 3) en meet eerst de vrije schijf (modellen plus Llama 8B zijn samen vele GB).
- Het is een meetlat en een bron van ruwe clips, geen vervanging van keuren: elke clip naast een referentie bekijken op het eigen rig.

## Links
- Repo: https://github.com/nv-tlabs/kimodo
- Model (aanbevolen): https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2
- Licentie: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Technisch rapport: https://research.nvidia.com/labs/sil/projects/kimodo/assets/kimodo_tech_report.pdf
- Docs (exports, CLI): https://research.nvidia.com/labs/sil/projects/kimodo/docs/
- SOMA-lichaamsmodel (Apache-2.0): https://github.com/NVlabs/SOMA-X
- Verwant: [[notities/2026-12-03 100STYLE looppatronen mocap]], [[notities/2026-12-03 CMU Motion Capture Database]]

## Onzeker
- De zoeker meldde ook **GLB**-uitvoer; dat vond ik niet in de repo (wel NPZ, BVH, AMASS-NPZ, MuJoCo-CSV). GLB moet dus via eigen retargeting.
- Niet zelf gedraaid: kwaliteit van clips voor alledaagse NPC-handelingen en hoe het SOMA-skelet op ons rig past, is ONBEVESTIGD.
- Wat de Llama 3-licentie precies eist als alleen de encoder lokaal draait (geen verspreiding), heb ik niet bij de bron nagelezen.
- NVIDIA's realtime-opvolger ARDY (07-2026) wordt in de README genoemd maar is niet gecontroleerd.
