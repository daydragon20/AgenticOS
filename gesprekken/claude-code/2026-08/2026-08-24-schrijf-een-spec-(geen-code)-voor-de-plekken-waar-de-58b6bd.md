---
bron: claude-code
datum: 2026-08-24
titel: "Schrijf een SPEC (geen code) voor de PLEKKEN waar de vier speelbare pr"
beurten: 2
id: 58b6bd19
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Spec voor de plekken van de vier speelbare proloogscenes van ECLIPSE."
---

# De plekken van de speelbare proloog (SPEC-P3-05)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Spec voor de plekken van de vier speelbare proloogscenes van ECLIPSE.

## Kern
- Opdracht: een spec van onder ~60 regels voor de plekken waar de vier proloogscènes (P0.S02, S04, S05, S06) spelen, in `SPEC-P3-05_de_plekken_van_de_proloog.md`. Eisen: toets "is het een betere versie van wat er staat, dan is het fout", de brug moet dezelfde brug blijven als in M1.1.S02, en zeg het als een plek niet nodig is.
- Aanleiding: van de elf proloogscènes laadt de runtime er alleen P0.S01 (`EclipseIntroSequenceWidget.cpp:299`); `PlayOpeningSceneThen` zet scènes aan de kaarttafel in Hollow Point, waar een gieterijgesprek niet hoort.

## Uitgewerkt
- Geteld uit het `location:`-veld: 18 scènes (11 proloog + 7 M1.1) delen vijf plaatsstrings.
  - `Foundry District / Overpass`: P0.S02, P0.S05 en M1.1.S02-S05 (zes scènes, één plek)
  - `Foundry District / Transit Checkpoint`: P0.S04, P0.S07, P0.S09, M1.1.S06
  - `Mid-Works / Worker Housing (Pump Gallery)`: P0.S03, S06, S08
  - `Underworks / Hollow Point`: bestaat al (`HP_`, X = -60000)
  - `Mid-Works / Supply Depot Yard`: alleen P0.S10, zit in de recap, dus bouw niets
- Conclusie: drie plekken voor dertien scènes, samen één wandeling van 220 m op bestaand terrein.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
