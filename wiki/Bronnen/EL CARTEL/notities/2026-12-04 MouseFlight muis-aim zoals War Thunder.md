---
bron: https://github.com/brihernandez/MouseFlight
datum: 2026-12-04
thema: 8 Vliegen en landen voelt echt
soort: techniek
licentie: MIT (LICENSE-bestand en kop in elk script, Copyright Brian Hernandez)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
MouseFlight (v1.3) is een klein Unity-voorbeeld van de muisbesturing uit War Thunder: de muis richt een cirkel, het vliegtuig vliegt daar zelf naartoe. De oorspronkelijke repo is van Brian Hernandez (712 sterren, MIT, laatste commit mei 2019); de voorgestelde `Unity3D-Projects/MouseFlight` is een fork met 27 sterren. Oud maar af: een kleine, veel aangehaalde referentie voor deze besturing.

## Waarom waardevol voor EL CARTEL
- Lost het grootste probleem van vliegen met muis en toetsenbord op: de muis wordt een aanwijzer ("vlieg daarheen"), geen nagebootste stuurknuppel. Dat maakt een vrachtvliegtuig speelbaar voor iemand zonder joystick.
- De rig scheidt twee dingen: een lege transform die direct door de muis draait (het doelpunt op `Aim Distance` vooruit) en een camera die die richting soepel volgt. Zo blijft richten precies en de camera rustig. De HUD tekent twee merktekens: de muiscirkel en het kruisje waar de neus naartoe wijst.
- De demo-autopiloot (`Plane.cs`, ~100 regels) is direct te vertalen naar three.js: zet het doel om naar lokale coördinaten; yaw en pitch volgen de x- en y-component; roll mengt tussen "vleugels horizontaal" (`right.y` naar nul) en "agressief inrollen" naar het doel, met `InverseLerp(0, aggressiveTurnAngle, hoek)` (standaard 10°). Toetsen W/S en A/D overschrijven pitch en roll boven een drempel van 0,25.
- De auteur waarschuwt zelf dat proportionele sturing overschiet bij realistischere fysica en raadt een PID-regelaar per as aan: belangrijk voor een zwaar vrachtvliegtuig met traag reagerende massa.

## Hoe te gebruiken
MIT: de logica mag over in het spel, met de copyrightregel. In de praktijk schrijf je het opnieuw in three.js (het is C#/Unity) en laat je de autopiloot de stuurvlakken van ons eigen vliegmodel aansturen in plaats van rechtstreeks koppels te geven. Meetlat: landen op een korte eilandbaan moet met de muis even goed lukken als met toetsen. Overweeg een PID per as en een aparte besturing voor de eindnadering (de muis-aim is gemaakt voor manoeuvreren, niet voor flaren).

## Links
- Origineel: https://github.com/brihernandez/MouseFlight
- Autopiloot-voorbeeld: https://github.com/brihernandez/MouseFlight/blob/master/Assets/MouseFlight/Demo/Scripts/Plane.cs
- Rig: https://github.com/brihernandez/MouseFlight/blob/master/Assets/MouseFlight/Scripts/MouseFlightController.cs
- Fork die de zoeker vond: https://github.com/Unity3D-Projects/MouseFlight
- Verwant: [[notities/2026-12-03 Phil Crowther three.js vliegsim]], [[notities/2026-12-03 MSFS Flight Model Physics primer]]

## Onzeker
- Repo stil sinds 2019 en alleen Unity; er is geen three.js-versie en geen demo in de browser.
- De demo-fysica is extreem eenvoudig (constante stuwkracht plus koppels); hoe het aanvoelt op een echt vliegmodel met overtrek, moeten we zelf testen.
- Niet zelf gespeeld; het gedrag komt uit de README en de broncode.
