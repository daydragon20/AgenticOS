---
bron: claude-code
datum: 2026-09-05
titel: "OPDRACHTGEVER: Nathan, 15 jaar, solo builder uit Belgie, Nederlandstal"
beurten: 21
id: 8184f285
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoek tools voor het brein (MCP-connectoren, GitHub-servers): welke onderhouden en geschikt zijn voor Nathans opzet."
---

# Jarvis-onderzoek spoor 14: verificatie hub-architectuur en MCP-tools

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoek tools voor het brein (MCP-connectoren, GitHub-servers): welke onderhouden en geschikt zijn voor Nathans opzet.

## Kern
- Verificatieronde van het spoor "hub": een persoonlijk brein (de assistent als stam) met takken naar alle bronnen.
- Conclusie ronde 1: markdown-bestanden zijn de waarheid, een database (SQLite of vector) is een weggooibare index.
- Belangrijkste oorzaak waarom AgenticOS stilviel: Nathan zelf was de schrijver. Gemeten in zijn log: 69 sessieregels waarvan 50 met "Touched: none" (73 procent).
- Zijn kennis zit versnipperd: 51 bestanden in de memory-map, 218 markdown-bestanden in een bevroren projectmap en de ECLIPSE-registers in de repo.

## Over Nathan
- 15, Belg, solo builder; GTX 1080 Ti-machine; AgenticOS ligt stil en hij wil het opnieuw opzetten als achterliggend brein.

## Uitgewerkt
- **Basic Memory**: markdown plus SQLite-index plus MCP-server waarin de AI leest en schrijft; AGPL-3.0, topkandidaat.
- **IWE** (Rust, Apache-2.0): markdown als graaf zonder database; **HPI** als ontwerpidee (lokale kopie per bron, periodiek ververst).
- **MCP-specificatie 2026-07-28**: elke tak is een MCP-server; Tasks, Elicitation en MCP Apps zijn relevant.
- Officiele MCP-serverlijst is uitgekleed tot zeven (Everything, Fetch, Filesystem, Git, Memory, Sequential Thinking, Time); GitHub, Drive, Slack en Postgres zijn gearchiveerd en leven bij de leveranciers.
- Op de GPU is dit spoor onproblematisch: alles draait op CPU.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] [[Nathan - wie ik ben]]
