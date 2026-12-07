---
bron: https://github.com/pmndrs/ecctrl
datum: 2026-12-03
thema: Voertuigen in de browser (rijfysica, schade)
soort: bibliotheek
licentie: MIT (LICENSE en NOTICE gelezen; voorbeeld-animaties zijn CC0 van Quaternius)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Ecctrl (pmndrs, versie 2.0.2) is een toolkit voor React Three Fiber en Rapier met een karakter-controller, auto's en drones. De auto bestaat uit `EcctrlVehicle` met `ShapeCastWheel`-wielen; elk wiel krijgt aandrijfkoppel, werkt het wielhoeksnelheid bij, rekent slip uit via vooraf gebakken krommen en zet daarna lengte- en zijwaartse grip als impuls op het chassis. Een aparte `ThrustPropeller` maakt drones met stuwkracht en reactiekoppel per propeller. GitHub-metadata op 2026-12-03: 824 sterren, laatste push 2026-09-06, niet gearchiveerd, MIT.

## Waarom waardevol voor EL CARTEL
- De wielketen "koppel, wielsnelheid, slip, grip, impuls" is helder beschreven en dient als vergelijking met ons eigen voertuigmodel, inclusief aandrijvingsverdeling (AWD, RWD, FWD), rolweerstand, bandrelaxatie en stabiliteit bij lage snelheid.
- Motor en versnellingsbak instelbaar (pk, toerental, versnellingsverhoudingen, automatisch of handmatig), met uitleesbare waarden (`engineRPM`, `gearIndex`) voor een meter in de HUD.
- Grip komt uit bewerkbare krommen (LUT's) met een optionele Leva-editor: een tuning-aanpak die voor ons afstelwerk een voorbeeld kan zijn.
- De drone-module (stuwkracht en koppel per propeller, snelheids- of positieregeling) is het enige hier dat dicht bij vliegen komt en toont hoe je stabilisatie bovenop echte krachten legt, in plaats van snelheid direct te zetten.
- Er is een levende demo met auto's en drones op ecctrl.app (antwoordt met HTTP 200).

## Hoe te gebruiken
MIT: bibliotheek mag direct gebruikt worden, met behoud van licentie en NOTICE. Het is een meetlat en bouwsteen, niet een mal: het rijgevoel en de afstelling van onze voertuigen blijven eigen werk. Vereist React Three Fiber en `@react-three/rapier`, en three >= 0.184; past dus alleen als ons spel die stapel gebruikt, anders alleen lezen. Naast de Rapier-controller-notitie in deze map: dit is een andere, eigen wielmodel.

## Links
- Repo: https://github.com/pmndrs/ecctrl
- Demo: https://ecctrl.app/
- Docs: https://github.com/pmndrs/ecctrl/blob/main/docs/api-reference.md
- Changelog: https://github.com/pmndrs/ecctrl/blob/main/CHANGELOG.md

## Onzeker
- Ik heb de demo niet gespeeld en geen frametijd of rijgevoel gemeten; alleen README en metadata gelezen.
- Geen schademodel gevonden: de README noemt geen voertuigschade of vervorming.
- Het is een React Three Fiber-pakket; of ons project dat gebruikt is niet nagegaan. Rapier-WASM voegt laadtijd en bundelgrootte toe.
- De drone-regeling is voor kleine quadcopters, niet voor vliegtuigen met vleugels; de aerodynamica van een echt vliegtuig zit er niet in.
- Versie 2.0 is van juni 2026 en jong; de API kan nog veranderen.
