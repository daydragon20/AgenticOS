---
bron: https://unity.com/blog/engine-platform/free-vfx-image-sequences-flipbooks
datum: 2026-12-08
thema: 5 open asset-bibliotheken
soort: bibliotheek (beeldreeksen en flipbooks)
licentie: CC0 1.0, volgens de blogpost van Unity Labs zelf (post van 28-11-2016, linkt naar de CC0-tekst)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een reeks van 28 rook-, wolk-, vuur- en explosie-reeksen die Unity Labs Paris in Houdini maakte om zijn eigen real-time VFX-gereedschap te testen. Elke reeks is te downloaden als kant-en-klaar flipbook-vel, als HDR-EXR-reeks of als TGA-reeks. Namen onder meer: Cloud01 tot en met Cloud04, WispySmoke01 tot en met 03b, FireBall01 tot en met 04, Flame02 en 03, Explosion00 tot en met 02HD, CandleSmoke01, DiscSmoke01 en drie SmallFlame-varianten.

## Waarom waardevol voor EL CARTEL
- Dit zijn gerenderde, fotorealistisch bedoelde volumes, geen gestileerde sprites: precies wat de lat voor realisme vraagt voor motorrook, uitlaatpluimen, scheepsschoorstenen, brandende wrakken of een explosie bij een neerstorting. Een gestileerd CC0-pakket (zoals Kenney) kan dat niet leveren.
- De reeksen zijn los en van elkaar gescheiden (rook zonder vuur, vuur met temperatuur-kanaal, "-nofire" en "-light" varianten): bruikbaar om de kleur zelf in de shader te bepalen en dus in de tropische belichting te laten passen.
- Het aanvult de bestaande notities over deeltjesmotoren en vuur: die geven het gereedschap (three.quarks, JFlow, nixie-fx), dit is een bron van kant-en-klare beelden om ze mee te voeden.

## Hoe te gebruiken
CC0 volgens de bron, dus commercieel en zonder naamsvermelding. Gebruik de flipbook-zips (3 tot 5 MB per reeks) voor billboards in three.js: een textuurvel plus een frame-afspeler in de shader; of zet de EXR/TGA-reeksen zelf om naar een vel. Het is materiaal en meetlat: leg de eigen rook naast deze reeksen voordat we zelf een effect als "klaar" bestempelen. Zet de bestanden niet dubbel op schijf (opslagregel 2) en meet vrije ruimte voor het uitpakken van EXR-reeksen, die groot kunnen zijn. Downloaden vraagt Nathans akkoord; tijdens deze keuring zijn alleen de headers opgehaald.

## Links
- De post: https://unity.com/blog/engine-platform/free-vfx-image-sequences-flipbooks
- Voorbeeld van een directe download (gecontroleerd, HTTP 200, 3.001.400 bytes): https://unity3d.com/files/labs/downloads/vfx/assets01/Explosion01/Explosion01-flipbooks.zip
- Idem Cloud01 (3.007.131 bytes) en WispySmoke01 (4.646.205 bytes), zelfde pad met de reeksnaam
- CC0-tekst: https://creativecommons.org/publicdomain/zero/1.0/

## Onzeker
- Uit 2016: geen onderhoud nodig voor een beeldenreeks, maar er is nergens een apart licentiebestand in de zip bevestigd. De CC0 staat alleen in de blogpost; leg bij gebruik die URL vast in ons bronnenlog.
- Resolutie, aantal frames en kleurruimte per reeks staan niet in de post; niet uitgepakt of bekeken, dus de beeldkwaliteit is onbeoordeeld.
- Alleen drie van de 28 downloadlinks (Explosion01, Cloud01, WispySmoke01) zijn gecontroleerd, en alleen op bereikbaarheid.
- Flipbooks van rook zijn 2D: tegen het licht van een lage tropische zon en bij vliegen er dwars doorheen kan het billboard-effect verraden worden. Een volumetrische oplossing blijft de hogere lat.
