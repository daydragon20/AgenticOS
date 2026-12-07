---
bron: chatgpt
datum: 2026-03-28
titel: "n8n Website Automatisering"
beurten: 4
id: 69c79c5d-269c-8330-a41c-01fc23413829
tags: [gesprek, chatgpt]
samenvatting: "Nathans n8n-workflow van ongeveer 100 nodes van mail tot live website, samengevat tot AI-prompt."
---

# n8n website-automatisering

> Onderwerp: [[Onderwerp - Websites-en-klanten]] · Project: [[Project - WEBSITES]] — Nathans n8n-workflow van ongeveer 100 nodes van mail tot live website, samengevat tot AI-prompt.

## Kern
- Nathan vroeg zijn beschrijving van een n8n-workflow van ongeveer 100 nodes (mail tot live website) in te korten tot een prompt van ongeveer 5000 tekens voor de n8n-AI-bot.
- De workflow bestaat uit zes deelworkflows: A website-generatie (ongeveer 45 nodes), B Telegram-besturing, C klant-feedback, D sales pipeline, E Supabase-sync en F dagelijkse statusrapporten.
- Flow A: Outlook-trigger op "vragenlijst" of "website aanvraag", filter op PDF, PDF-tekst via een lokale service, lead in Supabase, prompt bouwen, en HTML genereren.
- Pakketten: Starter via lokaal Ollama (mistral-nemo:12b), Business en Premium via GPT-4o.
- Het bewaarde gesprek eindigt midden in de node-beschrijving. De ingekorte prompt staat er niet in.

## Over Nathan
- Bouwt websites voor klanten die een PDF-vragenlijst per mail sturen, en werkt met Outlook, Supabase, Telegram en lokale Ollama.

## Uitgewerkt
Flow A, zoals Nathan die ontwierp:
- Filter: alleen mails met "vragenlijst" of "website aanvraag" in het onderwerp, en alleen van afzenders op een whitelist.
- Foutpad: geen PDF of onleesbare PDF geeft een automatische reply, en een Telegram-melding.
- Validatie: sleutelwoorden als bedrijf, adres en diensten; een lage score geeft een waarschuwing, geen stop.
- Nieuwe of bestaande klant: lead-record in Supabase.
- Sectordetectie op trefwoorden: kapper, restaurant, loodgieter, elektricien, boekhouder, garage, advocaat; anders algemeen.
- Prompt-eisen voor de site: scroll-animaties, hamburger-menu, responsive breakpoints 375, 768, 1024 en 1440 px, maximaal twee lettertypen, contactformulier, en een footer met contactgegevens.

## Verwant
[[agency-website-business|Agency Website Business]] [[ai-automation-agency|AI Automation Agency]]
