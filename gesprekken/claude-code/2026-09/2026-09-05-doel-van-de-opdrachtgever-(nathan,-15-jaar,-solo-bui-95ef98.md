---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 4
id: 95ef98e1
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoeksspoor 4: speech-to-speech (stemconversie en end-to-end) voor Jarvis."
---

# Jarvis-onderzoek spoor 4: speech-to-speech (verificatie)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoeksspoor 4: speech-to-speech (stemconversie en end-to-end) voor Jarvis.

## Kern
- Een verificatie-agent kreeg ronde 1 over speech-to-speech om te toetsen.
- Ronde 1: stemconversie is een volwassen maar stervend veld (so-vits-svc, Diff-SVC, FreeVC, seed-vc gearchiveerd of bevroren); end-to-end spraakmodellen (Qwen3-Omni, Moshi, Unmute) vallen op een GTX 1080 Ti af door vLLM-eis van compute 7.5+, VRAM of bf16.
- De gecascadeerde route (mic, VAD, STT, LLM, TTS) is wel haalbaar onder 800 ms, met faster-whisper in int8 op Pascal.
- Het gesprek is afgekapt; de verificatie-uitkomst staat er niet in.

## Over Nathan
- 15 jaar, solo builder, Belgie; wil een Jarvis met offline spraak (TTS en speech-to-speech) omdat per-gebruik betalen te duur is.
- Hardware: GTX 1080 Ti 11 GB, i7-8700, Windows 11.

## Uitgewerkt
Kandidaten uit ronde 1:
- Pipecat (BSD-2, 15,2k sterren, v1.8.1 van 27-08-2026): Python-pipeline transport, VAD, STT, LLM, TTS; goede barge-in (alleen echt uitgesproken woorden komen in de context); lokale Whisper/Kokoro/Piper/Ollama-integraties.
- Beatrice v2: CPU-only stemconversie, circa 50 ms latency, maar een release candidate en niet MIT (eigen EULA per stem); via VCClient te gebruiken.
- faster-whisper met `compute_type='int8_float32'` is de werkende weg op Pascal; small/distil-large-v3 voor realtime. Pas op met versieafhankelijkheden van CUDA/cuDNN.
- Smart Turn v3 (Pipecat): prosodie-gebaseerde "is hij klaar met praten"-detectie (~8M parameters).
- Vocode is dood (laatste commit 15-11-2024); MiniCPM-o 4.5 past theoretisch maar is krap.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
