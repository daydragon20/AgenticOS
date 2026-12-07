---
bron: claude-code
datum: 2026-09-05
titel: "Repo C:\Dev\ECLIPSE_WEB (Vite 8 + Three.js r185). Verslag in het Neder"
beurten: 6
id: 6b09f499
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Nathans klacht: Xbox-controller wordt niet herkend in Edge terwijl verbonden; bouwopdracht voor gamepad-ondersteuning ECLIPSE_WEB."
---

# Xbox-controller niet herkend in ECLIPSE_WEB

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Nathans klacht: Xbox-controller wordt niet herkend in Edge terwijl verbonden; bouwopdracht voor gamepad-ondersteuning ECLIPSE_WEB.

## Kern
- Klacht: pad is verbonden maar alleen de cursor beweegt een beetje, verder doet niets het. Dat wijst erop dat de pad muisinvoer levert en de Gamepad-API hem niet ziet.
- Onderzoek vond een echte codezwakte: `input.js:86` laat het eerste `gamepadconnected`-apparaat de pad claimen en geeft die nooit meer vrij, waardoor een spookapparaat de echte Xbox buitensluit. Vier verschillende pad-kiezers wijzen bovendien naar verschillende apparaten, dus de regel op het titelscherm kan liegen.
- Bouwopdracht: een CONTROLLER-testscherm (`src/ui/padtest_ui.js`) met de muis te bedienen, bereikbaar vanaf titelscherm en SETTINGS, plus taaiere detectie in `input.js` (connect/disconnect, herscannen bij focus, index loslaten, melding bij eerste pad).
- De sessie stopte vroegtijdig door een bereikte sessielimiet, terwijl een parallelle agent nog in `input.js` werkte; resultaat van beide toetsen is niet vastgelegd.

## Over Nathan
- Windows 11, Edge, Xbox-controller; werkt met een live site op Vercel (eclipse-web-lac).
- Wil dat een agent het probleem aan de bron oplost en meet met bestaande toetsen (`padtest.mjs` 57/57, `caltest.mjs` 11/11 moeten blijven slagen).

## Uitgewerkt
- Waarschijnlijke oorzaken op de pc (gegeven dat de cursor beweegt): Steam Desktop Layout, Xbox Game Bar gamepad-cursor, remappers (reWASD, DS4Windows e.a.), pad in muismodus, ontbrekende user gesture, geen focus, spookslot, dubbele verbinding.
- Neutrale controle: hardwaretester.com/gamepad in dezelfde Edge.
- Uitlevering gecontroleerd: geen Permissions-Policy, live build identiek aan de bron, Gamepad-API toegestaan.
- Regels voor de bouw: PAD_MAP, kalibratie (`padcal.js`) en `uinav.js` niet wijzigen zonder meting.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]]
