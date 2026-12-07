---
bron: https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin
aanvulling: https://x.com/rewind02/status/2107063404691132663 (X-artikel @rewind02, 5 oktober 2026), https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor, https://github.com/db-lyon/ue-mcp (derde partij, MIT; melding https://x.com/cutetoxicguy/status/2128345985554534806)
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: plugin (officieel, Epic Games) + praktijkverslag (X-artikel, één maker) + officiële docs + open-source MCP-server van derden (ue-mcp)
licentie: plugin MIT (Copyright 2026 Epic Games, Inc., LICENSE gelezen); ue-mcp MIT (README-pagina); X-artikel en Epic-docs geen open licentie (alleen lezen)
commercieel: ja (plugin en ue-mcp, MIT); artikel en docs: n.v.t.
tags: [el-cartel, bron]
---

## Wat het is
Epic Games heeft een eigen Claude Code-plugin, "Unreal Engine Skills for Claude Code". Die staat in de officiële plugin-marketplace van Anthropic (`claude-plugins-official`). Bij het bezoek had de repo ongeveer 2,1k sterren en 54 commits. De plugin bevat drie dingen:
- een skill `unreal-mcp` met werkregels voor het aansturen van de editor;
- een SessionStart-hook (bash-script) die Claude bij start, resume en clear vertelt dat dit een Unreal-project is;
- uitleg over de MCP-server die in de editor zelf zit (plugins ModelContextProtocol en AllToolsets, standaard op `127.0.0.1:8000/mcp`).

De plugin levert geen vaste `.mcp.json` mee. Die maak je in de editor met `ModelContextProtocol.GenerateClientConfig ClaudeCode`.

Het X-artikel van @rewind02 is een cursus om met die opzet een klein spel te bouwen: greybox, orbs verzamelen, één vijand, herstart. Het noemt ook waar het misging. De tweet zelf kon ik niet openen (X gaf 402). De tekst heb ik via een openbare spiegel (fxtwitter) gelezen.

### Aanvulling 3 december 2026: ue-mcp van db-lyon (derde partij)
Naast Epics eigen server bestaat er een open-source alternatief, `db-lyon/ue-mcp`. Gelezen op de repopagina:
- Licentie MIT ("Contributions are accepted under the same license"). 534 sterren, 78 forks, 135 open issues, 4.620 commits. Een releasedatum stond er niet bij, en de lijst met releases was leeg.
- Het is een MCP-server in Node.js (versie 20 of nieuwer) met een "bridge"-plugin (`ue_mcp_bridge`) die in het Unreal-project wordt gezet en bij de eerste start van de editor compileert (C++-compiler nodig, of vooraf gebouwde bestanden als de release ze heeft). Installatie gaat met `npx ue-mcp init`. Unreal 5.4 tot 5.9 op Windows; 5.6 en nieuwer op Linux en macOS.
- **Aantal tools:** de pagina noemt 3.772+ acties, waarvan ongeveer 2.191 "Epic's native tools" (dus een doorgeefluik naar Epics eigen werk) en ongeveer 1.581 toegevoegd door ue-mcp. Zoekresultaten noemden oudere aantallen (569+ of 608+ acties; 21 categorieën). De tellingen verschillen per versie, dus alleen de huidige pagina telt.
- Het voegt eigen dingen toe: schrijfbeveiligingen die kunnen blokkeren of om bevestiging vragen, bescherming van bestanden onder versiebeheer, "flows" (stappenreeksen in YAML die bij een fout terugdraaien) en een Windows-bureaubladprogramma "Studio" (alleen UE 5.7 tot 5.9). De pagina zegt zelf: "Gebruik hoe dan ook versiebeheer."

