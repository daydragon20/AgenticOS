---
bron: https://dougjam.github.io/demos/atmospheric-absorption/
datum: 2026-12-04
thema: 12
soort: techniek (interactieve demo met broncode)
licentie: geen LICENSE-bestand in dougjam/demos; DEMO_DISCLAIMER.md (versie 2026-04-06) staat delen en aanpassen toe voor educatieve doelen met naamsvermelding
commercieel: onbekend (alleen educatief toegestaan; formule zelf is een norm)
tags: [el-cartel, bron]
---

## Wat het is
Een interactieve Web Audio-demo van Doug James (Stanford, geluidssimulatie), gemaakt met Claude Code, die laat horen en zien hoeveel lucht een geluid dempt per frequentie volgens de norm ISO 9613-1. De demo rekent de absorptiecoëfficiënt uit (een klassieke term plus relaxatie van zuurstof en stikstof) als functie van temperatuur, luchtvochtigheid en druk, en speelt het resultaat af via een filterketen. De map is bijgewerkt in mei 2026.

## Waarom waardevol voor EL CARTEL
- Vliegtuigen, boten en stormen hoor je in onze wereld op honderden meters tot kilometers. Ver weg moet een motor dof klinken: hoge tonen sterven veel sneller uit dan lage. Bij 20 °C en 50 % vochtigheid is dat ongeveer 5 dB per km bij 1 kHz maar 160 dB per km bij 10 kHz.
- De uitvoering is goedkoop en direct overneembaar als idee: 10 peaking-biquads op octaafbanden (31,5 Hz tot 16 kHz, Q 1,41), elk met een gain gelijk aan de gewenste demping op die afstand. Via de AudioParams verander je dat zonder klikken terwijl een bron nadert. Een gewone lowpass met een gok-cutoff is het slechtere alternatief.
- Vochtigheid en temperatuur doen ertoe: de demping is niet monotoon in vochtigheid (piek rond 4 % bij 1 kHz, 19 % bij 10 kHz bij 20 °C), en koude lucht dempt meer. Een tropische, vochtige archipel klinkt dus anders dan een droge berg; dat kunnen we per weer of hoogte meenemen.

## Hoe te gebruiken
Meetlat en referentie: leg onze afstandsfilter naast deze curve (zelfde afstand, zelfde weer) en luister of het verschil hoorbaar is. De formule zelf komt uit de norm en uit de BSD-3-bibliotheek python-acoustics, dus die kunnen we zelf implementeren. Geen code uit dougjam/demos overnemen: geen licentiebestand en het vrijgeven is alleen educatief. De testclips in de demo hebben eigen licenties (deels CC BY-SA) en zijn niet voor ons.

## Links
- Demo: https://dougjam.github.io/demos/atmospheric-absorption/
- Broncode: https://github.com/dougjam/demos/tree/master/atmospheric-absorption (`app.js`, `iso9613.js`, `SPEC_AtmosphericAbsorption.md`, `python/`)
- Disclaimer: https://github.com/dougjam/demos/blob/master/DEMO_DISCLAIMER.md
- Verwant: [[2026-12-03 MSFS 2020 geluid wind cockpit en mixvolgorde]], [[2026-12-03 three-steam-audio ruimtelijk geluid met WASM]], [[2026-12-03 Omnitone ambisonics in de browser]]

## Onzeker
- De disclaimer zegt zelf dat de demo met AI gemaakt is en fouten kan bevatten; ik heb de waarden niet tegen de norm-tabel gecontroleerd (wel dat de code 10 banden met Q 1,41 gebruikt).
- Tien biquads per geluidsbron kosten CPU; bij veel bronnen tegelijk is één gedeelde keten per afstandsklasse misschien nodig. Niet gemeten.
- Commercieel gebruik van de code is niet geregeld (repo zonder LICENSE, 2 sterren).
