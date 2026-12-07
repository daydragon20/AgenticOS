---
bron: claude-code
datum: 2026-09-06
titel: "OPDRACHTGEVER: Nathan, 15 jaar, solo builder uit Belgie, Nederlandstal"
beurten: 22
id: a749083b
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Verificatie spoor betere STT: Nederlandse spraakherkenning adversarieel getoetst voor JARVIS op 1080 Ti."
---

# JARVIS: verificatie van het STT-onderzoek (Parakeet vooraan)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Verificatie spoor betere STT: Nederlandse spraakherkenning adversarieel getoetst voor JARVIS op 1080 Ti.

## Kern
- Een agent moest de uitkomst van ronde 1 van spoor C adversarieel toetsen: bestaan de bronnen, schrappen wat dood is of niet op Pascal draait, harde cijfers zoeken, minstens twee items aanvullen en een top 3 kiezen.
- Hoofdconclusie van ronde 1: Nathans 17,4% komt doordat het Whisper small is, niet doordat Nederlands moeilijk is. Parakeet-TDT-0.6B-v3 (int8, in sherpa-onnx) is de topkandidaat: kant-en-klaar, 640 MB, CPU-pad dus geen Pascal-probleem, ~1,5 GB RAM.
- Voor handsfree: TEN VAD (324 KB) of Silero VAD als vervanging van de energie-VAD; hotword-biasing werkt alleen op transducers met modified_beam_search.
- Wat ontbreekt: geen enkel cijfer voor Vlaams, geen meting van Parakeet op de i7-8700, geen Nederlandse WER voor Kroko of de cloudleveranciers; Nathan moet met ~50 eigen zinnen zelf meten.

## Over Nathan
- Is 15, spreekt Vlaams, draait JARVIS op een GTX 1080 Ti (~6 GB vrij), i7-8700 en Windows 11, met een Jabra Evolve 75.
- Wil eerlijke metingen en laat bronnen echt controleren.

## Uitgewerkt
- Nederlandse WER (arXiv 2509.14128v2): FLEURS whisper-large-v3 5,57%, Canary-1B-v2 6,12%, Parakeet v3 7,48%; CoVoST2 5,97% / 6,93% / 6,50%; MLS 12,08% / 11,27% / 12,78%.
- Snelheid: Parakeet RTFx 3332,74 tegen whisper-large-v3 145,51 (leaderboard); sherpa-onnx RTF 0,325 voor Parakeet int8 tegen Nathans 0,81; onnx-asr op een 9800X3D: Parakeet 36 RTFx, whisper-large-v3-turbo 2,9 RTFx.
- Ruis: Parakeet 12,21% WER bij -5 dB SNR tegen 19,38% voor Canary.
- Prijzen cloud: Deepgram Nova-3 ca. 0,35 USD/uur, AssemblyAI 0,15-0,45 USD/uur, Speechmatics 0,129 USD/min.
- Voxtral-Mini vraagt ~9,5 GB VRAM in bf16 en past dus niet.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
