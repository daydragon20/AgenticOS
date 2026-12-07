---
bron: https://www.youtube.com/watch?v=rmvDxxNubIg
datum: 2026-12-03
bron-datum: 2025-12-02 (YouTube-upload; talk op AI Engineer Code 2025)
thema: agent-werkwijze, contextbeheer
soort: video (talk) + repo (prompts) + essay (12 factor agents)
licentie: HumanLayer-repo Apache-2.0; 12-factor-agents code Apache-2.0, tekst en beelden CC BY-SA 4.0; de talk zelf standaard YouTube
commercieel: ja voor de ideeen; wie tekst uit 12-factor-agents overneemt moet bronvermelding geven en dezelfde licentie houden
tags: [el-cartel, bron, youtube]
---

# Horthy: onderzoek, plan, bouw en de "dumb zone"

## Wat het is
Een talk van 20 minuten van Dex Horthy (HumanLayer). Zijn stelling: een coding-agent faalt in een grote bestaande codebase vooral door slechte context, niet doordat het model te zwak is. Zijn middelen:
- **Bewust samenvatten ("intentional compaction")**: laat de agent de sessie samenpersen tot een markdownbestand met de exacte bestanden en regelnummers die tellen. Een verse agent start daarmee en hoeft niet opnieuw te zoeken.
- **De "dumb zone"**: hoe voller het contextvenster, hoe slechter het resultaat. Bij Claude Code rekende hij met ongeveer 168.000 bruikbare tokens en zag rond 40 % de winst afnemen. Hij zegt zelf dat het een richtlijn is en van de taak afhangt.
- **Subagents voor context, niet voor rollen**: een subagent leest en zoekt in een eigen venster en geeft een korte uitkomst terug. Geen "frontend-agent" of "QA-agent" om de rol.
- **Onderzoek, plan, bouw**: onderzoek is een objectieve momentopname uit de code, het plan bevat exacte stappen, bestandsnamen, codefragmenten en een test na elke wijziging, de bouw voert het plan uit met weinig context.
- **De mens leest onderzoek en plan**: een fout in het onderzoek of plan wordt honderden foute regels. Code review dient vooral om het team op dezelfde lijn te houden.
- **Uitleg in de repo veroudert**: liever per klus vers onderzoek uit de code dan documentatie bijhouden.
- **Schaal naar de taak**: een knopkleur wijzigen doe je met een zin, een grote klus krijgt het hele traject.
- **Het verloop telt**: wie de agent steeds terechtwijst, laat hem het patroon "fout, terechtwijzing" voortzetten. Begin dan liever opnieuw.

Gecontroleerd tegen het transcript: alle punten hierboven staan er in (40 % en 168k op regel 73-74 van het transcript, subagents op 75-77).

## Waarom waardevol
Het zit dicht tegen Nathans werkregels aan: een overdracht van hoogstens 10 regels is hetzelfde als bewust samenvatten, "één agent, één onderwerp" is subagents voor context, en een plan met bestanden en test is zijn taakkaart voor breekbaar werk. Nieuw is het idee om het contextpercentage zelf als drempel te meten, en de waarschuwing dat een fout vroeg in de keten het duurst is.

## Hoe te gebruiken (een lat, nooit namaken)
- Meet in eigen runs bij welk contextpercentage bouwers van EL CARTEL slechter gaan werken, in plaats van 40 % over te nemen. Nathans afrondgrens (rond 300k) is een gok tot dat gemeten is.
- Proef: dezelfde klus eens met een compacte overdracht en eens doorlopend op dezelfde sessie, en vergelijk het resultaat met de keurder.
- Gebruik HumanLayers `research_codebase`, `create_plan`, `implement_plan` en `validate_plan` alleen als lat voor wat een goede brief of plan bevat (bijvoorbeeld "wat we NIET doen" en succescriteria gesplitst in automatisch en met de hand). Schrijf eigen briefs; de originelen zijn op HumanLayers eigen hulpmiddelen en Linear gebouwd.

## Links
- Video: https://www.youtube.com/watch?v=rmvDxxNubIg
- Pagina met transcript en artikel: https://ai.engineer/talks/rmvDxxNubIg-context-engineering-for-complex-codebases
- HumanLayer-repo (Apache-2.0): https://github.com/humanlayer/humanlayer
- De prompts, 27 bestanden in `.claude/commands` (stand van 12-11-2025): https://github.com/humanlayer/humanlayer/tree/77c7fe99ee2b5016f897437ef70c9726efc86092/.claude/commands
- 12 factor agents (Apache-2.0 code, CC BY-SA 4.0 tekst): https://github.com/humanlayer/12-factor-agents. Het meest verwant zijn "Own your context window", "Compact errors into context window" en "Small, focused agents".

## Onzeker
- De prompts staan niet meer op `main`: de map `.claude/commands` geeft daar een 404. Een commit van 22-10-2026 ("HumanLayer: the desktop app, daemon, CLI...") raakte dat pad; ik concludeer dat ze toen zijn weggehaald en deels vervangen door `.claude/skills`. Dat laatste is niet gelezen. Gebruik de vaste commitlink hierboven.
- Dat de licentie op die oude commit dezelfde Apache-2.0 is als nu, is niet apart gecontroleerd.
- De resultaten (2 tot 3 keer meer doorvoer, 300.000 regels Rust, 35.000 regels in 7 uur) vertelt Horthy zelf over zijn eigen team en klanten. Er is geen onafhankelijke meting.
- De Stanford-studie waar hij mee opent, is niet opgezocht.
- De 40 % is een gevoelsgrens, geen meting. Modellen en vensters zijn sindsdien veranderd.
