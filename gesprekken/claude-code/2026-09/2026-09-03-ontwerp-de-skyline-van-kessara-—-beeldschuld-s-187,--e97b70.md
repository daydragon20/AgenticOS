---
bron: claude-code
datum: 2026-09-03
titel: "Ontwerp de SKYLINE van Kessara — BEELDSCHULD S-187, gemeten vannacht. "
beurten: 7
id: e97b7045
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Ontwerp van de skyline van Kessara (beeldschuld S-187) met gemeten gat."
---

# Skyline-ontwerp van Kessara (beeldschuld S-187)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Ontwerp van de skyline van Kessara (beeldschuld S-187) met gemeten gat.

## Kern
- Gemeten gat op camera 8 van het gieterijdistrict: de band tussen daklijn en horizon is 35,4 % donker en 33,5 % licht, tegen 52,8 % en 17,0 % in het doelbeeld. Er ontbreekt zeventien procentpunt silhouet; ook is het contrast 4,43x tegen 2,71x.
- Al weerlegd: het is niet de luchtkleur, niet het luchtperspectief en niet de bleke dozen (S-186, slechts 3,82 % van de band).
- Opdracht aan een ontwerp-agent: schrijf een spec (geen code) onder `phase0/specs/` met per laag afstand, aantal, maat en meetbare uitkomst met tolerantie; begin bij de vraag wat er achter een gieterij staat en waarom, niet bij "meer dozen".
- De agent schreef de spec en owner-kaart O-116, vond bij natelling drie T8-overtredingen, herstelde ze en voorspelde opnieuw; het gesprek stopte op het sessielimiet voor een eindrapport.

## Over Nathan
- Wil een ontwerp dat de gieterij het onderwerp laat blijven en dat een bouwer zonder verdere vragen kan uitvoeren, met een toets die kan zakken.
- Vragen die alleen hij kan beantwoorden (canon, smaak) wil hij als kaart in `owner_questions.json`.

## Uitgewerkt
- Te behouden: `Skyline`, `Skyline_Ver`, `Terr_Ver`, `Overpass`, `SkylineSpire`; `BldgB` mag niet gesloopt worden (dressing hangt op zijn coordinaten).
- Meetlat: BORDERLANDS_MEETLAT par 5b zakt ook op het doelbeeld zelf, dus de bruikbare maat is de verhouding tot het doelbeeld.
- Skyline-silhouetten werpen geen schaduw en mogen niets kosten.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
