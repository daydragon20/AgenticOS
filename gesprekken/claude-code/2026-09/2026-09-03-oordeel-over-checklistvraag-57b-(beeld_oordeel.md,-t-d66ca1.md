---
bron: claude-code
datum: 2026-09-03
titel: "Oordeel over checklistvraag 57b (BEELD_OORDEEL.md, toegevoegd 03-09 18"
beurten: 25
id: d66ca117
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Oordeel over checklistvraag 57b: volgt het waardebereik een kledingvorm (25 beurten)."
---

# ECLIPSE: beeldoordeel 57b (kleding of lichaam)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Oordeel over checklistvraag 57b: volgt het waardebereik een kledingvorm (25 beurten).

## Kern
- Nathan vroeg een streng oordeel over drie frames van dezelfde vaste camera: A) volgt het waardebereik op de speler nu kledingvormen of anatomie, B) is de jas nu te donker (doel V 0,220 tot 0,494), C) is dit netto vooruit.
- Aanleiding: een bug (`GetUsedTextures` is sinds UE 5.7 gedeprecieerd met een lege body) zette de albedotextuur nooit op de toon-materiaalinstantie; 102 van 102 slots stonden op "albedo GEEN". Dat is gerepareerd.
- Eerste bevinding: camera en licht zijn identiek (max 0,2/255 afwijking op zes controlepunten), maar de pose niet (maskerovereenkomst frame 1 tegen 3 is 0,590). Vaste coördinaten vergelijken is daardoor onbetrouwbaar; er is op verdelingen over een gesegmenteerd masker gemeten.
- Het oordeel staat in `phase0/BEELD_OORDEEL.md` en `phase0/BEELDOORDEEL.json`; `check_beeldrechter.py` staat groen.

## Uitgewerkt
- Pose-gelijk paar (frame 2 tegen 3, overlap 0,983) gebruikt voor de strenge A/B-toets.
- Dwarsbandtest op kledingdetail: 0 stappen boven 12 % op frame 1 en 2, 43 op frame 3, dus het bereik volgt nu kledingnaden.
- De speler werd 3,3x donkerder terwijl de menigte nauwelijks bewoog; dat ondersteunt Nathans vermoeden "te donker".

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
