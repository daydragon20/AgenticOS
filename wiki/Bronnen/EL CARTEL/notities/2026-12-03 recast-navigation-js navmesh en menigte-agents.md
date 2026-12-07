---
bron: https://github.com/isaac-mason/recast-navigation-js
datum: 2026-12-03
bron-datum: laatste release recast-navigation@0.44.0 op 2026-10-30; laatste commit op main 2026-10-30
thema: 4 Realistische mensen en menigtes
soort: bibliotheek (WebAssembly-port van Recast en Detour, met three.js-koppeling)
licentie: MIT (LICENSE-bestand, copyright 2025 Isaac Mason); het onderliggende Recast/Detour is zlib
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een WebAssembly-port van Recast (navmesh bouwen uit een 3D-model) en Detour (padzoeken, ruimtelijke vragen en een menigte-simulatie met lokaal uitwijken). Je kunt een navmesh bij het laden genereren, offline bakken en inladen, of alleen genereren en als glTF exporteren. Er is een officiële three.js-koppeling (`@recast-navigation/three`), een crowd-API (`Crowd`, `addAgent`, vaste tijdstap met interpolatie), tijdelijke obstakels via TileCache en een aparte site om een navmesh uit een model te maken. Gecontroleerd bij de bron: 446 sterren op 2026-12-03, niet gearchiveerd, actief onderhouden. De README noemt zelf ook `navcat`, een zuiver-JavaScript alternatief van dezelfde auteur (MIT, 311 sterren, commit van 2 december 2026).

## Waarom waardevol voor EL CARTEL
- Menigtes die niet door elkaar of door muren lopen zijn het verschil tussen "poppetjes die ronddwalen" en een haven of markt die leeft. De bestaande notities gaan over het tekenen van menigtes ([[2026-12-03 Horde octahedral impostor crowd]], [[2026-12-03 Render-Crowd-Of-Animated-Characters animatietextuur]]); dit is het ontbrekende deel: waar lopen ze en hoe wijken ze voor elkaar uit. [[2026-12-03 Yuka game-AI voor three.js]] noemt een navmesh, maar Yuka's uitwijkgedrag is steering, geen Detour-crowd.
- Bakken uit de echte havenmodellen (Blender-gebouwen, kades, trappen) geeft een loopvlak dat bij de geometrie past, met helling- en stapgrenzen per agent.
- De pijplijn past bij de keten uit [[2026-12-03 glTF-Validator als asset-poort]]: een navmesh als glTF is een gewone asset die je kunt keuren.

## Hoe te gebruiken
- MIT: vrij te gebruiken, ook commercieel; zlib van Recast vraagt alleen een vermelding in de broncode. Als bibliotheek in het spel, niet als mal.
- Bak het navmesh offline per eiland of per haven (statisch), laad het in en laat een beperkt aantal agents (tientallen, niet duizenden) het echte gedrag doen; de menigte op afstand blijft een goedkope animatie langs vaste routes.
- Voor een klein pakket: de README zegt dat de WASM-bestandsgrootte een afweging is en noemt `navcat` als pure-JS keuze. Meet de bundelgrootte voor je kiest.
- Alleen voor lopen op oppervlakken. Voor vliegende of varende agents (vliegtuigen, boten) is het niet bedoeld; daar blijft [[2026-12-03 ngraph.path A-ster padzoeker]] of eigen sturing het antwoord.

## Links
- Repo: https://github.com/isaac-mason/recast-navigation-js
- Voorbeelden (crowd, obstakels, three-pathfinding): https://recast-navigation-js.isaacmason.com
- NavMesh-generator: https://navmesh.isaacmason.com/
- Alternatief: https://github.com/isaac-mason/navcat

## Onzeker
- Ik heb niets uitgevoerd en geen metingen gezien: de README noemt geen maximum aantal agents of frametijden. Of een Detour-crowd op een zwakke laptop met 50+ agents op 60 fps blijft, moet gemeten worden.
- Detour-crowd is CPU-werk in WASM; hoeveel er op een eiland met veel gebouwen past, hangt af van het navmesh.
- De exacte WASM-bestandsgrootte staat niet in de README; niet nagekeken.
