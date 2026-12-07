---
bron: claude-ai
datum: 2026-06-25
titel: "💬 Ik ben dus bezig met het maken…"
beurten: 12
id: 269cb751-a3ee-4ac5-80a9-5ae1c590967c
tags: [gesprek, claude-ai]
samenvatting: "Werkend dashboard voor Rocadelo en LinkedIn-automationbusiness bouwen, 12 beurten"
---

# Prompt voor Claude Code: Rocadelo-dashboard en LinkedIn-automation

> Onderwerp: [[Onderwerp - Ondernemen-en-geld]] · Project: [[Project - ROCADELO]] — Werkend dashboard voor Rocadelo en LinkedIn-automationbusiness bouwen, 12 beurten

## Kern
- Nathan wil het werkende dashboard voor Rocadelo en zijn AI-LinkedIn-automationbusiness door Claude Code laten bouwen, vanuit één map met alle verzamelde data, in één grote autonome run (hij neemt het risico).
- Wat hij samen met Matias al bouwde: eerst lezen, goede stukken behouden, de rest herbouwen. Claude Code moet eerst alle bestanden en het marktonderzoek over concurrenten lezen en vragen stellen over wat niet klopt.
- Er kwam een volledige masterprompt (markdown) met een verplichte fase 0: alles lezen, diagnoserapport, vragen aan Nathan, daarna bouwen.

## Over Nathan
- Werkt met Matias aan Rocadelo; wil liever één grote prompt die een uur zelfstandig werkt dan een complex stap-voor-stap-systeem.
- Draait zijn systeem op een eigen server.

## Uitgewerkt
- Dashboard-wens: geen 101 widgets maar een groot overzicht (tabel of web) met foto's van kandidaten, hun fase, en overal doorklikken.
- Probleem met Unipile/LinkedIn-scraping: er kwamen 9 contacten binnen, maar de score (bv. 60) kwam enkel van de functietitel; zelfs zijn eigen account stond erbij. Wens: alleen de beste contacten, met signalen zoals recente jobwissel of heel lange anciënniteit (15 signalen, score op 100, maar veel data is niet beschikbaar).
- Onderzoek gevraagd: wat elke tool in de stack kan scrapen op LinkedIn, limieten, en nadelen van concurrenten met verbeteringen.
- Architectuur: Supabase = brein, Notion = spiegel (alle persoonsdata via API), Obsidian = spec met de exacte structuur; 21st-Magic en chrome-devtools optioneel.
- Gevraagde tools/skills: Kimi webbridge (API-keys ophalen), UX/UI Pro Max, jpisnice/shadcn-ui-mcp-server, 21st-dev/magic-mcp, chrome-devtools-mcp, Firecrawl, plus skills om een team agents op te roepen.

## Verwant
[[Project - ROCADELO]] [[ai-automation-agency|AI Automation Agency]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
