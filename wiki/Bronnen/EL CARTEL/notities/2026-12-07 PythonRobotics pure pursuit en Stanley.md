---
bron: https://github.com/AtsushiSakai/PythonRobotics/tree/master/PathTracking
datum: 2026-12-07
thema: 3 voertuigen
soort: bibliotheek / referentiecode (Python, twee padvolgers voor een wagen met stuur)
licentie: MIT (LICENSE-bestand gelezen; GitHub toont "Other" omdat de kop "and other contributors" bevat)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Uit de bekende leerrepo PythonRobotics (31.045 sterren, laatste push 30-11-2026) twee korte, leesbare regelaars die een voertuig een vooraf bepaald pad laten volgen: `pure_pursuit` en `stanley_control`. Beide gebruiken het fietsmodel (een wiel voor, een wiel achter, wielbasis `WB` = `L` = 2,9 m). Code gelezen in `PathTracking/pure_pursuit/pure_pursuit.py` (laatste wijziging 07-06-2025, achteruitrijden toegevoegd) en `PathTracking/stanley_control/stanley_control.py` (laatste commit 04-05-2025, naamgeving).

## Waarom waardevol voor EL CARTEL
- NPC-voertuigen die een weg of kustweg volgen (vrachtwagens, bussen, een jeep op het eiland) hebben twee dingen nodig: waarheen kijken en hoe sturen. Dit zijn de twee klassieke antwoorden, met cijfers die je zo kunt proberen.
- **Pure pursuit** (letterlijk uit de code): vooruitkijkafstand `Lf = k * v + Lfc` met `k` = 0,1 en `Lfc` = 2,0 m (snelheid 10 m/s geeft dus 3 m vooruitkijken); hoek `alpha` van het voertuig naar het doelpunt op het pad; stuurhoek `delta = atan2(2 * WB * sin(alpha) / Lf, 1)`; stuurbegrenzing `pi/4`, tijdstap 0,1 s, snelheidsregelaar `Kp` = 1,0. Het doelpunt is het eerste padpunt dat verder weg ligt dan `Lf`. Voordeel: weinig afstelling, glad op rechte stukken, maar snijdt scherpe bochten af.
- **Stanley**: `delta = theta_e + theta_d`, met `theta_e` het koersverschil met het pad en `theta_d = atan2(k * e, v)` waarbij `e` de zijdelingse afwijking van de voorwiel-as tot het pad is; versterking `k` = 0,5; stuurbegrenzing 30 graden; `Kp` = 1,0. Voordeel: volgt het pad nauwkeuriger in bochten; nadeel: schokt bij een pad met knikken en wil een glad pad met een koersrichting per punt (`cyaw`).
- Als meetlat bij een eigen implementatie: een testbaan met een scherpe bocht, een S-bocht en een rechte; meet de grootste zijdelingse afwijking (in meters) bij 5, 10 en 20 m/s. Een bewust slechtere variant (te korte `Lfc`) moet zichtbaar slingeren.

## Hoe te gebruiken
MIT: code mag worden gekopieerd met de licentietekst, maar het is Python en matplotlib-demo; in het spel schrijf je het in JavaScript opnieuw (de twee kernformules zijn vijf regels). Gebruik de getallen als beginwaarden, niet als afstelling: `WB` = 2,9 m past bij een personenauto, niet bij een truck of bus (neem je eigen wielbasis; `Lfc` schaalt grofweg mee). Samen met een padzoeker (zie ngraph.path) en een verkeersmodel (IDM, voor afstand houden) heb je een volledige NPC-stap: route, voorganger, sturen.

## Links
- Map: https://github.com/AtsushiSakai/PythonRobotics/tree/master/PathTracking
- Bron: https://github.com/AtsushiSakai/PythonRobotics/blob/master/PathTracking/pure_pursuit/pure_pursuit.py en https://github.com/AtsushiSakai/PythonRobotics/blob/master/PathTracking/stanley_control/stanley_control.py
- Verwant: [[2026-12-03 ngraph.path A-ster padzoeker]], [[2026-12-04 traffic-simulation.de IDM en MOBIL verkeersmodel]], [[2026-12-03 Yuka game-AI voor three.js]], [[2026-12-03 Voertuigfysica in three.js cannon-es Jolt en Rapier]]

## Onzeker
- Alleen voor wagens met voorwielsturing en een wielbasis; geen model voor boten (driften, geen sturende wielen), vliegtuigen (hoogte, rolhoek) of aanhangers. Voor een schip of vliegtuig zou je het idee (vooruitkijkpunt) kunnen lenen, de formules niet.
- Alles uit de code gelezen, niet uitgevoerd; ik heb de prestaties van de regelaar bij onze snelheden niet bekeken. De parameters zijn demowaarden voor een simulatie met tijdstap 0,1 s, niet voor een spel met 60 beelden per seconde met een fysica-voertuig; daar werkt de stuurhoek via een wielmodel (Rapier/Jolt) anders.
- De stuurbegrenzing verschilt tussen de twee bestanden (45 graden en 30 graden), dus de twee zijn niet rechtstreeks vergelijkbaar zonder die gelijk te trekken.
