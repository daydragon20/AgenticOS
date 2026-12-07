---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 25
id: 47c05452
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoek naar repos via gh-CLI met metadata voor de Jarvis-assistent (25 beurten)."
---

# Jarvis-onderzoek spoor 5: handgebaren met een camera van bovenaf

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoek naar repos via gh-CLI met metadata voor de Jarvis-assistent (25 beurten).

## Kern
- Nathan wil een camera boven zijn bureau/scherm hangen en met zijn handen dingen groter/kleiner maken (pinch-to-zoom in de lucht), slepen, wegvegen en selecteren.
- Een onderzoeksagent moest MediaPipe, handtrack.js, TensorFlow.js, Ultraleap/Leap Motion, RealSense, WiLoR, HaMeR en OpenCV-aanpakken vergelijken, de top-down opstelling doordenken en de interactie-ontwerpproblemen (gorilla arm, Midas touch, clutch) uitzoeken.
- Uit de gesprekslog: Windows-Python heeft nog geen GPU-delegate voor MediaPipe (open issue sinds 2023); een Google-maintainer raadt de JS-API aan. MediaPipe Model Maker is vast op Python <= 3.10. HaMeR is te zwaar voor realtime op Pascal. Ultraleap is opgegaan in ROLI, Python-bindings al ruim twee jaar stil.
- Het eindverslag zelf staat niet in het gesprek (de laatste stap was een schemafout en herindiening).

## Over Nathan
- Wil gebaren met een camera van bovenaf en vraagt naar concrete FPS/latency op een i7-8700 met webcam en de minimale webcam/resolutie.
- Heeft Python 3.12, Windows 11 en een GTX 1080 Ti; het dashboard draait op zijn lokale controletoren (127.0.0.1:8377).

## Uitgewerkt
- Bevindingen van deze run: kleine handmodellen draaien sneller op CPU dan op GPU (OpenCV Zoo: hand 2,40 ms, palm 5,35 ms op i7-12700K; Jetson CUDA trager dan CPU), dus Pascal is hier irrelevant.
- De palmdetector geeft een georiënteerde bounding box, dus rotatie van de hand van bovenaf is geen probleem; wel is hij getraind op "in-the-wild" foto's zonder veel bovenaanzichten.
- Voor het dashboard: MediaPipe via JavaScript (WASM/WebGL) in dezelfde pagina; `127.0.0.1` telt als secure context, dus `getUserMedia` werkt zonder HTTPS.
- Ontwerplessen: homografie van cameravlak naar schermvlak, 1-euro-filter voor smoothing (de hand-variant heeft geen ingebouwde smoothing).

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
