---
bron: https://developer.nvidia.com/gpugems/GPUGems3/gpugems3_ch16.html
datum: 2026-12-04
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist in real-time
soort: techniek
licentie: boektekst onder copyright (GPU Gems 3, 2007, gratis online gezet door NVIDIA); de techniek zelf mag je nabouwen
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Hoofdstuk 16 van GPU Gems 3 (Tiago Sousa, Crytek, 2007) beschrijft hoe Crysis de wind in zijn tropische jungle animeerde, volledig in de vertex-shader. Een klassieker: de basis die veel engines nog steeds gebruiken voor bomen, palmen en struiken.

## Waarom waardevol voor EL CARTEL
- Crysis speelt op een tropisch eiland; palmbladeren die bewegen in de wind zijn exact ons decor bij laag overvliegen en landen.
- Twee lagen: "main bending" (de hele plant buigt mee met de windvector, geschaald met de genormaliseerde hoogte en begrensd zodat de mesh niet uitrekt) en "detail bending" (bladranden fladderen en elk blad wipt op en neer).
- Concreet en meteen bruikbaar in een three.js-shader: vier gevectoriseerde driehoeksgolven, afgevlakt met een kubische curve, met voorbeeldfrequenties 1,975 / 0,793 / 0,375 / 0,193.
- Een vaste vertexkleur-indeling die de artiest in Blender kan schilderen: rood = stijfheid van de bladrand, groen = faseverschil per blad (zodat niet alles gelijk beweegt), blauw = stijfheid van het hele blad, alfa = vooraf gebakken occlusie.
- Kosten per vertex blijven gelijk ongeacht het aantal windbronnen; wind wordt per instantie berekend. Dat past bij InstancedMesh/BatchedMesh.

## Hoe te gebruiken
De tekst valt onder copyright; de techniek is vrij om zelf te schrijven. Neem het idee en de vertexkleur-afspraak over in onze eigen TSL- of GLSL-shader voor palmen (Blender = voorwerp met geschilderde vertexkleuren, three.js = de wind). Kopieer de shadercode uit het boek niet letterlijk. Meetlat: een palmengroep op 30 m zijhoogte moet er levend uitzien zonder merkbare kosten op een zwakke laptop.

## Links
- Hoofdstuk: https://developer.nvidia.com/gpugems/GPUGems3/gpugems3_ch16.html
- Verwant: [[notities/2026-12-03 EZ-Tree procedurele bomen met LOD]]

## Onzeker
- Geen gemeten frametijden in het hoofdstuk; het is ontworpen voor DirectX 10-hardware van 2007.
- De subsurface- en belichtingsdelen van het hoofdstuk zijn deels achterhaald door PBR; alleen het winddeel is de meetlat.
- Hoe goed de frequenties bij palmbladeren (lang, smal) passen in plaats van bij jungle-struiken, moet een proef laten zien.
