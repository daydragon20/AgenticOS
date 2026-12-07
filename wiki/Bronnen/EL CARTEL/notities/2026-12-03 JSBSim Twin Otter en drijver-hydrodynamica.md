---
bron: https://github.com/JSBSim-Team/jsbsim
datum: 2026-12-03
thema: 8 Vliegen en landen voelt echt
soort: techniek (open vliegmodel-bibliotheek met vliegtuig- en waterbestanden)
licentie: repo LGPL-2.1; systems/hydrodynamics.xml, hydrodynamic-planing.xml en hydrodynamic-planing-floats.xml LGPL-2.1+ (kop per bestand nagekeken); aircraft/DHC6/DHC6.xml zonder eigen kop (dus repo-licentie); aircraft/Short_S23 GPL-2+ (kop per bestand)
commercieel: ja voor de LGPL-delen met voorwaarden; nee/opletten voor de GPL-bestanden van de Short S23
tags: [el-cartel, bron]
---

## Wat het is
JSBSim is de bekende open vliegdynamica-bibliotheek (gebruikt door FlightGear), actief onderhouden: laatste commit op `master` 01-12-2026, 2.379 sterren. Elk vliegtuig is een XML-bestand met tabellen voor lift, weerstand en momenten. Naast de Twin Otter (`aircraft/DHC6/DHC6.xml`, Erik Hofman, 31 aerodynamische coëfficiënten) zit er ook een uitgewerkt watermodel in: algemene systemen voor drijfvermogen, waterweerstand en *planing* (het opglijden op de redan) volgens Wagner (1933, NACA-TM-1139), plus twee vliegboten die ze gebruiken: de Short S.23 en de Boeing 314.

## Waarom waardevol voor EL CARTEL
- Dit is wat de zoeker vroeg en beter: de echte bouwsteen voor het watervliegtuig zit niet in de DHC6, maar in `systems/hydrodynamic-planing-floats.xml`. Dat beschrijft per drijver een voor- en achterlijf (lengte, breedte, kielhoogte, eindpunt), de normaalkrachtfactor en de wrijving, en rekent uit waar het water de kiel snijdt en hoeveel draagkracht het glijvlak geeft. Precies de overgang "ploegen, op de redan komen, loskomen" die een waterstart moet laten voelen.
- `aircraft/Short_S23/Systems/Short_S23-hydrodynamics.xml` (1.531 regels, 19 tabellen) toont een volledig ingevuld voorbeeld: weerstand en trimmoment als functie van een snelheidscoëfficiënt C_V, de belastingscoëfficiënt C_Delta en de trimhoek (naar Dawson 1934), en ingevulde getallen voor de vleugeltipdrijvers. Zo zie je welke grootte-orde de krachten hebben.
- De DHC6-tabellen geven bruikbare startwaarden voor een STOL-tweemotorige vrachtkist met hoge vleugel: CL-alpha 5,81 per radiaal, CL-max 1,60, CD-0 0,02, stall rond 74 knopen, max. 12.500 lb. Goed om ons vliegmodel tegen te ijken ("voelt onze Otter even traag als hun Otter?").

## Hoe te gebruiken
Als meetlat en gegevensbron, niet als bibliotheek in de browser: JSBSim is C++ en er zit geen three.js-laag bij. De formules (Wagner-planing, C_V/C_Delta) zijn algemene natuurkunde en mag je zelf in JS schrijven. Getallen of hele XML-bestanden overnemen: de LGPL-bestanden mogen met naamsvermelding en het LGPL-bericht; de Short S23-bestanden zijn GPL-2+, dus daar alleen leren, niets in het spel zetten. Niet namaken: kies per effect wat het gevoel maakt (redan-overgang, neus die bij te hoge trim gaat stampen) en houd de rest eenvoudig.

## Links
- Repo: https://github.com/JSBSim-Team/jsbsim
- Twin Otter: https://github.com/JSBSim-Team/jsbsim/blob/master/aircraft/DHC6/DHC6.xml
- Drijvers (glijvlak): https://github.com/JSBSim-Team/jsbsim/blob/master/systems/hydrodynamic-planing-floats.xml
- Romp (glijvlak): https://github.com/JSBSim-Team/jsbsim/blob/master/systems/hydrodynamic-planing.xml
- Vliegboot-voorbeeld: https://github.com/JSBSim-Team/jsbsim/tree/master/aircraft/Short_S23

## Onzeker
- De DHC6 heeft in JSBSim een driewielonderstel, geen drijvers; de tabellen komen deels uit Aeromatic-schattingen ("BETA"), niet uit vlieg-testgegevens.
- Ik heb niets gedraaid; hoe goed het drijvermodel aanvoelt, weet ik alleen uit de opbouw van de bestanden.
- Er is geen kant-en-klaar watervliegtuig op drijvers (Beaver, Caravan) in de repo; dat moet je zelf samenstellen uit de DHC6-luchttabellen en de drijver-systemen.
- De eenheden zijn Engels (ft, lb); omrekenen is een bron van fouten.
