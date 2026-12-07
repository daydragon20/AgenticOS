---
bron: claude-code
datum: 2026-09-04
titel: "Twee toetsen staan rood op DEZELFDE onderliggende vraag, en het is ont"
beurten: 24
id: fd7f0671
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Twee rode toetsen op dezelfde ontwerpvraag; ontwerpbeslissing over het ECLIPSE-terrein (24 beurten)."
---

# ECLIPSE: de zeven Dominion-archetypen en de kleurnorm

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Twee rode toetsen op dezelfde ontwerpvraag; ontwerpbeslissing over het ECLIPSE-terrein (24 beurten).

## Kern
- Twee toetsen stonden rood op één ontwerpvraag: de bijbel noemt zeven gevechtsrollen (Enforcer, Trooper, Shock, Marksman, Drone Op, Heavy, Radiant Guard), de build droeg er vier; en drie archetypen leken te veel op elkaar (zelfde Dominion-goud).
- De agent moest ontwerpen: waar zit de leesbare "tell" (silhouet, waarde, telegrafering of kleur) en de drie ontbrekende archetypen uitwerken, zonder nieuwe canon te verzinnen.
- Bevinding: Marksman, DroneOp en Heavy hadden bestaan en waren drie keer gewist, doordat `setup_character_data.py` de tabel met een vervangende schrijver (5 CSV-rijen) overschreef. Eerst de schrijver repareren, dan rijen bouwen. Spec: `SPEC-P3-12_de_zeven_gezichten_van_het_dominion.md`.
- Op een tussenvraag van de coördinator bleken twee metingen niet dezelfde grootheid: HSV-Value (grootste kanaal) versus Rec.709-luminantie. De norm voor "Dominion leest niet als de spelerkant" is daarna herzien (§5.2-5.7).
- Tweede tussenvraag: de beloofde look-spec (O-108) bestond nooit; vijf beeldschuldrijen (S-134, S-77, S-89, S-99, S-80) en een zesde (spelerkant-tinten: grond naar ongeveer 70) wachten erop. Grondniveau eerst.

## Over Nathan
- Wil dat encounter-ontwerp van de agent komt (CLAUDE.md regel 7) en niet van hem; wil geen "een betere versie van wat er staat" en geen nieuwe canon (onbekende namen gaan naar `owner_questions.json`).

## Uitgewerkt
- Huidige tabel (Health/Damage/Perception/FireInterval/Engage): Enforcer 60/10/2500/0,8/600; Trooper 80/12/2800/0,7/700; Shock 70/16/2200/0,9/350; Veil 50/14/3200/1,1/900; RadiantGuard 140/18/3000/0,6/800. Pantser staat op 0; voorstel Shock 40, RadiantGuard 60 lag nog bij Nathan.
- Gemeten gelijkenis: Enforcer-RadiantGuard 14% waarde / 6 graden hue; Enforcer-Trooper 8% / 6 graden; RadiantGuard-Trooper 21% / 0 graden.
- Spelerkant versus Dominion (Rec.709-luminantie): Enforcer 21,7; Trooper 17,3; Shock 16,0; RadiantGuard 32,4 punten.
- Conflict tussen norm uit meetlat 2a (grond boven 120) en kruis-factienorm (onder 113,7); oplossing: grond naar ongeveer 70.
- De twee spelgebieden staan aan tegengestelde kanten van het doelniveau (district mediaan V 0,431-0,529, hinderlaag 0,165-0,243, elite-mediaan 0,310); belichting moet per gebied. Dominion-torens staan op #28170E terwijl het doelbeeld #F1DDB5 heeft.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] · [[controletoren-eclipse|Controletoren ECLIPSE]]
