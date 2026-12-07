---
soort: tekst
datum: 2026-09-10
titel: "Orthofoto's Vlaanderen (luchtbeelden, open data)"
herkomst: door Nathan zelf gegeven
tags: [bron, tekst]
---

# Orthofoto's Vlaanderen (luchtbeelden, open data)
Digitaal Vlaanderen levert luchtfoto's via open WMS - geen sleutel nodig.

  winter (recent):  https://geo.api.vlaanderen.be/OMWRGBMRVL/wms   laag: Ortho
  fijner (2013-15): https://geo.api.vlaanderen.be/OGW/wms          laag: OGWRGB13_15VL

DE VALKUIL, gemeten 10-09-2026: de LAAGNAAM is niet de DIENSTNAAM. Met 'OMWRGBMRVL' als
laagnaam antwoordt de server met status 200 en een XML-fout (LayerNotDefined). Vraag de
namen op met ?service=WMS&request=GetCapabilities&version=1.3.0.

Tweede valkuil: Web Mercator (EPSG:3857) rekt met de breedtegraad. Op 51 graden noord is
een mercator-meter maar ~0,63 echte meter; vergeet je die factor, dan valt het beeld 60%
te klein uit. Kant-en-klaar: C:\Dev\3D_PIPELINE\Tools\luchtbeeld.py

Waarvoor: dakvormen (de helft van elk silhouet), terreinindeling, en alles wat OSM vergeet.
