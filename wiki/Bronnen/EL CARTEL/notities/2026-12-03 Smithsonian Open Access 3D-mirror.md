---
bron: https://source.coop/harvard-lil/smithsonian-open-access
datum: 2026-12-03
thema: 5 Open asset-bibliotheken
soort: bibliotheek (3D-scans, beelden, metadata)
licentie: publiek domein / CC0 (Smithsonian Open Access)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een spiegel door het Library Innovation Lab van Harvard van de Smithsonian Open Access-collectie: ongeveer 9,1 miljoen bestanden uit meer dan 20 Smithsonian-musea, met een map `3d/` (GLB, glTF of OBJ per object, met metadata), beelden, metadata en Parquet-catalogi om te doorzoeken. Openbaar, wekelijks bijgewerkt volgens de README; laatste update op de pagina 24-07-2026.

## Waarom waardevol voor EL CARTEL
- Het National Air and Space Museum (NASM) zit in de collectie: echte scans van vliegtuigen en onderdelen zijn de beste referentie voor verhoudingen, details en materiaal van een realistisch vliegtuig.
- Ook gewone voorwerpen (gereedschap, kisten, scheepsonderdelen) als realistische props of als referentie bij het modelleren in Blender.
- Toegang zonder account: per bestand via de website, in bulk via de S3-endpoint met anonieme toegang.

## Hoe te gebruiken
- CC0: vrij te gebruiken, ook commercieel, zonder naamsvermelding (vermelden is wel netjes).
- Eerst zoeken in de Parquet-catalogi (bijvoorbeeld met DuckDB), dan gericht enkele bestanden halen. Nooit de hele spiegel binnenhalen: honderden terabytes, en de schijf zit bijna vol (opslagregels).
- Museumscans zijn zwaar en niet spelklaar: retopologie of decimeren, texturen verkleinen, keuren met [[2026-12-03 glTF-Validator als asset-poort]]. Gebruik ze als meetlat en referentie, of als prop na optimalisatie.

## Links
- Spiegel: https://source.coop/harvard-lil/smithsonian-open-access
- Smithsonian 3D-viewer: https://3d.si.edu/
- Zie ook [[2026-12-03 meshoptimizer en gltfpack]]

## Onzeker
- Hoeveel vliegtuigscans er echt als 3D-bestand in de spiegel zitten, is niet geteld; de pagina noemt NASM alleen als eenheid.
- De spiegelpagina zelf vermeldt geen licentietekst, alleen "publiek domein". Per object de rechten in de metadata nakijken; merknamen en logo's op vliegtuigen vallen niet onder CC0.
- Op de pagina staat "wekelijks bijgewerkt" maar de laatste update was 24-07-2026; mogelijk loopt de synchronisatie achter.
- Merkrechten van vliegtuigfabrikanten (vorm, naam) zijn een apart vraagstuk, los van de scanlicentie.
