---
bron: claude-code
datum: 2026-08-23
titel: "Ontwerp de BEGROEIING van de hinderlaagsite van M1.1 (owner-punt S-90 "
beurten: 5
id: 08f4c604
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Spec voor begroeiing van de hinderlaagsite van missie M1.1: gras en water ontbraken, ontwerpkeuzes uitgewerkt."
---

# Begroeiing van de hinderlaagsite van M1.1 (SPEC-P3-05)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Spec voor begroeiing van de hinderlaagsite van missie M1.1: gras en water ontbraken, ontwerpkeuzes uitgewerkt.

## Kern
- Aanleiding: Nathans punt S-90 (23-08), "er is geen gras en geen water, nul code". Opdracht: een spec, geen code, in `SPEC-P3-05_de_begroeiing.md`; het antwoord mocht niet "gras over de hele Grond-sectie" zijn, want de speler ligt op een richel en moet de kolom beneden kunnen lezen.
- Gevraagd: soorten (3-4), waar (via sectie, `Hoogte`, `HellingGraden`, afstand tot de dalas), hoeveel per hectare met frametijd, grootte ten opzichte van de spelersfiguur, kleur in dezelfde taal als de terreinbanden, uitzonderingen en één meetbaar getal uit de referentie.
- Resultaat: spec van 861 regels. Het idee: het groeit waar het water blijft staan, en nergens anders; één plant in drie levensfasen.
- Canonknoop opgelost: SPEC-P3-02 §6.5 ("er komt geen gras") is geen canon; `04_core_gameplay.md` r16 noemt "tall grass, ridgelines". Die paragraaf vervalt op dit punt.
- Een parallelle sessie bouwde al aan hetzelfde (`BouwBegroeiing`, `PolPrefix = "Veg_Pol"`, vlag `-EclipseGeenGras`, `SM_Veg_Tuft`); de spec sluit daarop aan en beschrijft alleen de laag eromheen.

## Uitgewerkt
- Terreinbanden-waarden voor kleur: waarde stijgt met steilte, verzadiging daalt (0,216 / 0,200 / 0,068).
- Site is ~450 x 700 m; een raster van 500 cm kost al 480-550 ms, dus dichtheid is een budget.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
