---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 5
id: 60df1b53
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoeksspoor 10: coole snufjes (aanwezigheid, avatar, ruimtelijk) voor de Jarvis-assistent."
---

# Jarvis-onderzoek spoor 10: coole snufjes (verificatie)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoeksspoor 10: coole snufjes (aanwezigheid, avatar, ruimtelijk) voor de Jarvis-assistent.

## Kern
- Een verificatie-agent kreeg het ronde-1-resultaat over "wow"-snufjes (aanwezigheid, blik, avatar, ruimtelijk, fysiek, schermbegrip) om te toetsen.
- Ronde 1: de meeste snufjes zijn gratis en haalbaar, maar splitsen scherp op een 1080 Ti: CPU/ONNX/GGUF-dingen werken; neurale-avatar-modellen (MuseTalk, LivePortrait, Ditto) zijn fp16 en dus onbruikbaar op Pascal.
- Eye tracking is het zwakste spoor (WebGazer.js onderhoud gestaakt en GPLv3; Tobii Eye Tracker 5 zonder vrije SDK); alternatief is hoofdrichting via MediaPipe-blendshapes.
- Het gesprek is afgekapt; de verificatie-uitkomst staat er niet in.

## Over Nathan
- 15 jaar, solo builder, Belgie; wil een Jarvis met "coole snufjes", maar binnen een budgetvriendelijke, lokale opzet.

## Uitgewerkt
Kandidaten uit ronde 1:
- MediaPipe (Face + Hand Landmarker, JS/WASM, Apache-2.0): aanwezigheid en blik-achtige activering in de browser, zonder VRAM.
- Open-LLM-VTuber (MIT, 13,6k sterren): Live2D-avatar met amplitude-gedreven mond, realtime op Pascal.
- SmolVLM-500M via llama.cpp (ngxson/smolvlm-realtime-webcam, MIT): "wat houd ik omhoog", onder 1 GB VRAM; repo is een demo en niet onderhouden.
- Windows.Media.Ocr: ingebouwde OCR met bounding boxes, nul GPU, voor schermbegrip.
- Fysiek: LD2410 mmWave-sensor via ESPHome (enkele euro's) en WLED op een ESP32 voor een lichtstrip die meekleurt met de AI-status.
- Licentiewaarschuwingen: Screenpipe is niet meer open source; Ultralytics YOLO is AGPL-3.0; InsightFace-modellen alleen non-commercial.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
