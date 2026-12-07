---
bron: claude-code
datum: 2026-09-05
titel: "Regels (hard): repo C:\Dev\ECLIPSE_WEB (Vite + Three.js r185, alles pr"
beurten: 8
id: 2626efc8
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Bouwopdracht ECLIPSE_WEB akte 2 en 3: harde regels (geen canon verzinnen, meten, eigen poort) voor biome-scenes."
---

# ECLIPSE_WEB: bouwplan voor missie M4.6 (Aurelion)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Bouwopdracht ECLIPSE_WEB akte 2 en 3: harde regels (geen canon verzinnen, meten, eigen poort) voor biome-scenes.

## Kern
- Opdracht: schrijf het bouwplan voor missie M4.6 (laatste akte) in `docs/M46_PLAN.md`, zo concreet dat een wereld-agent en een regisseur-agent kunnen bouwen zonder te raden.
- Het plan bestond al; de agent controleerde het tegen de beats en het script (alle negen scenetellingen klopten), vond twee echte gaten en vulde die aan.
- Uitkomst: "nagekeken, niet herschreven".

## Over Nathan
- Werkt met harde regels voor agents: geen canon verzinnen (namen en gebeurtenissen alleen uit de beats en het script), meten wat je beweert, geen scene registreren waarvan het bestand niet bestaat.
- De eigenaar commit zelf; agents committen niet en schrijven niets in ECLIPSE_GDD.
- Een stijl van werken met eigen poorten en een eigen build-map per agent, dist/ nooit aanraken.

## Uitgewerkt
- Technische opzet: Vite + Three.js r185, alles procedureel, toon-pipeline; elke biome geeft een K-object, een site is een Group met anchors, walk, obstacles en dims.
- Wereldtabel van akte 4: Dawnbreak, Vorn, The Hub en Kessara worden hergebruikt; Gate Spire en AURELION (met Outer Rings, Core District, Sun-Mirror Plaza en Radiant Spire) zijn nieuw.
- Aurelion-stijl: wit-goud monumentalisme onder kunstlicht; drie districtstoestanden (Dominion, contested, risen) op een ringsite vormen de structuur van M4.6.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[Tornyol Cinematic]]
