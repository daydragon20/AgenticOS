---
bron: claude-code
datum: 2026-09-06
titel: "OPDRACHTGEVER: Nathan, 15 jaar, solo builder uit Belgie, Nederlandstal"
beurten: 32
id: f554aee1
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "JARVIS STT-onderzoek ronde met Parakeet en Kroko; Nederlandse modellen, onbeslist zonder meting."
---

# JARVIS: snelheids-architect met geverifieerde STT-uitkomsten

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — JARVIS STT-onderzoek ronde met Parakeet en Kroko; Nederlandse modellen, onbeslist zonder meting.

## Kern
- De agent kreeg de rol van snelheids-architect: ontleed waar de 3,4-4,5 s tot de eerste zin heen gaat en ontwerp de snelst haalbare keten, met twee routes (gratis/abonnement en betaald).
- Het geverifieerde spoor-A-resultaat bevestigt dat ada_v2 een cloud-Gemini-opzet is zonder lokale spraakketen (nul treffers op whisper, piper, silero e.d.).
- Top 3 volgens de input: (1) Parakeet-TDT-0.6B-v3 int8 via sherpa-onnx op de CPU; (2) pipecat Smart Turn v3.2 voor beurtdetectie (Nederlands, 8 MB, ~12 ms CPU); (3) Claude Code CLI met `--include-partial-messages`, `--model haiku` en `--effort`, omdat de 3,4 s vooral uit de denker komt, niet uit VAD of STT.
- Eerste stap is meten: de 3,4 s splitsen in procesopstart, eerste token en eerste zin. De notitie is afgekapt vóór het architectuurontwerp zelf.

## Over Nathan
- Wil "het snelste antwoordende AI" en dat het op zijn abonnement draait zonder API-kosten.
- Is 15, spreekt Vlaams, werkt op een GTX 1080 Ti en wil bewijs met bronnen.

## Uitgewerkt
- Bewijspunten: ada_v2 MIT, 623 sterren, laatst gepusht 2025-12-23; Parakeet RTF 0,325 (3,845 s audio in 1,249 s) tegen Nathans 0,81; downloadgrootte 671 MB; smart-turn BSD-2, 1.565 sterren; sherpa-onnx Apache-2.0, 14.633 sterren, zeer actief.
- Winst: bij een uiting van 4 s ongeveer 1,9 s sneller met Parakeet; VAD en STT samen winnen hooguit ~2 s.
- Geschrapt/onbeslist: sherpa-onnx heeft geen streaming Nederlands model; Kroko is bevestigd bestaand maar zonder gepubliceerde Nederlandse WER; TEN VAD heeft een licentie met beperkende voorwaarden.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
