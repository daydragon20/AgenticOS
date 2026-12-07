---
bron: claude-code
datum: 2026-09-03
titel: "Je bouwt de wereld voor missie M1.5 'Cells' van de ECLIPSE-webgame in "
beurten: 9
id: 87c0a29a
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Bouw van de wereld voor missie M1.5 Cells in de ECLIPSE-webgame."
---

# Wereld van missie M1.5 Cells (Mid-Works)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Bouw van de wereld voor missie M1.5 Cells in de ECLIPSE-webgame.

## Kern
- Een agent bouwt de Mid-Works-site: drie woonblokken (Seven, Eight, Ten) rond een binnenplaats, een pompgalerij als kelder met drie uitgangen, de flat van de shift-baas, een portiek en een sweep-opstelling met truck en zoeklicht.
- Opgeleverd: `src/world/midworks.js` (266 regels), `src/scenes/m15.js` (75 regels) en één regel in main.js; zes bewijsframes en een beloopbaarheidsmeting na verplaatsing van `exitB.outside`.
- Site: betonnen terras van 80 x 81 m; plek op het plateau gemeten, niet gegist; route en route2 met waypoints >= 1,5 m vrij.

## Over Nathan
- Vraagt dat agents meten in plaats van gissen (terrein, hoogtes, vrije ruimte) en elk frame zelf bekijken.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]]
