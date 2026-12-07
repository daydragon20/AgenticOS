---
bron: https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them
aanvulling: https://www.anthropic.com/engineering/multi-agent-research-system
vondst: https://www.tiktok.com/@vibecodingiseasy/video/7709773803383049503
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: werkwijze + meetlat (officiële Anthropic-richtlijn over het splitsen in agents)
licentie: Anthropic-artikelen, geen open licentie (alleen lezen en in eigen woorden gebruiken)
commercieel: n.v.t. (kennis, geen code)
tags: [el-cartel, bron]
---

## Wat het is
Een TikTok van @vibecodingiseasy ("what is an agent and when do you need them") zegt dat een crew van subagents 3 tot 10 keer zoveel tokens kost en dat je alleen moet splitsen als de delen elkaar niet nodig hebben. Volgens de video moet je ook geen aparte agents maken voor plannen, bouwen en testen. De echte bron is het artikel *Building multi-agent systems: When and how to use them* van Anthropic (Cara Phillips e.a., 23 januari 2026). De cijfers en de raad in de video komen daaruit.

Wat het artikel zegt (in eigen woorden):
- **Kosten.** Voor dezelfde taak gebruiken meerdere agents doorgaans 3 tot 10 keer meer tokens dan één agent. Dat komt door context die dubbel wordt ingeladen, berichten om af te stemmen en samenvattingen bij elke overdracht.
- **Begin met één agent.** Meerdere agents winnen alleen in drie gevallen: (1) **context beschermen**, als rommel in de context het werk slechter maakt; (2) **parallel werk** aan delen die echt los van elkaar staan; (3) **specialisatie**, als een smallere focus de toolkeuze beter maakt. Buiten die drie kost het afstemmen meestal meer dan het oplevert.
- **Splits op context, niet op rol.** Een indeling naar rol (planner, bouwer, tester, reviewer) werkt vaak averechts: elke overdracht verliest context. In een proef van Anthropic gingen er zelfs meer tokens naar afstemming dan naar het eigenlijke werk. Wie een feature bouwt, schrijft ook de tests ervan. Splits alleen als de context echt los kan.
- **De uitzondering is de keurder.** Een aparte controle-agent werkt goed, omdat keuren weinig context nodig heeft: hij hoeft niet te weten hoe iets gebouwd is. Zijn grootste fout is **te vroeg goedkeuren**. Tegenmiddel: concrete eisen ("draai de volledige testsuite en meld alle fouten" in plaats van "kijk of het werkt"), volledige controles en negatieve tests.

Het oudere engineeringstuk van Anthropic (juni 2025, het onderzoekssysteem) vult aan. Een agent gebruikt ongeveer 4 keer zoveel tokens als een chat, en een systeem met meerdere agents ongeveer 15 keer. In hun test verklaarde het aantal tokens 80 % van de verschillen in prestatie. Codeerwerk heeft minder echt parallelle deeltaken dan onderzoek. Domeinen waar alle agents dezelfde context nodig hebben, passen er slecht bij. Elke subagent krijgt een doel, een uitvoervorm, raad over tools en bronnen, en duidelijke grenzen.

## Waarom waardevol
- Het is de officiële, gemeten onderbouwing van regels die Nathan al heeft: "één agent, één onderwerp, één brief", "elke bouwer begint vers", "een verse keurder oordeelt". Het brief-recept van Anthropic (doel, uitvoervorm, tools, grenzen) ligt dicht bij zijn brief (doel, lat, vloer, grenzen, hoe je meet).
- Het scherpt één punt aan: **een bouwer krijgt een heel stuk, inclusief de tests.** Een EL CARTEL-onderdeel (bijvoorbeeld het voertuigmodel) gaat dus niet van een planner naar een bouwer en dan naar een tester. Eén bouwer neemt plan, code en eigen tests. Alleen de keuring is apart, blind en op een ander model, en daarnaast is er de achtergehouden set.
- Het geeft een maat voor het weekbudget. Elke extra agent in een run moet een van de drie redenen hebben, anders is het 3 tot 10 keer verbruik zonder winst. Dat sluit aan bij de tokenaanvulling in [[notities/2026-12-03 skill-creator en grilling uit vijf Claude-skills]] (agent teams volgens de Claude Code-docs ongeveer 7 keer).

## Hoe te gebruiken
Als lat bij het schrijven van een plan, niet als mal:
- Toets elke voorgestelde agent op de drie redenen (context beschermen, echt parallel, specialisatie). Geen reden betekent geen aparte agent. Zet de reden in het plan.
- Splits een three.js-onderdeel op een grens in de context (eigen map of eigen systeem, eigen werkboom), nooit op fase.
- Geef de keurder eisen die je kunt controleren, plus minstens één negatieve test of nulpaar. "Onbeslist" blijft niet samenvoegen.
- Meet het zelf: één onderdeel met één bouwer tegen dezelfde klus opgesplitst over twee of drie agents. Vergelijk de tokens via `/usage`, de tijd en het keuroordeel. De 3-10x van Anthropic is hun cijfer, niet dat van EL CARTEL.

## Links
- Anthropic, wanneer en hoe meerdere agents: https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them
- Anthropic engineering, het onderzoekssysteem met meerdere agents: https://www.anthropic.com/engineering/multi-agent-research-system
- TikTok: https://www.tiktok.com/@vibecodingiseasy/video/7709773803383049503
- Verwant: [[notities/2026-12-03 Claude Code Game Studios rigor-meting]] (49 agents, meer documenten gaf geen beter spel), [[notities/2026-12-03 Horthy onderzoek-plan-bouw en context]], [[notities/2026-12-03 Superpowers werkwijze-plugin]], [[notities/2026-12-03 Claude Code advisor-tool]]

## Foto's
![[kijkers/beelden/tt-7709773803383049503-1.jpg]]

## Onzeker
- De video zelf heb ik niet bekeken. Het screenshot toont alleen een spelbeeld met ondertitel; de inhoud komt uit de melding van de kijker.
- Dat "plan/bouw/test als aparte agents te traag is", zegt het artikel zo niet. Het zegt dat het tokens en context kost. Over snelheid gaat het niet.
- De 3-10x en 15x komen uit interne metingen van Anthropic, op onderzoekstaken en niet op een game. Bij een three.js-game kan het anders uitvallen.
- Het artikel zegt dat een sterke orchestrator het werk vaak zelf kan keuren. Dat botst met Nathans regel "niemand keurt eigen werk". Zijn regel wint: hij is strenger, en de regisseur heeft het werk niet gebouwd.
