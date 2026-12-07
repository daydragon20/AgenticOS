---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 3
id: 0dcadf68
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoeksspoor 7: persistent geheugen en AGI-gedrag voor Jarvis; Nathan heeft al een goed geheugensysteem."
---

# Jarvis-onderzoek spoor 7: persistent geheugen en "nooit meer herhalen"

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoeksspoor 7: persistent geheugen en AGI-gedrag voor Jarvis; Nathan heeft al een goed geheugensysteem.

## Kern
- Een verificatie-agent moest het resultaat van een eerste onderzoeker over geheugen en AGI-gedrag adversarieel toetsen (URL's openen, dode of Pascal-ongeschikte items schrappen, cijfers zoeken, top 3 kiezen).
- Conclusie van ronde 1: Nathan heeft al het beste geheugensysteem draaien (Claude Code auto memory: 51 bestanden, 260 KB, MEMORY.md op 7973 bytes tegen een limiet van 25 KB / 200 regels). Het echte probleem is terughalen en toepassen, niet opslaan.
- Meer geheugen naar binnen proppen maakt het slechter ("context rot"); het ACE-paper noemt brevity bias en context collapse, opgelost met incrementele updates.
- Sleutelidee voor "nooit meer herhalen": een `UserPromptSubmit`-hook die elke prompt logt en gelijkende eerdere prompts detecteert, zodat herhaling mechanisch gemeten wordt.
- Het gesprek is afgekapt; het eindoordeel van de verificatie staat er niet in.

## Over Nathan
- 15 jaar, solo builder in Belgie, Nederlandstalig; bouwt een Jarvis-assistent en wil zich nooit hoeven herhalen (regels, voorkeuren, beslissingen onthouden).
- Hardware: GTX 1080 Ti 11 GB (Pascal), i7-8700, 32 GB RAM, Windows 11; Claude Code-abonnement.

## Uitgewerkt
Kandidaten uit ronde 1:
- Claude Code auto memory + CLAUDE.md: gelaagd, index eerst; boven 200 regels/25 KB wordt de rest stil weggegooid. Het is context, geen dwang; voor harde regels een hook gebruiken.
- Claude Code hooks (`UserPromptSubmit`, `SessionStart`): deterministisch; hook onder ~200 ms houden, zwaar werk in een nachtelijke taak.
- Anthropic memory tool (`memory_20250818`): client-side `/memories`-map; padtraversal zelf afvangen.
- mcp-memory-service (doobidoo): SQLite-vec met ONNX-embeddings op het apparaat.
- Zelf-modificerende systemen (SEAL, Darwin Gödel Machine) zijn op Pascal onhaalbaar (geen bf16, trage fp16).

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] · [[discipline-systemen|Discipline Systemen]]
