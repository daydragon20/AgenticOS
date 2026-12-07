---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 19
id: d1f2fb2c
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoeksspoor 12: naam, privacy, altijd-aan-werking en valkuilen van andere assistent-projecten."
---

# Jarvis-onderzoek spoor 12: naam, privacy en valkuilen

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoeksspoor 12: naam, privacy, altijd-aan-werking en valkuilen van andere assistent-projecten.

## Kern
- Nathan gaf een onderzoeksagent de opdracht om spoor 12 van het Jarvis-onderzoek te toetsen en te verdiepen: naam van de assistent, privacy, altijd-aan-werking en waarom zulke projecten sterven.
- Uitkomst van de eerste ronde: projecten stranden zelden op het taalmodel, maar op latency, microfoon-akoestiek en scope. De les: bouw eerst de responstijd, dan de naam, de HUD als laatste.
- Voor de wake-wordnaam geldt een akoestische regel (Picovoice): minstens zes fonemen, gevarieerde klanken, geen kort enkel woord. Wake words draaien op de CPU, dus de GTX 1080 Ti blijft vrij.
- Het kerkhof is groot: Mycroft en Rhasspy3 zijn gearchiveerd, Piper is verhuisd naar een GPL-licentie, en Picovoice heeft geen gratis plan meer voor persoonlijk gebruik.

## Over Nathan
- 15 jaar, solo builder, Belg, Nederlandstalig.
- Wil een persoonlijke Jarvis-achtige assistent die richting AGI groeit; zijn eigen naam ervoor is nog niet gekozen.
- Hardware: GTX 1080 Ti (11 GB, Pascal), i7-8700, 32 GB RAM, Windows 11; heeft een Claude Code-abonnement.
- Gebruikt nu ElevenLabs met maandelijkse credits; per-gebruik betalen is voor hem te duur, dus spraak moet offline/open source kunnen.

## Uitgewerkt
Wensen van Nathan voor de assistent:
- Sci-fi HUD als front page, die live dingen ophaalt, documenten en pop-ups toont.
- De bestaande controletoren (lokale Python-server op 127.0.0.1:8377, monitort ECLIPSE) blijft als achtergrond-datalaag; de oude pagina's wil hij niet meer zien.
- Spraak (TTS en speech-to-speech), offline; gebaren via een camera van bovenaf om met zijn handen te schalen.
- Assistent die zelf experimenteert en onthoudt, zodat hij zich niet hoeft te herhalen.

Opdracht aan de onderzoeker: URL's echt openen, dode of niet-Pascal-compatibele projecten schrappen, cijfers zoeken (VRAM, latency, WER, prijs), minstens 2 nieuwe items toevoegen, top 3 kiezen.

Kandidaatnamen uit ronde 1 (getoetst op de zes-fonemenregel): Nimbus, Novaris, Antares, Kastor, Solaris, Halcyon, Sirocco, Marduk, Vesper, Obsidiaan. Vermijden: Jarvis (al vaak gebruikt), Alexa/Siri/Cortana/Google, en "Orakel" (heet al zo bij zijn ECLIPSE-skill).
- Advies: drie namen trainen met openWakeWord of nanowakeword en 48 uur laten meedraaien; de winnaar is die met de minste valse wekkingen.
- openWakeWord: Apache-2.0-code, voorgetrainde modellen niet-commercieel (CC BY-NC-SA), CPU-only, laatste release februari 2024.
- Gemeten voorbeeld: een volledig lokale assistent haalde 8 s tot het eerste woord; ~1500 ms voice-to-voice geldt als target, mensen verwachten ~500 ms.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] [[controletoren-eclipse|Controletoren ECLIPSE]] [[eclipse-webgame|ECLIPSE webgame]]
