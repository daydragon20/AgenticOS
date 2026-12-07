---
bron: https://github.com/d3/d3-contour
datum: 2026-12-07
thema: 1 kaart
soort: bibliotheek (npm d3-contour 4.0.3)
licentie: ISC (LICENSE gelezen, 2012-2026 Mike Bostock; geen verplichting behalve de licentietekst meegeven)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een kleine bibliotheek (alleen afhankelijk van `d3-array`) die marching squares loslaat op een rechthoekig rooster met getallen en er contouren van maakt. Je geeft `contours().size([breedte, hoogte]).thresholds([...])`, dan `contours(waarden)`, en krijgt per drempel een GeoJSON-`MultiPolygon` terug: het gebied waar de waarde groter of gelijk is aan de drempel, met gaten netjes bij de juiste buitenring gevoegd. `smooth(true)` (standaard) interpoleert lineair, zodat randen niet blokkerig zijn; `contours.contour(waarden, drempel)` doet één niveau. Waarde op plek (i, j) staat op index `i + j * breedte`; coördinaat (i + 0,5, j + 0,5) hoort bij dat element.

## Waarom waardevol voor EL CARTEL
- De zeekaart (dieptelijnen rond de eilanden) en de hoogtelijnen op de eilandkaart zijn precies dit probleem: een hoogtegrid in, een reeks lijnen op vaste niveaus uit. De bestaande notities over zeekaarten (Pelorus) en kaartanalyse (Stamen) beschrijven het uiterlijk, deze bibliotheek is het stuk dat de vormen berekent.
- Past op elk rooster: als het terrein en de zeebodem als hoogtegrid bestaan, kan dezelfde data één keer per niveau worden omgezet in ringen, die als `Line2` (zie notitie Line2) of als vlakken in een kaarttextuur worden getekend.
- Gaten en meerdere eilanden per niveau zijn al opgelost (een ring binnen een ring wordt een gat, meerdere ringen worden meerdere polygonen). Zelf marching squares schrijven is makkelijk, het stikken van ringen en de gaten correct krijgen niet.
- Gebruikt en onderhouden: 38,4 miljoen downloads in de week 30-11 tot 06-12-2026 (npm-API); versie 4.0.3 van 03-11-2026 is een bundel- en afhankelijkhedenupdate, de eigenlijke rekenbroncode (`src/contours.js`) is sinds januari 2023 stabiel. Een klassieker: dat het ruim twee jaar geen codewijziging kreeg komt omdat het af is.

## Hoe te gebruiken
ISC: vrij te gebruiken, ook commercieel. Meetlat-opzet: één eilandgrid (bijvoorbeeld 512x512), zes dieptelijnen, tijd per `contours(...)` meten in een Web Worker en het resultaat bij het laden of in een bouwstap bakken (niet elk beeld). Controleer dat de dieptelijnen op de juiste plek vallen door ze over de bekende kustlijn te leggen. Voor lijnen zonder vlak: neem de ringen uit de MultiPolygon (`coordinates[i][0]` is de buitenring, de rest zijn gaten) en teken die als lijnen; let op dat randen op de gridrand ook als lijn verschijnen, die moet je weglaten of afkappen.

## Links
- Repo: https://github.com/d3/d3-contour
- Docs: https://d3js.org/d3-contour (en .../d3-contour/contour voor `contours`)
- Verwant: [[2026-12-03 Pelorus Nav zeekaart per zoomniveau]], [[2026-12-03 Stamen kaartanalyse Breath of the Wild]], [[2026-12-03 three-map-terrain echt terrein uit tegels]], [[2026-12-03 Copernicus DEM hoogtedata]], [[2026-12-07 three.js Line2 dikke lijnen]]

## Onzeker
- ONBEVESTIGD: of het met een `Float32Array` als `waarden` werkt. De docs noemen typed arrays niet (voorbeeld gebruikt `new Array(n*m)`); in `src/contours.js` wordt `values` alleen op index gelezen en aan `d3.extent` gegeven, dus dit zou moeten werken. Niet uitgevoerd.
- Geen snelheidscijfers: tijd per niveau op een groot grid is niet gemeten. De code maakt veel kleine arrays (ringen als lijsten van [x, y]) en hangt aan JavaScript-objecten, dus een groot grid kan zware afval-opruiming (GC) geven.
- Levert vlakken (`>= drempel`), geen "echte" isolijnen met hoogtelabels; labels op lijnen moet je zelf plaatsen (zie notitie over Mapbox-labelplaatsing).
