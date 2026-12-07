---
bron: claude-code
datum: 2026-09-05
titel: "Repo: C:\Dev\ECLIPSE_WEB (Vite + Three.js webgame). Verslag in het Ned"
beurten: 13
id: 22ba6d04
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "ECLIPSE_WEB: missies M3.6 en M3.x spelen niet uit met autopiloot; speler loopt vast tegen geometrie, onderzoek."
---

# ECLIPSE_WEB: M3.6 en M2.9 spelen niet uit met de autopiloot

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — ECLIPSE_WEB: missies M3.6 en M3.x spelen niet uit met autopiloot; speler loopt vast tegen geometrie, onderzoek.

## Kern
- Twee missies speelden niet uit: M3.6 "Two Fronts" bleef 1080 s hangen in fase `hold` en M2.9 "Hull-Right" 950 s in fase `push`.
- Eerste diagnose (een onbereikbaar looppunt in geometrie) was fout: de agent mat dat het punt vrij ligt, 3,7 m van het dichtstbijzijnde obstakel, en het loopvlak sluit naadloos aan.
- De echte oorzaak zat elders: een A/B-experiment toonde dat de raycast zonder collision-schil de simulatie vertraagde; de agent voegde een collision-schil toe in `carcass.js` en verplaatste de deck-2 luik in `fortress.js`.
- Resultaat: beide missies spelen uit; er bleef een andere fase (`after`) hangen die ook is opgelost.
- Alleen `src/world/fortress.js` en `src/world/carcass.js` zijn gewijzigd; `mission_m36.js` was in gebruik door een andere agent en is niet aangeraakt.

## Over Nathan
- Wil dat de oorzaak wordt hersteld, niet het symptoom: "zet de obstakelcontrole niet uit".
- Eist bewijs met een echte run: `node tools/akte.mjs m29 m36 --banen 2 --max 1300` moet UITGESPEELD melden.
- Werkt met meerdere agents tegelijk in dezelfde repo, met strikte bestandsgrenzen en eigen poorten.

## Uitgewerkt
- Regels: eigen build met `npx vite build --outDir dist_vast` en eigen preview-poort, nooit de poorten 4173, 4174 of 5198, previewserver herstarten na elke build, geen npm-installs, geen commit, code met de Write-tool en nooit een regelcommentaar achter code in een patch.
- Gemeten voorbeeld: speler (390, 3, 144), doel (398.43, 145.02), 6 vijanden, holds 0.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
