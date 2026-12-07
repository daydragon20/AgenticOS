---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 13
id: a6368402
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoeksspoor 8: lokale LLM-runtime op 11 GB Pascal en hybride met Claude."
---

# Jarvis-onderzoek spoor 8: lokale LLM-runtime op Pascal (verificatie)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoeksspoor 8: lokale LLM-runtime op 11 GB Pascal en hybride met Claude.

## Kern
- Een verificatie-agent kreeg ronde 1 over lokale LLM-runtimes op een GTX 1080 Ti om te toetsen.
- Hoofdregel van ronde 1: CUDA 13 heeft Maxwell, Pascal en Volta verwijderd (minimum compute 7.5); de 1080 Ti is 6.1. Nathan moet altijd CUDA-12-builds ("cuda-12" of "cu126") nemen, nooit "cuda-13".
- llama.cpp is nog steeds de enige serieuze runtime die Pascal compileert; vLLM (compute 7.5+) en ExLlamaV2 vallen af, TGI in onderhoud.
- Het gesprek is afgekapt; de verificatie-uitkomst staat er niet in.

## Over Nathan
- 15 jaar, solo builder, Belgie; wil lokale intelligentie voor altijd-aan-taken (intent, samenvatten, routeren, embeddings) en Claude voor zwaar denken.
- Hardware: GTX 1080 Ti 11 GB, i7-8700, 32 GB RAM.

## Uitgewerkt
Cijfers en keuzes uit ronde 1:
- Officiële 1080 Ti-meting (Llama-2 7B Q4_0): 1084 t/s prompt, 62,5 t/s generatie. Schatting: 4B Q4_K_M 90-100 t/s, 8B 45-50 t/s, 14B 25-30 t/s.
- llama.cpp release b10819 (5-9-2026); sm_61 zit er als "virtual" in, dus eerste start doet een JIT-compilatie; zet `CUDA_CACHE_MAXSIZE` ruim. Voorbeeld: `llama-server -m model.gguf --port 8080 --host 127.0.0.1 -ngl 99 -c 8192 --cache-type-k q8_0 --cache-type-v q8_0`.
- `--models-dir` met `--models-max 2` (router-modus) wisselt modellen zelf; llama-swap heeft expliciete TTL om modellen na stilte te lossen.
- Kandidaatmodellen onder 10 GB: Qwen3-4B/8B/14B, Gemma 4 12B (Apache 2.0), Granite 4.2 8B, EuroLLM-9B-Instruct-2512; gpt-oss-20b is 14 GB; Qwen3.8 bestaat alleen als 27B en 180B.
- Kennisbank-embeddings: bge-m3 en Qwen3-Embedding-0.6B met bge-reranker-v2-m3.
- Ollama vereist driver 570+ voor compute 5.0-6.2 en is de snelste route om te starten.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
