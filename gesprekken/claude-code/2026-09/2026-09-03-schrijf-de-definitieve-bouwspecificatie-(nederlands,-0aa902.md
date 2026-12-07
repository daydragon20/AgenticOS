---
bron: claude-code
datum: 2026-09-03
titel: "Schrijf de definitieve bouwspecificatie (Nederlands, compact maar voll"
beurten: 3
id: 0aa902f9
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Definitieve bouwspecificatie voor Xbox-controller-ondersteuning in de ECLIPSE-webgame."
---

# ECLIPSE webgame: specificatie Xbox-controller

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Definitieve bouwspecificatie voor Xbox-controller-ondersteuning in de ECLIPSE-webgame.

## Kern
- Nathan vroeg een definitieve, compacte bouwspecificatie (Nederlands, markdown) voor volledige Xbox-ondersteuning in `C:\Dev\ECLIPSE_WEB`, gebaseerd op een winnend ontwerp (aangeleverd als JSON).
- Ontwerpkern: de pad krijgt eigen flank-sets die per vaste stap gevuld worden, zodat alle bestaande `justPressed()`/`down()`-consumenten de pad zien zonder codewijziging. Menu's lopen via één nieuwe UiNav-laag; glyphs via één vertaler in `hud.prompt()`.
- Het ontwerp is gemeten met een runtime-prototype (nep-pad, nul paginafouten); het toetsenbord blijft onaangeroerd.
- De notitie in de vault is afgekapt; de uiteindelijke spec staat niet in dit gesprek.

## Uitgewerkt
Mapping uit het winnende ontwerp:
- Linkerstick lopen (dode zone 0,18); rechterstick kijken (dode zone 0,20, curve |v|^1,8, instelling PAD SENSITIVITY 0,3 tot 2,5).
- RT schieten (semi-auto één schot per haal), LT mikken (drempel 0,5), A springen, B hurken als toggle, L3 sprint-latch.
- X: herladen en interact (tik of vasthouden); Start: pauze en dialoog overslaan (1,1 s vasthouden); View: Command Mode.
- LB en D-pad omhoog: squadorder 1; RB en D-pad rechts: order 2; Y reserve; R3 reserve voor zoom.
- Command Mode: linkerstick als virtuele cursor, A is linkerklik, X rechterklik, B/View/Start terug.
- Menu's (titel, setup, debrief, instellingen, pauze, dialoogwiel) via D-pad of stick plus A/B/Start; rumble via `vibrationActuator` (schot, schade, landing) met instelling RUMBLE.
- Audio ontgrendelen kan niet met een padknop; de titel toont dan "CLICK OR PRESS ANY KEY FOR SOUND".

## Verwant
[[eclipse-webgame|ECLIPSE webgame]]
