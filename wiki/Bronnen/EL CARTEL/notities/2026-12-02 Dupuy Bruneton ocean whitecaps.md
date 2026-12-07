---
bron: https://liris.cnrs.fr/Documents/Liris-5812.pdf
datum: 2026-12-02
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist in real-time
soort: techniek
licentie: onbekend (ACM-technical brief, SIGGRAPH Asia 2012; PDF door de auteurs gehost; geen licentieregel in de tekst)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een korte vakpublicatie van Jonathan Dupuy en Eric Bruneton (3 pagina's, 2012) over schuimkoppen (whitecaps) op een oceaan op de gpu. De schuimdekking volgt uit een criterium op de golfvervorming dat lineair te voorfilteren is, zodat mipmaps en textuurfiltering het schuim netjes afvlakken op afstand. Zelf de PDF gelezen: de golven komen uit het Tessendorf-model (FFT), met meerdere patronen over verschillende delen van het spectrum.

## Waarom waardevol voor EL CARTEL
- De kern is concreet: schuim waar de Jacobiaan-determinant van de horizontale verplaatsing onder een drempel zakt (de oppervlakte "klapt om"). Dat is de wiskundige basis van veel moderne oceaanschuim, ook in [[2026-12-02 web-ocean WebGPU oceaan met schuim]].
- Geeft de reden achter anti-aliasing op afstand: de bijdrage van schuim blijft correct gemiddeld als je hoger vliegt. Dat is precies het probleem van een vliegspel boven open water, waar je van dichtbij naar kilometers kijkt.
- Is een klassieker: de aanpak is goedkoop (een paar milliseconden volgens de auteurs) en past dus bij zwakkere laptops.

## Hoe te gebruiken
Het is een artikel, geen code. Lees het voor de formule en de filteropzet en bouw dan zelf; geen tekst of figuren overnemen. Wil je er een bron van maken in het spel, controleer dan de ACM-voorwaarden voor de figuren. De methode zelf (een formule) is een idee dat je vrij mag toepassen, maar dat is mijn aanname, geen juridisch advies.

## Links
- PDF: https://liris.cnrs.fr/Documents/Liris-5812.pdf
- ACM-DOI: https://doi.org/10.1145/2407746.2407761
- Zie ook: [[2026-12-02 web-ocean WebGPU oceaan met schuim]]

## Onzeker
- De licentie is niet te achterhalen uit de PDF zelf.
- Het stuk is van 2012: de drempelwaarden en de textuur van het schuim zelf zijn eenvoudig; moderne gevallen (zoals persistent schuim met verval en drift) gaan verder.
- Of de gemeten milliseconden nog kloppen op huidige hardware is niet nagegaan.
