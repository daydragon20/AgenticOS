---
bron: https://discourse.threejs.org/t/speedmaxxing-a-three-js-racer-on-dubai-s-sheikh-zayed-road-with-cannon-es-crashes-and-an-fpv-replay-director/96230
datum: 2026-12-02
thema: Voertuigen in de browser
soort: voorbeeld
licentie: onbekend (geen broncode of licentie gepubliceerd)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een showcase-post (P3RPL3XITY, 1 november 2026, three.js-forum) over "Speedmaxxing", een gratis browser-racer op de Sheikh Zayed Road in Dubai, gebouwd in gewone three.js zonder engine. De post beschrijft twee technieken: hoe botsingen met verkeer worden afgehandeld (cannon-es) en een replay-regisseur met drone-camera.

## Waarom waardevol voor EL CARTEL
- Crash-aanpak als idee: een geraakte auto wordt een cannon-es-lichaam met massa naar voertuigsoort, een impuls op het contactpunt en spin bij een schuine klap; verkeer in de buurt wordt kinematische sensor, zodat een wrak de volgende auto kan raken en een kettingbotsing ontstaat. Wrijving tussen de dozen staat uit omdat die bij hoge snelheid "direct greep"; bandengrip en metaalgeschraap worden met de hand gedaan.
- Replay-opzet: de scène wordt 30 keer per seconde in een ringbuffer van ongeveer 11 seconden opgenomen (posities van alle voertuigen, lichten, puin, rook en vonken). Dat kan EL CARTEL gebruiken voor een "bekijk je crash/landing nog eens"-moment. De filmcamera volgt een Catmull-Rom-pad met veerwerking en tijdsvertraging, met een raycast tegen doorsnijden van objecten.
- Het delen van een clip: een 9:16-video wordt op het apparaat zelf gemaakt (canvas plus `MediaRecorder`), niets wordt geüpload. Handig voor een deelfunctie zonder server.

## Hoe te gebruiken
Alleen als idee en meetlat. Geen code beschikbaar, dus niets over te nemen; "nooit namaken": de ringbuffer-aanpak en het schermopname-idee zijn algemene technieken en kunnen zelf, op onze eigen manier, uitgewerkt worden.

## Links
- Post: https://discourse.threejs.org/t/speedmaxxing-a-three-js-racer-on-dubai-s-sheikh-zayed-road-with-cannon-es-crashes-and-an-fpv-replay-director/96230
- Spel (volgens de post): maxxing.games/speedmaxxing (niet zelf geopend)

## Onzeker
- Eén bericht van één maker, geen reacties; niets is onafhankelijk getoetst. Geen broncode, geen cannon-es-versie, geen parameters.
- Correctie op de kandidaat-omschrijving: de post zegt dat het verkeer in de buurt een kinematische sensor wordt, niet dat het dat na een botsing wordt. De botsing zelf zet de geraakte auto om naar een fysisch lichaam.
- Ik heb het spel niet gespeeld, dus of de crashes en de replay in de praktijk goed aanvoelen is onbekend.
- De post bevat ook niet-relevante zaken (tweespeler via Supabase, Arabische interface, politiedrone), niet beoordeeld.
- Dit is een racer op een rechte weg; een vliegspel in een open wereld heeft andere botsingen; overdraagbaarheid beperkt.
