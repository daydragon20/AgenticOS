---
bron: https://threejs.org/docs/pages/Curve.html ; https://threejs.org/docs/pages/InstancedMesh.html (de officiële documentatie)
melding: https://www.tiktok.com/@webloved/video/7705160038691835159
datum: 2026-12-03
thema: three.js-technieken voor kettingen, touwen en hekken (vaste decoratie, geen fysica)
soort: techniek uit een TikTok, gecontroleerd tegen de three.js-documentatie
licentie: three.js MIT; de video bevat geen code of repo die ik vond
commercieel: ja (techniek met three.js-eigen functies; niets overgenomen)
tags: [el-cartel, bron]
---

# Een ketting uit één InstancedMesh langs een curve

## Wat het is
Een korte TikTok van de maker "webloved" zegt: een ketting van 80 torus-schakels, getekend met één `InstancedMesh`, geplaatst langs een `CatmullRomCurve3` met `getPointAt` en `getTangentAt`. De video zelf kon ik niet lezen (de pagina geeft alleen titel en korte beschrijving) en er is geen code. De maker verkoopt een cursus (zie Foto's). De bewering is dus alleen die van de maker; wat hieronder staat als "gecontroleerd" komt uit de officiële documentatie.

## Controle tegen de bron
- **`getPointAt` en `getTangentAt` zijn de juiste keuze voor gelijke afstanden.** De docs zeggen dat `getPoint(t)` de interpolatiefactor volgt, en dat `getPointAt(u)` "honors the length of the curve" met gelijke afstanden tussen de monsters. `getTangentAt` is hetzelfde voor de raaklijn ("same as getTangent but with equidistant samples"). Met `getPoint` zouden schakels op plekken waar de curve strak buigt dichter op elkaar staan. Dat het om schakels gaat die even ver uit elkaar zitten, steunt op deze twee functies.
- **De nauwkeurigheid hangt af van `arcLengthDivisions`.** Standaard 200; de docs raden aan de waarde te verhogen "if the curve is very large". Voor een lange ankerketting of een lang hek is dat relevant. `getLength()` geeft de totale lengte, dus het aantal schakels is lengte gedeeld door schakelafstand.
- **`getSpacedPoints(divisions)`** doet hetzelfde in één keer: een lijst gelijk verdeelde punten (aantal = divisions + 1).
- **`InstancedMesh`:** één geometrie en materiaal, verschillende transformaties, dus weinig draw calls. Na het zetten van de matrices met `setMatrixAt` moet `instanceMatrix.needsUpdate = true`. De docs waarschuwen ook dat de `boundingSphere` kan verouderen als je instanties verplaatst, waardoor frustum culling de ketting verkeerd weg kan filteren; roep dan `computeBoundingSphere()` aan.
- `computeFrenetFrames(segments, closed)` bestaat en wordt in de docs genoemd voor `TubeGeometry` en `ExtrudeGeometry`. Of de video daar gebruik van maakt, weet ik niet.

## Eigen afleiding (niet uit de video of de docs, eerst proberen)
- Een echte ketting heeft schakels die om en om een kwartslag gedraaid zijn rond de raaklijn, anders ligt elke schakel vlak in hetzelfde vlak. Dat zou je zelf per even/oneven schakel moeten instellen.
- De afstand tussen schakels moet iets kleiner zijn dan de binnenlengte van een schakel, anders lijkt de ketting uit elkaar te hangen. De juiste waarde zie je alleen in beeld.
- Een `CatmullRomCurve3` is geen kettinglijn (catenary): de hanging van een slap hangende ketting komt uit de keuze van de controlepunten, niet vanzelf.
- 80 schakels in één draw call is weinig werk voor de GPU. De kosten zitten eerder in het aantal segmenten van de torus. Kies dat laag en kijk vanaf de echte kijkafstand.

## Waarom waardevol
Een goedkope manier om vaste, geloofwaardige dingen te zetten: ankerkettingen van boten en kranen, hekken, relingen en afzettingen op kades. Eén draw call per soort ketting, geen botsingsvormen per schakel. Als het gaat om kettingen die bewegen of een boot vasthouden, dan is dit alleen de weergave; de beweging komt uit [[notities/2026-12-03 Touwen en wormen met punten en afstandsbeperking]] (punten met afstandsregels). De curve kan dan door die punten lopen.

## Hoe te gebruiken (een lat, nooit namaken)
- **Proef:** één ketting van een kleine boeg naar de zeebodem, met schakels gezet via `getPointAt`, en daarna dezelfde ketting met `getPoint`. De meting: het verschil tussen de kleinste en grootste afstand tussen opeenvolgende schakels. Het eerste hoort bijna nul te zijn, het tweede niet.
- **Controle op culling:** verplaats de ketting, kijk er vanuit een hoek naar, en zie of ze verdwijnt terwijl ze in beeld is; zo ja, `computeBoundingSphere()` vergeten.
- **Lat voor het beeld:** een foto van een echte ankerketting of kadehek naast de render, op echte kijkafstand.
- Voor verre kettingen meer dan één soort schakel-geometrie (minder segmenten) is een idee, geen bevinding. Een bibliotheek met instanced LOD staat in [[notities/2026-12-02 InstancedMesh2 instanced-mesh]].
- Niets geïnstalleerd, niets gedraaid.

## Links
- Curve (getPointAt, getTangentAt, getSpacedPoints, arcLengthDivisions): https://threejs.org/docs/pages/Curve.html
- InstancedMesh (setMatrixAt, needsUpdate, computeBoundingSphere): https://threejs.org/docs/pages/InstancedMesh.html
- TikTok: https://www.tiktok.com/@webloved/video/7705160038691835159
- Verwant: [[notities/2026-12-03 Touwen en wormen met punten en afstandsbeperking]], [[notities/2026-12-02 InstancedMesh2 instanced-mesh]], [[notities/2026-12-03 webloved three.js vacht en deeltjeswolk]]

## Foto's
![[kijkers/beelden/tt-7705160038691835159-1.jpg]]
(Alleen het openingsbeeld van de video: een laptop met een website en de tekst "POV: 3,500 $ Budget" en "How I build with Claude, Academy in bio". Er is geen ketting te zien, dus de foto bewijst niets over de techniek.)

## Onzeker
- De video kon ik niet laden en er is geen transcript of code. Of de maker echt 80 schakels, `getPointAt` en `getTangentAt` gebruikt, is niet bevestigd; ik las alleen de beschrijving die de kijkers meegaven.
- Niets gemeten: geen fps, geen draw-call-tellingen. "Weinig werk voor de GPU" is een inschatting.
- De docs zeggen niets over kettingen; de koppeling aan schakels is mijn lezing van wat de functies doen.