## Waarom waardevol
Nathans 3D-pipeline draait al op deze MCP-server: 53 toolsets en 839 tools, gemeten op 10-09-2026 in `C:\Dev\3D_PIPELINE\PIPELINE.md`. Er staat ook een eigen vangnet `ue_mcp.py`. Wat de plugin toevoegt, zijn de werkregels van Epic zelf. Die vullen precies de gaten waar een agent in de editor stil faalt:
- **Lees elk resultaat.** Veel tools geven een statusveld terug in plaats van een fout. Alles wat geen expliciet succes is, betekent stoppen. Dat is Nathans regel "nooit een stille fout", maar dan van de maker van de tool.
- **Status van de proxy is geen bewijs.** "Verbonden" zegt niet dat Unreal bereikbaar is. Controleer met een aanroep die alleen leest. Dat sluit aan bij de valkuil in PIPELINE.md, waar `claude mcp list` groen stond terwijl de bouwer geen tools had.
- **Wijzigingen op hetzelfde asset gaan na elkaar.** De server voert toolaanroepen één voor één uit op de game thread (Epic-docs). Meerdere agents op één editor kunnen elkaars werk verstoren. Dat past bij "één schrijver per werkboom": één agent per editor.
- **Opslaan vóór en na elke bulkwijziging.** MCP-wijzigingen zijn niet altijd terug te draaien, zeker niet over een compilatie heen. Eén tool (`execute_tool_script`) voert willekeurig Python uit met volle toegang. Behandel die aanroep als een geprivilegieerde actie.
- **Stop Play-in-Editor en wacht op de compilatie** voor je iets vraagt. Tijdens het spelen gedragen editortools zich anders.
- **Tool search** (staat standaard aan) biedt drie meta-tools aan (`list_toolsets`, `describe_toolset`, `call_tool`) in plaats van honderden tooldefinities. Dat spaart context bij elke beurt. Zie de tokenaanvulling in [[2026-12-03 skill-creator en grilling uit vijf Claude-skills]].

Uit het artikel en de test van Puget Systems (juli 2026, UE 5.8, Opus 4.8) komen drie lessen met waarde:
- Twee eenvoudige taken lukten.
- De spelerbesturing aanpassen maakte het spel onspeelbaar, en de reparatiepoging hielp niet.
- Gevraagd om een procedurele stad plaatste het model losse meshes met de hand, in plaats van een PCG-graph te bouwen.

Dat laatste raakt Nathans regel "Unreal = systemen, PCG voor verspreiding". Epic heeft er een eigen antwoord op: de docs "Working with PCG and LLMs" laten de agent bij de start eerst `Skill_PCGGraphGeneration` lezen. Daarna zoekt hij voorbeeldgraphs, vraagt hij een plan of review van de graph vóór de uitvoering, en controleert hij de uitvoer in Data View. Zonder die skill en zonder voorbeelden bouwt het model volgens Epic vaak vanaf nul en gebruikt het nodes verkeerd.

**Wat ue-mcp daar aan toevoegt (voor Nathan):** niets dat de officiële weg vervangt. Het doet dezelfde Epic-tools plus een bovenlaag. De waardevolle ideeën om over te nemen als lat, ook zonder het pakket te nemen: schrijfpoorten met bevestiging, bescherming van gevolgde bestanden, en stappenreeksen die bij een fout terugdraaien. Het nadeel: het zet een derde bridge-plugin in het project, en beheer van die laag zit bij één maker met 135 open issues. Nathans bestaande opzet (Epics server, eigen vangnet, drempel op één agent per editor) is al bewezen in `PIPELINE.md`.

## Hoe te gebruiken
Lat, geen mal. Niets installeren vanuit deze notitie.
1. Leg de regels van de `unreal-mcp`-skill naast `C:\Dev\3D_PIPELINE\PIPELINE.md` en de builderbrief. Wat ontbreekt (statusveld lezen, één agent per editor, opslaan rond bulkwerk, PIE stoppen), hoort in de brief of in een poortcontrole.
2. Voor PCG-werk in Unreal: geef de bouwer Epic's PCG-skill en een voorbeeldgraph mee. Keur op "is er een graph", niet op "staan er meshes".
3. Meet daarna zelf. Neem dezelfde kleine klus met en zonder de plugin, en tel de mislukte toolaanroepen en het tokenverbruik met `/usage`.
4. Het advies uit het artikel om op effort "medium" te werken, botst met Nathans regel (autonome agents op xhigh). Nathans regel wint. Wel bruikbaar uit het artikel: één systeem per prompt, een duidelijke definitie van "klaar", een lijst van wat niet mag veranderen, en een rapport van alle gewijzigde assets. Na twee mislukte pogingen: terugdraaien en de taak kleiner maken (dat staat ook al in Nathans regels).
5. Voor ue-mcp: eerst vergelijken op papier. Zet de lijst met schrijfpoorten en terugdraaiflows naast wat de bouwer nu heeft. Wil Nathan het ooit proberen: alleen in een wegwerpkopie van het project (`git worktree`), met een back-up vooraf, en eerst lezen wat de bridge-plugin in het project zet. Dat is een voorstel voor Nathan, niets gedaan.

