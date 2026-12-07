---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 12
id: 11772bf5
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoek wake-word-akoestiek en naamkeuze voor Nathans Jarvis-assistent."
---

# Jarvis-onderzoek spoor 12: naam, privacy, altijd-aan en valkuilen

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoek wake-word-akoestiek en naamkeuze voor Nathans Jarvis-assistent.

## Kern
- Opdracht aan een onderzoeksagent in drie delen: (A) een eigen naam/wake word voor de assistent (niet "Jarvis", dat is Marvel-IP), met akoestische richtlijnen en 10 kandidaatnamen die in het Nederlands lekker klinken; (B) privacy en altijd-aan-microfoon in de kamer van een 15-jarige, inclusief GDPR/Belgische kant; (C) valkuilen uit postmortems van mensen die zelf een Jarvis bouwden.
- De agent haalde richtlijnen op bij Picovoice/openWakeWord/Home Assistant, zocht HN/Reddit-draden, las een EDPB-document en haalde GitHub-gegevens op.
- Het gesprek is afgekapt; de 10 namen en de "dit gaat je pijn doen"-lijst staan er niet in.

## Over Nathan
- 15 jaar, woont in Belgie, solo builder; zijn assistent zou de hele dag meeluisteren in zijn kamer, dus privacy van huisgenoten en vrienden telt.
- Wil een eigen naam voor zijn assistent en geen Marvel-merk.

## Uitgewerkt
- Gevraagde onderdelen voor privacy: on-device wake word (niets weg voor het triggerwoord), ringbuffer, hardware-mute, opname-indicator, retentiebeleid, GDPR-huishoudelijke uitzondering.
- Gevraagde onderdelen voor valkuilen: latency, wake-word false positives, robotachtige TTS, mooie maar lege UI, volgelopen geheugen, explosieve scope.
- Wake-wordcriteria die onderzocht werden: aantal lettergrepen, unieke klanken, weinig valse positieven.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
