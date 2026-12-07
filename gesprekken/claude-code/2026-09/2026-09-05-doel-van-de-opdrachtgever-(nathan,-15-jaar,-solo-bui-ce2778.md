---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 15
id: ce277874
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoek naar kandidaat-repos met GitHub-metadata (sterren, licentie, laatste push) voor Jarvis."
---

# Jarvis-onderzoek spoor 1: open-source Jarvis-repos (eerste ronde)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoek naar kandidaat-repos met GitHub-metadata (sterren, licentie, laatste push) voor Jarvis.

## Kern
- Een onderzoeksagent moest zo veel mogelijk serieuze open-source Jarvis/persoonlijke-assistentrepos vinden (microsoft/JARVIS, Leon AI, Mycroft/OVOS, Rhasspy, Willow, Home Assistant Assist, Open Interpreter, Jan, AnythingLLM, Khoj, GLaDOS, Amica en meer) en per repo beoordelen wat het kan, hoe modulair het is en of het nog leeft.
- Aanpak: websearch was snel op, dus de agent gebruikte WebFetch en de geauthenticeerde `gh`-CLI (`gh search`) voor sterren, licentie, laatste push en releases.
- Belangrijkste ontdekking: openclaw/openclaw (389k sterren, MIT, actief) heeft precies Nathans wensen (Canvas/widgets, voice, memory, plugin-SDK); gecontroleerd is ook of het op Windows als voice/camera-node werkt (openclaw-windows-node) en of lokale TTS op Windows kan.
- Twee dragende technische claims werden nagegaan: CTranslate2 op Pascal (int8 op 6.1) en OpenClaw's lokale TTS op Windows.

## Over Nathan
- 15 jaar, solo builder, Belgie, Nederlandstalig; wil een Jarvis-achtige assistent die richting AGI groeit, met architectuurpatronen die hij kan hergebruiken (skill/intent-registry, event bus, plugin-manifest, tool-calling, memory-store).

## Uitgewerkt
- Zoektermen waren onder meer "jarvis github", "local voice assistant github", "personal AGI assistant github" en "second brain AI assistant open source".
- Vereiste: minstens 8 items, breed en diep; wat is steelbaar (skills-systeem, wake word, plugin-architectuur, UI).
- Het volledige eindverslag staat niet in dit gesprek; de uitgewerkte versie hiervan is het verificatiegesprek van spoor 1 (zie verwante notitie in dezelfde map).

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
