---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 15
id: 6ce66108
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoeksspoor 5: handgebaren met camera van bovenaf; MediaPipe enige serieuze keuze."
---

# Jarvis-onderzoek spoor 5: handgebaren top-down (verificatie)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoeksspoor 5: handgebaren met camera van bovenaf; MediaPipe enige serieuze keuze.

## Kern
- Een verificatie-agent kreeg ronde 1 over handgebaren met een camera van bovenaf om te toetsen.
- Ronde 1: MediaPipe is in september 2026 de enige serieuze keuze (`@mediapipe/tasks-vision` 1.0.1 van 31-07-2026, circa 4,59 miljoen npm-downloads per week). TensorFlow.js hand-pose en handtrack.js zijn stil; Ultraleap is opgegaan in ROLI, dus geen Leap Motion kopen.
- De 1080 Ti is niet nodig: het handmodel draait op CPU of via WebGL2 in de browser.
- Het gesprek is afgekapt; de verificatie-uitkomst staat er niet in.

## Over Nathan
- 15 jaar, solo builder, Belgie; wil handgebaren (groter/kleiner maken, slepen) via een camera boven zijn bureau, met zijn dashboard op 127.0.0.1:8377.

## Uitgewerkt
Technische punten uit ronde 1:
- Het handmodel heeft geen temporele smoothing (de pose-variant wel): een 1-euro-filter is verplicht, starten met mincutoff ~1,0 en beta ~0,007 en als sliders in een debug-HUD zetten. Filter ook de pinch-afstand zelf en nooit na de drempel.
- Palmdetector geeft een georiënteerde bounding box, dus draaiing is niet het probleem; training op in-the-wild foto's met weinig bovenaanzichten wel.
- Het modelbestand is sinds 26-04-2023 niet meer bijgewerkt; alleen de runtime eromheen leeft.
- Schatting latency op i7-8700: ongeveer 3,7 ms per hand tracking, ~12 ms als de palmdetector opnieuw vuurt; de webcam is de bottleneck.
- Zet de detectie in een Web Worker met OffscreenCanvas zodat de HUD niet hapert.
- OpenCV-homografie (4 puntenparen) rekent camera- naar schermvlak om, anders voelt de cursor in de ene bureauhoek zwaarder dan in de andere.
- De z-as is maar "2,5D"; niet gebruiken voor precisie.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
