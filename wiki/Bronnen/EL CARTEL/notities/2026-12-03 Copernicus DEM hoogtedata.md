---
bron: https://registry.opendata.aws/copernicus-dem/
datum: 2026-12-03
thema: 5 Open asset-bibliotheken
soort: hoogtedata (digitaal oppervlaktemodel)
licentie: Copernicus WorldDEM-30 / WorldDEM-90 free & open licentie (ESA), met verplichte bronvermelding
commercieel: ja (met bronvermelding)
tags: [el-cartel, bron]
---

## Wat het is
Het Copernicus Digital Elevation Model van de EU en ESA: wereldwijde hoogtedata op 30 m (GLO-30, publieke versie, enkele landen ontbreken) en 90 m (GLO-90, volledige dekking), als Cloud Optimized GeoTIFF. Het is een oppervlaktemodel: gebouwen en bos zitten mee in de hoogte. Op AWS te halen zonder account (anonieme S3-toegang).

## Waarom waardevol voor EL CARTEL
- Echte tropische eilanden (Caribisch gebied, Stille Oceaan) hebben vormen die met ruis moeilijk te evenaren zijn: steile vulkaankernen, riffen, baaien. Echte hoogtedata als basis maakt de archipel geloofwaardiger van bovenaf, precies het zicht van een piloot.
- Oceaan heeft geen tegels (hoogte nul), dus eilanden zijn makkelijk uit te knippen.
- Basis voor het terrein in de pipeline; detail (erosie, kliffen, strand) komt er daarna bovenop.

## Hoe te gebruiken
- Licentietekst (ESA-PDF, sectie WorldDEM-30 en WorldDEM-90): kosteloos, wereldwijd, met recht op kopiëren, verspreiden, publiek tonen en aanpassen. Bij verspreiding is een vaste copyrightvermelding van DLR en Airbus "provided under COPERNICUS by the European Union and ESA" verplicht; bij aangepaste data een variant die zegt dat het product gemaakt is met WorldDEM-30 of -90 (exacte tekst in artikel 6 van de licentie). Die regel komt in de credits.
- Alleen de tegels halen van de eilanden die je nodig hebt; geen bulk.
- Als vorm-meetlat en startpunt: verschalen, combineren en bewerken mag, zodat de archipel fictief blijft.

## Links
- AWS-registry: https://registry.opendata.aws/copernicus-dem/
- Collectie en voorwaarden: https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
- Licentie-PDF: https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf

## Onzeker
- De PDF bevat ook een strengere licentie (GLO-30-R, en een algemene licentie die niet-commercieel gebruik oplegt aan "overige gebruikers"). De publieke AWS-versie hoort volgens de registry bij de vrije WorldDEM-licentie, maar het verschil tussen de varianten is verwarrend; voor een commerciële release laten nakijken.
- 30 m per pixel is grof voor laag vliegen; zonder extra detail ziet het terrein er dichtbij vlak en zacht uit.
- Het is een oppervlaktemodel: bos en gebouwen staan als bulten in de data en moeten eruit gefilterd of gladgestreken worden.
- Niet gedownload of getest.
