---
bron: claude-code
datum: 2026-09-03
titel: "Je bouwt de wereld voor missie M1.6 'The Tithe Train' van de ECLIPSE-w"
beurten: 10
id: 5307f4cf
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Bouw van de wereld voor missie M1.6 The Tithe Train in de ECLIPSE-webgame."
---

# Wereld van missie M1.6 The Tithe Train

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Bouw van de wereld voor missie M1.6 The Tithe Train in de ECLIPSE-webgame.

## Kern
- Een agent bouwt de goederenlijn van ~360 m met spoordijk, sein, wissel, Supply Depot Yard (zoeklichten, weegbrug, hekken) en een rijdende trein (loc plus vier ertswagons met luiken, dak en ladders als loopvlak).
- Opgeleverd: `src/world/tithe.js` (346 regels) en `src/scenes/m16.js` (76 regels); main.js bewust niet aangeraakt, de eigenaar registreert de scène zelf.
- Plaatsing gemeten: lijn-oorsprong op wereld (250, 5,35, -20), draaiing -100 graden, zodat de lijn de blokken, armory, plein en brug mijdt. Alle vrije ruimtes werden positief (laddervoet 0,30 m, loc-ladder 0,34 m).
- De trein rijdt met 5 m/s via `?ride=1`; de inverse matrix wordt elk frame ververst zodat lopen op een rijdende trein klopt.

## Over Nathan
- Wil dat agents hun eigen bestanden afbakenen en de regisseur-haak als marker laten staan.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]]
