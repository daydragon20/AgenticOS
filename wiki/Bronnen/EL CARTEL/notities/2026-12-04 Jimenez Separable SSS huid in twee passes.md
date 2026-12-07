---
bron: https://github.com/iryoku/separable-sss
datum: 2026-12-04
thema: 4 Realistische mensen en menigtes op het web
soort: shadercode plus DX10-demo (klassieker, 2012)
licentie: BSD-2-achtig (LICENSE.txt, copyright 2011-2012 Jorge Jimenez en Diego Gutierrez); bij verspreiding in binaire vorm moet de zin "Uses Separable SSS. Copyright (C) 2011 by Jorge Jimenez and Diego Gutierrez." in de documentatie
commercieel: ja (met die vermelding)
tags: [el-cartel, bron]
---

## Wat het is
De referentie-implementatie van Separable Subsurface Scattering van Jorge Jimenez en Diego Gutierrez: huid die er zacht en doorschijnend uitziet, berekend als nabewerking op het scherm in twee passes (eerst horizontaal, dan verticaal). Het bestand `SeparableSSS.h` bevat twee delen: een vervagingsfilter voor de reflectie van de huid en een transmissiefunctie voor dunne delen zoals oren en neusvleugels. De laatste code-commit is van juni 2012. Het is een klassieker: de techniek is breed overgenomen in game-engines.

## Waarom waardevol voor EL CARTEL
- **three.js heeft dit niet.** Gecontroleerd in de three.js-repo: `SubsurfaceScatteringShader.js` is een Phong-shader voor doorschijnendheid, geen schermvervaging van de huid. En `SSSNode.js` in de TSL-nabewerking betekent *Screen-Space Shadows* (contactschaduwen), geen subsurface scattering. Een agent die op de naam afgaat, kiest het verkeerde.
- Huid zonder subsurface ziet eruit als plastic of was. Voor close-ups (dialoog, cutscène) is dit het verschil tussen een pop en een mens. Het sluit aan bij [[2026-12-03 ptb_games MetaHuman in three.js WebGPU]], waar al staat dat de SSS-huid niet vanzelf meekomt naar glTF.
- De helptekst van de demo is een kleine les in huid, en die geldt ook buiten deze code. Drie punten:
  - SSS hoort alleen op het diffuse licht, dus spiegelingen apart houden.
  - Het filter verzacht de normal map. Maak bobbels daarom scherper dan je anders zou doen, en ook het albedo iets sterker.
  - Het filter moet **vóór** tonemapping draaien.
- De parameters zijn concreet: breedte, sterkte per kleurkanaal, falloff per kanaal, en transmissie voor dunne delen. Via het alfakanaal regel je de sterkte per gebied van het gezicht.

## Hoe te gebruiken
- Als meetlat en als bron voor een eigen TSL- of GLSL-pass. De header heeft een GLSL-doel (`SMAA_GLSL_3`), dus een port is goed te doen. De BSD-licentie staat overnemen toe, met de copyrightregel in de broncode en de vermelding in de credits.
- Alleen voor één personage in close-up, niet voor de menigte: het is een extra volle-schermpass met een masker. Meet de kosten (ms per frame) op een zwakke laptop. Op afstand mag het uit.
- Proef: één hoofd, aan en uit naast elkaar met identiek licht, en een blinde keurder kiest. Daarna een bewust slechtere variant (te breed filter: wasachtig) die lager moet scoren.
- Het hoofdmodel en de texturen in `Demo/Media/Head` niet overnemen (zie Onzeker).

## Links
- Repo: https://github.com/iryoku/separable-sss
- Uitleg reflectie: http://www.iryoku.com/sssss/
- Uitleg transmissie: http://www.iryoku.com/translucency/
- three.js, wat er wél is: https://github.com/mrdoob/three.js/blob/dev/examples/jsm/shaders/SubsurfaceScatteringShader.js
- Verwant: [[2026-12-03 ptb_games MetaHuman in three.js WebGPU]], [[2026-12-03 MPFB2 realistische mensen uit Blender]], [[2026-12-03 Physically Based API materiaalwaarden]], [[2026-12-03 vk_gltf_renderer referentie-pathtracer voor glTF]]

## Onzeker
- Niets gebouwd of uitgevoerd. De demo is DirectX 10 en Windows-only, dus niet zomaar te bekijken.
- De herkomst en licentie van de hoofdscan in de demo staan niet in de repo; de LICENSE dekt volgens de tekst de software. Daarom dat model niet gebruiken.
- De code is uit 2012. Of de kernels uit die tijd nog de beste keuze zijn naast nieuwere varianten (bv. de Burley-benadering in moderne engines), heb ik niet nagekeken. Gebruik het als ondergrens en vergelijk met een pathtrace-referentie.
- Hoeveel het kost in WebGPU op een zwakke GPU, is niet gemeten.
