---
bron: https://designingsound.org/2014/08/11/vehicle-engine-design-project-cars-forza-motorsport-5-and-rev/
datum: 2026-12-03
thema: 12 Geluid
soort: techniek
licentie: artikel (alle rechten voorbehouden; ideeën vrij te gebruiken, tekst niet kopiëren)
commercieel: ja (alleen de ideeën)
tags: [el-cartel, bron]
---

## Wat het is
Een artikel van Cormac Donnelly op Designing Sound (11 augustus 2014) met interviews met de geluidsmakers van Project CARS (Stephen Baysted, Greg Hill), Forza Motorsport 5 en Crankcase Audio (REV). Het vergelijkt hoe motorgeluid uit echte opnames gebouwd wordt. Ouder, maar een klassieker op dit gebied.

## Waarom waardevol voor EL CARTEL
- Alles start bij echte opnames, wat past bij Nathans regel dat echte opnames voorgaan op synthese.
- Gekruiste loops (de meest gebruikte methode): stukken uit meerdere opnames, met spectrale analyse gekozen, zodat resonanties en geknetter blijven. Granulaire synthese op opnames klinkt volgens Hill snel synthetisch; hij combineert beide.
- Schaal van de lat: in Project CARS bestaat één auto uit ruim honderd losse wav-bestanden, gelaagd en gestuurd door de fysica. Forza 5 stuurt met tientallen fysica-parameters (toerental per onderdeel, gas, belasting, koppel, turbodruk, koppeling, versnelling).
- REV knipt een opgenomen toerentalverloop in losse zuigercycli die herhaald, overgeslagen of omgekeerd worden.
- Voor EL CARTEL: een propeller- of turbopropmotor heeft dezelfde vraag (toerental, belasting, gas). Het artikel geeft de maat: meerdere lagen uit echte opnames, gestuurd door de vliegfysica, niet één loop met playbackRate.

## Hoe te gebruiken
Als meetlat voor het motorgeluid: aantal lagen en welke fysicawaarden ze sturen. Geen geluid of tekst overnemen. In de browser betekent het: meerdere AudioBufferSourceNodes met crossfade op toerental en belasting.

## Links
- Artikel: https://designingsound.org/2014/08/11/vehicle-engine-design-project-cars-forza-motorsport-5-and-rev/
- Crankcase REV (genoemd in het artikel): https://www.crankcaseaudio.com

## Onzeker
- Gaat over auto's, niet over vliegtuigen; de vertaling naar propeller en turboprop is mijn afleiding.
- De tijdsclaim van REV (minuten tegenover dagen) komt van de maker zelf.
- Het artikel is van 2014; nieuwere middleware is er sindsdien, maar de principes zijn niet verouderd.
