---
bron: https://advances.realtimerendering.com/s2006/Wenzel-Real-time_Atmospheric_Effects_in_Games.pdf
datum: 2026-12-08
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist
soort: techniek (conferentieslides, SIGGRAPH 2006, Crytek)
licentie: onbekend; geen open licentie vermeld. De formule is algemene wiskunde en mag je zelf programmeren; de slides en de shadercode van de dia niet kopieren
commercieel: ja voor de wiskunde zelf geschreven; de slides niet hergebruiken
tags: [el-cartel, bron]
---

## Wat het is
Slides van Carsten Wenzel (Crytek) over atmosferische effecten in CryEngine 2: hemellicht, mist, zachte deeltjes, wolken en een benadering van bliksemlicht, 39 pagina's, augustus 2006 (volgens de PDF-metadata en de titelregel). Het deel dat voor ons telt is "Global Volumetric Fog": mist die met de hoogte exponentieel dunner wordt, waarvan de totale dichtheid langs een kijkstraal in een gesloten formule is op te lossen, zonder lus en zonder extra texturen. Ik heb het PDF zelf uitgelezen en de formule en de shadercode gecontroleerd.

## Waarom waardevol voor EL CARTEL
- Laaghangende zeemist en een dunne nevel boven een lagune zijn precies een hoogtemist: dichtheid b maal e tot de macht min c maal hoogte. In eerdere rondes stond "geen open bron voor hoogtemist in TSL"; dit is de wiskunde erachter, in een paar regels.
- De oplossing is goedkoop genoeg voor een zwakke laptop: per pixel een lengte, een exponent en een deling. Geen raymarching, geen volume-textuur. Eén functie in een shader (of een TSL-node) die uit afstand en hoogteverschil tussen camera en punt een mistfactor maakt.
- Twee kanten van de formule: de dichtheid op de plek van de kijker (zodat mist op zeeniveau dichter is dan op 300 m hoogte), en de mistintegraal langs de straal. Bij een bijna horizontale straal (hoogteverschil kleiner dan ongeveer 0,01) valt de formule terug op gewone afstandsmist, anders deelt het door nul. Dat randgeval staat in de slides en is makkelijk te vergeten.
- Het slide-voorbeeld voegt ook "mistvolumes" toe (dozen en ellipsoiden door raytracen in de shader) en mengt de mistkleur met het hemellicht, zodat de mist aan de horizon in de kleur van de lucht overgaat. Voor een tropische archipel (lage mist die in de ochtend op het water ligt) is dat de goedkope variant naast de froxel-aanpak van Wronski.

## Hoe te gebruiken
Eerst als meetlat: bouw in een proefscene de formule als TSL-node en vergelijk met de mist van `three.js` (`Fog`, `FogExp2`) bij dezelfde dichtheid; kijk of de lage, plaatselijke zeemist er zichtbaar beter uitziet en meet de GPU-tijd (stats-gl) op de zwakste laptop. Schrijf de functie zelf uit de wiskunde, kopieer de dia-code niet (auteursrecht). Combineren met de Hillaire-/SkyMesh-hemel is een keuze van de eigenaar van het onderwerp mist.

## Links
- Slides: https://advances.realtimerendering.com/s2006/Wenzel-Real-time_Atmospheric_Effects_in_Games.pdf
- Aanvullend, zwaarder: Wronski, Volumetric Fog (SIGGRAPH 2014) in de vault
- Verwant: linegel water-optics en sky-haze skills (SkyMesh plus TSL-mist als goedkope vloer)

## Onzeker
- De formule in de dia is door de PDF-tekstlaag half onleesbaar (symbolen); de bijbehorende HLSL-code is wel leesbaar en daaruit heb ik de vorm gehaald. Zelf nalezen met een kleine rekenproef (integraal numeriek tegen de gesloten vorm) voor je hem inbouwt.
- Het is een uniforme-mist-in-één-hoogteprofiel: geen plaatselijke wolkjes mist, geen zonnestralen in de mist, en een vaste hoogterichting. Voor lichtbundels in mist zie de three.js-volumenotitie.
- Er staan in dit PDF geen frametijden voor mist op moderne hardware; de claim "goedkoop" volgt uit het aantal instructies, niet uit een meting.
- De slides stammen uit 2006; shadermodel 2/3 wordt genoemd. De wiskunde veroudert niet, de hardware-opmerkingen wel.
