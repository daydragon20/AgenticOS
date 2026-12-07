---
bron: chatgpt
datum: 2026-08-31
titel: "Vacaturebedrijf achterhalen"
beurten: 16
id: 6a956f2d-3e74-83eb-b751-1a8fcf86d620
tags: [gesprek, chatgpt]
samenvatting: "Vacature reverse-engineeren naar bedrijf en manager: leadmethode recruitment"
---

# Vacature herleiden naar bedrijf, en een methode via vertrekberichten

> Onderwerp: [[Onderwerp - Websites-en-klanten]] · Project: [[Project - ROCADELO]] — Vacature reverse-engineeren naar bedrijf en manager: leadmethode recruitment

## Kern
- Nathan vroeg een vacature voor een junior business support officer in Komen-Waasten te herleiden naar het bedrijf, de verantwoordelijke en de manager.
- Conclusie van de assistent: Clarebout Potatoes NV, met 85–90% zekerheid. De manager is niet bewezen; de assistent wees erop dat dat niet als vaststaand gepresenteerd mag worden.
- Nathan stelde voor te zoeken op afscheidszinnen ("vaarwel", "tot ziens", "op naar de volgende") in publieke LinkedIn-posts, om oude werkgever, functie, vertrekdatum en nieuwe stap te zien.
- De assistent kon geen betrouwbare lijst van de "recentste 100 posts" geven, omdat de zoekresultaten gemengd zijn. Wel leverde ze een lijst recente, verifieerbare treffers.
- Voor automatisering: een ochtendtaak (scheduled task) met vacature, bedrijf en verantwoordelijke als uitkomst, zonder API-kosten. De publieke RecruitmentAI-pagina op Vercel toont alleen de frontend. De echte logica zit in de repo, dus Claude Code in de projectmap is de juiste plek.

## Over Nathan
- Hij bouwt een recruitment-tool (RecruitmentAI) en wil recruitment-leads en kandidaten automatisch vinden.

## Uitgewerkt
Methode per vacature, in volgorde:
1. Vacature: functie, regio en contactpersoon.
2. Bedrijf: wie plaatst, en de productie- of sectorcontext.
3. Verantwoordelijke en manager: via publieke posts en functietitels.
4. Vertrekposts: oude werkgever, oude functie, vertrekdatum, nieuwe werkgever en nieuwe functie.

Database-idee voor recruitment (uit het gesprek): één levende intelligence-database waarin vacatures, bedrijven, recruiters, managers en kandidaten dezelfde entiteiten delen. Regel: alleen publiek professionele informatie, met herkomst. Geen privégegevens, geen verborgen contactgegevens en geen automatische beslissingen over personen.

## Verwant
- [[ai-automation-agency|AI Automation Agency]]
- [[agency-website-business|Agency Website Business]]
