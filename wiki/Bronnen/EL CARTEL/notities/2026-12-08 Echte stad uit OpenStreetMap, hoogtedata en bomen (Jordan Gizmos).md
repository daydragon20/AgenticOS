---
bron: https://www.youtube.com/watch?v=ErXOEkNMImU
melding: dezelfde video (Jordan Gizmos, "How to Build a Walkable 3D City with Claude Code and Blender")
datum: 2026-12-08
thema: echte plaatsen als referentie (OpenStreetMap, hoogtedata, stad in three.js)
soort: werkwijze (video van een maker, geen repo gevonden)
licentie: video = auteursrecht van de maker (alleen samengevat). Gegevens: OpenStreetMap is ODbL (vermelding verplicht, share-alike bij afgeleide databases); SRTM is publiek domein (NASA, vermelding gevraagd); de satellietbron van de bomen is niet bevestigd
commercieel: gegevens ja met vermelding, maar de share-alike van OpenStreetMap is voor een gesloten game een open vraag (zie Hoe te gebruiken)
tags: [el-cartel, bron]
---

# Echte stad in three.js uit OpenStreetMap (Jordan Gizmos)

## Wat het is
Een video waarin een maker met Claude Code en Blender een begaanbare 3D-stad bouwt uit echte gegevens. Volgens de samenvatting van de kijker:
- gebouwen uit OpenStreetMap als blokken, het hoogteveld uit NASA SRTM;
- ontbrekende gebouwhoogtes geschat uit de buren (ongeveer 9 op 10 gebouwen had geen hoogte);
- ongeveer 30.000 bomen geplant uit een satellietbeeld, ruim 5.000 gebouwen;
- three.js-tegels met meer dan 6 miljoen driehoeken en LOD voor verre tegels;
- ongeveer 96 uur rekentijd in de cloud en ongeveer 29 dollar.

Ik kon de video niet openen (de pagina leverde alleen de titel) en vond geen transcript of repo. Alle getallen hierboven zijn dus de bewering van de maker, doorgegeven via de melding. Wat ik wel kon nakijken, zijn de gegevensbronnen en hun voorwaarden.

## Waarom waardevol voor EL CARTEL
Het gaat niet om een echte stad nabouwen: de archipel van EL CARTEL is verzonnen. Bruikbaar is de werkwijze als meetlat:
- Een echte havenplaats op een tropisch eiland geeft harde getallen om onze procedurele haven tegen te toetsen: gebouwen per hectare, verdeling van de hoogtes, straatpatroon, afstand tot de kust. Dan weet je of de haven geloofwaardig oogt of te regelmatig is.
- De schatting van ontbrekende hoogtes uit de buren is een kleine, bruikbare techniek (ook voor eigen gegenereerde gebouwen: een nieuw huis krijgt de hoogteverdeling van de straat).
- Het bouwen in tegels met LOD voor verre tegels is de bekende aanpak; die staat al uitgewerkt in [[notities/2026-12-03 three-map-terrain echt terrein uit tegels]], [[notities/2026-12-03 3DTilesRendererJS tile-streaming]] en [[notities/2026-12-04 EverRealm stad streamen en eenrichtings-fpsregelaar]]. De hoogtegegevens staan in [[notities/2026-12-03 Copernicus DEM hoogtedata]], dat voor de tropen (30 m, ook van de eilanden) de betere keuze is dan SRTM.
- **Nieuw ten opzichte van die notities** zijn alleen twee dingen: de hoogteschatting en bomen uit satellietbeeld. Daarvoor hieronder de licentiecontrole.

## Hoe te gebruiken (een lat, nooit namaken)
- **OpenStreetMap (ODbL).** De OSM-pagina zegt: vermeld OpenStreetMap, zeg dat de gegevens onder de Open Database License vallen, en "als je onze gegevens bewerkt of erop voortbouwt, mag je het resultaat alleen onder dezelfde licentie verspreiden". De richtlijn van de OSM Foundation maakt onderscheid tussen een "Produced Work" (een afbeelding, zoals PNG, JPG of een kaart) en een afgeleide database (iets waaruit de gegevens weer te halen zijn). Een afgeleide database moet je onder dezelfde licentie delen. **Spelgebouwen die uit OSM zijn gebouwd en in de game worden uitgeleverd, staan in die richtlijn niet genoemd.** Dat is een echte juridische vraag voor een commerciële game. Veilige weg: OSM alleen gebruiken om te meten of als inspiratie (de uitkomst zijn getallen en een eigen ontwerp), niet om echte gebouwen in te bakken en uit te leveren.
- **SRTM** is publiek domein; NASA/USGS vragen om bronvermelding bij verspreiding. Bij EL CARTEL liever Copernicus DEM (zie hierboven).
- **Satellietbeeld voor bomen**: de bron in de video is niet bevestigd. Sentinel-2 mag gratis volgens de Copernicus-voorwaarden met vermelding "Copernicus Sentinel data [jaar]". De EOX-mozaïek "Sentinel-2 cloudless" is voor nieuwere jaren CC BY 4.0, maar de versie van 2016 is CC BY-NC-SA (zie de notitie over three-map-terrain). Beelden van commerciële kaartdiensten (Google, Bing, Mapbox) hebben eigen voorwaarden; ik heb die niet nagekeken en zou ze niet overtrekken voor een game.
- De cijfers (96 uur, 29 dollar) naast [[notities/2026-12-03 Wat AI-gamebouwen kostten en waar ze faalden]] leggen als schaal. Niets nabouwen: geen echte stad in de game.
- Niets geïnstalleerd, geen data gedownload.

## Links
- Video: https://www.youtube.com/watch?v=ErXOEkNMImU
- OpenStreetMap copyright en vermelding: https://www.openstreetmap.org/copyright
- Richtlijn Produced Work (OSM Foundation): https://osmfoundation.org/wiki/Licence/Community_Guidelines/Produced_Work_-_Guideline
- Copernicus Sentinel-gegevenslicentie: https://ads.atmosphere.copernicus.eu/licences/ec-sentinel
- Verwant: [[notities/2026-12-06 Eilandstatistiek uit ASTER GDEM (131.063 eilanden)]] (eilandvormen)

## Foto's
Geen.

## Onzeker
- De video is niet bekeken en er is geen transcript. Elk getal (9 op 10, 30.000 bomen, 5.000 gebouwen, 6 miljoen driehoeken, 96 uur, 29 dollar) is een bewering van de maker.
- Welke stad, welke satellietbron en hoe de bomen uit het beeld werden gehaald, weet ik niet.
- Hoe volledig OpenStreetMap is voor kleine tropische eilanden (gebouwen, hoogtes) heb ik niet nagekeken; in dunbevolkte streken is het vaak veel schaarser dan in een grote stad.
- De ODbL-uitleg voor ingebakken spelgeometrie is mijn lezing van de richtlijn en geen juridisch advies. Voor een uitgebrachte versie laten nakijken.
- "Jordan Gizmos" gaf geen treffers buiten de video zelf; ik kon de maker niet verder controleren.
