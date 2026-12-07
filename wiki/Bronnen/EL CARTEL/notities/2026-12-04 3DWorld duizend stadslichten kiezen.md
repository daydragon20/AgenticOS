---
bron: https://github.com/fegennari/3DWorld
datum: 2026-12-04
thema: 2 Duizenden lichten en nacht
soort: repo + techniek
licentie: GPL-3.0 (LICENSE-bestand in de repo)
commercieel: nee (code is GPL; het idee mag wel als meetlat)
tags: [el-cartel, bron]
---

## Wat het is
3DWorld is een procedurele game-engine in C++ en OpenGL van Frank Gennari, al jaren in ontwikkeling (1.456 sterren, laatste code-commit 3 december 2026). In de devlog van 10 april 2018 legt hij uit hoe een procedurele stad met duizenden straatlampen en koplampen 's nachts verlicht wordt, terwijl er maar een beperkt aantal dynamische lichten tegelijk kan branden.

## Waarom waardevol voor EL CARTEL
- Volgens de post: vier straatlampen per blok (spots van 180 graden naar beneden), twee koplampen per auto, en daarvan worden alleen de paar honderd invloedrijkste aangezet: lichten in het zichtveld, gesorteerd op straal en afstand, met een plafond van 1.024.
- In de code nagekeken (`src/city_gen.cpp`): `filter_dlights_to` berekent per licht een effectieve helderheid vanaf de camera, sorteert gedeeltelijk en houdt de beste `max_lights` (standaard 1.024 in `scene_config/config_city.txt`). Komen er meer dan vier keer zoveel lichten binnen, dan krimpt de lichtstraal de volgende frame met factor 0,95. Een eenvoudige zelfregelende rem.
- Dat vult de bestaande notitie over three.js ClusteredLighting aan: die addon heeft ook een plafond van 1.024 lichten, maar zegt niet welke 1.024 je uit de duizenden kiest. Dit is dat ontbrekende stuk.
- Occlusie voor auto's: vier stralen van de bovenhoeken naar de camera; raken ze allemaal hetzelfde gebouw, dan wordt de auto overgeslagen. In de stad ging het van 50-60 naar 80-90 fps (gemeten door de auteur in 2018, op zijn eigen pc).

## Hoe te gebruiken
GPL: geen code overnemen in het spel. Het recept (effectieve helderheid, gedeeltelijk sorteren, plafond, straal laten krimpen bij overvloed) is een meetlat voor ons eigen lichtbudget boven verlichte eilanden. Toets: hoeveel lichten staan er in onze wereld, hoeveel krijgt de GPU per frame, en wie kiest ze?

## Links
- Repo: https://github.com/fegennari/3DWorld
- Code: https://github.com/fegennari/3DWorld/blob/master/src/city_gen.cpp (`filter_dlights_to`, `clamp_to_max_lights`)
- Devlog: https://3dworldgen.blogspot.com/2018/04/procedural-city-update-lights-and.html
- Verwant: [[2026-12-02 three.js ClusteredLighting addon]], [[2026-12-03 three-cluster-lights]], [[2026-12-03 Procedural Tokyo lamplichtkaart]], [[2026-12-03 world-explorer nachtlicht en kwaliteitsregelaar]]

## Onzeker
- De fps-getallen zijn van 2018, op onbekende hardware, en gaan over occlusie van auto's, niet over de lichtselectie zelf.
- Hoe `calc_lights_efective_brightness` precies weegt, heb ik niet gelezen; alleen dat erop gesorteerd wordt.
- Desktop-OpenGL; in een browser ligt het haalbare aantal lichten mogelijk lager. Niet uitgevoerd.
