---
bron: https://github.com/JSBSim-Team/jsbsim/blob/master/src/models/atmosphere/FGWinds.cpp
datum: 2026-12-07
thema: 8 Vliegen en landen voelt echt
soort: techniek (broncode van een klassieke vluchtsimulator)
licentie: LGPL-2.1 (LICENSE in de repo; de kop van het bestand zegt LGPL versie 2 of later)
commercieel: onbekend (LGPL: een port van de code is een afgeleid werk; zie "Hoe te gebruiken")
tags: [el-cartel, bron]
---

## Wat het is
`FGWinds.cpp` (647 regels) is de wind-, rukwind- en turbulentiemodule van JSBSim (2382 sterren, het bestand laatst gewijzigd 26-09-2026, twee echte codecorrecties voor de turbulentiefilters). Ze telt vier delen op tot één windvector: steady wind, een door de gebruiker gezette rukwind, een "één-min-cosinus"-rukwind en turbulentie. Er zijn drie turbulentiemodellen: een simpel "Culp"-model, het Dryden-model volgens MIL-F-8785C in de formulering van MIL-STD-1797A (de standaard in de constructor) en een Tustin-variant volgens een rapport van Yeager (1998) dat het broncommentaar noemt.

## Waarom waardevol voor EL CARTEL
- Een vrachtpiloot vliegt veel laag over zee en eilanden. Het milspec-model heeft precies voor lage hoogte een eigen deel: onder 1000 ft is de lengteschaal van de verticale turbulentie gelijk aan de hoogte zelf (hoogte afgekapt op minimaal 10 ft), en de sterkte (sigma) van de verticale windstoten is 0,1 maal de windsnelheid op 20 ft. Een rekenvoorbeeld van mij: 15 kn is ongeveer 25 ft/s, dus sigma ongeveer 2,5 ft/s, ongeveer 0,8 m/s. Tussen 1000 en 2000 ft wordt lineair gemengd (lengteschaal 1000 + (h-1000)/1000 x 750 ft), boven 2000 ft is de lengteschaal 1750 ft en komt sigma uit een tabel met zeven kansen op overschrijding (7 rijen, 12 hoogten, uit figuur 7 van MIL-F-8785C: bijvoorbeeld op 500 ft van 3,2 ft/s voor de zwakste tot 18,7 ft/s voor de sterkste curve). Index 0 zet turbulentie uit.
- Het simpele Culp-model is wat de kandidaat noemde met "max_vs 40 fps": dat getal hoort bij Culp, niet bij het milspec-model. Daar is de verticale turbulentie een sinus met standaard 10 Hz, gewicht (1 - Rhythmicity), plus toevallige pieken (om de 0,71 tot 1,21 s) die elk beeld met 0,9 verzwakken; amplitude 40 ft/s bij TurbGain 1,0 (ongeveer 12 m/s), en bij een vlieghoogte lager dan 3 spanwijdten wordt het lineair teruggebracht. Dit is een goedkoop model dat lijkt op turbulentie zonder een filter, met een zeer harde bovengrens.
- De één-min-cosinus-rukwind is een kleine formule: stijgt met (1 - cos(pi t / T_start))/2, blijft op 1 voor de gelijkblijvende tijd, en daalt symmetrisch. Je geeft start-, vaste- en eindduur, een grootte in ft/s en een richting. Handig als een scripted rukwind in een missie ("squall bij de landing").
- Een bruikbare les voor onze eigen implementatie, ruw uit de commit van 26-09-2026: de tijdconstanten van de filters horen te rekenen met de luchtsnelheid relatief aan de luchtmassa zónder de turbulentie zelf, anders drijft het Tustin-filter weg, des te meer bij kleinere tijdstap. Dat is precies de fout die je in een eigen vaste-stap-lus maakt.
- Rekentechnisch goedkoop: een handvol vermenigvuldigingen en een paar toestandsvariabelen per as per stap, geen tabellen groter dan 7x12. Dat past op een zwakke laptop.

## Hoe te gebruiken
LGPL-2.1 of later: een port naar JavaScript is een afgeleid werk. Gebruik het dus als meetlat om te leren en ga voor het spel zelf terug naar de openbare bron (MIL-F-8785C, MIL-STD-1797A, het Yeager-rapport) en schrijf eigen code met onze eigen constanten. Het enige wat we vergelijken: onze windbeleving tegen deze lage-hoogte-schaal. Zet in onze tuning meer waarde op het lage-hoogte-deel dan op de tabel boven 2000 ft.

## Links
- Bron: https://github.com/JSBSim-Team/jsbsim/blob/master/src/models/atmosphere/FGWinds.cpp
- Header: https://github.com/JSBSim-Team/jsbsim/blob/master/src/models/atmosphere/FGWinds.h
- Verwant: [[2026-12-04 JSBSim FGLGear landingsgestel als veer en demper]], [[2026-12-03 JSBSim Twin Otter en drijver-hydrodynamica]], [[2026-12-05 JSBSim koershouder en Sperry-autopiloot]]

## Onzeker
- Alleen de broncode is gelezen. De standaardinstelling (milspec, TurbGain 1,0, TurbRate 10, Rhythmicity 0,1) komt uit de constructor; of de gebruikelijke JSBSim-configuraties die overschrijven, is niet gecontroleerd.
- De waarden zijn voor vliegtuigen op militaire eisen; het model weet niets van de lijzijde of het zog van een eiland, dus het geeft geen thermiek of "vallen" in het zog van een berg.
- Er is geen JavaScript-port bekeken en niets gemeten aan kosten of aan hoe het voelt. De "turbulentiesterkte voor een watervliegtuig" blijft dus een afregeling.
