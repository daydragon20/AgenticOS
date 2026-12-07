---
bron: https://github.com/obra/superpowers
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: plugin (werkwijze-skills voor coding agents)
licentie: MIT (Copyright 2025 Jesse Vincent)
commercieel: ja (MIT)
tags: [el-cartel, bron]
---

## Wat het is
Superpowers is een set samenwerkende skills die een coding agent een vaste werkwijze opleggen: eerst brainstormen tot een ontwerp, dan een eigen git-worktree, dan een plan in taken van 2 tot 5 minuten (met paden, code en verificatiestap), dan per taak een verse subagent met review, test-first (rood-groen-refactor, code die vóór de test geschreven is gaat weg), review tussen taken en een afsluitstap (tests, mergen of weggooien, worktree opruimen). Gemaakt door Jesse Vincent en Prime Radiant, MIT, ongeveer 332.000 sterren. Staat in Anthropics officiële marketplace (`superpowers@claude-plugins-official`).

## Waarom waardevol
Dit ligt dicht bij Nathans eigen werkregels (één brief per agent, verse bouwer, één worktree per taak, bewijs is een test van rood naar groen, keuren tussen stappen). Het is dus een sterke vergelijkingslat voor zijn eigen `bouwlijn`-skill: waar doet Superpowers iets strenger of slimmer, waar is Nathans opzet beter (blinde keurder op een ander model, achtergehouden scenario's, mutanten)?

## Hoe te gebruiken
Lees de skills (`brainstorming`, `writing-plans`, `subagent-driven-development`, `test-driven-development`, `requesting-code-review`) naast `bouwlijn` en noteer verschillen. Niet blind installeren naast `bouwlijn`: twee werkwijzen die allebei "eerst dit" zeggen, botsen. Let op één tegenstelling: Superpowers schrijft taken met de code erin voor, Nathans regel is "een brief geeft nooit het hoe", behalve bij breekbaar werk.

## Links
- Repo: https://github.com/obra/superpowers
- Gemelde video: https://www.tiktok.com/@sadie.ontech/video/7697561993997225249

## Foto's
Geen.

## Onzeker
- Of de werkwijze betere games oplevert, is niet gemeten; zie de rigor-meting in [[notities/2026-12-03 Claude Code Game Studios rigor-meting]], waar meer proces vooraf juist een slechter spel gaf.
- Test-first werkt goed voor logica, minder voor beeld en spelgevoel in three.js; daar blijven screenshots en een menselijke speelbeurt nodig.
- Het stertal is uitzonderlijk hoog en verandert snel; alleen de README en de LICENSE zijn gelezen, niet elke skill.
- De TikTok-claim over "OmniRoot 1,6 miljard gratis tokens" is niet onderzocht en hoort niet bij deze plugin.
