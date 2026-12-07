---
bron: claude-code
datum: 2026-09-05
titel: "OPDRACHTGEVER: Nathan, 15 jaar, solo builder uit Belgie, Nederlandstal"
beurten: 14
id: 33ea029a
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoek spraak op GTX 1080 Ti (Pascal): STT/VAD-modellen, Nederlandse streaming-ASR, CUDA-ondersteuning voor Pascal gecontroleerd."
---

# Jarvis-onderzoek spoor 15: snelste lokale spraak op Pascal

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoek spraak op GTX 1080 Ti (Pascal): STT/VAD-modellen, Nederlandse streaming-ASR, CUDA-ondersteuning voor Pascal gecontroleerd.

## Kern
- Nathan wil spraak die zo snel mogelijk reageert, volledig lokaal, en noemde dat er software is die sneller dan een mens reageert; de opdracht was dit op zijn machine te onderzoeken.
- De agent zocht de meetlat (menselijke turn-gap ongeveer 200 ms) en ontleedde het latency-budget in: microfoon, VAD/endpointing, streaming-STT, LLM-TTFT, TTS-eerste-chunk en afspelen.
- Belangrijkste bevinding: CUDA 13 heeft Pascal-ondersteuning verwijderd, dus alleen de cu126-rijstrook werkt voor de 1080 Ti; PyTorch 2.14 met cu126 bestaat voor Windows en Python 3.12 en bevat sm_60-kernels waar sm_61 op draait.
- Smart Turn is inmiddels v3.2 (de opdracht noemde v2), en er bestaan Nederlandse streaming-ASR-modellen.

## Over Nathan
- 15, Belg, solo builder; hardware GTX 1080 Ti (11 GB), i7-8700, 32 GB RAM, Windows 11, Python 3.12, Node 22, ffmpeg, git, Docker Desktop.
- Wil harde cijfers in milliseconden, geen marketing.

## Uitgewerkt
- Gevraagd resultaat: een opgeteld latency-budget in ms voor zijn hardware, in een snelst-haalbare en een realistisch goede combinatie, met eerlijk aangegeven waar Pascal beperkt.
- Trucs onderzocht: speculatieve generatie, full-duplex (Moshi/Kyutai), filler-audio, TTS-cache, modellen warm houden, eerste zin klein en snel.
- Zie het verificatiegesprek over ultra-latency voor de gemeten uitkomsten.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] [[Nathan - wie ik ben]]
