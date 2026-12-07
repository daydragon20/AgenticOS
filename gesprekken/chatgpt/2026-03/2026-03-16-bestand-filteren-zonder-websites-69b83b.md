---
bron: chatgpt
datum: 2026-03-16
titel: "Bestand filteren zonder websites"
beurten: 4
id: 69b83bbb-3848-8326-b46a-656404ca1880
tags: [gesprek, chatgpt]
samenvatting: "Nathan filtert zijn grote bedrijvenbestand op zaken zonder website met Python."
---

# Bedrijvenbestand filteren op zaken zonder echte website

> Onderwerp: [[Onderwerp - Websites-en-klanten]] · Project: [[Project - WEBSITES]] — Nathan filtert zijn grote bedrijvenbestand op zaken zonder website met Python.

## Kern
- Nathan wil uit een groot bedrijvenbestand alleen de zaken houden die geen echte website hebben. Facebook-, Instagram- en TikTok-links tellen als geen website, en een lege cel ook.
- ChatGPT gaf twee opties: een Excel- of Google Sheets-formule, of een Python-script met pandas.
- Nathan vroeg daarna om stap-voor-stap uitleg van Python (installatie, pandas, bestand inlezen).

## Over Nathan
- Heeft weinig programmeerervaring en wil het stap voor stap uitgelegd.

## Uitgewerkt
Excel/Google Sheets-formule (websitekolom in kolom C, headers in rij 1):
`=IF(OR(C2="", LEFT(C2,9)="facebook.", LEFT(C2,10)="instagram", LEFT(C2,7)="tiktok."), "Hou", "Verwijder")`

Stappen voor Python (uit het gesprek): Python 3 installeren met "Add Python to PATH", controleren met `python --version`, pandas installeren met pip, daarna het bestand inlezen, de filterregel toepassen en het resultaat wegschrijven.

## Verwant
- [[agency-website-business|Agency Website Business]]
- [[ai-automation-agency|AI Automation Agency]]
