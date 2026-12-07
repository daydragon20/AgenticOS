---
bron: claude-code
datum: 2026-08-20
titel: "(C:\Dev\ECLIPSE_GDD\phase0\OVERDRACHT_NAAR_VERSE_LEADER.md lees dit en"
beurten: 202
id: 64045add
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Overdracht naar verse leader; Nathan wil verhaal, missies en platte grond bijwerken"
---

# Overdracht naar verse leader: verhaal, missies en terrein herontwerpen

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Overdracht naar verse leader; Nathan wil verhaal, missies en platte grond bijwerken

## Kern
- Nathan: start de cycli weer op, start een verse builder-chat en daarna automatisch elke 12 uur; werk verhaal, missies en platte grond bij met een agent die de hele bijbel kent en het epische begrijpt.
- Zijn oordeel: een strook omzetten naar een landingszone is "een upgrade van dezelfde fout"; de grond van de eerste missie is al 90% fout. Het moet een platteland met heuvels en Borderlands-textuur worden. Bij elk gemaakt ding is Borderlands de vaste referentie.
- Gedaan: 12-uursritme (taak om 12:00 en 00:00, bewaakt door `zelfcontrole.ps1`, wachthond van 26 naar 14 uur), Nathans oordeel vastgelegd als V-20, `EERSTE_TIEN_MINUTEN.md` begint met blok 0: de grond. Drie ontwerpers kregen elk één onderwerp.
- Resultaten: `SPEC-P3-03` (verhaal van de eerste tien minuten, 1114 regels), `SPEC-P3-02` (de grond van missie 1, 1115 regels) en `BORDERLANDS_MEETLAT.md` (22 toetsen, ~20 KB).

## Uitgewerkt
- Verhaal: 329 scènebestanden, 5.173 dialoogregels, 71.320 woorden, maar de game laadt er maar 2. Een volledig geschreven speelbare proloog (P0.S02 t/m P0.S11) lag ongebruikt; 12 van de 14 blokken zijn dus ophalen, geen schrijven. Rode draad: "drie keer één brug" (proloog twee keer, later M1.1 met een wapen).
- Terrein: het speelveld was één kubus van 200 x 200 x 1 m (`EclipseGrayboxBuilder.cpp:68`). Nieuw ontwerp: heuvelrug, haalweg in een insnijding van 12 m, overlook 30 m boven de weg (depressiehoek 21°), geul van 4,2 m, 46 m beloopbaar reliëf. Speelgrens is hellingsgraad, geen hek; procedurele mesh in plaats van Landscape (alles wordt uit code gebouwd).
- `Site_Overlook` bestond nergens in de site-tabel, dus M1.1 was stilzwijgend een frontale aanval geworden in plaats van een hinderlaag; het extractiepunt lag 15 m van de perimeterhoek.
- Open owner-vragen: Engelse naam voor de plek, konvooi te voet of met voertuig, mag een val van 52 m dodelijk zijn, vier of twee proloogscènes in tien minuten, "dertien kogels" als echt systeem. Whisper mag niet in act 1 (canonregel AR-8).
- Aandachtspunt: de meting 61% naar 26% van de horizonlijn heeft geen script (`Tools/meet_horizonlijn.py` moet er komen).

## Over Nathan
- Stuurt op het gevoel dat iets grondig wordt aangepakt in plaats van opgelapt; wil een ontwerper-agent met de hele game in het hoofd.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
