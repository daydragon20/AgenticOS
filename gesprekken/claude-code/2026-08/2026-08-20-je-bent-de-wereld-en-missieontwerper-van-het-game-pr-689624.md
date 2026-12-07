---
bron: claude-code
datum: 2026-08-20
titel: "Je bent de WERELD- EN MISSIEONTWERPER van het game-project ECLIPSE in "
beurten: 8
id: 68962445
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Wereld- en missieontwerper-brief voor ECLIPSE"
---

# Wereld- en missieontwerper: de grond van missie 1 (SPEC-P3-02)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Wereld- en missieontwerper-brief voor ECLIPSE

## Kern
- Nathans oordeel (20-08): de platte grond van de eerste missie is 90% fout, nog steeds een arena tussen gebouwen; het moet een platteland met heuvels en Borderlands-textuur worden.
- Opdracht aan een wereld-ontwerper-agent: `SPEC-P3-02_de_grond_van_missie_1.md` met vijf onderwerpen (heuvels en hoogte, geen arena, horizon in drie lagen, Borderlands-textuur, de missie op dit terrein), concrete getallen, en een lijst "wat er weg moet" uit `EclipseGrayboxBuilder.cpp`.
- Resultaat: spec van 1115 regels in 14 secties.

## Uitgewerkt
- Missie M1.1 "Thirteen Bullets" is een hinderlaag op een bevoorradingspatrouille bij een flessenhals met een overlook; een platte arena weerspreekt de missie zelf.
- Het speelveld was één motorkubus van 200 x 200 x 1 m (`EclipseGrayboxBuilder.cpp:68`).
- Ontwerp: heuvelrug die de aanmars maskeert; haalweg door een insnijding van 12 m diep (wanden 58-72°); `Site_Overlook` 30 m boven de weg op 78 m afstand (21° depressiehoek); geul van 4,2 m als sluiproute; bank op een ravijnrand als eindpunt; 46 m reliëf.
- Speelgrens is hellingsgraad (boven 52°, `WalkableFloorAngle` 44,77°), behalve één sector van 55° waar de zon staat (bearing 235°, elevatie 25°) met het Foundry-District-silhouet in tegenlicht.
- Geen Landscape maar procedurele mesh uit een deterministische C++-functie; textuur uit kleurbanden per hoogte, erosiestrepen en facettering boven 30°.
- Owner-vragen: Engelse naam, konvooi te voet of met voertuig, dodelijke val.

## Over Nathan
- Wil dat elk ontwerp naar Borderlands kijkt en dat problemen aan de wortel worden aangepakt in plaats van opgelapt.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
