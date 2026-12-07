---
soort: tekst
datum: 2026-09-10
titel: "Een YouTube-kanaal openspelen als de handle niet meer klopt"
herkomst: door Nathan zelf gegeven
tags: [bron, tekst]
---

# Een YouTube-kanaal openspelen als de handle niet meer klopt
Een YouTube-kanaal dat 0 video's oplevert is meestal geen leeg kanaal maar een verkeerde handle.

GEMETEN 10-09-2026: in _kanalen.json stond @ImanGadzi. De oogst leverde daar sinds de start
NUL video's op, en niets meldde dat -- de andere drie kanalen werkten, dus het logboek zag er
normaal uit. Het kanaal heet in werkelijkheid @ImanGadzhi, met een h.

HOE JE ZO'N BRON OPENSPEELT:
  1. toets of het adres klopt:
       yt-dlp --flat-playlist --playlist-end 5 --print %(title)s || %(id)s <kanaal>/videos
     Antwoord This channel does not have a videos tab = de handle bestaat niet (meer).
  2. zoek het echte adres via een video in plaats van via het kanaal:
       yt-dlp --flat-playlist --playlist-end 3 --print %(channel)s || %(channel_id)s || %(uploader_url)s ytsearch3:<naam>
     Dat geeft de kanaal-URL EN het channel_id (UC...). Het channel_id verandert nooit; een
     handle wel. Bewaar dus het channel_id erbij.

DE ALGEMENE LES: een bron die nul oplevert terwijl de rest werkt, is verdacht. Nul is een
uitkomst die je moet controleren, geen uitkomst die je mag overslaan.
