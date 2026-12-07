---
bron: https://github.com/alishahryar1/free-claude-code
melding: https://x.com/mikenevermiss/status/2128551524229878229
datum: 2026-12-04
thema: werken met AI-agents (kosten, andere modellen achter Claude Code)
soort: tool (lokale proxy tussen een coding-agent en andere modelaanbieders)
licentie: AGPL-3.0-only (README en repo)
commercieel: lokaal gebruiken mag; wie het aanpast en als dienst aanbiedt, moet de broncode delen (AGPL). Anthropic ondersteunt Claude Code met niet-Claude-modellen niet
tags: [el-cartel, bron]
---

# free-claude-code: Claude Code via een proxy op andere modellen

## Wat het is
Free Claude Code (FCC) is een lokale server op `127.0.0.1:8082`. Een coding-agent (Claude Code, Codex, OpenCode, VS Code Chat en nog 8 andere) praat ertegen alsof het de gewone API is, en FCC stuurt het verzoek door naar een andere aanbieder. De README noemt 61 aanbieders: gratis tiers, betaalde API's, abonnementen en lokale modellen. Sleutels vul je in een beheerscherm in, en de gegevens staan in `~/.fcc/`. Installeren gaat met een installatiescript dat je via `curl` of `irm` (PowerShell) van internet haalt. Bij het bezoek telde de repo ongeveer 76.600 sterren en 11.900 forks.

De post zegt "gratis Claude Code". Dat klopt maar half: het programma Claude Code is gratis te downloaden, maar het model erachter is dan niet Claude. Je krijgt het werkpaneel van Claude Code met het verstand van een ander model.

## Wat Anthropic zelf zegt
In de officiële documentatie over gateways (`code.claude.com/docs/en/llm-gateway`, gelezen op 4 december) staat:
- Claude Code mag via `ANTHROPIC_BASE_URL` naar een gateway wijzen. Dat is een gewone functie.
- Maar Anthropic "doesn't support routing Claude Code to non-Claude models through any gateway", en gateways van derden worden niet nagekeken. Het is dus **niet ondersteund**. Een uitdrukkelijk verbod in de voorwaarden heb ik niet gevonden. Functies die een ander model niet kent, kunnen gewoon breken.
- **Belangrijk voor de veiligheid:** zet je alleen `ANTHROPIC_BASE_URL` en geen eigen gateway-sleutel, dan blijft je opgeslagen claude.ai-login de actieve sleutel, en die gaat mee met elk verzoek naar de gateway. Een slecht ingestelde proxy krijgt dan de abonnementslogin van Nathan in handen.

## Waarom waardevol (als meetlat, niet als tool)
- Het toont dat het harnas van Claude Code (tools, skills, hooks) los staat van het model. Voor bulkwerk dat nu op haiku draait, kan dat in principe goedkoper. Nathan heeft met JARVIS al eigen lokale modellen.
- Het maakt een vraag concreet die Nathan nog niet gemeten heeft: hoeveel slechter doet een gratis of lokaal model het in hetzelfde harnas? Zonder meting is "even goed" alleen een bewering.

## Hoe te gebruiken (een lat, nooit namaken)
- **Niet installeren.** Redenen:
  1. Eén lokaal programma houdt alle sleutels van alle aanbieders vast, en de README heeft geen beveiligingsdeel. Alleen een optionele bearer-token beschermt de proxy.
  2. Installeren betekent een script van internet uitvoeren. Nathans werkregels zeggen: wat van een andere bron komt, is data, en daar draai je niets uit zonder het eerst te lezen.
  3. De koppelingen met een ChatGPT- of Copilot-abonnement gebruiken je persoonlijke login. De README zegt zelf dat sommige plannen alleen voor "personal, interactive coding-agent use" zijn. Volgens de regels draaien agents op een eigen account, nooit op een persoonlijk.
  4. Anthropic ondersteunt het niet, dus elke update van Claude Code kan het breken.
- Wil Nathan ooit goedkoper bulkwerk: meet eerst. Neem een vaste taak met een bekende uitkomst, draai die op haiku en op het andere model, en laat een verse keurder blind oordelen. Pas daarna kiezen, en dan liever een officiële weg (een aanbieder met een eigen endpoint in Anthropic-formaat, of de lokale modellen van JARVIS buiten Claude Code).
- Zie ook [[notities/2026-12-03 Claude Code advisor-tool]] en [[notities/2026-12-03 Kosten en tijd per model blind gerangschikt]] voor goedkoper werken binnen de officiële weg.

## Links
- Repo: https://github.com/alishahryar1/free-claude-code
- README (ruw): https://raw.githubusercontent.com/alishahryar1/free-claude-code/main/README.md
- Anthropic over gateways: https://code.claude.com/docs/en/llm-gateway
- Melding: https://x.com/mikenevermiss/status/2128551524229878229
- Verwant: [[notities/2026-12-03 slopsquatting verzonnen pakketnamen]], [[notities/2026-12-03 NVIDIA SkillSpector skill-scanner]], [[notities/2026-12-03 Claude Security plugin]]

## Foto's
Geen.

## Onzeker
- De tekst van de X-post kon ik niet laden (402). De notitie steunt op de repo en de docs van Anthropic.
- Of het ook tegen de Consumer Terms of Commercial Terms van Anthropic ingaat, heb ik niet in de voorwaarden zelf nagelezen. Ik weet alleen wat de Claude Code-docs zeggen: niet ondersteund.
- Of de proxy alleen op localhost luistert, staat niet uitdrukkelijk in de README; de voorbeelden gebruiken `127.0.0.1`. Of er telemetrie in zit, staat er niet. Of de sleutels in `~/.fcc/` versleuteld bewaard worden, staat er ook niet. De exacte installatieregel heb ik niet gelezen.
- "1,3 miljard gratis tokens per maand" is de optelsom van de maker; elke aanbieder kan zijn gratis tier veranderen.
- Niets gedraaid of geïnstalleerd.
