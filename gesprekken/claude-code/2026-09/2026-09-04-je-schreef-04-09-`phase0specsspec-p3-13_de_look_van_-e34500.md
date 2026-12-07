---
bron: claude-code
datum: 2026-09-04
titel: "Je schreef 04-09 `phase0/specs/SPEC-P3-13_de_look_van_missie_1.md`. §1"
beurten: 23
id: e34500d8
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Review van SPEC-P3-13 de look van missie 1 (23 beurten)."
---

# ECLIPSE: SPEC-P3-13 herzien, de grond van missie 1

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Review van SPEC-P3-13 de look van missie 1 (23 beurten).

## Kern
- De spec eiste een schermmediaan van 170 voor de hinderlaaggrond via een tintwijziging op drie paletrijen. Een meting op bestaande frames weerlegde dat: de grond staat op ~39 (niet 119), met een enkele band.
- Nathan legde drie vragen voor: waar zit de ingreep (zonhoogte, middenbandgrens van de toon-master, eigen grondtak), wat worden de paletwaarden, en blijft de volgorde `Terr_Bed` > `Terr_Grond` > `Terr_Wand`.
- Uitkomst: de agent corrigeerde zijn eigen spec (589 regels erbij, 140 eruit): nieuwe §1.6 "hoe het niveau gehaald wordt", correctie op §1.4, herziene §6 (wandband).
- Grootste vondst: het gebruikte doelbeeld `elite_woestijn_konvooi_scheepswrak.png` is Tarsis (Akte 2, middag, woestijn), terwijl M1.1 op Kessara speelt (amber smog). De doelwaarde 170 kwam dus van de verkeerde planeet.

## Uitgewerkt
- Toon-master is een harde stap Lit-of-Shade; ketenfactor ~1,0 en ~1,5 in plaats van 2,24. Zon op -25/55 graden geeft vlak terrein ndl +0,4226, binnen de shade-band; geen horizontaal vlak haalt de lit-tak.
- Zelfs met alle vlakken lit komt de nieuwe paletwaarde (sRGB 75,7) niet verder dan ~114.
- Ingreep zit dus in het terrein zelf, niet in zon, bandgrens of een eigen grondtak (zie ook de vervolgopdracht van dezelfde dag).
- Randvoorwaarde S-210: district te licht (V 0,431 tot 0,529), hinderlaag te donker (0,243 tot 0,165); een globale ingreep repareert het ene en breekt het andere.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