Let op Windows: de hook vraagt een bash op het PATH (Git Bash of WSL). Zonder bash werkt de MCP wel, maar mist de projectcontext.

## Links
- Plugin: https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin
- Marketplace-pagina: https://claude.com/plugins/unreal-engine-skills-for-claude-code
- Epic-docs MCP-server: https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor
- Epic-docs PCG met LLM's: https://dev.epicgames.com/documentation/unreal-engine/working-with-pcg-and-llms-using-unreal-mcp-in-unreal-engine
- City Sample herbouwd met PCG en MCP: https://www.unrealengine.com/learning/city-sample-gets-a-major-update-with-pcg-and-unreal-mcp-workflows
- Puget Systems-test (gaf 403 bij ophalen): https://www.pugetsystems.com/blog/2026/07/09/unreal-engine-mcp-hands-on-testing-ai-inside-the-editor/
- X-artikel (gemeld): https://x.com/rewind02/status/2107063404691132663
- ue-mcp (derde partij): https://github.com/db-lyon/ue-mcp ; documentatie https://ue-mcp.com/docs ; melding https://x.com/cutetoxicguy/status/2128345985554534806
- Verwant: [[2026-12-03 rewind02 personage-pijplijn vervorming voor materialen]], [[2026-12-03 Claude Code Game Studios rigor-meting]], [[2026-12-03 threejs-devtools-mcp]]

## Foto's
Geen beeld gemeld.

## Onzeker
- De Puget-pagina zelf gaf 403. De uitkomsten van de besturings- en stadstest heb ik alleen uit het artikel van @rewind02. De zoekresultaten bevestigen alleen de opzet: UE 5.8, Opus 4.8, en dat de grenzen zich toonden bij de test die de vrije camera omzette in lopende besturing.
- Het artikel noemt cijfers die ik niet heb nagekeken: Opus 5.5 aan $4/$20 per miljoen tokens, 15 % van een wekelijkse teamlimiet op één ochtend, $0,55/$1,34/$5,98 per taak op low/medium/max, en NeoStack 3 van 5 tegen Epic 1 van 5. Die laatste meting komt van de maker van NeoStack zelf.
- De Epic-docs staan nu op UE 5.9, het artikel gaat over 5.8. Volgens het artikel staat de plugin sinds een update in september meerdere verzoeken tegelijk toe; de docs zeggen dat de server één voor één uitvoert. Niet nagemeten.
- Of de MCP-opzet van Nathan al tool search gebruikt, weet ik niet zeker. Zijn proef riep `list_toolsets` aan, dus waarschijnlijk wel.
- De skill zelf heb ik gelezen (SKILL.md), de hook niet gedraaid.
- ue-mcp: de tweet van @cutetoxicguy zelf is niet geopend. Uit de repopagina weet ik niet op welke poort of met welke beveiliging de bridge luistert, of er een tool is die willekeurig Python of consolecommando's uitvoert, of er telemetrie is ("auto-reported tool gaps" staat op een afbeelding zonder uitleg), noch de datum van de laatste commit. De README gaf daar geen antwoord op; de broncode van de bridge is niet gelezen. Geen enkele tool is gedraaid.
- ue-mcp: de actietelling (3.772+) komt van de maker. De kwaliteit van de 1.581 eigen acties is niet gemeten.
