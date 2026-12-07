---
bron: https://arxiv.org/abs/2609.39564
datum: 2026-12-05
thema: 6 AI-agents die games bouwen
soort: paper + benchmarkdata
licentie: paper CC BY 4.0 (arXiv-pagina); repo en HF-dataset MIT (LICENSE nagekeken, Copyright 2026 KRAFTON)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een benchmark van KRAFTON (paper 30-09-2026, auteurs Seonho Lee, Wonryeol Jeong e.a.) die meet hoe trouw coding agents een lang game-ontwerpdocument (GDD) uitvoeren. Elk van de 100 GDD's (14k tot 26k tokens) wordt omgezet in een vast "contract" van regels, invarianten en afhankelijkheden; een build wordt per eis gekeurd langs drie wegen: broncode lezen, vaste scenario's afspelen (replay) en een bot die adaptief speelt, ook vijandig.

## Waarom waardevol voor EL CARTEL
- **Feedback per eis werkt beter dan algemene herziening.** Op 50 grote GDD's, zelfde startbuilds en zelfde herzieningsagent, twee rondes: herziening met contractfeedback uit code + replay + playtest haalt 74,3, tegen 67,0 voor een keurder die alleen GDD en code leest (+7,3 punten, 10,9 % relatief). Gemeten, niet berekend; uit figuur 6 nagekeken.
- **Code die klopt is geen spel dat klopt.** Ook in de 3D-uitbreiding met **three.js** (3 builds, bijlage H, tabel S21): een Sonic-achtige build krijgt 99,7 op broncode maar 53,5 op replay en 80,0 op playtest. Dat is precies Nathans regel "bestaat in code is niet werkt", nu met getallen op three.js.
- **Afhankelijkheden vinden meer fouten.** Door bij elke eis ook de voorwaarden te volgen, steeg het deel van de echt gefaalde eisen dat de code-inspectie aanwijst van 71,1 % naar 80,2 % (95 %-interval van de winst 6,1 tot 13,0 punten).
- Direct toepasbaar op hoe EL CARTEL keurt: de bible/het ontwerp omzetten naar een vaste lijst eisen met "als X, dan Y"-relaties, die lijst **achterhouden voor de bouwer**, en de keurder per eis bewijs laten leveren uit code, een vaste replay (bv. "vlieg laag over de kade, menigte moet wijken") en een vrije speelbot.

## Hoe te gebruiken
- Als meetlat en werkwijze, niet om na te bouwen. De contractbestanden (`requirements.json`, `rules.json`, `invariants.json`, `scenarios.json` per spel) op Hugging Face tonen hoe zo'n eisenlijst eruitziet; MIT, dus vrij te gebruiken.
- De evaluatiecode is nog **niet** uitgebracht ("Code will be available soon" in de README; laatste repo-commit 08-10-2026). Wacht niet op hun code: het patroon is in een eigen keurscript te bouwen met Playwright op de draaiende game.
- Verwant en tegenhanger: Spec2Game (arXiv 2610.04253, 2D Pygame) vond dat een gedetailleerde specificatie de bouwer +18 punten oplevert, maar een extra gedragschecklist voor de bouwer gemiddeld niets toevoegt. Samen: geef de bouwer een volledig doel, en houd de checklist bij de keurder.

## Links
- Paper: https://arxiv.org/abs/2609.39564
- Projectpagina: https://a2z-gamespec-bench.github.io
- Repo (README, nog zonder code): https://github.com/krafton-ai/a2z-gamespec-bench
- Dataset met contracten: https://huggingface.co/datasets/KRAFTON/A2Z-GameSpec-Bench
- Verwant: [[notities/2026-12-03 GameDevBench beeldfeedback verbetert agents]], [[notities/2026-12-03 WorldBench three.js-werelden keuren]], [[notities/2026-12-04 3D GameDev Arena agents bouwen browsergames]], [[notities/2026-12-03 SceneProof beeld naast referentie met feiten]]

## Onzeker
- De hoofdbenchmark is 2D (Phaser 4.1, TypeScript, Vite). Het three.js-deel is maar 3 builds van één model, zonder herzieningsexperiment: de +10,9 % is niet in 3D gemeten.
- De "self-revision"-basislijn is een aparte evaluatoragent die GDD en code leest, geen bouwer die zichzelf nakijkt. De winst zit dus in contract + speelbewijs, niet in "een andere keurder".
- Herzieningsproef met één model (GPT-5.6-Sol) en twee rondes; geen herhaalde runs gemeld voor die figuur.
- Code nog niet beschikbaar: hoe de adaptieve speelbot precies werkt, is alleen uit de paper bekend.
