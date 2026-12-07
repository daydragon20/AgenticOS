---
bron: https://arxiv.org/abs/2610.23986
datum: 2026-12-05
thema: 6 AI-agents die games bouwen
soort: paper + benchmark (code en data)
licentie: repo MIT en HF-dataset MIT (LICENSE en dataset-kaart nagekeken); paper arXiv non-exclusive (geen CC)
commercieel: ja (code en rubrics); referentiebeelden onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een benchmark van het Qwen-team (Alibaba) met Zhejiang University en CUHK (paper 20-10-2026, eerste auteur Xinyu Fang) die meet hoe goed agents in Blender 3D maken uit tekst, foto's, video of specificaties: 223 taken, van gebouwen en producten tot landschappen en game-assets. Het ingeleverde `.blend`-project wordt vanuit meerdere hoeken gerenderd en gekeurd op 2.651 ja/nee-eisen per taak plus acht beeldkwaliteitsscores, half om half samengevoegd.

## Waarom waardevol voor EL CARTEL
- Nathans pijplijn legt **voorwerpen bij Blender** (gebouwen, gevels, props), gebouwd door Claude Code-agents via MCP. BlenderWorld meet precies dat, en de meeste modellen draaiden er in **Claude Code** met een Blender-MCP.
- Uitkomsten (tabel 2, gemeten, één run per taak): GPT-6-Astra 79,9, Opus-5 73,0, GPT-5.6-Sol 67,7, Opus-4.8 57,0. Zelfs de beste haalt maar op 42,2 % van de taken álle eisen (Opus-5: 25,6 %). Opus-5 gebruikt gemiddeld 158 beurten en 241k uitvoertokens per taak, de winnaar 46 beurten.
- Zwakke plekken die voor een tropische archipel tellen: natuur en landschappen, personages en dieren scoren lager dan gebouwen en procedurele game-assets. De auteurs zien dat agents op "2D-trucs" leunen: het ziet er van één kant goed uit, maar de 3D-vorm, contact en aansluiting kloppen niet.
- Werkwijze om over te nemen in de eigen assetkeuring: eisen per asset als ja/nee-lijst die de bouwer **niet** ziet, renders vanuit meerdere vaste hoeken plus een scène-inspectie (maten, materialen), en een aparte score voor beeldkwaliteit.
- Les voor de keurder: VLM-rechters stemmen tot 83 % overeen met mensen, maar bij artefacten die dicht bij elkaar scoren (< 10 punten verschil) zakt dat naar 56 tot 69 %. Een krap verschil is dus "onbeslist", geen winnaar.

## Hoe te gebruiken
- Als meetlat: een handvol taken uit de categorieën architectuur en game-assets draaien met de eigen bouwer-opzet, om te zien of een nieuwe werkwijze of een nieuw model beter Blender-werk levert. Niet om de taken na te bouwen.
- Grenzen: draait op Linux met Blender 4.2.10, Node 22 en Claude Code als scène-inspecteur, plus een **betaald** vision-model als rechter (in de paper GPT-5.6-terra voor alle drie de rollen). Elke keuringsrun kost dus geld: eerst `--dry-run`, kosten tonen, Nathans OK. Op Windows waarschijnlijk via WSL of Docker.
- Code MIT, dus de rubriccategorieën en het keurprotocol mogen in een eigen keurscript.

## Links
- Paper: https://arxiv.org/abs/2610.23986
- Projectpagina met ranglijst: https://blenderworld.github.io
- Repo: https://github.com/QwenLM/BlenderWorld
- Dataset: https://huggingface.co/datasets/Qwen/BlenderWorld
- Verwant: [[notities/2026-12-03 SceneProof beeld naast referentie met feiten]], [[notities/2026-12-04 3D GameDev Arena agents bouwen browsergames]], [[notities/2026-12-04 VLM clipping-detectie als hoge-recall filter]], [[notities/2026-12-04 hullyeah mesh-poort voor driehoeksbudget, LOD en collision]], [[notities/2026-12-05 A2Z GameSpec-Bench keuren per GDD-eis met replay en playtest]]

## Onzeker
- De dataset-kaart zegt MIT, maar de taken gebruiken "echte" referentiefoto's en -video's; of die allemaal herverdeelbaar zijn, staat er niet bij. Alleen intern gebruiken.
- Eén run per model per taak, geen spreiding gemeld; verschillen van een paar punten tussen modellen zijn dus zwak.
- Niet zelf gedraaid; de repo is jong (eerste commit 14-10-2026, laatste 20-10-2026) en het is onbekend of hij onderhouden wordt.
- Meet Blender-projecten, niet de export naar GLB en three.js: driehoeksbudget, LOD en hoe het asset er in de browser uitziet, vallen erbuiten.
