---
bron: https://www.youtube.com/watch?v=HJas6mdFDqI
datum: 2026-12-03
bron-datum: 2026-11-03 (short van 1:31)
thema: fysica, touwen, lianen, netten, zwermen
soort: video (short) + artikel (Jakobsen) + demo's (Muller) + kleine MIT-repo
licentie: Jakobsen-artikel auteursrecht Informa (lezen, niet kopieren); Muller-demo's repo zonder licentie (alleen lat); webgpu-spring-mesh MIT; three.js MIT
commercieel: de techniek is vrij te gebruiken; code alleen overnemen uit de MIT-bronnen
tags: [el-cartel, bron, youtube]
---

# Duizenden punten met afstandsbeperking: de truc van Hitman

## Wat het is
Een korte video (kanaal neener) over een gamevijand van honderden wormen. De uitleg in stappen:
1. Een worm met 12 stijve blokjes, elk met een eigen botsvorm en scharnier, kost bij 500 wormen (6.000 blokjes) te veel rekentijd.
2. Vervang de blokjes door punten die door een "touwtje" verbonden zijn. Een punt kan niet kantelen of draaien; de rekenaar duwt alleen een punt terug als het te ver van zijn buren raakt (afstandsbeperking).
3. Tegen de vloer: bak het level vooraf in een afstandsveld, een 3D-raster waarin elke plek het getal "afstand tot het dichtstbijzijnde oppervlak" bewaart. Eén opzoeking per punt; negatief betekent dat het punt in iets zit en eruit geduwd moet worden.
4. Wormen onderling: elk punt tegen elk punt is te veel, dus een raster (spatial grid) waarin een punt alleen punten in naburige cellen controleert.
5. Besturing: elk punt heeft maar een doel, richting de speler. Daardoor klimt de hoop tegen muren op en sluit zich weer.

De video noemt een truc uit een 26 jaar oude Hitman. Dat klopt: Thomas Jakobsen (IO Interactive) beschreef de methode voor Hitman: Codename 47 in "Advanced Character Physics": punten die hun vorige plek onthouden (Verlet), verbonden door afstandsregels die herhaald worden afgevlakt (relaxation), en botsing door een punt terug naar het oppervlak te schuiven. Hij laat er ook doeken, kettingen en stijve lichamen mee zien.

## Waarom waardevol
Voor EL CARTEL is dit het goedkoopste pad naar levende dingen: touwen en kettingen van schepen en kranen, lianen, vlaggen en netten, en bouwsteigers die meegeven. De kracht zit in het schrappen: geen botsingsvormen per schakel, alleen punten en afstanden. Het afstandsveld past bij wat een bouwspel toch al heeft (een vloer, een kade, een romp).

## Hoe te gebruiken (een lat, nooit namaken)
- Neem als lat: punten en afstandsregels (Verlet plus relaxatie), een vooraf gebakken afstandsveld voor de wereld, en een raster voor punt-tegen-punt. Meet eerst hoeveel punten Nathans pc bij een vaste beeldsnelheid haalt in three.js, eerst op de CPU, dan op de GPU. De video geeft die grens niet; die meting moet je zelf doen.
- Eerste proef: een enkel touw van 12 punten aan twee vaste punten, daarna honderden touwen, met een meting van beeldsnelheid per aantal punten.
- Leer van de bronnen, bouw je eigen versie. Lees Jakobsen voor het idee en Mullers "Ten Minute Physics" (deel 11 over het raster, 14 over doek, 15 over doek-zelfbotsing) voor de uitwerking in three.js.

## Links
- Video: https://www.youtube.com/watch?v=HJas6mdFDqI
- Jakobsen, Advanced Character Physics (Game Developer, 2003 herplaatsing): https://gamedeveloper.com/programming/advanced-character-physics
- Muller, alle demo's van Ten Minute Physics (three.js, geen licentie in de repo): https://github.com/matthias-research/pages
- Kleine MIT-voorbeelden in three.js met TSL op WebGPU (PBD met veerpunten): https://github.com/erik2810/webgpu-spring-mesh. Experimenteel, 1 ster, dus alleen als leesvoorbeeld.
- Officieel three.js-voorbeeld voor touw met een zachte-lichaam-bibliotheek (Ammo): `examples/physics_ammo_rope.html` in https://github.com/mrdoob/three.js. Dat is een andere techniek en bruikbaar om mee te vergelijken.

## Onzeker
- De short zegt "32 miljoen controles per beeld". Met 500 wormen van 12 punten is dat 6.000 punten; 6.000 tegen 6.000 is 36 miljoen, en elk paar eenmaal is ongeveer 18 miljoen. Het getal is dus een afronding of een eigen telling; neem het niet over.
- Het is een Unreal-voorbeeld (de tags noemen Unreal Engine). Dat het ook in three.js loopt, volgt uit de techniek, niet uit deze bron.
- Geen bron vond een three.js- of WebGPU-project dat touwen met afstandsveld en raster samen doet. Dat deel moet Nathan zelf bouwen en meten.
- Of de officiele three.js-voorbeelden een compute-doek hebben, is niet gecontroleerd; de lijst werd afgekapt.
- De Muller-repo heeft geen licentie. Zonder licentie is het geen toestemming om code over te nemen; lees en bouw opnieuw.

## Aanvulling 2026-12-05: Müllers "Chain of 100 Bodies" als stresstest voor hangende vracht
Bron: https://github.com/matthias-research/pages/blob/master/challenges/bodyChainPBD.html (code van 09-09-2020, hoort bij het paper over stijve lichamen met uitgebreide PBD; repo 928 sterren, nog steeds geen licentie).
- De opdracht is een harde, herhaalbare toets: 99 kleine blokjes (2 × 4 × 2 cm) en onderaan één blok van 20 × 4 × 20 cm dat 100 keer zo zwaar is, zwaartekracht 10 m/s², gewrichten afwisselend op tegenovergestelde hoeken, tijdstap 1/60 s. In de code: 40 substappen per frame en demping 1000 voor positie en rotatie.
- Waarom het telt voor EL CARTEL: een vrachtnet of container onder een vliegtuig of kraan is precies dat massaverschil (licht touw, zware last). Veel solvers rekken het touw dan uit of laten het trillen. Gebruik dit als proef voor elke touwkeuze (eigen Verlet, Rapier-touw, FORCE): rekt de ketting uit, blijft ze stil hangen, overleeft ze een ruk van de muis?
- De live demo laadt `threejs.org/build/three.js`, dat nu 404 geeft; de pagina werkt dus niet meer zoals ze is. Lees de code, bouw de proef zelf na met de specificatie hierboven. Geen licentie: niets kopiëren.
- Zie ook de touwen en zachte lichamen in Rapier: [[notities/2026-12-04 Rapier joints voor aanhanger en koppeling]].
