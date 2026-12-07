---
bron: claude-code
datum: 2026-09-03
titel: "Je bouwt de wereld van missie M2.2 'Krad-9' voor de WebGL-game ECLIPSE"
beurten: 7
id: a5ff65e4
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Bouw van de wereld van missie M2.2 Krad-9 voor ECLIPSE."
---

# Wereld van missie M2.2 Krad-9

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Bouw van de wereld van missie M2.2 Krad-9 voor ECLIPSE.

## Kern
- Een wereld-agent bouwt de ertsmaan Krad-9 (lage zwaartekracht 0,4 g, zwart regoliet met ertsaders, gasreus aan de hemel, harde schaduwen) plus de sites uit M22_PLAN: luchtsluis, kathedraal-hal, schacht met breach, spawns.
- Opgeleverd: `krad.js` (kraterveld, sterrenbol, gasreus, binnen/buiten-belichting, ademloop en pomploop), `kradsites.js`, scène `m22.js` en één regel in main.js; Player krijgt gravity 5.4 en jumpSpeed 3.6.
- Tussendoor liep de sessielimiet vol bij het schrijven van kradsites.js; de coordinator liet daarna doorgaan en het eindverslag volgde met meting en bewijsframes.

## Over Nathan
- Eist harde meetregels: ankers op het loopvlak (<= 5 cm), obstakelradii, routebreedte >= 1,5 m, geen paginafouten, en max ~12 frames op een gedeelde machine.
- Kwaliteitsdoel: low-poly gestileerd, "goed, maar niet AAA".

## Verwant
[[eclipse-webgame|ECLIPSE webgame]]
