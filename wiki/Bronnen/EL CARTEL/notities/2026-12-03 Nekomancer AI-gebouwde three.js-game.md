---
bron: https://discourse.threejs.org/t/nekomancer-game/93115
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: werkwijze (post-mortem, zelf gerapporteerd)
licentie: onbekend (forumbericht; geen code of licentie gedeeld)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een showcase-draad op het three.js-forum (vanaf juli 2026) van Usnul (Alex), maker van de eigen meep-engine, over Nekomancer: een duistere horde-shooter met katten op three.js, op 16-10-2026 op Steam uitgebracht. Hij zegt dat AI (vooral Claude) het meeste van de code schreef, met sterke menselijke sturing. Zelf opgegeven cijfers: ongeveer 9000 dollar aan tokens, 1380 commits, 311k regels TypeScript (186k bron, 126k tests).

## Waarom waardevol voor EL CARTEL
- Een van de weinige echt uitgebrachte, commerciële three.js-games die grotendeels met AI is gebouwd: bewijs dat de aanpak van EL CARTEL tot een product kan leiden, en een idee van de schaal (kosten, commits, testverhouding bijna 2 op 3).
- De maker noemt een headless simulator die het spel honderden keren versneld speelt als zijn waardevolste tool voor balans. Voor EL CARTEL: een simulator voor missies, economie en routes kan hetzelfde doen.
- Zijn lessen sluiten aan bij de werkregels: hoge effort loont, één gesprek per onderwerp (ongeveer 300 in totaal), geregeld laten herstructureren, eigen tools voor assetkeuze, levels, geluid en balans.
- Dezelfde maker als [[2026-12-03 Usnul schaduwatlas met frame-budget]].

## Hoe te gebruiken
- Als meetlat voor werkwijze en schaal, niet als stijl (gestileerd en duister, geen realisme) en niet om na te bouwen. Er is geen code gedeeld.
- Zijn beeldketen (FLUX met LoRA, vijf varianten, AI kiest eerst, mens verfijnt) en geluid via een generatief model zijn ideeën, geen opdracht; de regel "kunnen is geen reden om te doen" blijft gelden.

## Links
- Forumdraad: https://discourse.threejs.org/t/nekomancer-game/93115
- Steam: https://store.steampowered.com/app/5066530/Nekomancer/

## Onzeker
- Alle cijfers zijn zelf gerapporteerd, zonder bonnen of openbare repo.
- De simulatorcijfers kloppen niet vanzelf: 320 speelbeurten van tot een uur op ongeveer honderd keer versneld is ruwweg drie uur rekenen, niet de genoemde twintig minuten, tenzij parallel of korter; dat legt de draad niet uit.
- "AI schreef het meeste" zegt niets over hoeveel menselijke uren erin zaten.
- Het is een forumdraad die over maanden is aangevuld; latere berichten kunnen eerdere cijfers vervangen.
