---
bron: claude-code
datum: 2026-09-03
titel: "Je bouwt de Tarsis-biome voor act 2 van de ECLIPSE-webgame in C:\Dev\E"
beurten: 8
id: fd2abea7
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Bouw van de Tarsis-biome voor act 2 van de ECLIPSE-webgame."
---

# Tarsis-biome voor act 2

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Bouw van de Tarsis-biome voor act 2 van de ECLIPSE-webgame.

## Kern
- Een agent bouwt de woestijnwereld Tarsis (oker duinzee met scheepskarkassen aan de horizon, hitte overdag, vrieskou en statische bliksem 's nachts) in dezelfde K-objectvorm als de Kessara-wereld.
- Opgeleverd: `src/world/tarsis.js` (450 regels) en testscène `tarsis_test.js` met één regel in main.js; drie nieuwe sky-presets (tarsisDusk, tarsisNight, tarsisNoon).
- Onderdelen: eigen hoogteveld (duinen 6-14 m, vlakke pan van ~300 m, rotsplateau 36 m hoog op (0, -600)), terrein-mesh van 180k driehoeken met vertexkleuren, vijf horizonrompen en één dichtbij, bliksem bij nacht, hittetrilling bij dag/schemer, windgeluid.
- Meetdoel: frametijd <= 30 ms headless en draw calls via renderer.info.

## Over Nathan
- Wil kleine, afgebakende bestanden per agent: nooit in ECLIPSE_GDD schrijven, geen npm-installs, geen commits; het rapport moet kort zijn.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]]
