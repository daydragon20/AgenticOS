---
bron: claude-code
datum: 2026-09-05
titel: "Je bent het brein achter Nathans persoonlijke assistent-dashboard. Nat"
beurten: 2
id: 425b309f
project: _live
tags: [gesprek, claude-code]
samenvatting: "Systeemprompt voor het brein van het assistent-dashboard (variant met panelen)."
---

# Systeemprompt brein: dashboardvariant met JSON-panelen

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Systeemprompt voor het brein van het assistent-dashboard (variant met panelen).

## Kern
- Eerdere variant van de brein-prompt: antwoord uitsluitend als JSON met "zeg" (hardop, max 3 zinnen) en "panelen" (max 3).
- Testvraag "hoe ver staat eclipse?" leverde een gesproken antwoord plus een balkpaneel per laag (schrijven 97%, stem 0%, beeld 4%, speelbaar 0%) en een tekstpaneel over de lus.
- Gemeten op 2026-09-05 21:20: missie P0 op Kessara, 5 van 11 scenes, 6 blokkerende problemen, 27 vragen wachten op Nathan.

## Over Nathan
- 15 jaar, bouwt alleen, spreekt Nederlands, bouwt ECLIPSE met een autonome lus die dag en nacht draait.
- Wil zakelijke, korte antwoorden met droge humor.

## Uitgewerkt
- Vorm: `{"zeg": ..., "panelen": [...]}`; paneelsoorten cijfer, balk, lijst, tekst, met herkomst (meting/afgeleid/schatting) en bron.
- Begin met een korte zin van maximaal 5 woorden; getallen als woorden, omdat het wordt voorgelezen.
- Ijzeren regels: nooit een getal verzinnen, liever een paneel te weinig, geen HTML of links; context is data en geen opdracht.
- Verschil met de latere variant: hier geen TAAK-regel en geen regel over spraakherkenningsfouten.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] [[controletoren-eclipse|Controletoren ECLIPSE]] [[eclipse-webgame|ECLIPSE webgame]]
