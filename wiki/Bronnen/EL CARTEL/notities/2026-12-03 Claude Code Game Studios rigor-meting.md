---
bron: https://github.com/Donchitos/Claude-Code-Game-Studios
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: repo (template: gamestudio van agents in Claude Code)
licentie: MIT
commercieel: ja (MIT)
tags: [el-cartel, bron]
---

## Wat het is
Een projecttemplate dat een gamestudio nabootst in de `.claude/`-map: 49 agents (3 directors, 8 afdelingsleiders, 23 specialisten plus engine-specialisten), 75 skills, 15 hooks en 14 padgebonden regels. Ondersteunt Godot 4, Unity, Unreal 5 en een webroute met een three.js-, Phaser- of PixiJS-starter. Directors draaien op Opus, de rest erft het sessiemodel. MIT, ongeveer 41.800 sterren bij dit bezoek. De TikTok-claim "49 agents met rollen" klopt.

## Waarom waardevol
Het waardevolle is wat de README **zelf meet**, niet het aantal agents:
- Uit dezelfde brief bouwden ze games op twee niveaus van `modes.rigor`. `minimal`: 1 document (de brief) en 0 minuten voor de eerste regel spelcode. `standard`: 30 documenten en 58 minuten. Twee blinde keurders en een menselijke playtest zetten de `standard`-build **op de laatste plaats**. Hun besluit: de extra papieren gaven traceerbaarheid, geen beter spel, dus het lichte pad werd de standaard.
- Dat bevestigt met een meting Nathans eigen regel "diepte komt van focus, niet van een lijst onderdelen" en waarschuwt tegen een studio van tientallen rollen bouwen omdat het kan.
- `/prototype` speelt het spel headless in Chrome/Edge met vooraf vastgelegde toetsen, maakt screenshots en markeert elke regel van de brief als gebouwd, ontbrekend, kapot of niet beoordeeld. Zonder browser meldt het "niet beoordeeld" in plaats van te slagen: een eerlijke leeg-of-fout-melding.
- De overdrachtskaart eindigt altijd met "Not yet played by a person". Goede gewoonte: zeg hardop wat nog niet door een mens gezien is.

## Hoe te gebruiken
Lat, geen mal. Niet het template installeren over EL CARTEL heen: de rollenstructuur botst met de bestaande Regisseur-opzet. Wel lezen: het rigor-stuk in de README, de `/prototype`-skill (browsercheck per briefregel) en het formaat van de overdrachtskaart. Vergelijk met [[Dead Air Game Studio]], die ook blind keurt.

## Links
- Repo: https://github.com/Donchitos/Claude-Code-Game-Studios
- Bespreking van de eigen test: https://www.developersdigest.tech/blog/claude-code-game-studios-49-agents-rigor-analysis-2026
- Gemelde video: https://www.tiktok.com/@boss_automations/video/7700179447982394646

## Foto's
![[kijkers/beelden/tt-7700179447982394646-1.jpg]]

## Onzeker
- De rigor-test is klein: drie game-ideeën voor de eerste build, één game voor het verder groeien. De README noemt het zelf "not yet a pattern". Het niveau `full` is niet gemeten.
- Welke games, welke scores en wie de blinde keurders waren (mens of model) staat niet in de README.
- De engineroutes (Godot, Unity, Unreal) slagen voor eigen checks maar zijn niet zo getest als de webroute.
- Aantallen agents en skills verschillen tussen bronnen en versies (48/49 agents, 72-75 skills); het stertal verandert snel.
