---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 7
id: cd49502a
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoeksspoor 2: offline Nederlandse text-to-speech op GTX 1080 Ti voor Jarvis."
---

# Jarvis-onderzoek spoor 2: offline Nederlandse TTS op Pascal (verificatie)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoeksspoor 2: offline Nederlandse text-to-speech op GTX 1080 Ti voor Jarvis.

## Kern
- Een verificatie-agent kreeg ronde 1 over offline Nederlandse TTS om te toetsen.
- Twee filters halen 80% van de hype weg: (1) Nederlands (Kokoro, Dia2, VibeVoice, Orpheus en anderen kunnen het niet; TTS Arena/Artificial Analysis testen alleen Engels) en (2) Pascal (PyTorch liet sm_61 vallen vanaf 2.8, dus vast op torch <= 2.8 met cu126; alles wat vLLM, flash-attention of bf16 eist valt af).
- Er bestaat nergens een MOS- of CER-tabel voor Nederlands; Nathan moet het zelf horen.
- Het gesprek is afgekapt; de verificatie-uitkomst staat er niet in.

## Over Nathan
- 15 jaar, Belg: een Hollands accent uit zijn eigen assistent is irritant, dus Vlaamse stemmen tellen. Wil een eigen Jarvis-stem en offline spreken omdat ElevenLabs credits kost.

## Uitgewerkt
Kandidaten uit ronde 1:
- Chatterbox Multilingual v3 (Resemble AI, MIT, 25 talen incl. Nederlands, 0,5B, stem klonen uit ~10 s, "exaggeration"-knop): fp32 draaien op Pascal, 4-6 GB VRAM; schatting 0,5-1,5x realtime, dus per zin streamen; Turbo-variant kan alleen Engels; Perth-watermerk.
- Supertonic 3 (99M, ONNX, 31 talen incl. Nederlands, OpenRAIL-M): draait op CPU, ook in de browser via WebGPU; klein dus minder emotie.
- Piper (piper1-gpl, GPL-3.0): echte Vlaamse stemmen `nl_BE-nathalie` en `nl_BE-rdh`, onder 1 GB, snel; klinkt robotachtig en zoekt nieuwe onderhouders.
- OmniVoice (k2-fsa): 646 talen, 2264 uur Nederlandse data, Qwen3-0.6B-basis, "voice design" uit tekstbeschrijving; code Apache-2.0 maar gewichten CC-BY-NC.
- audio.cpp (ggml/GGUF-runtime, Vulkan-build) als ontsnapping rond PyTorch's Pascal-breuk.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
