---
bron: claude-code
datum: 2026-09-06
titel: "OPDRACHTGEVER: Nathan, 15 jaar, solo builder uit Belgie, Nederlandstal"
beurten: 11
id: 83e8798f
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "JARVIS-onderzoek spoor C: veel betere Nederlandse spraakherkenning dan Whisper small (nu 17,4 procent woordfout)."
---

# JARVIS-onderzoek spoor C: betere Nederlandse spraakherkenning

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — JARVIS-onderzoek spoor C: veel betere Nederlandse spraakherkenning dan Whisper small (nu 17,4 procent woordfout).

## Kern
- Nathan vindt de spraak-naar-tekst "echt slecht": Whisper small int8 haalt 17,4% woordfout (RTF 0,81) op zijn Vlaamse stem.
- Spoor C moest modellen vinden die aantoonbaar beter Nederlands verstaan en op zijn hardware draaien (Whisper large-v3/turbo, Parakeet TDT 0.6B v3, Kroko, Voxtral, Canary, cloud-STT) en een tabel met WER, snelheid en Windows-route leveren, met een duidelijke beste keuze.
- Uit de log: sherpa-onnx levert Parakeet TDT v3 int8 al kant-en-klaar; Kroko heeft Nederlands; harde Nederlandse WER-cijfers kwamen uit de NVIDIA-paper (een PDF). Ada_v2 bleek een doodlopende weg (cloud-only Gemini met webcam).
- De eindtabel staat niet in de bewaarde notitie (de verificatieronde is een apart gesprek).

## Over Nathan
- Is 15, Belgie, spreekt Vlaams; werkt op een GTX 1080 Ti (Pascal, ~6 GB VRAM vrij), i7-8700 en Windows 11.
- Vraagt om harde cijfers en een duidelijke aanbeveling.

## Uitgewerkt
- Extra aandachtspunten uit de opdracht: taalmodel-nabewerking voor verhaspelingen, hotwords/biasing, betere VAD en audio-voorbewerking.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
