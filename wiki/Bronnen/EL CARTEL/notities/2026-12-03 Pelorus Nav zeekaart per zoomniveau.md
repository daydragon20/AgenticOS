---
bron: https://github.com/garyo/pelorus-nav
datum: 2026-12-03
thema: 1 Kaart en minimap
soort: open-source app en documentatie (kaartstijl)
licentie: MIT (LICENSE.md gelezen). Een deel van de symbolen (ongeveer 85 van 718 S-52-symbolen) komt uit het project enc-tiles onder Apache 2.0, volgens het meegeleverde NOTICE-bestand.
commercieel: ja (met behoud van de licentieteksten; NOTICE meenemen als symbolen worden overgenomen)
tags: [el-cartel, bron]
---

## Wat het is
Een webgebaseerde zeekaartplotter (MapLibre GL JS, PMTiles, TypeScript) die officiële Amerikaanse zeekaartdata (NOAA S-57) omzet naar vectortegels en tekent met de internationale zeekaartsymbolen (S-52), in vier thema's: dag, schemering, nacht en e-ink. Eén ontwikkelaar, aangemaakt 5 maart 2026, laatste commit op `main` 1 december 2026 (de dag voor mijn controle). Er zijn ook app-versies voor iPhone en Android. De zoeker had README en code niet gelezen; ik wel, en de beweringen kloppen (MIT, vectortegels, zeekaartsymbolen, 10 sterren).

## Waarom waardevol voor EL CARTEL
- `docs/detail-levels.md` (door een script gegenereerd) toont per laagtype vanaf welk zoomniveau het zichtbaar wordt, voor vier detailstanden. Dat is precies "welke labels en iconen op welk zoomniveau" en een bruikbare matrix om eigen kaartlagen langs te leggen.
- Drie regels uit die doc zijn direct leerzaam: gevaarlijke obstakels claimen ruimte en dunnen zichzelf uit onder zoomniveau 13 (dichte groepen verstoppen elkaar niet), diepe dieptecijfers verschijnen pas bij inzoomen, en vuurtorenlichten met een kleine reikwijdte wachten tot zoomniveau 10. Een goede maat voor een eilandenkaart met ondiepten en vuurtorens.
- `tools/s57-pipeline/MULTI_SCALE.md` beschrijft vijf aanpakken die mislukten bij het combineren van kaartschalen (gaten, spookranden, L-vormige gaten). Eerlijk bewijs van wat misgaat bij overgangen tussen schaalniveaus.
- `docs/perf-findings.md` bevat metingen op een M1: een instellingswijziging bevroor de hoofddraad ongeveer 620 ms omdat de stijl 2436 lagen had; een stijl met alleen de actieve regio was ongeveer zes keer sneller (100 ms tegen 17 ms). Een les voor onze kaartlagen: niet alles tegelijk als aparte lagen laden.
- Dag-, schemer- en nachtthema's als echte stijlsets: bruikbaar als meetlat voor onze eigen kaart bij nacht (past bij het nachtthema 2).

## Hoe te gebruiken
MIT: lezen en leren mag, code of symbolen overnemen mag met de licentietekst (en het Apache-NOTICE bij de symbolen). Dit is een meetlat voor kaartontwerp en laagbeheer, niet te namaken: het is een navigatie-app voor echte zeeën, wij bouwen een spelkaart. De zeekaartsymbolen zelf passen waarschijnlijk niet bij de stijl van het spel; neem de regels (zoom, uitdunnen, thema's), niet de pictogrammen.

## Links
- Repo: https://github.com/garyo/pelorus-nav
- Detailniveaus: https://github.com/garyo/pelorus-nav/blob/main/docs/detail-levels.md
- Prestatiemetingen: https://github.com/garyo/pelorus-nav/blob/main/docs/perf-findings.md
- Meerdere schalen: https://github.com/garyo/pelorus-nav/blob/main/tools/s57-pipeline/MULTI_SCALE.md
- Live app: https://pelorus-nav.com/

## Onzeker
- Kleine repo met één auteur en 10 sterren; hoe lang het onderhouden blijft, is onbekend. De documentatie is wel concreet en gemeten, wat de gewone afkeur van kleine repo's zonder cijfers hier niet raakt.
- Prestatiecijfers zijn van één M1-machine, niet van zwakke laptops.
- De live app en de app-versies heb ik niet gebruikt; ik beoordeel de repo en de documenten.
- NOAA-data zijn voor de Amerikaanse kust; ons spel heeft eigen gegevens, dus het volgende is vooral de werkwijze, niet de data.
