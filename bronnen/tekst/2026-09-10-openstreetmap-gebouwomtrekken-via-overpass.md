---
soort: tekst
datum: 2026-09-10
titel: "OpenStreetMap gebouwomtrekken via Overpass"
herkomst: door Nathan zelf gegeven
tags: [bron, tekst]
---

# OpenStreetMap gebouwomtrekken via Overpass
Gebouwomtrekken, wegen, water en groen van elke plek - gratis, geen sleutel.

  geocoderen:  https://nominatim.openstreetmap.org/search?q=<adres>&format=json
               (zet een echte User-Agent, anders weigert hij)
  bevragen:    POST https://overpass-api.de/api/interpreter met data=<query>

In Vlaanderen zijn de gebouwomtrekken meestal uit het GRB van Digitaal Vlaanderen
overgenomen en dus opgemeten. Waar je NIET op mag vertrouwen: building:levels ontbreekt
vaak en height bijna altijd - die zijn met de hand ingetypt.

Kant-en-klaar, inclusief omrekenen naar meters en een leesbare plattegrond-PNG:
  C:\Dev\3D_PIPELINE\Tools\plaats_ophalen.py --lat .. --lon .. --straal 300 --naam ..

Let op de cosinus: een graad lengte krimpt met de breedtegraad. Op 51 graden noord is dat
nog ~70%; wie dat vergeet bouwt 30% te breed.
