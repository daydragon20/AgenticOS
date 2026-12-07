---
bron: claude-code
datum: 2026-09-06
titel: "Kies en schrijf de VOLGENDE opdracht in `phase0/DE_OPDRACHT.md`, uit *"
beurten: 12
id: d9e9194f
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Opdrachtgever kiest volgende opdracht uit mijlpaal 2 van het bouwplan ECLIPSE en schrijft DE_OPDRACHT.md."
---

# ECLIPSE: opdracht herschreven na een gemeten editorfout (449x)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Opdrachtgever kiest volgende opdracht uit mijlpaal 2 van het bouwplan ECLIPSE en schrijft DE_OPDRACHT.md.

## Kern
- De agent kreeg de taak de volgende opdracht uit mijlpaal 2 te kiezen. Hij koos een specular-stap voor de grond van M1.1 op basis van de grondzone-metingen.
- Tijdens het werk meldde de coordinator dat die metingen uit een kapotte editorstand kwamen: dezelfde kaart gaf na een verse `load_level` een grondwaarde die 449x hoger was (0,00158 tegen 0,71011).
- Gevolg: alle vijf "weerlegde assen" (diafragma, hemellicht, zon, GI, Mobility) waren weerlegd op een beeld dat niet de kaart was. De bias werd daarna gekalibreerd van -4,60 naar -7,70.
- De agent herschreef de opdracht: de ijkpoort op `kaartplaatsing.py foto` (verse `load_level`, twee schoten met herlaadbeurt, weigeren bij meer dan 0,10 stop). De specular-opdracht is als ingetrokken bewijsstuk gearchiveerd.

## Uitgewerkt
- Uitkomst na kalibratie: grond_lin 0,0585 (KADER-1) en 0,0849 (KADER-2) tegen elite-doelbeeld 0,0579; zwart 0,16% en 0,09%.
- De sessie van die dag had als stand: `M1_1_FoundryOverpass` bleek een nachtscene te zijn gedragen door 22 puntlampen (9000 cd, straal 1500), met een zon die 3% van het beeld droeg.
- Het gereedschapsdefect (een `CaptureViewport` kan 450x verkeerd renderen zonder dat iets rood wordt) hoort in `GEREEDSCHAP.md`.
- Nog open: de zon staat op 2000 terwijl het ijkpunt op 4 staat, eigen stap.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
