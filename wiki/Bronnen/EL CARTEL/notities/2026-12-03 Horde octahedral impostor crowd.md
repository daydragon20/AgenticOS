---
bron: https://github.com/sweriko/Horde
datum: 2026-12-03
thema: 4 Realistische mensen en menigtes op het web
soort: repo (three.js WebGPU-demo)
licentie: MIT (LICENSE in de repo, copyright-regel meenemen; herkomst van de meegeleverde figuren en textuur niet vermeld)
commercieel: ja (code); onbekend (de bijgeleverde assets)
tags: [el-cartel, bron]
---

## Wat het is
Een demo van menigtes met octahedral impostors in three.js met WebGPU en TSL: elke figuur wordt vooraf vanuit veel hoeken gerenderd in een atlas, en op afstand tekent de GPU alleen een plat vlak dat de juiste hoek uit die atlas kiest. De repo heeft een geanimeerde variant en een geïnstancede variant (`instanced-animated-octahedral.ts`, ongeveer 60 kB) plus een demo met Rapier-physics, een first-person- en een orbit-camera en een eigen teller voor draw calls en driehoeken. Gemaakt op 16 oktober 2025 (alle zes commits op één dag), 111 sterren, niet gearchiveerd, geen fork.

## Waarom waardevol voor EL CARTEL
- Een werkend voorbeeld van de grootste hefboom voor ver weg staande mensen: een menigte op een kade of strand vanuit een vliegtuig is bijna altijd "ver weg", en daar is een impostor veel goedkoper dan echte geometrie.
- Het bevat een eigen WebGPU-meting van draw calls en driehoeken per frame; die aanpak is te lenen voor onze eigen prestatiepoort.
- Samen met threeSBML laat het twee tegengestelde keuzes zien (impostor versus gebakken skelet met LOD), zodat je kunt meten welke bij vliegen op hoogte past.

## Hoe te gebruiken
MIT: lezen, overnemen en aanpassen mag. Maar de code is een demo, geen bibliotheek, en eist WebGPURenderer (three ^0.180). Als meetlat en voor ideeën, niet blind overzetten. De repo is klein genoeg om te klonen (de grootste bestanden zijn een 22 MB `merged.ktx2` en een 8,8 MB skybox), maar doe dat in een wegwerpmap en meet eerst de vrije ruimte.

## Links
- Repo: https://github.com/sweriko/Horde
- Verwant, met bibliotheekopzet: https://github.com/agargaro/octahedral-impostor

## Onzeker
- De README is drie regels en zegt "tooling to create the needed assets will be open sourced soon"; dat is sinds oktober 2025 niet gebeurd. De atlas is dus niet opnieuw te maken met eigen figuren zonder zelf een baker te schrijven.
- Ik heb de demo niet gedraaid en geen framerate gezien; er is geen livedemo-link of screenshot.
- Wie of wat er in de atlas zit (herkomst en licentie van de modellen en animaties) staat nergens; die assets niet hergebruiken.
- Een impostor oogt van dichtbij en bij schuin zonlicht plat; hoe dat bij een laag overvliegend toestel uitpakt is niet getest.
- 13 maanden stil, eenmalige dump van één persoon.
