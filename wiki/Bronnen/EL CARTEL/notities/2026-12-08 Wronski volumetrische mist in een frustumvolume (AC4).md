---
bron: https://advances.realtimerendering.com/s2014/wronski/bwronski_volumetric_fog_siggraph2014.pdf
datum: 2026-12-08
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist
soort: techniek (conferentieslides met meting, SIGGRAPH 2014, Ubisoft, Assassin's Creed IV)
licentie: onbekend; auteursrecht bij auteur/uitgever, geen open licentie vermeld. Alleen ideeën en getallen overnemen, geen slides of figuren kopiëren
commercieel: onbekend (de techniek is breed gepubliceerd en door vele engines nagebouwd; de slides zelf niet hergebruiken)
tags: [el-cartel, bron]
---

## Wat het is
De slides van Bartłomiej Wronski over de volumetrische mist in Assassin's Creed IV (de piratengame in de Caraïben), 67 pagina's, SIGGRAPH 2014. In plaats van elke pixel door de mist te laten marcheren, wordt de mist eerst in een lage-resolutie 3D-textuur vastgelegd die aan de camerapiramide vastzit. Een scherm-pixel leest daarna alleen nog die textuur (trilineair) uit. Ik heb de tekst uit het PDF-bestand zelf gehaald (pypdf) en de getallen daar gecontroleerd.

## Waarom waardevol voor EL CARTEL
- Het is de bron waar bijna elke "froxel"-mist op teruggaat, en het is gemaakt voor precies ons decor: eilanden, zee, zon in laag licht, een open wereld. Eerdere rondes vonden geen open bron met een frametijd voor froxelmist; dit is hem, met een meting uit een uitgebrachte game.
- Gemeten in de slides: de hele mist kostte "ongeveer 1,1 ms" (op een console van toen; welke wordt in de tekst die ik las niet genoemd). Op dubbele resolutie 1,6 ms. Het duurste deel was dichtheid opbouwen en belichten (ongeveer 0,43 ms); de overige passen bleven elk onder 0,2 ms.
- Ontwerpkeuzes met getal: volume van 160 x 90 x 64 of 160 x 90 x 128 cellen (afhankelijk van platform), diepte verdeeld met een exponentiele spreiding (veel resolutie dicht bij de camera), effectbereik tussen 50 en 128 meter. De kosten hangen niet af van de schermresolutie: 160 x 90 x 64 is evenveel cellen als een 720p-beeld.
- Slimme goedkope trucs: de zonneschaduw wordt voor de mist eerst vier keer verkleind (naar een 1024 x 256-textuur) met exponentiele schaduwkaarten, zodat bladeren geen flikkering geven; de dichtheid is maar een octaaf Perlin-ruis met wind erin (meer octaven gaven weinig winst); een exponentiele hoogtedaling laat mist rond het grondniveau hangen; lichtkleur is kunstmatig (twee kleuren, naar de zon toe en ervan af) in plaats van een fysisch fasefunctie.
- Temporele jitter plus herprojectie (een sample per beeld) haalt vrijwel alle randartefacten weg; dat is in 3D makkelijker dan in 2D.

## Hoe te gebruiken
Als meetlat en ontwerpschets, niet om na te bouwen: onze mist moet in three.js (WebGPU/TSL, compute) en op een zwakke laptop draaien. Neem de redenering mee: vaste kosten per volume, lage resolutie (160 x 90) is genoeg omdat de diepte per pixel precies blijft, en alleen de zon en een paar gemarkeerde lampen (vuurtoren, havenlampen) lichten het volume. Ons budget meten we zelf met stats-gl op de zwakste laptop; de 1,1 ms van een console zegt daar niets over. Zie ook de notitie over het three.js-volumelichtvoorbeeld (één afgebakende doos) voor wat er al in three.js zit.

## Links
- Slides: https://advances.realtimerendering.com/s2014/wronski/bwronski_volumetric_fog_siggraph2014.pdf
- Overzicht SIGGRAPH Advances 2014: https://advances.realtimerendering.com/s2014/index.html
- Verwant in de vault: three.js WebGPU volume lighting voorbeeld; linegel water-optics en sky-haze skills

## Onzeker
- Het consoletype achter de 1,1 ms staat niet in de slidetekst die ik las; de slides noemen alleen "next-gen consoles". Het getal is dus een orde van grootte, geen meting op ons soort hardware.
- Alleen de tekstlaag is gelezen; de figuren en de bonusslides (code) niet. Een deel van de uitleg (fasefuncties, sferische harmonieken) is voor onze eerste versie te zwaar.
- Er is geen three.js-voorbeeld dat dit 1-op-1 doet; de vertaling naar compute shaders in WebGPU is eigen werk. Op WebGL2-terugval is een 3D-textuur bijwerken per beeld waarschijnlijk te duur (niet gemeten).
