---
bron: https://github.com/JSBSim-Team/jsbsim/blob/master/src/models/FGLGear.cpp
datum: 2026-12-04
thema: 8 Vliegen en landen
soort: techniek (broncode van een klassieke vluchtsimulator)
licentie: LGPL-2.1 (LICENSE in de repo)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
`FGLGear.cpp` is het grondcontact van JSBSim (2380 sterren, repo nog actief, dit bestand laatst gewijzigd 09-02-2026). Elk wiel of contactpunt is een veer met demper langs de poot, met aparte demping bij in- en uitveren, plus statische, dynamische en rolwrijving en een zijkracht volgens Pacejka's Magic Formula. De gemelde FlightGear-wikipagina gaf 403; de broncode zelf is gelezen.

## Waarom waardevol voor EL CARTEL
- Een vrachtwatervliegtuig landt ook op strookjes, rolt een helling op of raakt een steiger. De bestaande JSBSim-notitie gaat over drijvers op water, de MSFS-primer geeft wrijvingsgetallen; dit is de concrete rekenregel voor het contact zelf.
- Drie kleine trucs die een spelbouwer meteen helpen:
  - De indrukkingssnelheid wordt begrensd op indrukking / tijdstap. Zo knalt een wiel dat in één stap diep de grond in gaat er niet met een enorme kracht uit.
  - Uitveren wordt harder gedempt dan inveren. Standaard voor romp- en vleugelcontact: demping bij uitveren is 10 × die bij inveren, en de veer is gelijk aan het leeggewicht per voet indrukking. Dat voorkomt stuiteren.
  - De zijkracht van een band volgt `D·sin(C·atan(Bx − E(Bx − atan Bx)))` met als standaard B = 0,06, C = 2,8, D = 0,8, E = 1,03. Eén regel voor slippen bij zijwind op een strook.
- Echte startwaarden uit de meegeleverde Cessna 172 (`aircraft/c172x/c172x.xml`), neuswiel: statische wrijving 0,8, dynamische 0,5, rolwrijving 0,022, veer 1800 lbs/ft, demping 500 en bij uitveren 2000 lbs/ft/s, maximale stuurhoek 10°.
- Een crashgrens die je kunt overnemen als spelregel: een daalsnelheid bij contact boven 1,4666 × 30 ft/s (ongeveer 13 m/s) telt als crash.

## Hoe te gebruiken
LGPL-2.1: de C++-code niet in het spel plakken of porten zonder de LGPL-voorwaarden; voor een browsergame is dat onhandig. Gebruik het als meetlat en schrijf de formules zelf in JS (een veer-dempermodel en de Magic Formula zijn algemene natuurkunde). Rapier of Jolt kunnen het contact ook leveren; vergelijk dan hun gedrag met deze waarden. Niet namaken: alleen wat het gevoel maakt (niet stuiteren, slippen bij zijwind, harde landing = schade).

## Links
- Broncode: https://github.com/JSBSim-Team/jsbsim/blob/master/src/models/FGLGear.cpp (functies `ComputeVerticalStrutForce`, `ComputeSideForceCoefficient`, `CrashDetect`)
- Voorbeeldwaarden: https://github.com/JSBSim-Team/jsbsim/blob/master/aircraft/c172x/c172x.xml
- Wikipagina (gaf 403): https://wiki.flightgear.org/JSBSim_GroundReactions
- Verwant: [[2026-12-03 JSBSim Twin Otter en drijver-hydrodynamica]], [[2026-12-03 MSFS Flight Model Physics primer]], [[2026-12-03 Voertuigfysica in three.js cannon-es Jolt en Rapier]]

## Onzeker
- Eenheden zijn Engels (lbs, ft); omrekenen naar SI is nodig en een bron van fouten.
- Het commentaar in de code zegt zelf dat remmen en sturen tegelijk nog niet goed gaan, en dat de Pacejka-standaardwaarden voor een generiek wiel gelden, niet voor een specifieke band.
- Of een licht veer-dempermodel in JS stabiel blijft bij de tijdstap van een browsergame (60 Hz of minder op een zwakke laptop) is niet gemeten; JSBSim draait in FlightGear meestal op 120 Hz, dus vaste substappen zijn waarschijnlijk nodig.
- De wikipagina zelf is niet gelezen (403).
