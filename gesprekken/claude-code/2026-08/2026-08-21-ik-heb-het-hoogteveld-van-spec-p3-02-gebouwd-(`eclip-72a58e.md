---
bron: claude-code
datum: 2026-08-21
titel: "Ik heb het hoogteveld van SPEC-P3-02 gebouwd (`Eclipse/Source/Eclipse/"
beurten: 12
id: 72a58e1c
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Hoogteveld missie 1 gebouwd; ontwerpspanning tussen walstraal en vaste punten"
---

# Hoogteveld missie 1: de wal wordt een dal (SPEC-P3-02 §12B)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Hoogteveld missie 1 gebouwd; ontwerpspanning tussen walstraal en vaste punten

## Kern
- De bouwer had het hoogteveld gebouwd (`EclipseAmbushTerrain.cpp`, pure functie `Hoogte(X,Y)`, 50.400 driehoeken, vijf tests) en haalde de spec-maten, maar het eerste frame na missiestart toonde één grondvlak zonder horizon of lucht.
- Hij legde drie vragen voor aan de ontwerper: wat gebeurt waar kamlijn en wal elkaar raken, waar de speler start en kijkt, en welke vaste camerastandpunten bij deze site horen.
- Besluit (in `SPEC-P3-02` §12B): geen van de drie opties. De grens is een dal, geen cirkel; de spanningen waren vijf in plaats van twee.

## Uitgewerkt
- Gemeten maten: engte -11,9 m, overlook +18,0 m boven wegvloer (21,1° depressiehoek), kam +33,5 m, beloopbaar reliëf 47,8 m, steilste aanmars 26,4°.
- Vijf vaste punten lagen buiten de walstraal: `Entry_Main` -24 m, `K0` -48 m, `K5` -15 m, `Site_Extraction` -109 m, `R5` -209 m. Alle 19 punten liggen binnen 185 m van de wegpolylijn, dus een cirkel van 280 m kan die weg niet bevatten.
- Ontdekt: het oorspronkelijke wandprofiel bereikte nooit een onbeloopbare helling, en de overlook kon de weg niet zien; beide met een Python-replica van `Hoogte()` doorgerekend en gecorrigeerd.
- De reviewcamera's in `AdvanceShotRig` (EclipseGameMode.cpp r3513) staan nog op districtcoördinaten en zitten deels onder de grond.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
