---
bron: https://leafletjs.com/examples/crs-simple/
datum: 2026-12-08
thema: 1 Kaart en minimap
soort: bibliotheek (met officiële handleiding voor spelkaarten)
licentie: BSD-2-Clause (LICENSE in https://github.com/Leaflet/Leaflet gelezen); de voorbeeldcode van de handleiding staat volgens de pagina onder CC0
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Leaflet is de bekendste open 2D-kaartbibliotheek (46.000 sterren, BSD-2-Clause, laatste commit 07-12-2026, dus levend). De handleiding "Non-geographical Maps" laat zien hoe je er een kaart mee maakt die niet op de aarde ligt: het voorbeeld is een scan van een sterrenkaart uit een spel. Je kiest een eenvoudig, plat coördinatenstelsel (`SimpleCRS`, in oudere versies `L.CRS.Simple`), legt de kaartafbeelding er als `ImageOverlay` met grenzen in kaarteenheden overheen, en zet markers, popups en lijnen op eigen spelcoördinaten. Dit is de basis onder de twee Leaflet-notities die er al staan (route slepen en puntclustering), maar die zeggen alleen dat het zou kunnen; deze bron laat het werkende recept zien.

## Waarom waardevol voor EL CARTEL
- Een officieel, gelezen recept voor een kaartscherm van een verzonnen archipel: geen aardkaart, geen tegelserver, gewoon een kaartbeeld plus spelcoördinaten (x, y in meters of in onze eigen wereldeenheid).
- De handleiding noemt zelf de twee valkuilen die ons anders een middag zouden kosten: (1) in `SimpleCRS` is één kaarteenheid één pixel bij zoom 0, dus een kaart van 1000 eenheden past niet in het venster en `fitBounds()` toont niet alles tot je `minZoom` op een negatieve waarde zet (het voorbeeld gebruikt -5, het uitgewerkte voorbeeld -3); (2) kaarteenheden zijn niet gelijk aan beeldpixels (het voorbeeld: kaart van 1000 x 1000 eenheden, afbeelding van 2315 x 2315 pixels), dus de grenzen van het beeld moeten gemeten worden, hier tot `[[-26.5,-25],[1021.5,1023]]`.
- Coördinaatvolgorde is [y, x], net als [lat, lng]. De handleiding geeft een klein hulpfunctietje `xy(x, y)` zodat je in spelvolgorde kunt schrijven. In onze wereld (three.js, y omhoog) moet de kaart-y de wereld-z worden: één plek om dat vast te leggen.
- Leaflet levert per se wat een kaartscherm nodig heeft zonder eigen werk: zoom en pan, markers met popups, lijnen, lagen aan en uit, en een grote plugin-wereld (clusteren, route slepen, zie de twee bestaande notities).
- Het project is nog in beweging naar versie 2: `2.0.0-beta.6` van 03-12-2026, het stabiele 1.9.4 stamt van 18-05-2023. In 2.0 is de bibliotheek een ES-module (`"type": "module"`), en zijn de namen anders (`LeafletMap`, `SimpleCRS` als imports in plaats van `L.map`, `L.CRS.Simple`). Dat telt voor welke versie we kiezen.

## Hoe te gebruiken
BSD-2-Clause: opnemen mag, ook commercieel, met de licentietekst erbij. De handleiding is een meetlat voor "hoe ziet een kaartscherm met eigen coördinaten eruit", geen ontwerp voor de kaart zelf: de inhoud, de symbolen en de bediening van EL CARTEL moeten uit ons eigen ontwerp komen (zie de notities over icon soup, contrast en kleurenblinde markers). Een eerste proef: één kaartbeeld van de archipel, `SimpleCRS`, eilandmarkers uit ons eigen register en een controle dat een punt op de kaart op dezelfde plek ligt als in de wereld.

## Links
- Handleiding (Leaflet 2.0 beta): https://leafletjs.com/examples/crs-simple/
- Repo: https://github.com/Leaflet/Leaflet
- Bron van het uitgewerkte voorbeeld: https://github.com/Leaflet/Leaflet/blob/main/docs/examples/crs-simple/crs-simple-example3.md
- Verwant: [[2026-12-05 Leaflet.DraggableLines route slepen met waypoints]], [[2026-12-03 supercluster kaartpunten per zoomniveau]]

## Onzeker
- Ik heb de voorbeelden niet zelf laten draaien; ik las de handleiding en de broncode van het voorbeeld.
- De handleiding is geschreven voor de 2.0-beta. Of de plugins uit de andere notities (DraggableLines, supercluster) met 2.0 samenwerken, is niet nagegaan; sommige plugins vragen nog 1.x.
- Een 2D-kaartbibliotheek bovenop een three.js-spel is een extra afhankelijkheid. Of een eigen canvas-kaart lichter en beter bij de stijl past, is een ontwerpkeuze die nog niet gemaakt is; Leaflet is een meetlat om tegen te vergelijken, geen besluit.
- Leaflet tekent met DOM en SVG; voor een kaart met duizenden markers moet de snelheid nog gemeten worden (de bestaande clusternotitie is hier het antwoord, niet deze).
