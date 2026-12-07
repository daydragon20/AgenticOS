---
bron: https://github.com/google-research/harness2
vondst: https://www.tiktok.com/@vladojoinee/video/7714836848056634644
datum: 2026-12-04
thema: werken met AI-agents (het harnas rond een model verbeteren en lessen bewaren)
soort: onderzoek + code (Python-framework, research-release)
licentie: Apache-2.0 (code); benchmarks en datasets houden hun eigen licentie
commercieel: ja voor de code (Apache-2.0); "geen officieel ondersteund Google-product"
tags: [el-cartel, bron]
---

# Harness²: een agent-harnas dat zichzelf per taak bijstuurt

## Wat het is
De TikTok noemde het "Harness 2" en zei dat het met Claude Code werkt. Het echte project is **Harness²** (`google-research/harness2`) van onderzoekers van Google Cloud AI Research en Northwestern University, bij een paper van 9 oktober 2026. Stand op 4 december: Apache-2.0, ± 26.900 sterren.

Het idee: niet het model verbeteren, maar **alles eromheen** (systeemprompt, vangrails, geheugen, uitleg bij tools, subagents, skills, scripts, plugins). Het werkt op twee niveaus:
- **Per taak (Propose, Probe, Compose):** een editor stelt een paar wijzigingen aan het harnas voor, draait de taak opnieuw met elke wijziging, en voegt samen wat aantoonbaar ander, beter gedrag gaf. Dat gebeurt **zonder het juiste antwoord te kennen**.
- **Over taken heen:** een "reflector" bewaart gebruikte harnassen en lessen in een bibliotheek, voor de volgende taak.

Volgens de makers: tot +11,5 punten op WorkBuddy-Bench (GLM-5 onder OpenCode van 64,2 naar 75,7) en tot +4,5 op JobBench, met GLM-5 en Gemini 3.5 Flash. De vaste harnassen Claude Code en Codex werden als vergelijking gebruikt; Claude Opus 4.8 was de standaard-editor.

**Wat de TikTok fout had:** volgens de README draaien de uitvoerders op **OpenCode (standaard) en Codex**, niet op Claude Code. Het vraagt Linux, Python 3.12, de Google Cloud CLI en Vertex AI (betaald per aanroep).

## Waarom waardevol
Nathans werkregels doen dit al met de hand: "wat twee keer misgaat, wordt een regel", "laat verse agents elke stap nakijken op iets beters", en lessen in bestanden. Harness² is daar een gemeten versie van, met twee lessen die tellen:
- **Wijzigingen aan de werkwijze test je op dezelfde taak, naast elkaar**, en je neemt alleen over wat aantoonbaar ander gedrag geeft.
- **De eigen foutanalyse is het nuttigste deel** (via Remio samengevat): de methode koos eens een uitkomst die 55 scoorde boven een van 95; een te smalle wijziging liet een juridische taak zakken van 54 naar 26; als alle voorstellen dezelfde foute aanname delen, ziet de vergelijking het niet (2 tot 11 punten verlies). Kortom: **zelfbijsturing zonder echte keurder kiest soms het slechtere**. Dat bevestigt Nathans regel dat een aparte, blinde keurder en een achtergehouden set scenario's nodig blijven.

## Hoe te gebruiken (een lat, nooit namaken)
- **Niet installeren of draaien.** Het vraagt betaalde Google Cloud-diensten, en de README waarschuwt zelf: de uitvoerder heeft onbeperkt netwerk en Codex draait **zonder sandbox**. Dat botst met Nathans veiligheidsregels.
- Lat voor de bouwlijn: een wijziging aan een skill of CLAUDE.md-regel komt pas in gebruik na een proef op een paar vaste taken (met en zonder de wijziging), met een keurder die de bouwer niet is. Bewaar per les de taak waarop ze getest is.
- Lat voor een lessenbibliotheek: elke les met bron, datum en de taak die haar bewees. Let op het risico dat de makers zelf noemen: bewaarde lessen kunnen vertrouwelijke dingen meenemen naar een andere context. Geen geheimen of persoonsgegevens in lessen.

## Links
- Repo: https://github.com/google-research/harness2
- Bespreking met de foutanalyse (Remio): https://www.remio.ai/post/google-harness2-open-sources-agent-self-improvement-but-verification-remains-the
- Handleiding (DataCamp): https://www.datacamp.com/tutorial/google-harness-2-tutorial
- TikTok: https://www.tiktok.com/@vladojoinee/video/7714836848056634644
- Verwant: [[notities/2026-12-04 Loop Engineering 217 agent-loops gemeten]], [[notities/2026-12-03 Claude Code Game Studios rigor-meting]], [[notities/2026-12-03 Arena skill toernooi met blinde rechter]], [[notities/2026-12-03 Hindsight agentgeheugen en gedeeld geheugen]]

## Foto's
Geen.

## Onzeker
- De paper zelf heb ik niet gelezen; de foutanalyse en de details over de editor (Claude Opus 4.8) komen uit de bespreking van Remio, de rest uit de README.
- Alle resultaten zijn van de makers, gemiddeld over drie runs, en nog niet onafhankelijk herhaald. Volgens Remio is er een open probleem waarbij oude uitkomsten uit een cache hergebruikt kunnen worden.
- Hoeveel rekenkracht en geld één verbeterstap kost, staat niet in de README.
- De TikTok heb ik niet bekeken; de melding gaf geen link.
