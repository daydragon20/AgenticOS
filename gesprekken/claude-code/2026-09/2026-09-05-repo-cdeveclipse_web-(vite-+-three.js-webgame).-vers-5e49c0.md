---
bron: claude-code
datum: 2026-09-05
titel: "Repo: C:\Dev\ECLIPSE_WEB (Vite + Three.js webgame). Verslag in het Ned"
beurten: 14
id: 5e49c0d1
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "ECLIPSE_WEB: finaledecor Aurelion (Directorate Seat, AEGIS Vault) laten aansluiten bij Nathans doelbeeld, witte doos weg."
---

# ECLIPSE_WEB: finaledecor Aurelion afmaken

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — ECLIPSE_WEB: finaledecor Aurelion (Directorate Seat, AEGIS Vault) laten aansluiten bij Nathans doelbeeld, witte doos weg.

## Kern
- Opdracht: het decor van de finale (Radiant Spire met Directorate Seat en AEGIS Vault, missie M4.7) afmaken; dat was de zwakste plek: een witte doos met twee zuilen en een gouden paneel met verticale strepen.
- Streepartefact: geen z-fighting maar een textuur die honderd keer te grof was geschaald; de poortbladen gebruikten `BoxGeometry` zonder `planarUV` en de gildtextuur (256 haarlijnen) werd over 3,9 x 6,4 m uitgerekt. Bewezen door de map op de vijf `sp_gold`-meshes op null te zetten.
- De agent bouwde de lobby, de vault (deurkader, console, luik) en de Directorate Seat (schaal, gangen, lantaarn); werd onderbroken door een sessielimiet en ging daarna verder, ook met het spiegelmechanisme van het Sun-Mirror Plaza.
- Alleen `src/world/aurelionsites.js` is gewijzigd.

## Over Nathan
- Heeft een eigen kwaliteitsdoel: `docs/referentie/doelbeeld_nathan.png` (gefacetteerd low-poly, sterke silhouetten, een duidelijke lichtbron, diepte door lagen).
- Wil bewijs met echte schermafdrukken die de agent zelf bekijkt, en een licht-meting (`node tools/licht.mjs`): heldere scenes rond 90-170 gemiddelde helderheid, nooit onder 45.

## Uitgewerkt
- Ankercontract van `mission_m47.js` moet exact blijven werken: toevoegen mag, verwijderen of hernoemen niet.
- Tussendoor veranderd in de repo: camerabotsing in `player.js` en een lichtere schaduwvloer in `toon.js` (0,34 naar 0,48), dus frames opnieuw controleren.
- Gebruik poort 5391 voor de preview en stop de server na afloop (er stonden dertig vergeten previewservers open).

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[Tornyol Cinematic]]
