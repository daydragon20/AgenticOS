---
bron: https://www.youtube.com/watch?v=UTI9oii4J8w
datum: 2026-12-03
bron-datum: 2026-11-28
thema: JARVIS-scherm, handbesturing
soort: video + officiele documentatie (MediaPipe)
licentie: MediaPipe-repo Apache-2.0; de app uit de video heeft geen vermelde licentie (download via een Skool-groep)
commercieel: ja voor MediaPipe (Apache-2.0); de app uit de video niet
tags: [el-cartel, bron, youtube]
---

# Handgebaren met MediaPipe in de browser als JARVIS-scherm

## Wat het is
Ilya Savkin bouwt in een avond met Claude Code een "Jarvis"-scherm dat met de webcam je handen volgt, in Chrome. Gesproken vragen worden door Claude Code in stille modus (Haiku) beantwoord als zwevende glazen panelen met een schema. Je pakt een paneel met een knijp, verschuift het, trekt het met twee handen open voor een dieper schema, en gooit het weg. Een ander tabblad kun je als paneel de lucht in trekken. Het muziekdeel (snaren in de lucht, een klap om de muziekstand te starten) is voor de lol.

De techniek volgens de video: MediaPipe vindt 21 punten per hand, de afstand tussen twee punten (duim en wijsvinger) is het knijp-gebaar, gewone JavaScript in de browser en een kleine Node-server. Het antwoord van Haiku duurt 3 tot 5 seconden. Op een laptop zonder ventilator liep alles traag tijdens het opnemen.

Gecontroleerd: de officiele gids van Google voor Hand Landmarker (web) bevestigt 21 punten per hand met x, y en z, een tweede set in meters (wereldcoordinaten), links of rechts per hand, en het pakket `@mediapipe/tasks-vision` met een model `hand_landmarker.task`. Voor video is er `detectForVideo()`; die blokkeert de hoofddraad, dus de gids raadt een web worker aan.

## Waarom waardevol
Voor JARVIS is het een aanpak voor een scherm dat je zonder muis of toetsenbord bedient, met alles lokaal in de browser. De ontwerpkeuzes zijn bruikbaar: een gebaar is een afstand tussen punten (geen training nodig), de "pagina" is een paneel dat je verplaatst, openklapt en weggooit, en wat al klaar is komt direct, wat gegenereerd wordt kost enkele seconden.

## Hoe te gebruiken (een lat, nooit namaken)
- Bouw het zelf op de officiele MediaPipe-gids, niet door de app uit de video te installeren. Eerste meting: aantal beelden per seconde met alleen handen volgen, zonder rest van JARVIS erachter, en wat een knijp-gebaar aan vals alarm geeft.
- Neem als lat: een knijp als afstand, panelen die je verplaatst en weggooit, de mogelijkheid alles te pauzeren, aan te passen en over te nemen (Nathans eigen regel voor producten). Zet het zichtbaar aan met een uitknop voor de camera.
- Privacy: de handvolging draait lokaal in de browser. Beelden gaan niet naar buiten; controleer wel of het modelbestand van een Google-server wordt gehaald en host het zo nodig zelf.

## Links
- Video: https://www.youtube.com/watch?v=UTI9oii4J8w
- Officiele gids Hand Landmarker (web): https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker/web_js
- MediaPipe (Apache-2.0): https://github.com/google-ai-edge/mediapipe
- Gebarenherkenner (kant-en-klare gebaren): https://developers.google.com/edge/mediapipe/solutions/vision/gesture_recognizer/web_js

## Onzeker
- De app staat achter een aanmelding bij een Skool-groep. Er is geen broncode of licentie gezien; niets daarvan is gedownload, bekeken of gedraaid. Behandel het als onbetrouwbaar.
- De demo toont het scherm met hulp van kant-en-klaar voorbereide antwoorden op de vraag "hoe werkt dit"; wat live is (3 tot 5 seconden) is alleen het deel dat naar Haiku gaat.
- Of de licentie van het model `hand_landmarker.task` zelf dezelfde Apache-2.0 is als de repo, is niet gecontroleerd; lees de modelkaart voor gebruik.
- Geen meting van nauwkeurigheid, vals alarm of belasting op een gewone pc; de maker zegt alleen dat zijn ventilatorloze laptop vertraagde.
- De indeling van de 21 punten (duimtop, wijsvingertop) staat in de gids; de nummers zijn hier niet opnieuw nagelezen.
- Of dit past bij JARVIS' echte gebruik (kijken naar een scherm of juist vrije handen) is een ontwerpvraag voor Nathan.
