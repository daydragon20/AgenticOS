---
bron: claude-code
datum: 2026-09-04
titel: "Regels (hard): repo C:\Dev\ECLIPSE_WEB (Vite + Three.js r185, alles pr"
beurten: 18
id: a39bb8d6
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Bouwopdracht voor ECLIPSE-webgame met toon-pipeline (18 beurten)."
---

# ECLIPSE act 2: Elystra (M3.4 The Garden) bouwen

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Bouwopdracht voor ECLIPSE-webgame met toon-pipeline (18 beurten).

## Kern
- Nathan gaf een subagent de opdracht om voor missie M3.4 de wereld `src/world/elystra.js`, de sites `elystrasites.js` en de scene `src/scenes/m34.js` te bouwen (Vite + Three.js r185, alles procedureel, toon-pipeline).
- Een eerdere poging was gestrand op een gebruikslimiet; de agent moest eerst kijken wat er al bestond en daarop voortbouwen.
- De agent vond een harde crash (`mergeGeometries` met ongeïndexeerde Icosahedron-geometrie naast geïndexeerde boxes) en repareerde die, verzette een huis dat in de graanschuur stond en herbouwde de graanzee.
- Uitkomst: werkende scene m34 met cams 1-8, markerregel en registratie in `main.js`; niets gecommit, `dist/` niet aangeraakt.

## Over Nathan
- Werkt met harde regels voor agents: Nederlands verslag, spelteksten in het Engels, geen npm-installs, geen commit door de agent, GDD alleen lezen.
- Eist meetbaar bewijs: ankers op het loopvlak (verschil <= 5 cm), vrije routebreedte >= 1,5 m, maximaal 10 frames bekijken en zelf repareren.
- Kwaliteitsdoel is low-poly gestileerd, "goed maar niet AAA".

## Uitgewerkt
- Contract M3.4: graanzee tot de horizon, graanstadje, boomgaard-arcologie in Dominion-palet (goud, wit, hemelsblauw). De stad mag niet kapot: burgers blijven staan, de Radiant Guard vecht tussen de huizen.
- Ankers volgens contract: grain { approach, sea }, town { arrival, square, well, aegisSpeakers, houses, stand, civilians, guardPosts, path }, orchard { entry, ledgerRoom, terraces, path }.
- Opbouw van het systeem: een biome geeft een K-object, een site is een Group met anchors/walk/obstacles, een scene bouwt biome + sites, een regisseur (mission_m21 t/m m29) stuurt de autopiloot.
- Visuele fixes: graanhalmen versmald (peddels werden aren), LOD-ring van graanmuur verholpen, belichting en palet getemperd, ruitglas toegevoegd, cams 7 en 8 herplaatst.
- Werkafspraak: een blokcommentaar gebruiken, nooit `//` achter code in een patch (dat had al drie keer stil code weggevreten).

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] · [[controletoren-eclipse|Controletoren ECLIPSE]]
