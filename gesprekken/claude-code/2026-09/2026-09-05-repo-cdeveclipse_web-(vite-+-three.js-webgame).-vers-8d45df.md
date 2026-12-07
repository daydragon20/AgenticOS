---
bron: claude-code
datum: 2026-09-05
titel: "Repo: C:\Dev\ECLIPSE_WEB (Vite + Three.js webgame). Verslag in het Ned"
beurten: 22
id: 8d45dfbd
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "ECLIPSE_WEB: thuisbasis Hollow Point te donker herstellen en tweede opdracht; meten met echte schermafdrukken."
---

# ECLIPSE_WEB: Hollow Point te donker en HUD overlapt het kompas

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — ECLIPSE_WEB: thuisbasis Hollow Point te donker herstellen en tweede opdracht; meten met echte schermafdrukken.

## Kern
- Twee opdrachten: (1) de thuisbasis Hollow Point is onleesbaar donker, (2) de HUD-doelregel loopt door de kompasbalk.
- Het zwarte vlak was de dichtgemetselde gravingskop aan het einde van de ruggengraat: `box(7, 4.2, 0.6, rock)` op z=23 met een stalen plaat op z=22,5, 5 m voorbij het bereik van de laatste werklamp. Geen normalenfout en geen doorgang.
- Dezelfde oorzaak maakte de deuropeningen onzichtbaar, en de slaapkamer had als enige kamer helemaal geen lichtbron.
- Oplossing: praktische lichten (gangarmaturen, licht uit deuropeningen, gloed boven de kaarttafel) en minder omgevingslicht; de lichtkegel werd uit de cutscene gehaald en het lateilicht getemd.
- De HUD-opmaak is aangepast zodat doelregel en kompas elkaar niet raken, te testen op 1280x720 en 1920x1080.
- Het werk werd onderbroken door een sessielimiet en hervat; alle drie de takken (kluis, schip Dawnbreak, romp The Carcass) zijn gecontroleerd.

## Over Nathan
- Eist dat de OORZAAK wordt hersteld, niet de omgevingshelderheid opgeschroefd ("een egaal opgetild beeld ziet er wasachtig uit"): de bunker blijft donker en benauwd maar je ziet waar je loopt.
- Wil echte schermafdrukken als bewijs; `readPixels` of `drawImage` op het WebGL-canvas liegen zonder `preserveDrawingBuffer`.
- Kwaliteitsdoel: `docs/referentie/doelbeeld_nathan.png`.

## Uitgewerkt
- Ambient (hemi) lichtwaarden op dat moment: 4,6 kluis, 4,4 schip, 4,0 romp.
- Alleen `src/scenes/hollowpoint.js`, `src/world/interiors.js` en `src/ui/hud.js` mochten worden aangeraakt; preview op poort 5291, daarna opruimen.
- Een andere agent had `hud.js` intussen aangeraakt voor een teller (`setTally`), dus herlezen voor het wijzigen.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[Tornyol Cinematic]]
