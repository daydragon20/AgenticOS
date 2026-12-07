---
bron: claude-code
datum: 2026-09-06
titel: "OPDRACHTGEVER: Nathan, 15 jaar, solo builder uit Belgie, Nederlandstal"
beurten: 8
id: dd7b6093
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "JARVIS-onderzoek spoor D: handsfree met VAD, turn-detection en barge-in, want energie-VAD is te primitief."
---

# JARVIS-onderzoek spoor D: handsfree met VAD, turn-detection en barge-in

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — JARVIS-onderzoek spoor D: handsfree met VAD, turn-detection en barge-in, want energie-VAD is te primitief.

## Kern
- Nathans handsfree gebruikt een zelfgebouwde energie-VAD in de browser (RMS boven de ruisvloer, 900 ms stilte is einde zin); hij zegt dat die ook niet goed werkt.
- Spoor D moest uitzoeken wat professionele systemen doen: Silero VAD (browser en Python), ten-vad, WebRTC VAD, semantische turn-detection (LiveKit, Pipecat Smart Turn, Krisp), barge-in/echo (AEC, headset) en valkuilen (vals starten, afkappen tijdens nadenken, ademhaling als spraak).
- Gevraagd: een concreet ontwerp voor browser plus headset op Windows, met echte drempels en ms.
- De agent mat de modellen op Nathans i7-8700, ook Smart Turn v3.2 op CPU zonder zijn venv te wijzigen; het eindontwerp staat niet in de bewaarde notitie.

## Over Nathan
- Werkt met een Jabra Evolve 75 headset in de browser op Windows; wil handsfree dat echt werkt.
- Is 15 en bouwt JARVIS solo; wil getallen in plaats van gevoel.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
