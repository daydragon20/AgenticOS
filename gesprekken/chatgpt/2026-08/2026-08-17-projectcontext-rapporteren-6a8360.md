---
bron: chatgpt
datum: 2026-08-17
titel: "Projectcontext Rapporteren"
beurten: 2
id: 6a8360a2-ce50-83eb-ac48-2a9bd0dfaf12
tags: [gesprek, chatgpt]
samenvatting: "Agentprompt om de bible van een project te verbeteren, met eerst zelf context zoeken"
---

# Agentprompt: projectbible verbeteren

> Onderwerp: [[Onderwerp - Ai-en-agents]] — Agentprompt om de bible van een project te verbeteren, met eerst zelf context zoeken

## Kern
- Nathan gaf een prompt voor een agent die de bible (ontwerpdocument) van een project verbetert, zonder aan de code te komen.
- De agent moet eerst zelf context zoeken en rapporteren: repo, bestaande bible, eerdere sessies en losse bronnen, met datums, en ook wat niet te vinden was.
- Daarna alleen toevoegen wat nergens vastligt: mislukte pogingen, beslissingen met reden, herhaalde uitleg en foute aannames.
- De AI kon fase 0 niet uitvoeren, omdat de projectbron in het gesprek niet beschikbaar was. Het gaf wel een korte samenvatting van wat het uit eerdere context wist over ECLIPSE: Rise of the Resistance (UE 5.8).

## Uitgewerkt
- Fase 0: bronnen zoeken en melden. Repo, README, git-historie, bible, sessies (jsonl), losse notities en gedeployde versies. Vindt de agent te weinig, dan vraagt hij aanvulling in plaats van iets aan te nemen.
- Fase 1: uit de bronnen halen wat nergens vastligt, in volgorde van waarde: wat niet werkte en waarom, beslissingen met reden, herhalingen, foute aannames, en wat een verse sessie niet weet.
- Fase 2: schrijven. Elke bewering herleidbaar tot een bron. Fouten krijgen een regel die ze voortaan voorkomt. Kort, Nederlands, geen gedachtestreepjes, index bijwerken.
- Rapporteren: gebruikte bronnen, wat is toegevoegd of herschreven en waarom, en wat is laten liggen. Hoogstens één vraag.

## Verwant
- [[eclipse-webgame|ECLIPSE webgame]]
