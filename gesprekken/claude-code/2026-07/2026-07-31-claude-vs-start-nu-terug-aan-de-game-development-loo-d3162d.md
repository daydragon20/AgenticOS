---
bron: claude-code
datum: 2026-07-31
titel: "claude vs start nu terug aan de game development loop is hij helemaal s"
beurten: 683
id: d3162d30
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Legt aanpak game-development-loop uit: scope, kwaliteit, agents met systeemprompts, verhaal eerst"
---

# ECLIPSE: aanpak van de game-development-loop

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Legt aanpak game-development-loop uit: scope, kwaliteit, agents met systeemprompts, verhaal eerst

## Kern
- Nathan legde uit hoe VS Claude de hele game moet aanpakken: met scope-limiet en kwaliteit, verschillende agents met uitgeschreven systeemprompts, en eerst de volledige verhaallijn (goed onderzocht, authentieke dialoog, geënt op echte games).
- Daarna de wereld uitschrijven en bouwen, en vroeg de basis-HUD (vizier-info, minimap, munitie). Die maakt testen en renderen veel sneller.
- Claude las eerst de bestaande repo (17 GDD-docs, specs, 4 agents, risk-first uitvoeringsplan) en hield die. Het verwierp pure waterfall en koos twee parallelle sporen: schrijfspoor (alles uitschrijven) en stemspoor (gepriorteerd inspreken).
- De bouw leverde onder meer: schrijfbijbel, stemproductie-document (doc 19), vijf nieuwe agents, quality mandate, wereldopbouwstandaard, debugdiscipline, een contextdieet-kaart, een startprompt en een live dashboard.
- Opschoning: 1,9 GB screenshots teruggebracht (1,8 GB vrij), automatisch op 50 gehouden.

## Uitgewerkt
- ElevenLabs-rekensom: 1 credit is ongeveer 1 teken, dus 310.000 credits zijn ongeveer 50.000 woorden of 5 tot 6 uur audio. De campagne blijkt 160+ uur (34 storymissies plus 8 loyaliteitsmissies), dus schrijven is gratis maar inspreken moet geprioriteerd worden.
- De vijf agents: story-architect, hud-builder, dialogue-writer, dialogue-critic, voice-director.
- Debugdiscipline: het trillen en het inslagspoor zijn bekende Unreal Engine-problemen met gedocumenteerde oorzaken (onder andere oscillerend blendgewicht in Layered Blend Per Bone); eerst opzoeken in plaats van lang raden.
- Wereldopbouw: verkeersborden zijn niet alleen lelijk maar een fictiebreuk.
- Dashboard op http://127.0.0.1:8377/ (ververst elke 5 seconden): tabbladen Nu, Agents, Documenten, Beeld, Schrijflaag, Taken en Historie; liet 9 agents live zien.
- Afsluiting: de oude sessie werkte vanuit een verouderde context; Nathan plakt de NIEUWE_CHAT_PROMPT in een verse chat zodat alle agents beschikbaar zijn, met HUD eerst en story-architect parallel. 185 tests groen.

## Over Nathan
- Heeft een maandabonnement bij ElevenLabs met 310.000 credits en wil dat volledig benutten.
- Werkt vanuit principes: eerst een fundering, zodat latere veranderingen cosmetisch zijn; wil dat agents onderzoek doen in plaats van de kortste weg te nemen.
- Let op staande regels en vraagt dat ze in alle documenten doorgevoerd worden.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]] [[controletoren-eclipse|Controletoren ECLIPSE]]
