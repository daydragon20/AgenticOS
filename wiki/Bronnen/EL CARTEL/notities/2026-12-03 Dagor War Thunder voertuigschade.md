---
bron: https://gaijinentertainment.github.io/DagorEngine/projects/wt/wt_designing_vehicle_deformations.html
datum: 2026-12-03
thema: Voertuigen in de browser (rijfysica, schade)
soort: techniek
licentie: docs staan in de DagorEngine-repo (BSD-3-Clause, LICENSE-bestand gelezen); de docspagina zelf toont alleen "(c) Gaijin Entertainment 2026" en geen aparte docs-licentie
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een handleiding uit de documentatie van Gaijins Dagor-engine (War Thunder) over hoe een kunstenaar voertuigschade maakt: eerst het model fijn genoeg verdelen, dan een vervormde versie bouwen, en het verschil als vertex-kleur op het heile model zetten. De engine kan zo bij een botsing de vervorming per punt afspelen. De pagina meldt "Last updated on Nov 07, 2026"; de repo heeft 3.012 sterren, laatste push 2026-11-07, niet gearchiveerd.

## Waarom waardevol voor EL CARTEL
- Geeft een complete, door een grote studio gebruikte pijplijn voor schade, geschikt als vergelijking met wat wij met vliegtuigen en boten kunnen doen: verdeel vervormbare delen met ongeveer elke 20 tot 30 cm een snede, houd het model onder 65.000 driehoeken, vorm grof met een FFD-modifier en werk bij met zachte selectie en ruis.
- Het vertex-kleurmasker is een heldere truc: een kleur per punt laat zien hoe sterk dat punt moet vervormen (levendig is veel, grijs weinig). Dat is een idee dat ook in een shader in de browser is na te bouwen.
- Losse onderdelen: deuren en breekbare delen apart maken, per bestand één vervormbaar object, glasscherven onder 100 houden, botsingsvormen uit dozen. Dat zijn harde plafonds om een eigen schadebudget tegen te meten.
- Dichtheden uit de handleiding (zwaar voertuig ongeveer 15.500, personenauto 5.000 tot 7.000) tonen hoe een studio massa per voertuigklasse kiest.

## Hoe te gebruiken
Als meetlat voor het ontwerp van schade en onderdelen: wat een studio per model laat maken. Niets overnemen: de tools zijn Dagor-specifiek (eigen Dagor-tools, .dag-bestanden) en de documentatie heeft geen eigen licentie. Maak een eigen browser-pijplijn; de BSD-3-engine kan wel gelezen worden voor het idee.

## Links
- Pagina: https://gaijinentertainment.github.io/DagorEngine/projects/wt/wt_designing_vehicle_deformations.html
- Repo: https://github.com/GaijinEntertainment/DagorEngine (bron van de docs onder `_docs/source/projects/wt/`)

## Onzeker
- De pijplijn werkt in Dagor en 3ds Max-achtige tooling; hoe ver het naar three.js vertaalt (vertex-schaduwer, geheugen op mobiel) is niet nagegaan.
- Het gaat over de kunstenaarsstap, niet over de botsingsberekening zelf of de prestaties in de engine.
- De waarden zijn voor War Thunder (tanks en voertuigen); voor vliegtuigen en boten hebben we geen cijfers.
- De docs-licentie is niet apart aangegeven; ik neem aan dat ze onder de repo-licentie vallen, maar dat staat er niet.
