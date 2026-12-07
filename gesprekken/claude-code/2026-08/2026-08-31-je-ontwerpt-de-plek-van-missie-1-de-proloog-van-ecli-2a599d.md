---
bron: claude-code
datum: 2026-08-31
titel: "Je ontwerpt de PLEK van missie 1 / de proloog van ECLIPSE. De opdracht"
beurten: 10
id: 2a599de9
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Ontwerp van de plek van missie 1 / proloog van ECLIPSE (spec)."
---

# Spec voor de Kessaran Foundry (missie 1, proloog)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Ontwerp van de plek van missie 1 / proloog van ECLIPSE (spec).

## Kern
- Opdracht (subagent, geen code): een spec schrijven voor de plek van missie 1, de rantsoenrij in Kessara's Foundry District, met de foundry-loods en haar naambord als leesbare bestemming vanaf de spelerstart.
- Doelbeelden zijn de elite-beelden (dagploeg, nachtploeg, paletkaart); die zijn het doel, geen sfeerbron (owner V-41).
- Spec staat in `C:\Dev\ECLIPSE_GDD\phase0\specs\SPEC-FOUNDRY-M1_kessaran_foundry.md` (niet in `phase0/ontwerp/`).
- Randvoorwaarde: het beeldbudget was die dag op (20/20), dus de eerste stappen moeten zonder editor kunnen; apart staat wat de eerste ronde na middernacht moet renderen.

## Uitgewerkt
- **Geometrie (UE cm, `BuildDistrict`, +X vooruit, +Y rechts):** gevel als rechte lijn van (-4500, -2800) naar (-900, +3440), yaw 60 graden, lengte 7200, wanddikte 60, goot op Z 1150, dakruiter tot Z 1500.
- **Aanbouw:** 1600x800x500 op (-1900, +2600), hergebruik van `BldgB`.
- **Naamgeving en kleur:** eigen prefixfamilie `Fdy_` (meetlat 8a eist 0 gedeelde labels); wandkleur `#8C3B1E` uit de vergrendelde paletkaart, niet de salmkleur van `BldgA`.
- **Zicht:** vanaf `Entry_Main` (-9000, 0, ooghoogte 155, yaw 0, FOV 80) zijn de gevelhoeken op 53 m, azimut -31,9 graden gemeten.
- **Gemeten werkelijkheid:** de wijk wordt uit code gebouwd (9333 regels in `EclipseGrayboxBuilder.cpp`), het woord "foundry" komt er één keer voor; de wereld rendert onverlicht, dus licht door de drie roldeuren moet emissief zijn en geen lamp.
- **Kleurwet O-113:** koud licht is van het Dominion, warm natriumoranje van de arbeiders.
- **Ook gemeten:** het hoogste gebouwde ding in het speelgebied is een hekdeel van 9 m; de spawnpunten verschilden tussen twee rondes op dezelfde dag.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
