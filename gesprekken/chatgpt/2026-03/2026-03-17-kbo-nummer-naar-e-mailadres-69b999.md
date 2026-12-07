---
bron: chatgpt
datum: 2026-03-17
titel: "KBO-nummer naar e-mailadres"
beurten: 8
id: 69b9993d-993c-8329-8eae-1765920a1412
tags: [gesprek, chatgpt]
samenvatting: "Plan om via adres het KBO-nummer en e-mail van zaken te vinden en dat te laten bouwen."
---

# KBO-nummer naar e-mailadres

> Onderwerp: [[Onderwerp - Websites-en-klanten]] · Project: [[Project - WEBSITES]] — Plan om via adres het KBO-nummer en e-mail van zaken te vinden en dat te laten bouwen.

## Kern
- Nathan wil een tool: een CSV of Excel met adressen erin, die per adres het KBO-nummer opzoekt en daarna e-mail of telefoon uit de KBO-data teruggeeft.
- ChatGPT: dit is een data- en matchingprobleem, geen AI-probleem. Pipeline: adres, dan KBO-nummer, dan contactgegevens, met klassieke tools (Python en een database).
- Realiteit: KBO bevat niet altijd een e-mailadres. ChatGPT schatte een hit rate van 30-60%.
- Nathan vroeg een bouwprompt. ChatGPT gaf een master prompt (Flask, pandas, rapidfuzz, SQLite). Nathan vroeg daarna of Claude Opus of Sonnet beter codeert; het antwoord was Opus voor complexe projecten.

## Over Nathan
- Wil zelf een werkende tool bouwen en vindt alleen een adres-naar-e-mail koppeling niet bestaan.

## Uitgewerkt
Eisen die Nathan in zijn prompt zette:
- Input: CSV met een kolom "adres". Bestanden groter dan 50 MB worden geweigerd.
- Output per rij: input_adres, matched_adres, kbo_nummer, email, telefoon, match_score.
- Fuzzy matching met rapidfuzz; minimumscore 85, anders "NOT FOUND".
- Verwerking in batches van 500 rijen. Fouten naar een logbestand. Output-bestanden krijgen een uuid.
- Keuze: alleen e-mails, of alle contactgegevens.

## Verwant
[[ai-automation-agency|AI Automation Agency]]
