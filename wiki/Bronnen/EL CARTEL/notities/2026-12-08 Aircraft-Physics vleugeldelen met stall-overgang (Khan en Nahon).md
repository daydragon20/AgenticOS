---
bron: https://github.com/gasgiant/Aircraft-Physics
datum: 2026-12-08
thema: 8 Vliegen en landen voelt echt: flight model, camera, haptiek
soort: repo (Unity C#, vliegtuigfysica per vleugeldeel) en bijbehorend paper
licentie: MIT (LICENSE in de repo, gecontroleerd via de GitHub-API)
commercieel: ja (MIT, met behoud van de licentietekst)
tags: [el-cartel, bron]
---

## Wat het is
Een kleine Unity-bibliotheek die een vliegtuig opdeelt in vleugeldelen (`AeroSurface`: vleugel, stuk vleugel, staart) en per deel lift, weerstand en moment uitrekent uit invalshoek, snelheid en luchtdichtheid. Gebaseerd op Khan en Nahon, ICUAS 2015 ("Real-time modeling of agile fixed-wing UAV aerodynamics"). De kern is één bestand van ongeveer 250 regels (`AeroSurface.cs`) plus een `AircraftPhysics.cs` dat de krachten op een rigid body zet. 689 sterren. Aangemaakt in juni 2020; de laatste commit op `master` is van 20 maart 2021 (geen enkele commit sinds 2022); de README en een video leggen de opzet uit.

## Waarom waardevol voor EL CARTEL
- De bestaande notities (MSFS Flight Model Physics primer en het YASim-patroon uit de JSBSim-/FlightGear-notities) beschrijven "stall per oppervlak" als idee; YASim is GPL en MSFS een doc. Dit is de MIT-versie in compacte, leesbare code: je mag de aanpak dus 1-op-1 in JavaScript overzetten zonder licentieprobleem.
- Wat erin zit (gelezen in de broncode): lift-helling gecorrigeerd voor de slankheid van de vleugel; invloed van een klep op de nul-liftinvalshoek en de stallhoeken; een gladde overgang tussen "normale" en "gestalde" coefficienten met een koppelstuk van 5 tot 15 graden (kleiner bij uitgeslagen kleppen); in de stall een model naar een platte plaat op 90 graden; en een apart momentcoefficient. Geen tabellen per vliegtuig nodig: een vleugeldeel heeft maar een paar getallen (liftslope, nul-liftinvalshoek, twee stallhoeken, koorde, spanwijdte, huidwrijving).
- Een eerlijke waarschuwing van de auteur zelf: het model geeft ongeveer 1,5 keer te veel weerstand bij een Cessna 172 (modelbereik overschreden); hij compenseert met 1,5 keer meer stuwkracht. Dat is nuttig als vloer: ook wie de formules goed overtypt, moet afstellen tegen een bekende vlucht.
- Elk vleugeldeel heeft zijn eigen stall, dus een asymmetrische stall (een vleugel eerder) valt vanzelf uit de opzet; dat is ook het moment waarop het stall-buffet uit de Aurora Vibra-notitie zou beginnen.

## Hoe te gebruiken
Als referentie en meetlat voor ons eigen vliegmodel: zet de formules om naar JavaScript (zelf schrijven, MIT-tekst bewaren als code overgenomen wordt) en meet tegen de bekende gegevens van een Twin Otter of vergelijkbaar (zie JSBSim-notitie). Zet een eigen testvlucht naast de Unity-demo om de drempel van de eerste stall en de reactie op kleppen te vergelijken. Niet als bibliotheek: Unity-gebonden code, geen npm-pakket.

## Links
- Repo: https://github.com/gasgiant/Aircraft-Physics
- Kern: `Assets/Aircraft Physics/Core/Scripts/AeroSurface.cs`
- Paper: Khan en Nahon, ICUAS 2015, doi 10.1109/ICUAS.2015.7152411
- Verwant in de vault: MSFS Flight Model Physics primer, JSBSim Twin Otter en drijver-hydrodynamica, FALCON-S grondeffect, MouseFlight

## Onzeker
- De repo is sinds maart 2021 stil: ik beoordeel hem als klassieker (689 sterren, het bekendste open voorbeeld van dit paper), niet als onderhouden bron; "bekendste" is mijn indruk, niet geteld. Dat de wiskunde klopt voor de Cessna-demo is door de auteur zelf maar half bevestigd (1,5 keer te veel weerstand).
- Ik heb de code gelezen, niet gedraaid; de Unity-demo en de video niet bekeken. Het paper zelf heb ik niet gelezen; de weergave van wat erin staat is die van de README en de code.
- Het model is bedoeld voor wendbare drones; voor een zwaarder watervliegtuig zijn de standaardwaarden niet gekalibreerd. Drijver- en waterkrachten zitten er niet in.
