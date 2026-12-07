---
bron: https://www.asoundeffect.com/flight-simulator-2020-sound/
datum: 2026-12-03
thema: 12 Geluid
soort: interview (werkwijze van een sounddesignteam)
licentie: artikel op A Sound Effect, alle rechten voorbehouden; ideeën vrij te gebruiken, tekst niet kopiëren
commercieel: ja (alleen de ideeën)
tags: [el-cartel, bron]
---

## Wat het is
Een lang interview van Jennifer Walden (A Sound Effect, 3 november 2020) met het geluidsteam van Microsoft Flight Simulator 2020: audiodirecteurs van Microsoft en Asobo, opnemers van Dynamedion en Pole Position Production, en BOOM Library. Het gaat over opnemen van echte vliegtuigen, wind, cockpitgeluid en de volgorde in de mix.

## Waarom waardevol voor EL CARTEL
- **Mixvolgorde** van belangrijk naar minder: 1) motoren (toerental, propeller, terugslag), 2) radioverkeer, dat ook bij vol gas verstaanbaar moet blijven, 3) fysica (landing, snelheid, weer), 4) omgeving (ander verkeer, luchthavens). Een duidelijke regel voor wat moet wijken als er te veel tegelijk klinkt.
- **Twee soorten wind**: weerwind rond de luisteraar, gestuurd door de windsnelheid in de simulatie, met lagen die breder worden dicht bij de grond (bomen, water); en "luchtstroom" gestuurd door de snelheid en versnelling van het toestel (luchtsnelheid, stijgen, rollen). Gemaakt als mengsel van een windsynthesizer en echte windopnames.
- **Rammel- en piepgeluiden** per materiaal die reageren op versnelling langs drie assen; sommige opgenomen door kleine vliegtuigen fysiek te schudden. Goedkoop en sterk voor het gevoel van een oud vrachttoestel.
- **Cockpit**: hetzelfde motorgeluid binnen met filtering en isolatie; radio door een filter dat een piloten-headset nabootst.
- **Wereldgeluid** per biotoop (o.a. tropisch), gestuurd door weer, verkeer, nabijheid van luchthavens en bebouwing: een model voor eilandgeluid dat verandert met de plek.
- **Keuring**: elke echte overvlucht werd als video naast de versie in het spel gelegd. Dat past bij "klaar is het beeld naast de referentie", hier voor geluid.
- Opnamecijfers als lat: 16+ sporen per opname, minstens 2 opnames per toestel (4+ bij tweemotorige), ongeveer drie vliegtuigen per dag.

## Hoe te gebruiken
Als meetlat en checklist voor het geluidsontwerp: de mixvolgorde, de twee windlagen, rammel op versnelling en een A/B-vergelijking met echte opnames. In de browser na te bouwen met Web Audio en eigen of vrij gelicentieerde opnames (GELUIDBANK, Sonniss); niets uit MSFS zelf gebruiken. Echte opnames gaan voor op synthese, ook bij wind (synthese alleen als laag).

## Links
- Interview: https://www.asoundeffect.com/flight-simulator-2020-sound/
- Verwant in de notities: MSFS luidheidsdoelen per vliegtuigklasse, MSFS motorgeluid uit samples met RPM-blend, Sonniss GDC-bundel licentie, Designing Sound motorgeluid racegames

## Onzeker
- MSFS gebruikt Wwise en een eigen engine; hoe zwaar een vergelijkbare windlaag in Web Audio is, is niet gemeten.
- De werkwijze gaat over MSFS 2020; in MSFS 2024 kan veel veranderd zijn.
- Turbofan-geluid is daar gemodelleerd omdat opnemen niet mocht; voor turboprops en zuigermotoren nam men wel op. Geen exacte getallen over het aantal lagen per motor in het spel.
