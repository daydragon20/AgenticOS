---
bron: claude-code
datum: 2026-09-06
titel: "OPDRACHTGEVER: Nathan, 15 jaar, solo builder uit Belgie, Nederlandstal"
beurten: 16
id: 0d152a89
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "JARVIS-onderzoek spoor B: snelst antwoordende spraak-AI in 2026, latency in milliseconden, full-duplex en caching."
---

# JARVIS-onderzoek spoor B: de snelst antwoordende spraak-AI

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — JARVIS-onderzoek spoor B: snelst antwoordende spraak-AI in 2026, latency in milliseconden, full-duplex en caching.

## Kern
- Nathan wil "het snelste antwoordende AI": nu komt de eerste zin na 3,4-4,5 s. Spoor B moest het minimum uitzoeken en hoe je daar komt.
- Te vergelijken met echte ms-cijfers: realtime spraak-API's (OpenAI Realtime, Gemini Live, Nova Sonic, Moshi, Cartesia, ElevenLabs, Deepgram, Hume e.a.), orkestratie (Pipecat, LiveKit, Vocode, TEN), snelle LLM-inferentie (Groq, Cerebras, SambaNova) en wat lokaal kan op zijn 1080 Ti. Twee routes: gratis/abonnement en betaald met prijs per minuut.
- Trucs: speculatief antwoorden, semantische turn-detection, filler-audio, voorgecachete openingszinnen, warme modellen, eerste zin apart van de rest.
- Gevonden onderweg: ada_v2 is cloud-only (Gemini) met verplichte webcam; Nova Sonic heeft geen Nederlands; Parakeet v3 haalt 7,48% Nederlandse woordfout en past in zijn bestaande sherpa-onnx; TTS (Piper ~105 ms) is niet het knelpunt, het LLM is dat. De bewaarde notitie bevat de eindtabel niet.

## Over Nathan
- Is 15, solo builder uit Belgie, Nederlandstalig (Vlaams), bouwt JARVIS in `C:\Dev\BREIN`.
- Hardware: GTX 1080 Ti (11 GB, ~6 GB vrij), i7-8700, 32 GB RAM, Windows 11, Jabra Evolve 75 headset, geen webcam; Claude Code-abonnement zonder API-kosten.
- Hecht aan meten: wil milliseconden, geen gevoel. Betaalt liever niets per gebruik, maar snelheid gaat voor.

## Uitgewerkt
- Huidige keten: Sonnet via Claude Code CLI (effort low) als denker, Opus als werker, Piper nl_BE-rdh voor stem uit, Whisper small int8 voor stem in (17,4% woordfout, RTF 0,81), SQLite FTS5-geheugen over 15.892 stukken.
- Klachten: STT slecht, handsfree te primitief (energie-VAD), antwoord te traag.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
