---
bron: claude-code
datum: 2026-08-17
titel: "de gema ziet er nog steeds zeer slecht uit basis dingen van allemaal b"
beurten: 18
id: 10fce495
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Nathan klaagt dat game slecht oogt: trillingen, wapens, scopes, UI; waarom zo traag"
---

# Waarom ECLIPSE er nog slecht uitziet en traag vordert

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Nathan klaagt dat game slecht oogt: trillingen, wapens, scopes, UI; waarom zo traag

## Kern
- Nathan vindt de game nog slecht: trillingen, squads die hun wapen niet goed vasthouden, scopes, eerstepersoonsview, grafics en knoppen. Hij vraagt waarom het zo traag gaat.
- Gemeten antwoord: het is geen assetprobleem (387 meshes, 496 materialen, 345 animaties, acht characterpacks), maar een ontbrekende koppelingslaag: 0 montages, 0 blend spaces, nauwelijks wapen-aan-hand of IK.
- De meetlat meet het verkeerde: het orakel (86 van 111 beloften) controleert of code met de juiste naam bestaat, niet of het goed oogt. Tests draaien `-nullrhi`, dus nooit een getekend frame.
- Nathan wil dat zijn vaste uitgangspunten (de hele bijbel volgen, eerst grote verhaallijnen met planeten en secties, dan dialogen, missies, grafics) in CLAUDE.md komen en bewaakt worden, zodat een aanpassing vroeg niet alles erboven laat instorten.
- Er kwam een poort die de lagen bewaakt: L1 loopt 29 punten voor op L0 (systemen staan op een fundament dat er nog niet is). De assetgeneratoren (Blender-scripts) stonden sinds 1 augustus stil. De wachthond wachtte 26 uur voor hij ingreep.

## Over Nathan
- Verwacht dat de AI zelf assets kan maken; daarom heeft hij deze computer met zwaardere hardware.
- Wil dat vaste afspraken in een bestand staan dat altijd gebruikt wordt, in plaats van per chat herhaald te moeten worden.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]] [[controletoren-eclipse|Controletoren ECLIPSE]]
