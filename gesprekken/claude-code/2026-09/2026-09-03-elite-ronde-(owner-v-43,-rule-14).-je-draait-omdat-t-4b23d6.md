---
bron: claude-code
datum: 2026-09-03
titel: "ELITE-RONDE (owner V-43, rule 14). Je draait omdat twee gewone bouwron"
beurten: 4
id: 4b23d6bb
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Elite-ronde: ontwerp van de grond van het Kessara-district (spec)."
---

# Elite-ronde: spec voor de grond van Kessara en de lichtplek bij de poort

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Elite-ronde: ontwerp van de grond van het Kessara-district (spec).

## Kern
- Twee gewone bouwrondes (S-192, S-201) waren op dezelfde lichtplek gestrand; dan is niet de uitvoering fout maar het ontwerp. De elite-agent schreef een spec, geen code: `C:\Dev\ECLIPSE_GDD\phase0\SPEC-P3-12_de_grond_van_kessara.md`.
- De grond neemt 15,16 % van het beeld in en is bimodaal kapot: het poortplein (camera 1 en 2) is uitgebleekt, de gieterijcamera's (4, 5, 9) zijn juist vlak. Camera 11 haalt de eis en dient als ijkpunt.
- Belangrijkste vondst bij het schrijven: er lag al een commit (S-201, 15:18) die de buitenste plaat `DecoGate` repareerde (bleke fractie 60,0 % naar 10,9 %). De tint bleef 44,2 (eis 28-42) door de twee binnenste platen.

## Uitgewerkt
- **Meetwaarden bleking:** grondmediaan 0,5041 en 0,5066 tegen 0,034-0,038 in de doelbeelden; p99/mediaan 1,5x tegen de eis 8-18x; tint 44,1-44,2.
- **Vlakke camera's:** p90/p10 1,50 / 1,67 / 1,82x tegen 3,61 en 3,73x in de doelbeelden.
- **Oorzaak:** de lichtplek bestaat uit drie genestelde platen en een radiale decal (`DecoGateHot`, `DecoGateWarm`, `DecoGate` van 1160x1500 cm). `DecoGate` is 8,7x helderder op rood dan de `Floor`; de camera staat 4 tot 17 m van de platen.
- **De lamp:** balk van 940 cm lang, 60 cm diep, op 760 cm hoogte (`GlowGate`).
- **Kleur van de grond is al goed** (S-199: tint 20,7, verzadiging 0,59); winst zit in bereik en vlakken.
- **Eisen aan de spec:** de grond in lagen met per laag een getal uit een doelbeeld, de lichtplek opnieuw ontworpen vanuit "wat gooit die lamp op dit oppervlak", acceptatiemetingen met `meet_lichtplek.py`, en een volgorde waarbij de eerste stap in één bouw en één render zichtbaar is.
- **Randvoorwaarden:** luminantieladder S-28/S-29 blijft; `Fdy_Roof` en `KitRow` blijven met opzet koel; het beeldbudget stond op 48 van 20.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
