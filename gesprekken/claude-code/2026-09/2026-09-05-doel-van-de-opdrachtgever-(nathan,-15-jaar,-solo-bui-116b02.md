---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 15
id: 116b021c
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoeksspoor 3: offline STT, wake word, VAD op Pascal GTX 1080 Ti voor Nederlands."
---

# Jarvis-onderzoek spoor 3: offline STT, wake word en VAD op Pascal (verificatie)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoeksspoor 3: offline STT, wake word, VAD op Pascal GTX 1080 Ti voor Nederlands.

## Kern
- Een verificatie-agent moest het ronde-1-resultaat over offline spraakherkenning voor Nederlands toetsen en aanvullen met cijfers.
- Hardware-gedreven conclusie: CUDA 13 liet Pascal vallen en PyTorch stopt met cu126-wheels; modellen die bf16, flash-attention-2 of vLLM nodig hebben vallen af. Lichtpunt: CTranslate2 (faster-whisper) ondersteunt int8 op compute 6.1.
- Picovoice heeft de gratis tier van Porcupine op 30 juni 2026 uitgezet; de vervanger is livekit-wakeword (Apache 2.0, Nederlandse wake words trainbaar).
- Het gesprek is afgekapt; de eigen verificatie-uitkomst staat er niet in.

## Over Nathan
- 15 jaar, solo builder, Belgie, Nederlandstalig (Vlaamse klanken en Engelse vaktermen in zijn spraak); wil een altijd-luisterende offline Jarvis op een GTX 1080 Ti.

## Uitgewerkt
Kandidaten uit ronde 1:
- faster-whisper (MIT, ~25k sterren): large-v3 int8 circa 2,5 GB VRAM; nooit `float16` op deze kaart; VAD-filtering verplicht tegen hallucinaties; cuDNN 9 op Windows is een struikelblok.
- Whisper large-v3-turbo: 4 decoderlagen, WER 7,75% tegen 7,4% voor large-v3, veel sneller.
- yuriyvnv/whisper-large-v3-high-mixed-nl: Nederlandse fine-tune, 4,43% WER op Common Voice, maar 20,29% op MLS; als A/B-test gebruiken.
- NVIDIA Parakeet-TDT-0.6B-v3: sinds augustus 2025 ook Nederlands, RTFx 3332; Pascal staat niet op de modelkaart, daarom liever via onnx-asr zonder PyTorch.
- NVIDIA Canary-1B-v2 scoort beter op papier (7,52% WER FLEURS-nl) maar heeft geen Pascal-test.
- Rond de STT: Silero VAD of TEN VAD, Smart Turn v2 of LiveKit turn detector, pyannote/SpeechBrain voor sprekers.
- Advies: zet `language="nl"` hard en test met eigen stem; geen publieke 1080 Ti-meting beschikbaar (schatting 4-8x realtime voor large-v3 int8).

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
