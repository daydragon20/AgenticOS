---
bron: claude-code
datum: 2026-09-05
titel: "OPDRACHTGEVER: Nathan, 15 jaar, solo builder uit Belgie, Nederlandstal"
beurten: 15
id: 814ee05d
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoek gespreksdata Nathan: 0,42 procent signaal, 35 unieke sessies in 341 bestanden; exportformaat 2026 gewijzigd."
---

# Jarvis-onderzoek spoor 13 (tweede run): gespreksdata gemeten

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoek gespreksdata Nathan: 0,42 procent signaal, 35 unieke sessies in 341 bestanden; exportformaat 2026 gewijzigd.

## Kern
- Zelfde opdracht als spoor 13 (alle gesprekken naar een centraal brein), maar deze run mat Nathans echte transcripts.
- Resultaat: 341 bestanden, 1,2 GB, maar slechts 35 unieke sessies (veel duplicaten) en maar 0,42 procent echt signaal.
- `type:"summary"` bestaat in 2026 niet meer; de ChatGPT-export komt in shards (`conversations-000.json`).
- Belangrijk risico: Claude Code wist transcripts standaard na 30 dagen.

## Over Nathan
- 15, Belg, solo builder; wil dat zijn assistent alles onthoudt zodat hij zich nooit herhaalt.

## Uitgewerkt
- Meting en filter: na ontdubbelen en het weglaten van tool-uitvoer blijft er ongeveer 6 MB tekst over; dat past in een prompt, een zware vectordatabase is voorlopig overbodig.
- Hoge-ruis-bronnen: tool_result-blokken zitten in user-berichten, dus filteren op rol is fout; filter op blokinhoud.
- Aanbevolen: cleanupPeriodDays hoog zetten (stond al op 3650 in de actieve config) en een eigen extractielus via Claude Code gebruiken in plaats van mem0 of Letta.
- Tools verkend voor lezen en exporteren: claude-code-log, ccusage, hooks (SessionEnd, PreCompact).

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] [[Nathan - wie ik ben]]
