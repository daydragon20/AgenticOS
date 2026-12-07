---
bron: claude-code
datum: 2026-08-17
titel: "Lees NIEUWE_CHAT_PROMPT_AUTONOOM.txt en phase0/DAGRAPPORT.md en volg z"
beurten: 918
id: 0aef7f44
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Lange autonome ECLIPSE-bouwrun volgens nieuwe-chat-prompt, 918 beurten"
---

# Autonome ECLIPSE-bouwrun volgens de nieuwe-chat-prompt (17 aug)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Lange autonome ECLIPSE-bouwrun volgens nieuwe-chat-prompt, 918 beurten

## Kern
- Opdracht van Nathan: lees de prompt en het dagrapport, volg ze, en meld alleen wat af is ("ik stuur niet"). Een stop-hook houdt de loop aan en eist stoppen op 90% van de gebruikslimiet met een overdracht in `SESSIELOG.md`.
- De bar stond rood: een build die niet compileerde (`EclipseHorizonPanelWidget.cpp`, vier keer C4458 door lokale namen die klassenleden verbergen). Hernoemd; daarna 383 tests groen, 11 gerenderde poorten.
- Vier klaarliggende beloften (B-91, B-67, B-36, B-37) stonden alleen in de werkmap en zijn vastgelegd. B-59 stond 15 dagen vals rood omdat het meetpatroon de bestaande code niet herkende; gate gecorrigeerd met roodproef en tegengeval.
- Beloftenregister groeide naar 110 (B-114: referentiebibliotheek `phase0/referentie/beeld/` is leeg). Daarna begonnen aan B-89 (pantser, sprint en slide): een pure-logic kern plus aansluiting op loadout en loopsnelheid; `slide` bestond nergens in de code. Ontwerpkeuze als owner-kaart O-54 gezet.

## Over Nathan
- Laat agents dagen autonoom doorwerken en wil alleen meldingen over wat af is.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
