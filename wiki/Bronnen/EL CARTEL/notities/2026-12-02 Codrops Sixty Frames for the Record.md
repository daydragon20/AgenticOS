---
bron: https://tympanus.net/codrops/2026/08/22/sixty-frames-for-the-record-a-three-js-game-seven-fly-throughs-and-a-wall-of-crts/
datum: 2026-12-02
thema: 9 Prestaties op zwakke laptops
soort: voorbeeld
licentie: onbekend (de Codrops-pagina gaf 403; licentie en demo-links niet bij de bron gecontroleerd)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een Codrops-artikel van Filip Zrnzevic (gepubliceerd 2026-08-22) over een three.js/react-three-fiber-labo voor een muziekalbum: een 3D-spelletje in Space Invaders-stijl (FRONTIER), zeven fly-through-werelden (LXSTNGHT) en een muur van 24 CRT-schermen. De prestatiecijfers staan in het artikel. SECUNDAIR: de Codrops-pagina zelf gaf een 403 bij WebFetch; ik heb de feiten uit een zoekfragment en uit een kopie op blog.aimactgrow.com gehaald (een herplaatsing die zich "Sixty Frames for the Document" noemt, herschreven en onbetrouwbaar volgens het zoekresultaat) plus een korte vermelding op readtheq.com.

## Waarom waardevol voor EL CARTEL
(Volgens de kopie, niet bij de bron bevestigd.)
- Draw calls van 1.421 naar 25 in één fly-through-zaal: geometrieën gekloond, wereldmatrix ingebakken, per materiaal samengevoegd met `mergeGeometries`, "geen zichtbaar verschil". Daarna bleek de frustum culling te verdwijnen (één samengevoegde mesh snijdt altijd het zichtveld); opnieuw samenvoegen per materiaal per 3-meter-segment sneed 21-37% aan driehoeken weg.
- Pixelbudget: `dpr={2}` op een groot venster gaf ongeveer 9,7 megapixel; begrensd op 5,2 MP, met een afgeleide dpr en LOW/HIGH-niveaus, volgens de auteur "even goed, half zoveel fill". Het 5K- tegenover 14-inch-verschil is rekenwerk (zelfde dpr, veel meer pixels), geen meting.
- Meetlat voor meten: een sonde met `renderer.info` (autoReset uit) om driehoeken per frame te tellen; het weghalen van een bevel-modifier op ongeveer 1.600 greeble-dozen (27% van de driehoeken) bracht de frametijd p95 van 49,6 naar 17,9 ms.
- Ook: lampen in de scène houden in plaats van aan/uit zetten (minder shader-hercompilaties), en een DOM-overlay met `mix-blend-mode` (30-45 ms per frame) vervangen door een GLSL-effect.

## Hoe te gebruiken
Nuttig als checklist van dingen om te meten in ons eigen spel (draw calls, pixelbudget, shadercompilaties). Eerst de originele pagina in een gewone browser lezen om de cijfers te bevestigen; de voorbeeldcode of bestanden niet kopiëren zonder licentie te zien.

## Links
- Origineel (403 voor mijn tool): https://tympanus.net/codrops/2026/08/22/sixty-frames-for-the-record-a-three-js-game-seven-fly-throughs-and-a-wall-of-crts/
- Secundaire samenvatting: https://readtheq.com/the-floor-is-a-shader-now/
- Herplaatsing (onbetrouwbaar): https://blog.aimactgrow.com/sixty-frames-for-the-document-a-three-js-recreation-seven-fly-throughs-and-a-wall-of-crts/

## Onzeker
- Alle cijfers komen uit tweede hand; de herplaatsing is volgens het zoekresultaat "garbled" en kan fouten bevatten.
- Alle metingen zijn van de auteur zelf, op één gpu (M1 Max, Chrome); op een zwakke laptop kan het heel anders uitpakken.
- Niet duidelijk of er een repo of live demo is en onder welke licentie.
- Draw-callwinst geldt voor één scène; de eindstand na het opnieuw opdelen is niet genoemd.
