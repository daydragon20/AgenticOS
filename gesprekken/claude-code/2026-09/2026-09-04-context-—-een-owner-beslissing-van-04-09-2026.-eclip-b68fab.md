---
bron: claude-code
datum: 2026-09-04
titel: "CONTEXT — EEN OWNER-BESLISSING VAN 04-09-2026. ECLIPSE (Unreal Engine "
beurten: 12
id: b68fab9c
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Owner-besluit 04-09: Borderlands-kunstrichting opgeheven; uitwerking van wat dat betekent (12 beurten)."
---

# ECLIPSE: Borderlands-lock opgeheven, nieuwe visuele norm

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Owner-besluit 04-09: Borderlands-kunstrichting opgeheven; uitwerking van wat dat betekent (12 beurten).

## Kern
- Nathan hief op 04-09-2026 de gelockte kunstrichting "stylized, Borderlands-leaning" op (cel/toon-shading, inktlijnen). Zijn opdracht: één echte scene-plattegrond met alle personages op hoog niveau, het hoogste dat mogelijk is met de assets, en dat overal in de bijbel doorvoeren.
- De agent kreeg een kavel van acht bestanden in `.claude\agents` en `.claude\rules\reasoning.md` en paste ze alle acht aan, zonder andere bestanden of git aan te raken.
- Per bestand: oude norm vervangen, historie gemarkeerd als opgeheven met verwijzing naar `phase0/UNREAL_NATIVE.md`, niets weggegooid, de Blender-route blijft als fallback (element-builder), de vijf harde regels van de wereld-ontwerper blijven.

## Uitgewerkt
De nieuwe norm "HOOGSTE HAALBARE MET DE ASSETS DIE ER ZIJN":
- Fysiek geloofwaardig, PBR, geen cel/toon, geen inktlijnen of outlines; Lumen GI en reflecties staan al aan.
- Meetlat is de eigen Content Browser: 3500+ meshes; de referentie voor "goed genoeg" is de demokaart `/Game/Factory_Pack_V1/Maps/Demo`.
- De engine doet het zware werk: Nanite, Lumen, volumetrische mist, virtual shadow maps; geen eigen shaders die een look nabootsen.
- Bewijs is een gerenderd frame (`CaptureViewport`), geen oordeel op papier.
- Eerste scene onder de nieuwe norm: `/Game/Maps/M1_1_FoundryOverpass` (367 actors), bewijsbeelden in `phase0/referentie/m11/`.
- Nieuwe blokkerende stijlfouten: low-poly, devgrijs, achtergebleven toon/outline, materialen zonder PBR.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
