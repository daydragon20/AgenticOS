---
bron: https://zenodo.org/records/15353099
datum: 2026-12-04
bron-datum: vluchten februari 2024; record v2, aangemaakt 2025-05-08
thema: 5 Open asset-bibliotheken
soort: dataset (drone-fotogrammetrie, Pix4D)
licentie: CC BY 4.0 (Zenodo-record)
commercieel: ja, met naamsvermelding (Bastian van den Bout en Yolla Al Asmar, Universiteit Twente)
tags: [el-cartel, bron]
---

## Wat het is
Een fotogrammetrisch model van het gebied rond Pichelin, een dorp aan de voet van de bergen in het zuidoosten van Dominica (Caribisch vulkaaneiland), gemaakt uit loodrechte dronebeelden van februari 2024. Het hoort bij een onderzoek naar natuurrampen op kleine Caribische eilanden (Pichelin kende recent een aardverschuiving). Het is één zip van 1,6 GB (1.619.517.184 bytes), open toegankelijk: een HEAD op de downloadlink geeft 200 zonder aanmelden.

Inhoud volgens de zip-voorvertoning (43 bestanden): een vereenvoudigde getextureerde mesh als FBX (54 MB), OBJ (73 MB), PLY (44 MB) en DXF, met één textuur van 25 MB; een dichte puntenwolk (LAS, LAZ, PLY, XYZ, samen ruim 2 GB uitgepakt); een DSM en een DTM als GeoTIFF (ook in tegels).

## Waarom waardevol voor EL CARTEL
- Het is echte geometrie van een tropisch bergdorp, gezien zoals een piloot het op lage hoogte ziet: huizen, wegen en bos tegen een steile helling. Daarmee kun je meten in plaats van gokken: hoe dicht staan huizen, hoe breed zijn wegen, hoe steil zijn de hellingen, hoe groot zijn de boomkruinen.
- Het DTM (kale grond) en DSM (met gebouwen en bomen) zijn als hoogtekaart direct naast ons eigen terrein te leggen; het verschil DSM min DTM geeft de hoogte van begroeiing en gebouwen.

## Hoe te gebruiken
- Als referentie en meetlat, niet als spelwereld: de mesh is een ruwe scan van een bestaand dorp en hoort niet als asset in het spel. Bij elk gebruik naamsvermelding (CC BY 4.0).
- Eerst Nathans akkoord voor de download: 1,6 GB gezipt en uitgepakt ruim 3 GB, terwijl de schijf krap is (opslagregels: meten vóór groot schrijven, > 1 GB melden). Alleen de mesh-map en het DTM uitpakken, de puntenwolken niet. Regenereerbaar: ja (opnieuw te downloaden van Zenodo).

## Links
- Record: https://zenodo.org/records/15353099
- Zusterrecord Coulibistrie (alleen puntenwolk, kustdorp): https://zenodo.org/records/15224568

## Onzeker
- Pichelin ligt in het binnenland, niet aan zee: voor kustlijn en strand geeft dit niets. Het zusterrecord van het kustdorp Coulibistrie bevat alleen een puntenwolk (670 MB) en is daarom afgewezen.
- Gemaakt zonder grondcontrolepunten, dus de ligging kan verschoven zijn; voor vormen en verhoudingen maakt dat weinig uit.
- De resolutie van mesh en DTM staat niet op de pagina; de kwaliteit van de textuur (één jpg van 25 MB voor het hele gebied) is niet bekeken. Niets gedownload.
