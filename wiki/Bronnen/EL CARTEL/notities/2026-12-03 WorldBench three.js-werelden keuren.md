---
bron: https://github.com/KrishBakshi/worldbench
datum: 2026-12-03
thema: 6 AI-agents die games bouwen (keuring)
soort: benchmark en werkwijze
licentie: code MIT (LICENSE-bestand aanwezig); paper CC BY 4.0
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een benchmark (met paper op arXiv, 7 oktober 2026) die meet of een door een taalmodel gebouwde three.js-wereld echt werkt. Een model krijgt één beschrijving van een zwevend voxel-eiland met tien biomen, weer, dag-nacht en seizoenen, en levert één HTML-bestand. Dat wordt in headless Chromium gedraaid met vaste willekeur en vastgezette klok, en gekeurd op ongeveer 200 rubriekpunten (280 punten totaal).

## Waarom waardevol voor EL CARTEL
Niet de voxelstijl telt, wel de keurmethode; die sluit bijna één op één aan bij de werkregels (bewijs, blind keuren, mutanten):
- Elke bewering "de code bouwt dit" moet een citaat uit de bron zijn dat letterlijk wordt nagekeken; een verzonnen citaat levert niets op.
- Twee getuigen per punt: de code en een beeld van de draaiende wereld.
- Beweging en dag-nacht worden gemeten uit pixels (frameverschil, helderheid, kleur) in plaats van aan een beeldmodel gevraagd.
- Een mutatietest (functies bewust weghalen) toonde dat alleen naar de code kijken vier van vijf verwijderde functies toch volle punten gaf; in 32% van de punten waren code en beeld het oneens.
- Een vroege versie telde trefwoorden en werd gefopt door een bestand met alleen trefwoorden: een nuttige les voor elke eigen poort.

## Hoe te gebruiken
- MIT: de harnas-code mag hergebruikt worden. Als meetlat en voorbeeld voor een eigen keurpoort van EL CARTEL (vaste seed, vastgezette tijd, vaste camerastandpunten, pixelmetingen voor wolken, water en lichten), niet als nabouw.
- De rubriek en het voxelthema zelf zijn niet relevant.

## Links
- Repo: https://github.com/KrishBakshi/worldbench
- Paper: https://arxiv.org/abs/2610.10622
- Website: https://worldbench.krishbakshi.com
- Dataset en Space op Hugging Face (gelinkt in de README)

## Onzeker
- Klein project: 7 sterren, één auteur, één paper; nog niet onafhankelijk herhaald.
- De arXiv-pagina geeft geen scores per model, alleen de mutatietest in totalen (van 5,44 naar 3,55 behouden punten op 7,11).
- De keuring gebruikt zelf taal- en beeldmodellen; kosten per run zijn niet nagekeken.
- Niet gedraaid of getest.
