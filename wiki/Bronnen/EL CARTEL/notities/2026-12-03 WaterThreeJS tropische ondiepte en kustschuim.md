---
bron: https://github.com/achrefelouafi/WaterThreeJS
datum: 2026-12-03
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist
soort: repo (three.js-oceaandemo, WebGL2)
licentie: MIT (LICENSE in de repo, copyright 2026 mohamedachrefelouafi)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een procedurele oceaan in three.js met een zandeiland, zonder textuur of asset: Gerstner-golven, schermruimte-reflecties, breking met Beer-Lambert-absorptie, kustschuim, caustics, onderwaterbeeld en eenvoudige drijvende voorwerpen. Alles draait op WebGL2 en GLSL, zonder WebGPU of FFT. De gemelde Gitee-link is een kopie; de oorspronkelijke repo staat op GitHub (aangemaakt 21-07-2026, laatste push 23-07-2026, 106 sterren, MIT).

## Waarom waardevol voor EL CARTEL
- Het tropische beeld zit precies in het ontwerp: helder turkoois in de ondiepte dat naar donker diep verloopt. De code gebruikt `ABSORB = (0.45, 0.09, 0.04)` per kleurkanaal (rood sterft eerst) en een `shoreFoamWidth` van 3,4 m waterdiepte waarover de schuimband opbouwt. Dat zijn concrete startwaarden om tegen te ijken.
- Het schuim is één "energie"-veld uit vier bronnen (brekende kammen, kammen, de kustband en contactschuim rond voorwerpen), zodat het geen harde witte stempel wordt. Bruikbaar als patroon voor het spoor van een watervliegtuig dat landt of opstijgt.
- WebGL2 in plaats van WebGPU: dichter bij wat een schoollaptop aankan dan de al goedgekeurde web-ocean (WebGPU).
- De CPU kent de golfhoogte en de eilandhoogte; drijvende voorwerpen gebruiken die. Dat is hetzelfde wat drijvers van een watervliegtuig nodig hebben.

## Hoe te gebruiken
MIT: lezen, overnemen en gebruiken mag, ook commercieel, met de copyrightregel erbij. Als meetlat voor het kustbeeld en als bron van startwaarden; niet gedownload of gedraaid tijdens deze keuring.

## Links
- Oorspronkelijke repo: https://github.com/achrefelouafi/WaterThreeJS
- Kopie die de zoeker vond: https://gitee.com/theyn/WaterThreeJS
- Kernbestanden: `src/Ocean.js` (watershader, absorptie, kustschuim), `src/Island.js`, `src/FloatingBodies.js`, `src/shaders/common.js`

## Onzeker
- Zwaar voor zwakke laptops: een golfrooster van 600 x 600, twee HDR-passes, schermruimte-reflecties en geraymarchte wolken. Op een schoollaptop moet waarschijnlijk veel uit; dat is niet gemeten.
- Geen livedemo-link in de repo; niet zelf gezien hoe het oogt.
- Twee dagen actief en daarna stil (juli 2026); een eenmalig project, geen onderhouden bibliotheek.
- De README is opvallend wervend ("production-quality"); de cijfers hierboven komen uit de code, de kwaliteitsclaim is niet getoetst.
