---
bron: https://ataulien.github.io/Inside-Gothic/DailyRoutine
datum: 2026-12-04
thema: 10
soort: techniek (samengevoegd: Gothic-dagroutines + Life Island LLM-dagplanner)
licentie: Inside-Gothic geen LICENSE-bestand (onbekend); portfolio-island MIT (LICENSE-bestand, © 2025-2026 Syed Abbas Ali)
commercieel: onbekend (Gothic: alleen idee) / ja (Life Island-code onder MIT)
tags: [el-cartel, bron]
---

## Wat het is
Twee bronnen over hetzelfde probleem, samengevoegd: hoe laat je een eilandbevolking een geloofwaardige dag leven zonder dat het per frame veel kost.
- **Gothic (2001, klassieker)**, uitgelegd door de documentatiesite Inside-Gothic: elke NPC heeft een routinefunctie die bij spawnen één keer draait en een to-dolijst vult met regels als `TA_Sleep(23,00, 03,00, "OCR_HUT_1")`: begintijd, eindtijd, waypoint. Elke regel start een scripttoestand (`ZS_...`) met init, lus en einde; als het tijdvak voorbij is, wordt de toestand netjes afgebroken. Een andere toestand (schade, gesprek) onderbreekt de routine; daarna begint de routine opnieuw (geen hervatting van de onderbroken stap).
- **Life Island** (three.js-portfolio, forumpost 4 aug 2026, repo actief tot 14-11-2026): een geplande cloudfunctie roept om 6 uur 's ochtends één keer Claude Haiku 4.5 aan. Het model kiest alleen indexen uit vaste lijsten (18 activiteiten, 6 dagevents, persona-id's), de server valideert, en bij elke fout of als het maandplafond (4 miljoen tokens) bereikt is, schrijft een deterministische terugvaloptie toch een geldig plan. De client valideert de activiteit-id's nog een keer en valt terug op het eigen standaardrooster.

## Waarom waardevol voor EL CARTEL
- Havenarbeiders, douaniers, smokkelaars en marktkramers op de eilanden hebben een dagritme nodig dat de speler ziet als hij landt. Gothic geeft het minimale datamodel: (tijdvak, plek, activiteit) per regel, tijdvakken die over middernacht lopen, en "onderbreken, daarna opnieuw de routine kiezen" in plaats van een ingewikkelde hervatting.
- De waypoint is een ruwe plek, geen exacte tegel: een activiteit als "praatje" pakt zelf een NPC in de buurt, en een bezette werkplek valt terug op een andere activiteit. Dat maakt een kleine dataset robuust.
- Life Island laat zien hoe je een LLM veilig in die lus zet: één goedkope oproep per dag, alleen keuze uit vaste lijsten (nooit vrije tekst die in de wereld verschijnt), twee validatielagen en een terugvaloptie zodat de wereld nooit stilvalt. Uitvoering per frame is gewone code (de client vraagt een nieuw doel alleen bij de overgang van stilstaan naar lopen). De repo heeft ook een evals-map met tests voor de planner-validator.

## Hoe te gebruiken
Meetlat, niet namaken. Ons eigen rooster-formaat (TypeScript, data-gedreven) moet minstens kunnen wat Gothic kan: tijdvak met wrap over middernacht, ruwe plek, terugval bij een bezette plek, onderbreken en opnieuw kiezen. Een LLM-laag komt pas daarbovenop en volgt de regels van Life Island: index-keuze uit vaste lijsten, valideren aan beide kanten, deterministische terugval, hard tokenplafond. Life Island-code mag onder MIT (met naamsvermelding) als voorbeeld dienen; Gothic-scripts en de Inside-Gothic-tekst niet overnemen (geen licentie).

## Links
- Inside-Gothic DailyRoutine: https://ataulien.github.io/Inside-Gothic/DailyRoutine (repo ataulien/Inside-Gothic, laatste commit 13-06-2020)
- Gothic-modkit met de scripts: https://github.com/GothicII/GOTHIC-MOD-Development-Kit (`Story/NPC/PC_Thief.d`, `Story/ZS/Ta.d`)
- Life Island forumpost: https://discourse.threejs.org/t/life-island-a-living-world-portfolio-llm-npcs-with-daily-ai-planned-schedules/93305
- Repo: https://github.com/digiscalability/portfolio-island (`functions/src/npcPlanner.ts`, `functions/src/plannerPrompt.ts`, `NpcActivities.ts`, `evals/`)
- Demo: https://island.digiscalability.com
- Verwant: [[2026-12-03 Yuka game-AI voor three.js]], [[2026-12-03 mistreevous behaviour trees voor browser]], [[2026-12-03 Ubisoft GOAP postmortem Odyssey en Fenyx]], [[2026-12-03 Valve Response Rules dynamische dialoog]]

## Onzeker
- Inside-Gothic legt niet uit hoe een tijdvak over middernacht intern werkt; het volgt alleen uit het voorbeeld (23,00 tot 03,00). Ik heb de Gothic-scripts zelf niet gelezen.
- Inside-Gothic is sinds 2020 stil en heeft geen licentie; Gothic geldt als klassieker, daarom toch opgenomen.
- De forumpost noemt 18 NPC's; de repo spreekt nu van 28 bewoners, waarvan 24 met een Claude-persona. De post noemt geen kosten of gemeten fps ("60 fps" is de doelwaarde van de lus, geen meting).
- portfolio-island heeft 0 sterren: het is één maker; de kwaliteit van de code is niet door anderen getoetst.
- De Stardew-roosterpagina (zelfde onderwerp) gaf op alle wegen 403 en is niet opgenomen.
