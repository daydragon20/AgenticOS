---
bron: https://github.com/iamtechartist/spell-vfx-pack
melding: https://x.com/techartist_/status/2130039155346534765 (7-12-2026)
datum: 2026-12-08
thema: VFX en vuur in three.js WebGPU
soort: bibliotheek-demo (acht effecten, vuur als GPU-vloeistofsimulatie, geluid uit code)
licentie: MIT voor code, modellen, geluid en afbeeldingen volgens de README; de naam en het logo "Techartist" vallen erbuiten. De herkomst van mage.glb en court.glb staat nergens, dus de MIT-claim op die modellen is niet te controleren. De textuur stone_diff.jpg is Poly Haven (CC0)
commercieel: code waarschijnlijk ja (MIT); de twee modellen niet gebruiken zolang de herkomst onbekend is
tags: [el-cartel, bron]
---

# Spell VFX Pack: vuur als echte vloeistofsimulatie

## Wat het is
Een kleine demo van Techartist (iamtechartist) met acht aanvalsspreuken die in real time in de browser draaien: vuurbal, vlampilaar, kettingbliksem, rotspieken, ijslansen, meteoor, arcane raketten en geestbladen. Een mage gooit ze naar een staande steen in een binnenplaats met lampen. Je kunt de tijd pauzeren, naar elk moment slepen of op een kwart van de snelheid kijken.

Wat ik in de repo zelf nagekeken heb (de post stelt het voor, de repo bewijst het):
- three.js 0.187 met Vite, alleen WebGPU en TSL-shaders (Node 20.19 of nieuwer).
- **Vuur is echt een vloeistofsimulatie**: een solver op de GPU met een raymarched renderer (`src/sim.js`, `src/volume.js`). Vuurbal, vlampilaar en meteoorinslag gebruiken hem. De post klopt hier.
- **Geluid zit niet in bestanden**: elke spreuk krijgt zijn geluid uit JavaScript, op dezelfde tijdstippen als het beeld, gerenderd in een worker. `tools/sound.mjs` kan een spoor naar WAV schrijven. Ook dit klopt.
- Repo is piepklein: 2 sterren, 2 commits, geen datum van de laatste commit zichtbaar. De post kreeg 74 likes en ongeveer 1.900 weergaven. Dit is een demo, geen onderhouden bibliotheek.

## Waarom waardevol voor EL CARTEL
- De zichtbare vlam is het zwakke punt van de meeste browsergames: platte deeltjesprites. Hier staat een voorbeeld van vuur dat zich als volume gedraagt. Voor EL CARTEL zijn dat een brandend wrak, een motor die rookt en vlamt, een tank die ontploft en een afgeschoten vliegtuig.
- De tijdbalk (pauzeren, slepen, kwart snelheid) is precies het gereedschap dat een bouwer nodig heeft om een effect per beeld te keuren. Dat past bij "eerst een beeld, dan bouwen" en bij de stills-op-vaste-tijden van [[Werkwijze visuele QA]].
- Effecten zijn gekoppeld aan één lijst met tijdstippen, voor beeld én geluid. Dat is dezelfde gedachte als [[notities/2026-12-03 MANIFEST skill één klok en manifest]].

## Hoe te gebruiken (een lat, nooit namaken)
- Als lat voor "hoe goed kan een vlam in three.js WebGPU eruitzien": open de livedemo naast onze eigen explosie en kijk wat ontbreekt (volumegevoel, hitte, licht op de omgeving).
- De solver lezen als uitleg hoe vloeistof op de GPU in TSL past. Een eigen versie voor EL CARTEL bouwen op onze eigen eisen en meten op de zwakste laptop, niet de code overnemen.
- Eerst vragen wat het kost: een vloeistofsimulatie per effect zal duur zijn; de repo noemt geen fps of frametijd. Vergelijk altijd met een goedkope variant uit [[notities/2026-12-06 three.quarks deeltjes- en VFX-bibliotheek]] of [[notities/2026-12-06 nixie-fx deeltjes met WebGPU-simulatie en clusterlicht]], op dezelfde scène.
- Het geluid niet overnemen: onze regel is dat spelgeluid uit echte opnames komt (GELUIDBANK) en niet uit oscillator-achtige synthese. Het idee dat geluid en beeld uit dezelfde tijdlijn komen, is wel bruikbaar.
- Niets geïnstalleerd, niets gedraaid.

## Links
- Repo: https://github.com/iamtechartist/spell-vfx-pack
- Demo: https://iamtechartist.com/spell-vfx-pack
- Post: https://x.com/techartist_/status/2130039155346534765
- Dezelfde maker heeft ook `coastal-simulation` (golven, schuim, nat zand, spray, 69 sterren), `ocean-simulation` (FFT/JONSWAP, schuim, caustics, tropisch eiland, 46 sterren) en `tideglass-cove` (26 sterren) op https://github.com/iamtechartist. Die zijn voor EL CARTEL waarschijnlijk interessanter dan de spreuken, maar ik heb hun licentie niet gelezen: apart keuren.

## Foto's
![[kijkers/beelden/x-2130039155346534765.jpg]]

## Onzeker
- Geen fps of frametijd van de solver, op geen enkele GPU. Of het vuur op een gewone laptop draait, is onbekend. De demo zelf waarschuwt dat ze snelle graphics nodig heeft.
- Alleen WebGPU. Spelers zonder WebGPU zien niets; er is geen WebGL-terugval vermeld.
- Herkomst van `mage.glb` en `court.glb` onbekend. "Gebouwd met Claude" komt uit de post en is niet te controleren.
- Welk deel van de vloeistofsolver eigen werk is en welk een bekende techniek (Stam-solver) volgt, heb ik niet nagekeken.
- Ik heb de demo niet geopend; de screenshot is van de post.
