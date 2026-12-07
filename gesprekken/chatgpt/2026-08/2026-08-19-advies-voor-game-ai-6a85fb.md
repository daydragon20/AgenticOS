---
bron: chatgpt
datum: 2026-08-19
titel: "Advies Voor Game AI"
beurten: 6
id: 6a85fb46-f588-83eb-9ffe-c1402f888dcb
tags: [gesprek, chatgpt]
samenvatting: "Weet niet hoe hij zijn leader-AI laat doen wat hij verwacht bij game bouwen"
---

# Advies voor game-AI: de leader-agent laten denken en werken

> Onderwerp: [[Onderwerp - Ai-en-agents]] — Weet niet hoe hij zijn leader-AI laat doen wat hij verwacht bij game bouwen

## Kern
- Nathan had een leader-agent (Claude Code) die bij het bouwen van de game ECLIPSE niet deed wat hij verwachtte, ondanks veel instructies. Hij vroeg advies over de prompt, de structuur en CLAUDE.md.
- De AI zag het probleem als "verkeerde autonomie": de agent mat productie van bestanden (bijvoorbeeld "4 missies" uit het aantal .uasset-bestanden), niet van een speelbaar spel.
- Nathan plakte de audit van de agent: de slice bestaat als skelet, 0 van 64 missies is aantoonbaar uitgespeeld, 0 van 295 scenes is ingesproken. Vijf grootste gaten: geen onboarding, het gevecht voelt niet, de look is één kleur, beweging glitcht, en begin en eind zijn onaf en ongezien.
- Volgorde: eerst gevecht en beweging, dan de look, dan begin en eind, dan onboarding, dan de wereld.
- De AI wees op één fout in CLAUDE.md: de zin "je bent klaar als een agent kan nakijken dat die zin waar is, zonder dat hij speelt" moest weg, en vervangen worden door REPOSITORY-STATE is niet GAME-STATE.

## Uitgewerkt
- CLAUDE.md bepaalt de denkwijze van de leader (hoe beslissen, controleren, handelen), niet de inhoud van het spel.
- Losse documenten: BIBLE.md (wat het spel moet worden), CURRENT_STATE.md (wat het nu is), ROADMAP.md (waar nu naartoe), QUALITY_BAR.md (wanneer iets goed genoeg is).
- Een "Lead Reasoning Layer" toevoegen: hoe de agent problemen interpreteert, oorzaken zoekt en prioriteiten kiest.
- Regels uit de werkwijze van het project: wacht nooit, een groene test is geen bewijs voor iets dat de speler ziet, meet voor je concludeert, bouw van onder naar boven, en elke ronde verandert iets dat de speler ziet.
- Bewijs voor "af": een opname van dertig seconden, niet een groene test.

## Verwant
- [[eclipse-webgame|ECLIPSE webgame]]
- [[controletoren-eclipse|Controletoren ECLIPSE]]
