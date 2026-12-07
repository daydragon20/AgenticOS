---
bron: https://gamedeveloper.com/design/game-design-deep-dive-i-watch-dogs-2-i-s-invasion-of-privacy-missions
datum: 2026-12-03
thema: 10 Open-wereld-verhaal en missies
soort: werkwijze
licentie: artikel (alle rechten voorbehouden; ideeën vrij te gebruiken, tekst niet kopiëren)
commercieel: ja (alleen de ideeën, niet de tekst)
tags: [el-cartel, bron]
---

## Wat het is
Een "Game Design Deep Dive" op Game Developer (3 april 2017), geschreven door Christopher Dragert (lead programmer, Ubisoft Toronto). Hij legt uit hoe de Invasion of Privacy-missies in Watch Dogs 2 werken: geschreven scènes met motion capture die de speler op elk moment kan verstoren door te hacken, waarna de NPC's reageren en het verhaal toch afloopt.

## Waarom waardevol voor EL CARTEL
- Concrete regels voor geschreven scènes die de speler mag onderbreken, precies wat een vrachtpiloot krijgt bij het afleveren, onderhandelen of een radiogesprek dat door een gebeurtenis wordt verstoord:
  - Elk dialoogblok krijgt een "point of no return" uiterlijk 1,5 s na de start; de kern van het blok valt daarvoor. Onderbreking vóór dat punt: het blok herhaalt; erna: de rest wordt overgeslagen.
  - Reactie op een ingreep binnen ongeveer 1 s, door animaties kort te houden en de reactie op de volgende animatiegrens te laten vallen.
  - Patroon reageren, herstellen, hervatten; later versoepeld (sommige NPC's gaan naar een nieuwe basistoestand).
  - Elke ingreep verhoogt de spanning (geïrriteerd, boos, ontploffing).
  - Elke opname begint in de pose waar de vorige tak eindigde; takken die samenkomen eindigen in dezelfde pose.
  - Finales zonder vertakking, als laatste redmiddel om het verhaal netjes af te sluiten.
- Bruikbaar als meetlat: een missiescène in EL CARTEL is "klaar" als onderbreken nergens een gat of herhaalde zin oplevert.

## Hoe te gebruiken
Artikel, geen licentie voor de tekst: alleen de regels als meetlat gebruiken, in eigen ontwerp en eigen woorden. Niet de missies of scènes namaken. De getallen (1,5 s, ~1 s) zijn een startpunt voor onze eigen scènes, geen wet: zelf meten in de browser.

## Links
- Artikel: https://gamedeveloper.com/design/game-design-deep-dive-i-watch-dogs-2-i-s-invasion-of-privacy-missions

## Onzeker
- Watch Dogs 2 gebruikt volledige motion capture; EL CARTEL heeft dat niet. Pose-matching wordt bij ons eerder een kwestie van animatieclips en blending in three.js, wat niet getest is.
- Artikel is van 2017; de principes zijn tijdloos, maar de pagina noemt "Game Developer Staff" als auteur, de tekst zelf noemt Dragert.
