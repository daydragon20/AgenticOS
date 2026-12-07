---
bron: claude-code
datum: 2026-09-04
titel: "Regels (hard): repo C:\Dev\ECLIPSE_WEB (Vite + Three.js r185, alles pr"
beurten: 23
id: d7dca6e9
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Bouwopdracht voor ECLIPSE-webgame met toon-pipeline (23 beurten)."
---

# ECLIPSE act 2: Hub / Trade Station (M3.1 en M3.10) bouwen

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Bouwopdracht voor ECLIPSE-webgame met toon-pipeline (23 beurten).

## Kern
- Opdracht aan een subagent: `src/world/hub.js` (neutraal handelsstation) plus `src/scenes/m31.js` bouwen en registreren in `main.js`, volgens contract in `docs/M310_PLAN.md` en `M31_PLAN.md`.
- De canon geeft geen sublocaties: één grote hal met zones (dok, wandelgang, tafel, podium), onderscheiden door wie erin staat; geen verzonnen zalen.
- De agent bouwde voort op een bestaande hub.js (535 regels) van de gestrande poging, repareerde drie routes die door obstakels geblokkeerd waren en schreef de scene (Dawnbreak op de oorsprong, Hub op x +2000).
- Beelden: de hal was te donker en de dokramen leken dichte panelen; ruiten donker gemaakt, belichting bijgesteld.

## Over Nathan
- Stelt dezelfde harde werkregels als in de andere bouwopdrachten (eigen build/preview-poort 5202, geen commit, `dist/` ongemoeid, Write-tool voor code).
- Kwaliteitsdoel: low-poly gestileerd, "goed maar niet AAA".

## Uitgewerkt
- Anchors (lokaal; wereld = +2000 op x): dock (-88,0,0), sign.pos (-24,0,-8.6), concourse.path van (-88,0,0) tot (-10,0,-8), plus table, delegations, emissary, stage.
- Contractvorm: hub { dock, concourse { path, crowdArea }, table { pos, seats[4] }, delegations { miners, syndicates, houses, armada }, emissary, stage { pos, floor, audienceArea }, sign { pos, board } }.
- Meetcriteria: ankers op loopvlak <= 5 cm, vrije routebreedte >= 1,5 m, obstakelradii, geen paginafouten, maximaal 10 frames.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] · [[controletoren-eclipse|Controletoren ECLIPSE]]
