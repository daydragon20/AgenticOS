---
bron: https://blog.maximeheckel.com/posts/shaping-light-volumetric-lighting-with-post-processing-and-raymarching/
datum: 2026-12-07
thema: 2 lichten
soort: techniek (blogartikel met shadercode, 10-06-2025)
licentie: geen licentie bij het artikel; de blogrepo (maximeheckel/blog.maximeheckel.com, 751 sterren) heeft een MIT-bestand, maar of dat de artikeltekst en shadercode dekt is niet duidelijk
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een uitleg, stap voor stap, van een nabewerkingseffect in three.js (met de pmndrs `postprocessing`-klasse `Effect`, WebGL) dat een zichtbare lichtkegel in de lucht tekent. Per pixel marcheert een straal door de wereld, en bij elke stap wordt gevraagd: ligt dit punt binnen de kegel (een afstandsfunctie, `sdCone`, met `coneAngle`), staat het in de schaduw (schaduwkaart van een aparte lichtcamera), en is de scène-diepte nog niet bereikt. Daarna komen demping met de wet van Beer, een fasefunctie, ruisdichtheid (fbm) en blue-noise-dithering.

## Waarom waardevol voor EL CARTEL
- Dit is de vorm die de bestaande notities missen: een kegel met scherpe rand. De godrays-notitie gaat over zon- en puntlicht (schaduwkaart van een DirectionalLight), het officiële WebGPU-voorbeeld over één mistdoos van 20 bij 10 bij 20. Een vuurtorenbundel, een heli-zoeklicht of een koplamp in de mist is een kegel, en deze post laat precies die vorm zien.
- Harde getallen (letterlijk bij de bron gecontroleerd): `coneAngle` standaard 40 graden; `NUM_STEPS` van 250 naar 50 en `STEP_SIZE` van 0,05 naar 0,5, dus 5000 stappen per pixel naar 100 "met vergelijkbare kwaliteit"; schaduwtexture standaard 256 bij 256, de schrijver kiest zelf 512 bij 512; de lichtcamera krijgt een `fov` gelijk aan de kegelhoek.
- De kostenregels zijn bruikbaar als opzet voor een kwaliteitsschaal: minder stappen geeft een lichtkegel die te vroeg ophoudt, grotere stappen geeft banding, en blue noise (een textuur met een offset die elk frame schuift, `frame % 32`) verbergt die banding. Stoppen bij scène-diepte of `cameraFar` spaart werk en voorkomt licht dat door muren heen schijnt.
- Het effect is schermruimte: de kosten hangen aan het aantal pixels en stappen, niet aan scène-complexiteit (staat zo in het artikel).

## Hoe te gebruiken
Alleen als meetlat en kennis; geen code overnemen (geen licentie voor de post, dus "commercieel: onbekend"). De techniek zelf (kegel-afstandsfunctie plus schaduwkaart plus raymarch) is algemeen en zelf te schrijven. Proef: één vuurtorenbundel op een testeiland, eigen implementatie, GPU-tijd (stats-gl) bij 50 en 100 stappen en op volle en halve resolutie, naast hetzelfde beeld zonder de pass. Combineer met `layers`-selectie uit het three.js-voorbeeld zodat alleen enkele lichten volumetrisch zijn.

## Links
- Artikel: https://blog.maximeheckel.com/posts/shaping-light-volumetric-lighting-with-post-processing-and-raymarching/
- Blogrepo: https://github.com/maximeheckel/blog.maximeheckel.com
- Verwant: [[2026-12-04 three.js WebGPU volume lighting voorbeeld]], [[2026-12-05 three-good-godrays zonnestralen met schaduwkaart]], [[2026-12-02 takram three-clouds volumetrische wolken]], [[2026-12-03 stats-gl GPU-tijd meten]]

## Onzeker
- Geen FPS-cijfers in het artikel; "vergelijkbare kwaliteit" is zijn oordeel op een beeld, niet gemeten tegen een referentie. Hardware onbekend.
- WebGL en `postprocessing`, geschreven met React Three Fiber: niet rechtstreeks bruikbaar op WebGPURenderer/TSL; vertalen is eigen werk.
- Eén kegel met één schaduwkaart per lamp; meerdere volumetrische lampen tegelijk zijn niet behandeld.
- De lichtcamera-schaduwkaart is nodig; die staat niet vanzelf klaar voor een lamp die we verder kaal houden.
