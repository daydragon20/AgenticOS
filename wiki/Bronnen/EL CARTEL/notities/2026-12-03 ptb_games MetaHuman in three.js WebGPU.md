---
bron: https://x.com/ptb_games/status/2128087661349085476
datum: 2026-12-03
thema: 4 Realistische mensen en menigtes op het web
soort: referentie (korte video van een oud experiment, geen code)
licentie: post en video alle rechten voorbehouden; MetaHuman-assets zelf vallen sinds UE 5.6 onder de Unreal Engine EULA en mogen volgens Epic ook buiten Unreal gebruikt worden
commercieel: MetaHumans gratis onder $1 miljoen omzet (Unreal-voorwaarden); de video van Pavel niet
tags: [el-cartel, bron]
---

## Wat het is
Een post van Pavel (@ptb_games, solo-gamedev die met AI en three.js werkt, ongeveer 800 volgers) van 2 december 2026. Hij toont een video van ongeveer 9 seconden: een MetaHuman-hoofd (vrouw, kaal, profiel, mond die beweegt) in close-up, met een lil-gui-instellingenpaneel ernaast. Volgens de post draait het in de browser met three.js en WebGPU. Hij noemt het zelf "een van mijn oude experimenten". Er is geen demo-link, geen repo en geen uitleg van de techniek.

## Waarom waardevol voor EL CARTEL
- Een beeld-lat voor personagekwaliteit: zo goed kan een huid- en gezichtsrender in three.js eruitzien als het bronmodel goed is. Onze NPC's kunnen hiermee vergeleken worden in een close-up (cutscène, dialoog, garage).
- De licentievraag is de echte vondst. Sinds MetaHuman 5.6 (juni 2025) vallen MetaHuman Creator en Animator onder de gewone Unreal Engine EULA. Epic zegt op de licentiepagina dat MetaHumans met elke engine of creatieve software gebruikt mogen worden; vakpers (DigitalProduction, 5 juni 2025) meldt dat afgewerkte personages als "niet-engine-product" gelden, zonder 5 %-royalty in een andere engine, gratis onder $1 miljoen omzet, en niet bruikbaar als AI-trainingsdata. Omdat EL CARTEL al Unreal in de keten heeft, is een MetaHuman uit Unreal naar glTF voor three.js dus juridisch geen doodlopende weg meer.

## Hoe te gebruiken
Als meetlat voor een close-up van één personage, niet als bouwplan. Een open wereld met veel NPC's kan geen MetaHuman-gezichten op volle kwaliteit dragen: denk aan één held of één gesprekspartner in beeld, met LOD of impostors voor de rest (zie de notities over InstancedMesh2, Horde en animatietexturen). Leg bij een eigen proef vast: driehoeken, texturgeheugen, fps op een zwakke laptop, en zet een screenshot naast deze video. Haar (groom) en de subsurface-huid van Unreal gaan niet vanzelf mee naar glTF; reken op eigen shaders.

## Links
- Post: https://x.com/ptb_games/status/2128087661349085476
- Licentie MetaHuman (officieel, vraagt soms inloggen): https://www.metahuman.com/license
- Vakpers over de licentiewissel: https://digitalproduction.com/2025/06/05/metahumans-graduate-ready-for-unity-godot-and-the-fab-cash-register/
- Unreal-EULA-update van 29 oktober 2026 (AI-training naar keuze): https://www.unrealengine.com/ue-devs-can-now-choose-to-train-ai-models-on-their-projects
- Verwant, al in de notities: MPFB2 realistische mensen, TalkingHead lipsync

## Foto's
![[kijkers/beelden/x-2128087661349085476.jpg]]

## Onzeker
- Niets aan de techniek is te controleren: geen fps, geen hardware, geen polycount, geen code. Het kan een zwaar, statisch kijkerscenario zijn dat in een game niet houdbaar is.
- Of het WebGPU-pad echt gebruikt werd, staat alleen in de hashtags.
- De officiële licentiepagina van Epic kon ik niet zelf openen (doorverwijzing naar inloggen); de licentiezinnen komen uit zoekresultaten en uit DigitalProduction. Oudere forumdraden zeggen nog "alleen Unreal". Lees de EULA zelf voor iets gepubliceerd wordt.
- Ik heb alleen de screenshot gezien, niet de video.
