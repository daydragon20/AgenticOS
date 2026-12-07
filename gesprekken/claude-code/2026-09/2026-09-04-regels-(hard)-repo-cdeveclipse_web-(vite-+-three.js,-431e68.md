---
bron: claude-code
datum: 2026-09-04
titel: "Regels (hard): repo C:\Dev\ECLIPSE_WEB (Vite + Three.js, alles procedu"
beurten: 32
id: 431e6833
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Bouwopdracht voor ECLIPSE-webgame (32 beurten), repo-regels en uitwerking."
---

# ECLIPSE webgame: loopanimatie en draairichting repareren

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Bouwopdracht voor ECLIPSE-webgame (32 beurten), repo-regels en uitwerking.

## Kern
- Nathan klaagde dat het karakter in de webgame verkeerd draait en dat de armen omgekeerd zwaaien. Een eerdere meting wees naar `human.js`; de opdracht was dit te repareren met bewijs (cijfers voor en na, beelden).
- Hoofdoorzaak: niet de armzwaai maar de draairichting van het hele lichaam. De kompas-yaw (`atan2(vel.x, -vel.z)`) werd ongewijzigd in `group.rotation.y` gezet, terwijl het model naar -z kijkt; dat is een spiegeling, dus de fout is 2x yaw en het lichaam loopt achterstevoren.
- De armzwaai zelf is goed (correlatie hand en voet -0,925, dus contralateraal). Wel fout: de elleboogbuiging (hand zwaait 29,5 cm naar achteren, maar maar 7,1 cm naar voren) en de fase van bekken en schouders.
- Alle drie de fixes zijn toegepast; gemeten: kijkrichting nu 0,0 graden fout bij elke yaw, gang blijft contralateraal, IK-tak met wapen ongewijzigd.
- Controles: toetsenbordtest 30/30; padtest 53/55, met twee mislukkingen (stickdeadzone, audioslider) die de agent naar eigen zeggen op de oude build ging natrekken.

## Over Nathan
- Eist harde repo-regels: de eigenaar commit zelf, previewpoorten 4173/4174 blijven vrij, niets in `ECLIPSE_GDD`, en meten wat je beweert.

## Uitgewerkt
- Fix 1: `group.rotation.y = -this.yaw` op vier plekken (`player.js` 28 en 79, `npc.js` 38 en 139) plus commentaar bij `human.js:450`. Handmatige yaw's in scenes (o.a. `hollowpoint.js:46`) staan apart te controleren.
- Fix 2: tekens van de elleboogregels 544 en 546 omdraaien (onderarm naar voren, ook bij dragen).
- Fix 3: tekens van de y-termen op regels 493 tot 495 omdraaien, zodat het bekken met het zwaaibeen meedraait.
- Niet aanraken: benen (500-503), armzwaai om x (543, 545) en rustrol (508).
- Beeldbewijs: vier frames van een lopende figuur van opzij, voor en na; de nieuwe rustpose (handen net voor de heup) is anatomisch beter.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]]
