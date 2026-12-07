---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 16
id: 0dfbe5d7
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoeksspoor 1: open-source Jarvis/persoonlijke-assistent repos in 2026 (16 beurten)."
---

# Jarvis-onderzoek spoor 1: open-source Jarvis-repos (verificatie)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoeksspoor 1: open-source Jarvis/persoonlijke-assistent repos in 2026 (16 beurten).

## Kern
- Een verificatie-agent kreeg het resultaat van ronde 1 over open-source Jarvis-assistenten en moest het toetsen (repo bestaat, licentie, laatste commit, sterren), dode items schrappen, cijfers aanvullen en een top 3 kiezen.
- Ronde 1: de klassiekers (microsoft/JARVIS, Mycroft, Rhasspy, OpenInterpreter 01, Kalliope) zijn dood of gearchiveerd; vervangen door openclaw/openclaw (MIT, circa 389k sterren, commits van 5-9-2026).
- Belangrijkste beslissing die eruit volgt: bouw je eigen laag bovenop een bestaande gateway of bouw je de gateway opnieuw?
- Het gesprek is afgekapt; de eigen verificatie-uitkomst staat er niet in.

## Over Nathan
- 15 jaar, solo builder, Belgie, Nederlandstalig; wil een persoonlijke Jarvis met sci-fi dashboard, offline spraak en een AGI-achtige agent.
- Hardware: GTX 1080 Ti (Pascal), i7-8700, 32 GB RAM, Windows 11; Claude Code-abonnement.

## Uitgewerkt
Kandidaten uit ronde 1:
- openclaw/openclaw: Node.js-gateway met plugin-SDK, geheugenproviders, voicewake, Talk-mode, camera-nodes en een `show_widget`-tool waarmee de agent zelf HTML-widgets op een dashboard pint (past op de wens "AI genereert live UI"). Risico: snel bewegende kalenderreleases, TTS-providers vooral cloud.
- openclaw/openclaw-windows-node (C#, MIT, native Windows-companion met scherm, camera en talk).
- dnhkng/GLaDOS: lokale ONNX-spraakpipeline (Silero VAD, Parakeet TDT, Kokoro) onder 600 ms; werkt goed op Pascal omdat het geen fp16 nodig heeft.
- CopilotKit + AG-UI-protocol voor agent naar UI.
- Avatar-opties: moeru-ai/airi en Open-LLM-VTuber (MIT, offline).
- Pascal-regel: CTranslate2/faster-whisper werkt via int8 op compute 6.1; float16 niet.
- Terugkerende architectuurpatronen: centrale bus/gateway, plugins op contract, apparaten als nodes, geheugen als verwisselbare laag, streaming spraaklus met barge-in.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
