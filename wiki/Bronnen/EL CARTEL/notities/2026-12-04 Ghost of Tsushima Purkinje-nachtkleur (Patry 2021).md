---
bron: https://www.advances.realtimerendering.com/s2021/jpatry_advances2021/index.html
datum: 2026-12-04
thema: 2 Duizenden lichten en nacht
soort: techniek
licentie: SIGGRAPH 2021-cursuspagina, auteursrecht 2021 (Sucker Punch); alleen lezen. De formule zelf komt uit gepubliceerd visieonderzoek (Cao e.a. 2008, Kirk 2011)
commercieel: ja (de methode; geen tekst, beelden of shadercode overnemen)
tags: [el-cartel, bron]
---

## Wat het is
De talk "Real-Time Samurai Cinema" van Jasmin Patry (Sucker Punch) over de belichting van Ghost of Tsushima, op SIGGRAPH 2021 (Advances in Real-Time Rendering). Eén deel gaat over de Purkinje-verschuiving: hoe de staafjes in het oog 's nachts kleur blauwer en minder verzadigd maken, zodat nacht als nacht voelt en niet als donkere dag.

## Waarom waardevol voor EL CARTEL
- Volledige formule met constanten, zelf op de pagina gezien: RGB naar LMSR (drie kegeltjes plus staafjes), dan per kegel een versterking g = (1 + (0,33/m)(q + k·qR))^-1/2, met m = [0,63721; 0,39242; 1,6064], k = 0,2 voor L en M en 0,29 voor S, en dan een verschuiving in tegenkleurruimte met K = 45,0, S = 10,0, k3 = 0,6, rw = 0,139, p = 0,6189. De shader telt het resultaat gewogen met het staafjeskanaal bij de HDR-kleur op.
- Het vergelijkingsbeeld staat op 0,05 lux gemiddelde verlichting: een ijkpunt voor hoe donker een maanloze eilandnacht moet zijn voor dit effect telt.
- Rest van de talk met getallen voor een open wereld: wolken in een paraboloïde textuur van 768 x 768, verdeeld over 60 frames; nevel in een froxelraster van 128 x 64 x 64 van 10 cm tot 100 km met dieptestappen die elk 1,2 keer groter zijn; een lokale tonemapper met een bilateraal raster van 64 x 32 x 64.
- De lat: een AAA-open wereld die 's nachts leesbaar bleef. Voor een vrachtpiloot boven donkere zee is dat precies het probleem.

## Hoe te gebruiken
Als meetlat en recept: de formule eigen implementeren als TSL- of GLSL-stap vóór de tonemapping, en vergelijken met en zonder effect op 0,05 lux. De matrix M (RGB naar LMSR) staat niet als getallen op de pagina: die moet je zelf uit de spectrale gevoeligheidscurven en D65 integreren, of uit Cao e.a. halen. Geen shadercode of beelden overnemen.

## Links
- Talk: https://www.advances.realtimerendering.com/s2021/jpatry_advances2021/index.html
- Cursus: https://advances.realtimerendering.com/s2021/
- Verwant: [[2026-12-04 Ghost of Tsushima weenies landmark-taxonomie]], [[2026-12-03 McCurdy emissive en bloom]], [[2026-12-04 takram three-atmosphere hemel en luchtperspectief]]

## Onzeker
- De pagina geeft geen drempel in lux waarboven het effect uitgaat; alleen het ene vergelijkingsbeeld op 0,05 lux.
- De getallen van M ontbreken; in de shader zitten de factoren 0,33/m en k vermoedelijk in voorberekende matrices (afgeleid, niet bevestigd).
- Niet uitgevoerd in three.js; de kost per pixel is laag (een matrix en een rsqrt) maar niet gemeten.
