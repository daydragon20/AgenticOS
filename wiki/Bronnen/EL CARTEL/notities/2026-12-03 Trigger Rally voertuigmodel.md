---
bron: https://discourse.threejs.org/t/why-trigger-rally-so-immersive/94369
datum: 2026-12-03
thema: Voertuigen in de browser (rijfysica, schade)
soort: techniek
licentie: forumpost zonder licentie; de gelinkte broncode (CodeArtemis/TriggerRally) is GPL v3, de spelinhoud mag niet worden herverdeeld (LICENSE.md gelezen)
commercieel: nee (GPL v3 en inhoud niet herbruikbaar; alleen lezen en leren)
tags: [el-cartel, bron]
---

## Wat het is
Een forumthread over waarom het browserspel Trigger Rally zo goed aanvoelt. In een antwoord van manthrax (2026-09-16) staat de kern: geen apart lichaam per wiel, maar een intern model van motorkoppel en aandrijflijn dat één chassis-lichaam aanstuurt, gedragen door vier raycasts, één per wiel; krachten worden direct in de simulatielus gezet tegen slippen en voor de invoer. Hij noemt ook een glad hoge framerate, geen geheugenallocaties in de hoofdlus (tegen haperingen door garbage collection) en een terrein met geomorphing-LOD uit een hoogtekaart. Hij linkt naar de bron.

## Waarom waardevol voor EL CARTEL
- De bron zelf is leesbaar: `server/public/scripts/game/vehicle.js` (ongeveer 28 kB, door Code Artemis, 2012-2013) met vaste constanten bovenaan voor veerstijfheid, demping, wielmassa, motorrem, slipverschillen en wielwrijving. Dat is een echt, afgestemd voorbeeld van "motormodel naar wielkracht" om tegen ons eigen voertuiggedrag te leggen.
- De repo leeft nog: 373 sterren, laatste push 2026-01-20, niet gearchiveerd; het is een klassieker voor browserracen.
- De drie levensregels uit de post (geen allocaties in de lus, strakke camera met kleine beweging, glad terrein) zijn direct toetsbaar op ons eigen spel.

## Hoe te gebruiken
Alleen lezen en meten. Code is GPL v3, dus niets in onze (gesloten) code overnemen; de spelinhoud mag niet herverdeeld worden. Het is een meetlat voor het gevoel van een raycast-voertuig, naast de Rapier-notitie in deze map. Nooit namaken.

## Links
- Thread: https://discourse.threejs.org/t/why-trigger-rally-so-immersive/94369
- Repo: https://github.com/CodeArtemis/TriggerRally
- Voertuigmodel: https://github.com/CodeArtemis/TriggerRally/blob/master/server/public/scripts/game/vehicle.js (de thread noemt de `v3`-tak; hoofdtak niet apart gecontroleerd)
- Licentie: https://github.com/CodeArtemis/TriggerRally/blob/master/LICENSE.md

## Onzeker
- De post bevat zelf geen getallen; de constanten haal ik uit de bron, niet uit het forum. Of de huidige bron nog hetzelfde model is, is niet nagegaan.
- De bron is van 2012-2013 en gebruikt een oude three.js met `define`-modules; hoe het op moderne three.js loopt, weet ik niet.
- Eén antwoord op de thread noemt de code "niets bijzonders"; dat is een mening, zonder meting. Het "immersieve" is een gevoel van de poster.
- Alleen grondvoertuigen, geen boten of vliegtuigen.
- Of de standaardtak `master` of `v3` de bron is die de post bedoelt, is niet uitgezocht.
