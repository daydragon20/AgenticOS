---
bron: claude-code
datum: 2026-09-03
titel: "Ontwerpvraag over het TERREIN van het district, vastgelegd als `S-199`"
beurten: 26
id: 46b2e65b
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Ontwerpvraag over het terrein van het district (S-199), 26 beurten."
---

# ECLIPSE: terrein van het district (S-199)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Ontwerpvraag over het terrein van het district (S-199), 26 beurten.

## Kern
- Nathan vroeg een ontwerpspec (geen code) voor de grond van het district: waar komen extra vlakken, hoeveel (meetbaar), met welke bestaande middelen, en wat het niet mag worden (een tweede egale laag).
- Gemeten feit: de paletrij `Floor` beslaat 15,16 % van het beeld. De kleur klopt al; het bereik niet (p90/p10 van onze grond 1,82x tegen ~3,6x in de doelbeelden).
- De agent mat alles zelf na en vond: het donkere uiteinde van onze grond zit al op doel; de bestaande macrolaag `T_toon_macro_wet` kan alleen verdonkeren (plafond 1,199x, 0 % boven 1,0).
- Camera 9 blijkt de spawn van de speler op (-9000, 0), dus het eerste beeld van de missie.
- Het gesprek eindigt bij het schrijven van de spec in `phase0/specs/`; de inhoud van die spec staat niet in deze notitie.

## Uitgewerkt
- Doelbeelden: nachtploeg 0,119 -> 0,443 (3,72x), dagploeg 0,098 -> 0,356 (3,61x); ons frame 0,127 -> 0,231 (1,82x).
- Het bereik komt in de doelbeelden uit natte plekken, plassen, olievlekken en slijtsporen, niet uit een andere grondkleur.
- Camera 4 (1,50x) en camera 5 (1,67x) zijn slechter dan camera 9; camera 1 geeft 5,28x door de lichtwig van de checkpoint-poort (S-192).
- Randvoorwaarden: waardeladder van `SPEC-P3-02`, contactschaduw (S-149) en `G2.waardeijk` (marge 15) mogen niet omvallen; een translucente zwarte decal werkt niet (BLEND_Modulate-val).

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
