---
bron: claude-ai
datum: 2026-05-30
titel: "Persoonlijk levensplanningssysteem met dagelijkse begeleiding"
beurten: 6
id: 3e5142b7-006c-4063-8a3b-b3de8a8957da
tags: [gesprek, claude-ai]
samenvatting: "Systeem voor levensplanning met dagelijkse begeleiding uit repo bouwen"
---

# Persoonlijk levensplanningssysteem met dagelijkse begeleiding

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - AGENTICOS]] — Systeem voor levensplanning met dagelijkse begeleiding uit repo bouwen

## Kern
- Nathan wil een systeem dat hem elke dag zegt wat hij wanneer moet doen (tot kleine dingen als tanden poetsen), met meldingen op zijn gsm, en 's avonds een evaluatie met gerichte vragen om de volgende dag te verbeteren.
- Claude moest de repo lezen, onderzoek doen en een uitgebreid bouwrapport/prompt maken voor Claude Cowork.
- Keuzes: dagplan en meldingen via Apple Agenda op zijn gsm; data bij voorkeur in de repo; Claude kiest de bouwwijze (met uitleg).
- Voorgestelde architectuur: Cowork schrijft naar een aparte Google Agenda die op de iPhone geabonneerd is (echte meldingen); Claude Code beheert de repo (statische kennis, protocollen, skills).

## Over Nathan
- Wil zijn dag volledig laten sturen door een systeem met meldingen en avondreflectie.
- Wil bij vragen één vraag tegelijk, liefst als tikbare knoppen.

## Uitgewerkt
- Valkuil: geplande taken in Cowork draaien enkel als de laptop aanstaat, dus meldingen moeten via de agenda lopen, niet via Cowork zelf.
- Onderdelen: dagelijkse loop met meldingen, avond-evaluatie, skills, lijst van te omzeilen problemen.

## Verwant
[[discipline-systemen|Discipline Systemen]] [[nathans-ideaal-leven|Nathans Ideaal Leven]] [[nathans-levensplan|Nathans Levensplan]]
