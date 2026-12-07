---
bron: claude-code
datum: 2026-09-03
titel: "Je bouwt de wereld van missie M2.4 'Loyal Ghost' voor de WebGL-game EC"
beurten: 17
id: ac093100
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Bouw van de wereld van missie M2.4 Loyal Ghost voor ECLIPSE (17 beurten)."
---

# Wereld van missie M2.4 Loyal Ghost

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Bouw van de wereld van missie M2.4 Loyal Ghost voor ECLIPSE (17 beurten).

## Kern
- Een wereld-agent bouwt het drift-station met de korvet Loyal Ghost (~90 m, Dominion wit-goud) en de scène m24, bovenop de Shroud/Nym-sites van M2.3; de latere missies M2.7 en M2.9 hergebruiken de ankers (courierCell, cargoLock, bridge.windowCam, enz.).
- De agent liep vast op het sessielimiet na veel lezen; de coordinator liet doorgaan.
- Opgeleverd: `src/world/loyalghost.js` (377 regels) en `src/scenes/m24.js` (96 regels, shroud + nym + station); route van luik via machinekamer naar brug.
- Gemeten vrije routebreedtes: terras naar luik 0,83 m, luik naar machinekamer 0,80, machinekamer naar brug 1,25, cel naar sluis 0,80, sprawl 4,76. De eis was >= 1,5 m, dus de smalle stukken wijken af van het plan.

## Over Nathan
- Laat meerdere missies op elkaar bouwen met ankercontracten, zodat latere regisseurs de wereld hergebruiken.

## Uitgewerkt
- Brugmodus: `ship.fly(on)` (reus draait weg, sterren scrollen, twee douanelichten vallen achter) en `ship.jump()` (streepeffect 2 s plus wit).
- Station: dokplatform, koppelbuizen, kranen, bewaking (3 posten plus patrouille), onderhoudscel met verzegelde koffer.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]]
