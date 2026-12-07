---
bron: claude-code
datum: 2026-09-05
titel: "PROJECT: ECLIPSE, Unreal Engine 5.8, C++. Repo: C:/Dev/ECLIPSE_GDD. We"
beurten: 39
id: c206ebfc
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "ECLIPSE milestone 2: speler valt door lege kaart, geen vloer onder Entry_Main; metingen en oorzaakonderzoek van kaartplaatsing."
---

# ECLIPSE mijlpaal 2: speler valt door de kaart

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — ECLIPSE milestone 2: speler valt door lege kaart, geen vloer onder Entry_Main; metingen en oorzaakonderzoek van kaartplaatsing.

## Kern
- Opdracht aan een onderzoeksagent: waar staat Entry_Main in de authored kaart /Game/Maps/M1_1_FoundryOverpass, en ligt er grond onder?
- Probleem: na het wisselen van de procedurele graybox naar de authored kaart valt de speler bij de start door een lege wereld (acht lege schermafbeeldingen, het logmelding "geen vloer onder Entry_Main").
- De agent mat in de binaire .umap en de bron: Entry_Main is een uniek getagde actor; de grond is een 9x9 raster van 81 M11_grond-tegels met mesh SM_Street_6.
- Belangrijke correctie van de agent op zijn eigen meting: de meshes bestaan wel (hij had het FName-nummer niet gelezen).
- De insertie-trace gebruikt simple collision; de tegel bleek een gebogen wegstuk, geen dichte plaat, wat de val kan verklaren.
- Een andere graybox-plek voor Entry_Main (-9000, 0) in de bron versus (20000, 27000) elders; de speler stond op (-6400, 3400), wat Entry_Sewer is.

## Over Nathan
- Eist harde, nagemeten feiten met bestand:regel; "een bewering zonder meting is waardeloos".
- Beperkt token- en testbudget (beeld 20/20, test 8/4): de agent mocht de engine niet starten en moest op bron, log en assets werken.

## Uitgewerkt
- Regels voor de agent: bestanden boven 20 KB greppen, geen engine starten, geen tweede UnrealEditor-Cmd, niet gokken en expliciet zeggen wat niet vast te stellen is.
- SPEC-M2-01: M11_grond op z=0, PlayerStarts op z=120, dek op z=900, lampen op z=600.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
