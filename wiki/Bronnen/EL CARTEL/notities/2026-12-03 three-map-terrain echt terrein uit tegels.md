---
bron: https://github.com/whidrubeld/three-map-terrain
datum: 2026-12-03
bron-datum: laatste release v3.5.4 op 2026-11-27; laatste commit op master 2026-11-27
thema: 5 Open asset-bibliotheken (hoogtedata en terrein)
soort: bibliotheek (three.js, met documentatiesite en live voorbeelden)
licentie: code MIT (LICENSE-bestand, copyright 2023 Vasilev Gennady). De gegevens hebben eigen voorwaarden: de standaard-satellietlaag `eox` (Sentinel-2 cloudless, 2016) is CC BY-NC-SA 4.0, dus niet-commercieel; AWS Terrain Tiles en Mapterhorn vragen naamsvermelding en de attributiepagina noemt geen licentietekst; OpenStreetMap vraagt vermelding en eerbiediging van het tegelgebruiksbeleid
commercieel: code ja; standaard-satellietbeelden nee; hoogtetegels onbekend (zie Onzeker)
tags: [el-cartel, bron]
---

## Wat het is
Een three.js-bibliotheek die uit kaarttegels echt terrein bouwt: hoogte uit AWS Terrain Tiles, Mapterhorn, Mapbox, MapTiler of eigen tegels, beelden uit een bron naar keuze, daarbovenop gebouwen, wegen, water en bomen uit OpenStreetMap, en export naar GLB, STL, OBJ en USDZ. Ze werkt met `WebGLRenderer` en `WebGPURenderer` en heeft geen runtime-afhankelijkheden (three als peer). De bewering klopt dus: MIT-code, en de standaard in de quick-start (`source: { api: 'eox' }`) is de niet-commerciële Sentinel-2-laag. 21 sterren, jonge maar actief onderhouden repo (twee maanden drie releases).

## Waarom waardevol voor EL CARTEL
- De pagina over grote gebieden is een compact, concreet voorbeeld van terrein-streaming met LOD in three.js: een raster van 5 bij 5 tegels om de camera, een ring op lager zoomniveau eromheen, `alignTo()` zodat een plek op elke hoogte op hetzelfde punt in de scène ligt, en een "skirt" van vaste hoogte (300 m in het voorbeeld) om scheuren op de grens van twee zoomniveaus te verbergen. De documentatie noemt zelf hoogteverschillen tot 170 m tussen zoom 10 en 11 in de Alpen. Dat is precies het probleem van een eilandengroep die van ver naar dichtbij moet kunnen.
- Een standaardtegel is 100 bij 100 segmenten (20.000 driehoeken), en 48-64 is volgens de docs genoeg voor stadsschaal: dat geeft een budget om tegen te meten.
- Als meetlat voor echte eilanden: een echt Caribisch of Pacifisch eiland als hoogtekaart naast ons procedurele terrein zetten laat zien of onze kustprofielen en hellingen geloofwaardig zijn. Aanvulling op [[2026-12-03 Copernicus DEM hoogtedata]], [[2026-12-03 3DTilesRendererJS tile-streaming]] en [[2026-12-03 Godot planeet met chunked LOD (cuberact)]].

## Hoe te gebruiken
- Alleen de ideeën (ring-LOD, skirts, uitlijnen) bekijken en de code lezen. Niet de standaardbeelden gebruiken in een product: `eox` is niet-commercieel. Hoogtetegels: de voorwaarden van AWS Terrain Tiles en Mapterhorn zelf lezen voor je ze in een uitgebrachte versie zet.
- Voor een fictieve archipel is het een controle- en leergereedschap; de wereld zelf blijft eigen, procedurele inhoud.
- Geen tegels bulkgewijs downloaden voor testen (gebruiksbeleid van de tegelservers).

## Links
- Repo: https://github.com/whidrubeld/three-map-terrain
- Docs: https://whidrubeld.github.io/three-map-terrain/
- Grote gebieden: https://whidrubeld.github.io/three-map-terrain/large-areas/
- Attributie en bronnen: https://whidrubeld.github.io/three-map-terrain/attribution/
- Prestaties: https://whidrubeld.github.io/three-map-terrain/performance/

## Onzeker
- De prestatiepagina noemt geen fps of geheugengetallen, alleen formules en tips; het is dus geen gemeten bewijs.
- De licentie van AWS Terrain Tiles en Mapterhorn staat niet op de attributiepagina; per bron nakijken.
- Eén ontwikkelaar, 21 sterren; de repo kan stilvallen. Niet uitgevoerd of getest.
- De repo heeft een eigen "agent skill"; die niet gebruikt of gelezen.
