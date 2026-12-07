---
bron: https://github.com/jrouwe/JoltPhysics.js
datum: 2026-12-03
thema: Voertuigen (auto's en boten)
soort: bibliotheek
licentie: MIT (GitHub en package.json; Jolt zelf is ook MIT)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
De WebAssembly-versie van Jolt Physics, de physics-engine van Jorrit Rouwé die ook in grote games gebruikt wordt (o.a. Horizon Forbidden West). npm-pakket `jolt-physics`, versie 1.1.2 van 2026-11-21, 592 sterren, actief. Er zijn varianten met en zonder multithreading en een optie voor dubbele precisie voor werelden van meer dan een paar km. De voorbeelden draaien met three.js in de browser; twee ervan zijn voor ons relevant:
- `vehicle_wheeled.html`: een auto via `VehicleConstraint` en `WheeledVehicleController`, met motorkoppel, koppeling, differentiëlen voor en achter (met limited slip), anti-rolstangen, vering per wiel en een aanpasbare bandenwrijving.
- `buoyancy.html`: drijvende lichamen via `ApplyBuoyancyImpulse`, met stilstaand en stromend water, drijfvermogen en lineaire en hoekweerstand.

## Waarom waardevol voor EL CARTEL
- Auto's en boten op één engine, met echte aandrijflijn in plaats van alleen een raycast-wiel. Dat is de lat om onze rijfysica tegen af te zetten, naast de Rapier-notitie (DynamicRayCastVehicleController) en Trigger Rally.
- Boten zijn bij ons kern (archipel). `ApplyBuoyancyImpulse` neemt per stap een wateroppervlak (punt en normaal) en een stroomsnelheid; zo kan een boot op golven drijven als we de golfhoogte onder de boot doorgeven.
- Dubbele precisie is relevant voor een grote open wereld met vliegtuigen.

## Hoe te gebruiken
MIT: mag in het spel, ook commercieel. Gebruik de demo's als meetlat voor rijgevoel en stabiliteit (rijdt hij over een helling zonder te stuiteren, kantelt hij geloofwaardig) en meet in onze eigen scène de physics-tijd per frame. Let op: alles wat je met `new Jolt.X` maakt, moet je zelf opruimen met `Jolt.destroy`, anders lekt geheugen; de voorbeelden doen dat zelf niet. Niet de demo's namaken.

Ook bekeken maar afgewezen voor EL CARTEL: `soft/soft_body.html` (een doek met vastgepinde hoeken); zie het keuringsverslag.

## Links
- Repo: https://github.com/jrouwe/JoltPhysics.js
- Demo-overzicht: https://jrouwe.github.io/JoltPhysics.js/
- Auto-demo: https://jrouwe.github.io/JoltPhysics.js/vehicle_wheeled.html
- Code auto: https://github.com/jrouwe/JoltPhysics.js/blob/main/Examples/vehicle_wheeled.html
- Drijf-demo: https://jrouwe.github.io/JoltPhysics.js/buoyancy.html
- Code drijven: https://github.com/jrouwe/JoltPhysics.js/blob/main/Examples/buoyancy.html
- Jolt (C++): https://github.com/jrouwe/JoltPhysics

## Onzeker
- De README geeft geen prestatiecijfers of bundelgrootte; zelf niet gemeten. Een WASM-engine is groter dan een eigen raycast-auto.
- Het drijfvoorbeeld gebruikt een plat wateroppervlak en een bal; drijven op een golvende zee moet zelf gekoppeld worden, en of dat stabiel blijft is niet getest.
- De voorbeelden gebruiken een oude three.min.js (bestand uit 2022); dat zegt niets over de physics, maar de demo-code is geen moderne three.js-stijl.
- Multithreading vraagt cross-origin isolation (COOP/COEP-headers) op de host; niet nagekeken voor onze hosting.
