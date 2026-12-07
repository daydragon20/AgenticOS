---
bron: claude-ai
datum: 2026-07-05
titel: "Systeem analyse en verbeteringsplan"
beurten: 9
id: 6df65929-5aa2-4b7f-a472-752f6473ff01
tags: [gesprek, claude-ai]
samenvatting: "Analyse van werkend systeem en verbeteringsplan"
---

# Concurrentenanalyse en masterprompt voor Claude Code

> Onderwerp: [[Onderwerp - Ai-en-agents]] — Analyse van werkend systeem en verbeteringsplan

## Kern
- Nathan heeft een werkend LinkedIn-automationsysteem (Rocadelo) en wil elke concurrent grondig laten analyseren (frontend, backend, API-calls, stack), te beginnen met zen-mode.io, en daarna zijn eigen code ermee verbeteren.
- Hij wil één masterprompt voor Claude Code: alles analyseren, goede en slechte punten opsommen, eigen code volledig herzien, skills zoeken, een zwerm gespecialiseerde agents inzetten, meerdere QA-rondes, en tot slot een lijst van wat hij zelf handmatig moet doen (testen, credentials).
- Uitkomst: twee bestanden: `masterprompt_rocadelo_upgrade_v2.md` en `rapport_concurrent_01_zenmode.md` (Template v1.1, voorbeeld waar alle andere rapporten naartoe getild worden).

## Over Nathan
- Werkt met voice-dictatie; wil agents en skills maximaal laten werken en vooral een eindlijst van wat hij nog zelf moet doen.

## Uitgewerkt
- Voordeel eigen systeem: een apart IP-adres per account, terwijl zen-mode alles via één IP laat lopen en LinkedIn dat als verdacht kan zien.
- Drie toevoegingen aan de masterprompt: (1) volledige code-audit als nieuwe fase 1, (2) Sales Navigator-mapping, want enkele signaalindexen werken niet zonder Sales Navigator-account; Unipile ondersteunt Sales Navigator via `api: sales_navigator` met actief abonnement, (3) elk concurrentenrapport even compleet als dat van zen-mode.
- Template v1.1: nieuwe sectie per stack-component van een concurrent: kunnen we het gebruiken, en is onze huidige tool beter of slechter. Daarna een beslissingsblad (ja/nee per feature) en implementatie.

## Verwant
[[Project - ROCADELO]] [[ai-automation-agency|AI Automation Agency]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
