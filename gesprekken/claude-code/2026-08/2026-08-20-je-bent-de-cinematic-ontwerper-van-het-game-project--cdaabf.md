---
bron: claude-code
datum: 2026-08-20
titel: "Je bent de CINEMATIC-ONTWERPER van het game-project ECLIPSE in C:\Dev\"
beurten: 5
id: cdaabf28
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Cinematic-ontwerper brief: intro als film volgens Nathans speelverslag"
---

# Cinematic-ontwerper: de intro als film (SPEC-P3-04)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Cinematic-ontwerper brief: intro als film volgens Nathans speelverslag

## Kern
- Nathan vond de intro goed na zelf spelen (V-23 t/m V-27): hij wil een uitwerking tot echte film. Tekst moet automatisch verdergaan, onderaan maar minder opvallend als ondertitel, gegenereerd naar echte stemmen, en nergens op tikken (zoals Borderlands). Lang indrukken van B slaat over; kort doet niets.
- Opdracht aan een ontwerper-agent: levering `phase0/specs/SPEC-P3-04_de_intro_als_film.md` in vijf delen (A tijdlijn zonder drukken, B ondertiteling, C camerawerk, D skippen, E stemmen), zonder bouwen of committen.
- Resultaat: spec van 63 KB.

## Uitgewerkt
- Duur per regel: `clamp(600 + 71 × tekens, 1300, 12000)` ms (14 tekens/s, ongeveer 158 wpm, ook het tempo van Engelse TTS). Zodra er een clip is wint de audiolengte (+350 ms staart, vloer 60% van de formule), in één functie `Regelduur()` zodat er één waarheid is.
- Ondertitel: 82%-dekkende plaat van 980 px weg; 20 pt, gedimd `FColor(150,144,132)`, zwarte outline 3 px, gecentreerd, 96 px van onderen, sprekerlabel inline.
- Stand stemmen: 0 van 295 scènes ingesproken terwijl er 71.320 woorden dialoog liggen. Kostenbeslissingen zijn als owner-vraag geformuleerd.

## Over Nathan
- Denkt in filmgevoel en gemak voor de speler; spelers zijn zo'n 15 jaar en lezen Engels als tweede taal (uitgangspunt in de brief).

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[Tornyol Cinematic]]
