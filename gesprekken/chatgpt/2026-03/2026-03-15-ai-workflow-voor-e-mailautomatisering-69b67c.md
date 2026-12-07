---
bron: chatgpt
datum: 2026-03-15
titel: "AI workflow voor e-mailautomatisering"
beurten: 11
id: 69b67c3b-9d24-8331-a06f-de92e2c21c77
tags: [gesprek, chatgpt]
samenvatting: "Workflow om e-mails en telefoonnummers te halen uit een lijst van een miljoen Belgische zaken."
---

# AI-workflow voor e-mailautomatisering van een miljoen zaken

> Onderwerp: [[Onderwerp - Websites-en-klanten]] · Project: [[Project - WEBSITES]] — Workflow om e-mails en telefoonnummers te halen uit een lijst van een miljoen Belgische zaken.

## Kern
- Nathan heeft via PhantomBuster een spreadsheet met ongeveer een miljoen Belgische zaken (kappers, restaurants, nagelsalons).
- Doel: filteren op zaken zonder echte website (Instagram, Facebook of LinkedIn telt niet), minstens 10.000 overhouden, en daar een zelfde mail naar sturen met demo en pdf.
- Idee: een AI-agent die antwoorden leest, in een spreadsheet zet en volgens een patroon terugmailt. Meerdere Lovable-accounts om niet te beperkt te zijn.
- ChatGPT: opschonen met regels kan al veel; alleen het opstellen en versturen van mails en het beantwoorden zijn echt te automatiseren met AI. Daarna een lijst met gratis tools per functie.

## Over Nathan
- Bouwt websites met Lovable en werkt met grote datalijsten van PhantomBuster.

## Uitgewerkt
Stap 5.1, data opschonen (uit het gesprek):
- Regel: als de websitekolom instagram.com, facebook.com of linkedin.com bevat, markeer als "geen echte website"; als er een echte site is, verwijder.
- Google Sheets-formule voor de markering:
  `=IF(OR(ISNUMBER(SEARCH("facebook.com",B2)),ISNUMBER(SEARCH("instagram.com",B2)),ISNUMBER(SEARCH("linkedin.com",B2))),"geen echte website","heeft website")`
- Bij meer dan 100.000 rijen: Python met pandas.

Gratis tools die genoemd werden:
- Opschonen: Google Sheets, OpenRefine.
- E-mail zoeken en checken: PhantomBuster (gratis plan met beperkte acties).
- Mail met bijlage: Gmail (één mail per keer), GMass (bijlagen mogelijk, limiet per dag), YAMM (Google Sheets-add-on, bijlage via Drive-link).
- Mailmeteor werkt in de gratis versie niet met bijlagen.

## Verwant
- [[agency-website-business|Agency Website Business]]
- [[ai-automation-agency|AI Automation Agency]]
