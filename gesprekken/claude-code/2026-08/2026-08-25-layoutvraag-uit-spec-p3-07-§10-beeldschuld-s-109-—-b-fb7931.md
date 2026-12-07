---
bron: claude-code
datum: 2026-08-25
titel: "LAYOUTVRAAG UIT SPEC-P3-07 §10 / BEELDSCHULD S-109 — beslis en schrijf"
beurten: 6
id: fb79316e
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Layoutbeslissing en spec voor SPEC-P3-07 (beeldschuld S-109) in het ECLIPSE-district."
---

# Layoutbeslissing S-109: wat staat er voor het wrak?

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Layoutbeslissing en spec voor SPEC-P3-07 (beeldschuld S-109) in het ECLIPSE-district.

## Kern
- Het wrak-landmerk haalde toets T1 op het looppad (26,3% kolombreedte) en de controlepost, maar zakte op standpunt A, het allereerste frame: 15,1% breedte (grens 18) en 1,43% aandeel (grens 1,50).
- Oorzaak: een "propagandawand" staat voor het wrak; het wrakmasker eindigt op x 1336 en de gele wand begint op x 1352, met een kaarsrechte verticale rand. Zonder die wand zou het silhouet 21,9% halen, precies zoals §5 ontwierp.
- Opdracht: beslis de layout (wand verzetten, verkleinen, wrak verzetten of spawn verzetten), met referentie uit Borderlands/RDR2, een getal in `BORDERLANDS_MEETLAT.md`, en een toets met roodproef in `SPEC-P3-07` §11. Het is het eerste frame van de game en de wand is zelf een verhaalobject (bezetterspropaganda).
- Resultaat: spec §11 en meetlat-toets §1c.

## Uitgewerkt
- De "wand" is `Boards[0]` uit `EclipseGrayboxBuilder.cpp` r5797, op (-8300, 500, 0): een bord van 2,2 x 3,0 m op twee poten, 10 m van de spawncamera.
- Cameramodel (camera A op (-9300, +55, 165), hFOV 80) voorspelt de linkerrand op x 1351,5 tegen gemeten 1352 (0,5 pixel), en de wraktop op 133 px tegen 137 gemeten. Daarmee staat de dader en het model vast.
- Gekozen ingreep: niet verzetten en niet verkleinen; uitwerking in §11 (de tekst is in de bron afgekapt).

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
