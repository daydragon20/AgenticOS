---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 15
id: 0522a4fd
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoek lokale LLM op Pascal en Nederlandse benchmarks voor Nathans Jarvis-assistent (MoE-modellen)."
---

# Jarvis-onderzoek spoor 8: lokale LLM op een GTX 1080 Ti

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoek lokale LLM op Pascal en Nederlandse benchmarks voor Nathans Jarvis-assistent (MoE-modellen).

## Kern
- Een onderzoeksagent kreeg het doel van Nathans persoonlijke Jarvis-assistent en moest spoor 8 uitzoeken: welke lokale LLM-runtime en welke modellen draaien goed op 11 GB Pascal (compute 6.1, geen snelle fp16, geen bf16, geen flash-attention-2), en wanneer iets naar Claude (cloud) moet.
- Gevraagd werd ook: Nederlandse benchmarks, embeddings/reranking voor de kennisbank, een concreet VRAM-budget voor STT + TTS + LLM + gebaren tegelijk, en een beslisregel lokaal versus cloud.
- De agent zocht op het web (llama.cpp, Pascal-benchmarks, MoE-offload, Amsterdamse "Grip on LLMs"-suite voor Nederlands). Belangrijkste vondst: mixture-of-experts-modellen zijn de sleutel voor Pascal; CUDA 13 heeft Pascal geschrapt.
- Het eindverslag is in het gesprek niet bewaard (afgekapt).

## Over Nathan
- 15 jaar, solo builder in Belgie, Nederlandstalig; bouwt een persoonlijke Jarvis-achtige assistent die richting AGI-achtige persoonlijke agent moet groeien.
- Hardware: GTX 1080 Ti (11 GB), Intel i7-8700, 32 GB RAM, Windows 11; Python 3.12, Node 22, ffmpeg, git, Docker Desktop. Heeft een Claude Code-abonnement; gebruikt nu ElevenLabs met maandelijkse credits.
- Wil offline/open source omdat per-gebruik betalen te duur is; denkt groot ("het beste van het beste").

## Uitgewerkt
- Doel van de assistent: coole sci-fi HUD/dashboard als gezicht, live data en documenten tonen, achter het dashboard blijft de "controletoren" (lokale Python-server op 127.0.0.1:8377) als datalaag.
- Voorbeeld: "hoe ver staat de progress?" geeft links een voortgangsbalk en rechts gesproken of geschreven uitleg.
- Wensen: offline TTS en speech-to-speech, handgebaren met een camera van bovenaf, een assistent die zelf experimenteert en onthoudt (persistent geheugen), alle oude documenten als kennisbron.
- Lokaal is vooral nodig voor spraak, wake word, gebaren en altijd-aan-taken; zwaar denken kan naar de cloud.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] · [[controletoren-eclipse|Controletoren ECLIPSE]]
