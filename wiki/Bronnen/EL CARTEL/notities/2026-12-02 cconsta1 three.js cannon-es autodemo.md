---
bron: https://github.com/cconsta1/threejs_car_demo
datum: 2026-12-02
thema: Voertuigen in de browser
soort: voorbeeld
licentie: code MIT; het automodel is CC BY 4.0 (Mateusz Woliński, via Sketchfab, naamsvermelding vereist); vloertextuur van 3dtextures.me
commercieel: ja (code); model alleen met naamsvermelding
tags: [el-cartel, bron]
---

## Wat het is
Een kleine, actief bijgewerkte demo van een vintage racewagen met echte fysica in de browser: three.js (r187) plus cannon-es, met een volgcamera, sky-shader en omgevingsreflectie. De auto is een cannon-es `RigidVehicle` (chassis als doos, vier cilinderwielen met scharnieren; achterwielen aandrijving, voorwielen sturen).

## Waarom waardevol voor EL CARTEL
- Laat zien hoe je met weinig code een voertuig laat rijden en het GLTF-model aan het fysica-lichaam koppelt (meshes nemen elk frame positie en rotatie van de bodies over).
- Een concreet, klein trucje voor stuurgevoel: de stuurhoek wordt kleiner naarmate de snelheid stijgt, zodat de zijwaartse versnelling onder een grens blijft en de auto niet omrolt. Het zwaartepunt ligt laag. Dat is direct een meetpunt voor elk voertuig in het spel (jeep, boot, vliegtuig op de grond).
- Chase-camera die naar een punt achter de auto toe glijdt, als referentie voor onze volgcamera.
- Recente commits (29 november 2026) en `three r187`: gebruikt dezelfde three.js-versie als de ClusteredLighting-addon, dus makkelijk samen te proberen.

## Hoe te gebruiken
Code MIT: mag gelezen en hergebruikt worden. Het is een meetlat voor "hoe voelt een simpele voertuigfysica zonder raycasts", niet een mal voor ons voertuigmodel. Het automodel niet meenemen zonder CC BY-vermelding. Voor een groot open-wereldspel is een raycast-voertuig (zie notitie Rapier) meer geschikt dan een `RigidVehicle`.

## Links
- Repo: https://github.com/cconsta1/threejs_car_demo
- Demo: https://threejs-car-demo.vercel.app/
- cannon-es: https://pmndrs.github.io/cannon-es/docs/index.html

## Onzeker
- Alleen README en repo-metadata gelezen; de demo zelf niet gespeeld en geen frametijd gemeten.
- Het is een one-man-demo met 20 sterren; de stuurlogica is eenvoudig en niet onafhankelijk getoetst.
- cannon-es zelf heeft sinds januari 2024 geen push gehad (onderhoud gestagneerd). Voor een lange bouw is een actief onderhouden engine (Rapier) veiliger.
- De README bevat een PayPal-donatielink van de maker; irrelevant, niet gebruiken.
