---
bron: claude-code
datum: 2026-09-04
titel: "Regels (hard): repo C:\Dev\ECLIPSE_WEB (Vite + Three.js r185, alles pr"
beurten: 32
id: 6a94d7fc
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Bouwopdracht voor ECLIPSE-webgame met toon-pipeline (32 beurten)."
---

# ECLIPSE webgame: M3.3 Sylvaris (The Green Cathedral)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Bouwopdracht voor ECLIPSE-webgame met toon-pipeline (32 beurten).

## Kern
- Opdracht: de biome `sylvaris.js` en de sites `sylvarissites.js` bouwen voor M3.3 volgens het contract in `docs/M33_PLAN.md`, plus de scene `m33.js` met cams en de regel in `main.js`. Wereld: megaflora van 300 m, drie verticale lagen, bioluminescente bodem; de verbrande stad is een gedenkplaats, geen spektakel.
- De twee wereldbestanden bestonden al uit een gestrande eerdere poging maar waren ongemeten; `m33.js` ontbrak. De agent bouwde voort, niet opnieuw.
- Een offline probe vond 17 echte problemen (relingstijlen op looproutes, draagpalen op bochten, een helling die het aankomstpunt 15 cm optilt); die zijn aan de bron gerepareerd tot alles schoon was.
- Gemeten in de echte engine: 0 paginafouten, speler op het insertiedek (44 m) na een `heightAt`-fix, alle cams op het dek. Bewijsframes bekeken en lichten/materialen bijgesteld.
- Open: de verbrande stam blijft een zwarte muur; dat zit in de toon-schaduwband van de gedeelde shader, en is gemeld in plaats van daar geforceerd.

## Uitgewerkt
- Contractonderdelen: `canopy`, `trunk`, `burned` en `floor` met ankers; meetdoelen waren anker op loopvlak (verschil 5 cm of minder), obstakelradii, vrije routebreedte van 1,5 m of meer, en geen paginafouten.
- Kwaliteitsdoel: `docs/referentie/doelbeeld_nathan.png` (low-poly gestileerd, goed maar niet AAA).

## Verwant
[[eclipse-webgame|ECLIPSE webgame]]
