---
bron: claude-code
datum: 2026-09-05
titel: "OPDRACHTGEVER: Nathan, 15 jaar, solo builder uit Belgie, Nederlandstal"
beurten: 16
id: fa9e26fb
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoek lokale LLM-snelheid op 1080 Ti: llama.cpp, kleiner Nederlands model, slot-cache voor snellere eerste zin."
---

# Jarvis-onderzoek spoor 15: verificatie ultra-latency op de 1080 Ti

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoek lokale LLM-snelheid op 1080 Ti: llama.cpp, kleiner Nederlands model, slot-cache voor snellere eerste zin.

## Kern
- Verificatieronde van het snelheidsspoor: gemeten milliseconden in plaats van gevoel.
- Menselijke lat: modale pauze 100-200 ms, maar mensen halen dat door te voorspellen; een realistisch eerlijk doel is 300-400 ms echt en ongeveer 190 ms waargenomen met filler-audio.
- Grootste vondst: CUDA 13 heeft Pascal verwijderd; PyTorch werkt voor de 1080 Ti alleen via de cu126-index.
- LLM op de 1080 Ti (llama.cpp): Llama-2 7B Q4_0 haalt 1084 tok/s prefill en 62,5 tok/s generatie; met warme KV-cache is TTFT ongeveer 45-60 ms, koud ruim 1,4 s.

## Over Nathan
- Wil meetbare latency en een assistent die zo snel reageert als een mens, lokaal op zijn GTX 1080 Ti.

## Uitgewerkt
- Pin torch op `pip install torch --index-url https://download.pytorch.org/whl/cu126`; een gewone upgrade zet hem op CUDA 13 en de GPU valt weg.
- llama.cpp compileert eigen kernels en is dus ongevoelig voor de CUDA-13-wijziging; houd llama-server altijd aan, gebruik prompt-cache, `--cache-reuse` en slot-save.
- Voor Nederlands: 3-4B-model Q4 in plaats van 7B, geschat rond 110 tok/s.
- Endpointing: Smart Turn v3.2 (8M parameters, 23 talen) in plaats van 500 ms blind wachten; TTS eerste chunk in 35-70 ms op CPU met Supertonic 3 of Piper.
- Nederlandse streaming-zipformer (Kroko/sherpa-onnx) draait op CPU, zodat de GPU vrij blijft voor het LLM.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] [[Nathan - wie ik ben]]
