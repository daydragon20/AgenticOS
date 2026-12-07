---
bron: claude-code
datum: 2026-08-25
titel: "Je schrijft een PLAATSINGSSPEC (geen code) voor ÉÉN landmerk in het di"
beurten: 5
id: 0c3dd780
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Plaatsingsspec met coordinaten voor een landmerk in het ECLIPSE-district, onderbouwd met de meetlat."
---

# Het wrak als landmerk in het district (SPEC-P3-07)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Plaatsingsspec met coordinaten voor een landmerk in het ECLIPSE-district, onderbouwd met de meetlat.

## Kern
- Aanleiding: BEELDSCHULD S-107 ("eerst één landmerk-silhouet op een gekozen plek") en S-108 (district meet 1,94% grondopbreking, "een volstrekt egale plaat"). `SM_Wreck_Hauler` (14,8 x 4,1 x 6,5 m, 1394 driehoeken) was gebouwd maar stond nergens.
- Opdracht: een korte plaatsingsspec met coördinaten, redenering vanuit "waar speelt dit zich af", hoekgrootte, een toets met roodproef, één of meer wrakken, en kleinere dressing voor een volgende ronde.
- Het eerste frame van de speler is `Entry_Main` (-9000, 0, 200), kijkend het district in.
- Spec staat onder `SPEC-P3-07_het_wrak_als_landmerk.md` (P3-05 was al bezet door de begroeiing).

## Uitgewerkt
- Plaatsing: `SM_Wreck_Hauler` op (-5800, +900, 0), rotatie (0, -85, 0), schaal 1, Static, `PM_Metal`.
- Redenen: X = -5800 is 37 m voor de spawncamera en geeft 17,0% framehoogte tegen 18% uit Borderlands-beeld `game_8980_7` (gevallen buis); Y = +900 zet de linkerrand op 55% van de framebreedte (in de zichtlijn, niet pal ervoor); Z = 0 met 75 cm ingegraven (`gen_wreck.py` r77).
- Blijft bij één wrak, conform S-107.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
