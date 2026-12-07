---
bron: claude-code
datum: 2026-09-06
titel: "OPDRACHTGEVER: Nathan, 15 jaar, solo builder uit Belgie, Nederlandstal"
beurten: 17
id: 7d54f16f
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "JARVIS-onderzoek spoor A: ada_v2-repo van nazirlouis volledig ontleed als bron voor snellere spraakmodus."
---

# JARVIS-onderzoek spoor A: de ada_v2-repo ontleed

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — JARVIS-onderzoek spoor A: ada_v2-repo van nazirlouis volledig ontleed als bron voor snellere spraakmodus.

## Kern
- Nathan wees zelf naar `github.com/nazirlouis/ada_v2` als mogelijke bron van een snellere spraakmodus. Spoor A moest de repo volledig ontleden: architectuur, spraakketen, latency-claims, licentie, activiteit, Windows/1080 Ti, en wat overneembaar is.
- Bevindingen uit de gesprekslog: de laatste code-push was 2025-12-23 (negen maanden oud); de auteur heeft nieuwere Ada-repo's, waaronder `ada_local` (zonder licentie).
- Het echte bruikbare onderdeel is RealtimeSTT (MIT, ~10k sterren). Op compute 6.1 valt fp16 stil terug naar fp32, dus int8 is het enige snelle pad.
- Nederlands: Parakeet haalt 7,48% woordfout tegen Nathans 17,4% en draait in de sherpa-onnx die hij al heeft; TEN VAD en Silero zitten al in sherpa-onnx.

## Over Nathan
- Is 15, solo builder uit Belgie, Nederlandstalig (spreekt Vlaams); hardware: GTX 1080 Ti, i7-8700, Jabra-headset, geen webcam.
- Wil een snellere en betere spraakketen voor JARVIS en laat agents dit uitzoeken.

## Uitgewerkt
- Huidige keten: Whisper small int8 + Piper + Claude CLI, eerste zin na 3,4 s; klachten: STT slecht, handsfree primitief.
- De eindtabel met het volledige oordeel staat niet in de bewaarde notitie.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
