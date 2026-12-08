---
bron: https://github.com/KSHR-AI/Mirage
site: https://mirageml.com
datum: 2026-12-08
bron-datum: repo aangemaakt 10-07-2025; laatste push 07-12-2026 (de grote herbouw van de site: 27-11-2026)
thema: 6 AI-agents die games bouwen (referenties en keuring)
soort: benchmark en register van speelbare, door modellen gebouwde browserspellen (open wereld)
licentie: Apache-2.0 (het register en de site, LICENSE gecontroleerd met gh api). De spellen zelf hebben elk een eigen licentie: MIT bij BAYLINE HEAT, OPUS SANFRAN en Slop New York, bij de andere vier "NOASSERTION" (niet vastgesteld)
commercieel: ja voor de registercode; de spellen alleen spelen en bekijken, niets overnemen
tags: [el-cartel, bron]
---

## Wat het is
MirageML Bench stelt één vraag: kan een codeermodel een GTA-achtig open-wereldspel in de browser bouwen? Elke toegelaten run is een speelbaar spel op een openbare https-link, met een bestand dat vastlegt welk model, welk harnas, welke prompt en welke licenties erbij hoorden (en "unknown" waar dat niet bekend is). Op 8 december 2026 staan er zeven runs op de site. De rangschikking is een Elo-score uit anonieme onderlinge stemmen van spelers (nu 15 stemmen, K = 32); er zijn geen scores van de beheerders.

De zeven runs, met hun model: Slop New York (Claude Opus 5.5 in Claude Code, door mrdoob gepubliceerd), Grand Theft Astra (GPT-6-Astra in Codex), OPUS SANFRAN (Claude Opus 5), CROSSTOWN (Claude Fable 5.2, harnas onbekend), Port Solano (Claude Opus 5.5), not GTA 6 (GPT-6-Astra via ChatGPT Sites) en BAYLINE HEAT (GPT-5.6 Ultra in Codex).

Nagekeken tegen de bewering van de zoeker: "nog geen scores" klopt niet meer. De README zegt dat er geen rangschikking wordt gepubliceerd, maar de site toont wel een Elo-tabel (de commit van 27-11-2026 herbouwde het leaderboard). Met 2 tot 6 stemmen per run betekent dat getal bijna niets: het verschil tussen plaats 1 (1.556) en plaats 4 (1.512) is ruis.

## Waarom waardevol voor EL CARTEL
- **Eén run past rechtstreeks op ons spel: "not GTA 6".** Een vliegbare watervliegtuigsimulatie boven een tropisch kustgebied met eilanden, baaien, wegen en vegetatie. Het is gemaakt door een ander model zonder onze brief, dus een directe vergelijking: neem de scherpste beelden van EL CARTEL naast dit spel. De pagina toont HUD-velden voor snelheid, hoogte, stijgsnelheid, gas, toerental en overtrek, een tijd-van-dag-knop en een "cinematic start".
- De bestanden vertellen wat er niet bekend is. Bij "not GTA 6" staat letterlijk dat bron, prompt, lijn en licentie ontbreken. Zo'n eerlijke "onbekend"-rij is precies onze regel "geen getal zonder bron".
- De spelprompt (`submissions/AGENT_PROMPT.md`) en het overdrachtsblok `MIRAGE_RUN_HANDOFF` zijn een uitgewerkt voorbeeld van een brief met doel, harde eisen (bouwt tot één map, werkt in een afgeschermd iframe, geen server, geen paid dienst), speeltest in de echte browser en een vast overdrachtsformaat. De eis "test de productie door de echte besturing te gebruiken" staat er zelf in.
- De opzet "begin in een leeg repo en kijk nooit naar eerdere runs" is dezelfde als onze vers-beginnende bouwer: ze laten zien hoe je onafhankelijkheid probeert te garanderen, en zeggen eerlijk dat een prompt "begin van nul" dat niet bewijst. In de roadmap (`TODO.md`) staan nog achtergehouden scenario's en browser-telemetrie als toekomstig werk, dus daar is het register zelf nog niet.
- Drie runs hebben een MIT-licentie en een bron: Slop New York, OPUS SANFRAN en BAYLINE HEAT. Daarmee is er materiaal om te lezen hoe andere modellen verkeer, achtervolging en camera's aanpakten, naast [[2026-12-04 3D GameDev Arena agents bouwen browsergames]] (daar zijn geen spellen te spelen).

## Hoe te gebruiken
- Als meetlat, nooit als mal: speel de zeven runs een keer, vooral "not GTA 6" en Slop New York (helikopter), en leg onze eigen scène ernaast voor een blinde keuring met nulpaar. Geen code overnemen: bij vier runs is de licentie niet vastgesteld, en bij "not GTA 6" bestaat er helemaal geen bron.
- Bij Slop New York is de code MIT, maar de kaartgegevens komen uit NYC Open Data en OpenStreetMap (ODbL): dat geldt niet voor onze wereld en is ook geen reden om gegevens over te nemen.
- Het registerformaat is een goed sjabloon voor onze eigen run-rapporten: model, harnas, prompt, ingrepen door mensen, licentie per asset, bekende beperkingen.
- Niets indienen en geen stemmen uitbrengen zonder dat Nathan het zegt: een pull request en een stem zijn handelingen naar buiten.

## Links
- Repo: https://github.com/KSHR-AI/Mirage
- Site met leaderboard: https://mirageml.com
- Record van het watervliegtuig: https://github.com/KSHR-AI/Mirage/blob/main/submissions/not-gta-6-seaplane.json
- Het spel zelf: https://gta6.love.chatgpt.site/
- De prompt voor een eigen run: https://github.com/KSHR-AI/Mirage/blob/main/submissions/AGENT_PROMPT.md
- Roadmap: https://github.com/KSHR-AI/Mirage/blob/main/TODO.md
- Verwant: [[2026-12-04 3D GameDev Arena agents bouwen browsergames]], [[2026-12-05 A2Z GameSpec-Bench keuren per GDD-eis met replay en playtest]], [[2026-12-03 WorldBench three.js-werelden keuren]], [[2026-12-03 Lakehopper watervliegtuig-vrachtspel]]

## Onzeker
- Ik heb het register en de pagina's gelezen, maar de spellen zelf niet gespeeld; van "not GTA 6" heb ik alleen de laadpagina gezien (bij het ophalen stond "Building the world" op 0 procent). Of het spel goed vliegt, is dus onbekend.
- Het record noemt three.js r170 als bibliotheek, de pagina zelf noemt geen versie; het model "GPT-6-Astra" is wat de bron zegt, niet door mij te toetsen.
- De Elo-score berust op 15 stemmen in totaal en is geen kwaliteitsmaat. Geen van de runs heeft een achtergehouden scenario of meting.
- De pagina van "not GTA 6" biedt een "Windows launcher" aan: niet downloaden. Alleen in de browser bekijken.
- De zoeker las alleen de README; de bron-/licentiegegevens per run komen uit de JSON-bestanden in `submissions/`.
