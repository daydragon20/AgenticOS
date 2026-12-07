---
bron: https://github.com/Domenicobrz/R3F-in-practice/tree/main/car-physics
melding: https://www.youtube.com/watch?v=wHw3Gh0IhNc ; https://x.com/charliejhills/status/2128475503409693158 (tien gratis repos voor gamedev, daarin Jolt Physics)
aanvulling: https://github.com/jrouwe/JoltPhysics.js ; https://github.com/pmndrs/cannon-es ; https://rapier.rs/javascript3d/classes/DynamicRayCastVehicleController.html
datum: 2026-12-03
thema: rijden in een three.js-spel, welke fysica-motor
soort: voorbeeldrepo (auto met raycast-wielen) en een vergelijking van fysica-bibliotheken
licentie: R3F-in-practice: geen licentie (GitHub-API: license null, dus alle rechten voorbehouden); automodel "Low Poly Car Muscle Car 2" van "the 86 guy" op Sketchfab, CC BY 4.0 en downloadbaar; cannon-es MIT; JoltPhysics.js MIT; Rapier niet nagekeken
commercieel: de repo niet kopiëren (geen licentie); het automodel ja met naamsvermelding; cannon-es en Jolt ja (MIT)
tags: [el-cartel, bron]
---

# Auto-fysica in three.js: wat de voorbeeldrepo laat zien en welke motor je dan kiest

## Wat het is
**De voorbeeldrepo (video van Domenico Brz).** `car-physics` zit in `R3F-in-practice` (245 sterren, "een verzameling eenvoudige R3F-projecten"). Het is een React-app met `@react-three/cannon` 6.4.0, three 0.145.0 en react-three-fiber 8.8.10, met `credits.txt` voor het model. De laatste push naar de repo was **5 januari 2023**, dus het is oude stof. De README is de standaardtekst van Create React App; geen licentiebestand. De video heb ik niet gezien (geen transcript) en de demo-pagina gaf geen tekst.

**Is cannon.js nog een goede keuze?** Het origineel (schteppe/cannon.js) is oud. Het voortgezette `cannon-es` (pmndrs) noemt zichzelf een onderhouden fork, MIT, zonder gebonden bouwstap, met typen en tree-shaking; 1.481 commits en 54 open issues. Een samenvatting uit de zoekresultaten uit de three.js-handleiding zegt dat het "waarschijnlijk niet meer onderhouden wordt", en een forumreactie zegt dat grote problemen een herschrijving vragen. De bronnen spreken elkaar tegen; ik heb de commit-datum van cannon-es niet kunnen zien.

**De alternatieven:**
- **Rapier** (`@dimforge/rapier3d`): heeft een `DynamicRayCastVehicleController` in de JavaScript-API. Volgens een vergelijking sneller en actiever (v0.30 in 2025). Een three.js-forumbericht toont een arcade-racer met Rapier-raycastvoertuigen (nog geen minimaal voorbeeld).
- **Jolt Physics** (JoltPhysics.js, MIT, 592 sterren, npm `jolt-physics`, zeven smaken inclusief WASM): de demo's omvatten een wielvoertuig, motor en tank. three.js heeft in zijn eigen addons een `JoltPhysics`-koppeling (documentatie op threejs.org). Ik vond geen three.js-voorbeeld met voertuigbesturing.
- De Charlie Hills-lijst bevat naast Jolt vooral C++- en Rust-motoren (Godot, O3DE, Bevy, EnTT, Dear ImGui, Tracy) en Unity-MCP; die zijn voor een three.js-spel niet bruikbaar. Of "PhysX is nu open source", "Godot kreeg 2.200 sterren deze maand" en dat Jolt in grote games zit, heb ik niet nagegaan.

## Waarom waardevol
- EL CARTEL heeft rijden. Het is de vraag welke motor het wielvoertuig levert en hoe je dat controleert, niet hoe de demo er uitziet.
- Dit geeft een keuze met de feiten ernaast: cannon-es (klein, eenvoudig, onzeker onderhoud) tegen Rapier of Jolt (actiever, voertuigbesturing aanwezig).

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor een auto:** raycast-wielen met veerkracht en demping; eisen die getest worden: de auto blijft op terrein met hellingen, kantelt niet bij hoge snelheid in een bocht, en rijdt op een vaste tijdstap onafhankelijk van de beeldsnelheid. Dat is een test, geen oordeel.
- **Kiezen:** eerst een proef van één bouwer met Rapier of Jolt, niet met cannon-es als er geen reden is. Meet de rekentijd per frame op Nathans pc voor één auto op het eilandterrein. Kies na de meting. Hier is niets gemeten.
- **Boten en vliegtuigen:** deze motoren leveren geen drijfkracht of lift; die moet je zelf schrijven en testen.
- De voorbeeldrepo niet kopiëren (geen licentie). Het automodel mag met naamsvermelding aan "the 86 guy", maar het is low-poly en past waarschijnlijk niet bij de stijl.
- Niets installeren.

## Links
- Video: https://www.youtube.com/watch?v=wHw3Gh0IhNc
- Repo: https://github.com/Domenicobrz/R3F-in-practice/tree/main/car-physics
- Demo: https://domenicobrz.github.io/youtube/r3f/car-physics/
- Automodel: https://sketchfab.com/3d-models/low-poly-car-muscle-car-2-ac23acdb0bd54ab38ea72008f3312861
- cannon-es: https://github.com/pmndrs/cannon-es
- JoltPhysics.js: https://github.com/jrouwe/JoltPhysics.js
- Rapier vehicle controller: https://rapier.rs/javascript3d/classes/DynamicRayCastVehicleController.html
- three.js-handleiding over fysica: https://threejs.org/manual/en/physics
- Lijst van Charlie Hills: https://x.com/charliejhills/status/2128475503409693158

## Foto's
Geen.

## Onzeker
- De video en de demo zijn niet bekeken; wat de makers uitleggen, weet ik niet.
- Of cannon-es in 2026 nog onderhouden wordt, is niet vastgesteld. De sterkte van Rapier en Jolt komt uit vergelijkingspagina's, niet uit eigen meting.
- Rapier-licentie en de laatste Jolt-release niet nagekeken. Een werkend Jolt-voertuig in three.js is niet gezien.
- Niets gedraaid.
