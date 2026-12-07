---
bron: claude-code
datum: 2026-09-05
titel: "OPDRACHTGEVER: Nathan, 15 jaar, solo builder uit Belgie, Nederlandstal"
beurten: 22
id: 971f8613
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoek brein-tools zoals claude-code-log: lezer versus brein; lokale tools, verdict per optie voor Nathan."
---

# Jarvis-onderzoek spoor 13: verificatie chat-ingest

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoek brein-tools zoals claude-code-log: lezer versus brein; lokale tools, verdict per optie voor Nathan.

## Kern
- Verificatieronde voor de ingest van alle gesprekken: de agent moest ronde 1 adversarieel toetsen, harde cijfers zoeken en de top 3 kiezen.
- Ronde 1 had Nathans echte transcripts gemeten: 341 .jsonl-bestanden, 1,2 GB, 35 unieke sessies, slechts 0,42 procent echte tekst.
- Na ontdubbeling blijft ongeveer 6 MB over (5100 tekstberichten, 499 echte Nathan-beurten, ruim 1,5 miljoen tokens): een vectordatabase is bij deze omvang overbodig.
- Urgent risico: Claude Code wist transcripts standaard na 30 dagen.

## Over Nathan
- Zijn oudste bewaarde transcript is van 07-08-2026; alles daarvoor is al weg.
- In zijn actieve config staat `cleanupPeriodDays` op 3650, maar in `C:\Users\natha\.claude\settings.json` niet.

## Uitgewerkt
- Filterregel: neem alleen text-blokken, sla tool_use, tool_result en eventueel thinking over, ontdubbel op uuid, scheid isSidechain.
- Het formaat is niet door Anthropic gedocumenteerd of gegarandeerd; bouw een parser die onbekende type-waarden overslaat.
- Advies: zet cleanupPeriodDays ook in de tweede config en maak een wekelijkse robocopy van de projects-map; een instelling is geen back-up.
- Hooks (SessionEnd, PreCompact) geven `transcript_path`, zodat elke sessie incrementeel eenmaal verwerkt wordt.
- claude-code-log (daaain, MIT) is een goede lezer maar geen brein, en verwacht nog summary-records.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] [[Nathan - wie ik ben]]
