---
bron: https://rapier.rs/javascript3d/classes/DynamicRayCastVehicleController.html
datum: 2026-12-02
thema: Voertuigen in de browser
soort: techniek
licentie: Apache-2.0 (Rapier, gecontroleerd via GitHub)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
De API-pagina van de raycast-voertuigcontroller in Rapier (physics-engine in Rust, met JS/TS-bindings, `@dimforge/rapier3d`). Je geeft een chassis-lichaam en voegt per wiel aanslagpunt, veerrichting, as, rustlengte en straal toe; `updateVehicle(dt)` rekent veer-, motor- en remkracht uit en schrijft ze in de chassissnelheid.

## Waarom waardevol voor EL CARTEL
- Volledige, bekende wielopzet voor grondvoertuigen op eilanden: per wiel instelbaar veerstijfheid, rustlengte, maximale veerweg, demping (compressie en relaxatie), wrijvingsslip, zijwaartse wrijving, motorkracht, sturing en rem.
- Per wiel uitleesbaar of het contact heeft, het contactpunt en de normaal, de veerlengte en veerkracht: precies wat nodig is voor stofwolken, geluid en terrein-afhankelijk gedrag (strand, gras, steen).
- De filters (`filterFlags`, `filterGroups`, `filterPredicate`) laten de wielstralen alleen op gekozen colliders botsen, handig voor een groot terrein waar water en terrein anders behandeld worden.
- Onderhouden: Rapier staat nu in één monorepo (`dimforge/rapier`, 6.164 sterren, push 2026-11-01); de JS-repo is op 2026-07-12 daarin samengevoegd (`bindings/typescript/src.ts/control/ray_cast_vehicle_controller.ts`).
- Het Rust-voorbeeld `examples3d/vehicle_controller3.rs` laat een volledige opzet zien om tegen onze eigen opzet te leggen.

## Hoe te gebruiken
Apache-2.0: bibliotheek mag direct in het spel, met behoud van licentie- en kennisgevingsteksten. De klasse is een bouwsteen; het rijgevoel (afstelling) is eigen werk. Geen automodel of afstelling kopiëren: het is een meetlat voor "wat moet er per wiel instelbaar zijn".

## Links
- API: https://rapier.rs/javascript3d/classes/DynamicRayCastVehicleController.html
- Repo (nu): https://github.com/dimforge/rapier (map `bindings/typescript`); oude JS-repo https://github.com/dimforge/rapier.js (gearchiveerd naar monorepo)
- Voorbeeld in Rust: https://github.com/dimforge/rapier/blob/master/examples3d/vehicle_controller3.rs
- Pakket: `@dimforge/rapier3d` (jsDelivr toont versie 0.19.3; recentere versie niet nagegaan)

## Onzeker
- De pagina toont geen versienummer; of de API in de nieuwste release dezelfde is, is niet gecontroleerd.
- Ik heb geen werkend three.js-voorbeeld met deze controller gevonden (een aframe-demo van een derde en forumposts bestaan, niet door mij bekeken). Een officieel three.js-voorbeeld ontbreekt.
- De documentatie zelf is dun (een Rapier-issue zegt dat de controller niet op de site is uitgelegd); de afstelling moet dus uit proeven komen.
- Dit is een voertuig-op-grond-controller; geen boten (drijfkracht) of vliegtuigen. Dat valt buiten wat de bron biedt.
- Rapier-WASM voegt een bundelgrootte en laadtijd toe; niet gemeten.
