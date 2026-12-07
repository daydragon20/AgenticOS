---
bron: claude-code
datum: 2026-08-25
titel: "Ontwerp de MIDDELSTE TREDE van de schaaltrap voor de GRAYBOX-DISTRICT-"
beurten: 4
id: d2c0b58e
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Ontwerp van de middelste trede van de schaaltrap voor de graybox-districtvloer, waar Nathan het spel binnenkomt."
---

# Middelste trede van de schaaltrap voor het district (SPEC-P3-08)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Ontwerp van de middelste trede van de schaaltrap voor de graybox-districtvloer, waar Nathan het spel binnenkomt.

## Kern
- Aanleiding: de districtvloer meet op standpunt A (eerste frame) maar 3,93% grondopbreking (Borderlands mediaan 37,0%); de nabije grond is "een volstrekt egale grijze plaat". Nathans S-107 (24-08): het gras zijn "kleine plantjes overal random gespawnd", en er moeten grote wrakken en andere dingen bij.
- De schaaltrap heeft een gat tussen 55 cm (`SM_Veg_Tuft`) en 15,3 m (`SM_Wreck_Hauler`): precies waar een oog op rust. Opdracht: een spec voor de middelste trede (objecten van ongeveer 1-4 m), geen code, in `SPEC-P3-08_de_schaaltrap_van_het_district.md`, met par 0-6 (referentiegetal, waar speelt het zich af, wat de speler ziet, meshes, plaatsing, toets met roodproef, regel-7-toets).
- Resultaat: spec staat er; meer gruis en dichtere strooiing is expliciet een betere versie van hetzelfde en dus afgewezen.

## Uitgewerkt
- Randvoorwaarden: de wereld is onverlicht (schaduw moet een decal zijn); `M_EclipseToon` kwantiseert tot Lit of Shade, dus oppervlaktedetail komt niet aan, alleen omtrek en holtes; `PP_EclipseInk` heeft een drempel `4,0 × (1 + diepte_cm × 0,0033) + 0,5 × helling` (op 11 m al 18,5 cm), dus vormen moeten via silhouet lezen; vertexkleur is sinds 24-08 bruikbaar (sRGB-pre-image schrijven); een kijklus in Blender is verplicht; het district is door mensen achtergelaten terrein en de haalweg blijft vrij.
- Referentiemetingen (Borderlands): werf `game_8980_7` heeft 15 middenschaalobjecten op 54,0% van de meetzone, geveegd plein `game_8980_0` 3 op 8,3%; mediaan waardeverschil object tegen grond 16,5 van 255 (62% haalt 15), onze palettabel geeft 16,1; 33% is één herhaalde familie, 40% eenlingen; groepen van 6-12 stuks binnen ~7 m met niets ertussen.
- Huidige dressing: 3778 gruis en 852 onkruid op 1435 van 1521 cellen van 5 m (`BouwVloerdressing`, r2927).

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
