---
bron: https://discourse.threejs.org/t/webgpurenderer-2x-slower-cpu-and-5-10x-slower-first-frame-than-webglrenderer-on-many-mesh-scenes-r183-same-on-both-backends/91904
datum: 2026-12-03
thema: 9 Prestaties op zwakke laptops
soort: techniek (forummeting met reproductie)
licentie: forumpost, geen licentie; alleen de feiten gebruiken
commercieel: ja (feiten en meetopzet; geen tekst overnemen)
tags: [el-cartel, bron]
---

## Wat het is
Een meting op het three.js-forum (29-05-2026, r183): dezelfde scène met 4.000 losse meshes (ongeveer 8 miljoen driehoeken, 200 gedeelde geometrieën, één eenvoudig materiaal), alleen de renderer verschilt. WebGLRenderer: 4,5 ms CPU per frame en 32 ms voor het eerste frame. WebGPURenderer met WebGPU: 9,7 ms en 167 ms. WebGPURenderer met de WebGL2-terugval: 10,3 ms en 344 ms. Er is een CodePen om het na te doen.

## Waarom waardevol voor EL CARTEL
- Dit raakt de keuze van de renderer voor schoollaptops. Op een zwakke CPU telt elke ms per draw call, en het verschil groeit met het aantal losse meshes (de auteur meldt een grotere kloof bij 9.000).
- Belangrijk: de WebGL2-terugval van WebGPURenderer is níét even snel als de klassieke WebGLRenderer. Wie WebGPURenderer kiest "omdat het terugvalt", betaalt op een laptop zonder WebGPU dus twee keer.
- De oorzaak is bekend en nog open: three.js-issue #30560 ("Current UBO system has severe performance issues with many render items"), open sinds februari 2025, laatste reactie 15-09-2026 met een r186-meting van +31% CPU voor de WebGL2-terugval (2,88 tegen 2,20 ms).
- Het lange eerste frame (shader-compilatie) is relevant voor laadtijd en haperen bij het binnenvliegen van een nieuw eiland.

## Hoe te gebruiken
Als meetlat en als reden om op een schoollaptop zelf te meten: draai dezelfde EL CARTEL-scène met beide renderers voor een keuze valt. Houd het aantal losse meshes laag (instancing, samenvoegen), wat met beide renderers helpt. Geen tekst of code overnemen; de CodePen is van de auteur.

## Links
- Forumdraad: https://discourse.threejs.org/t/webgpurenderer-2x-slower-cpu-and-5-10x-slower-first-frame-than-webglrenderer-on-many-mesh-scenes-r183-same-on-both-backends/91904
- Reproductie: https://codepen.io/S-bastien-GOUBIER/pen/bNBaEor
- Issue: https://github.com/mrdoob/three.js/issues/30560

## Onzeker
- Gemeten op een RTX 4090-laptop met Chrome 148, niet op een schoollaptop. De verhouding kan op een zwakke CPU anders uitvallen.
- r183; in r186 is de kloof volgens het issue kleiner maar nog aanwezig. Een nieuwere versie kan het verhelpen; dat moet opnieuw gemeten worden.
- Geen antwoord van een three.js-onderhouder in de draad.
- Een extreme testscène (alle meshes los, geen culling); een echt spel met instancing merkt minder.
