---
bron: https://www.gamedeveloper.com/programming/water-interaction-model-for-boats-in-video-games-part-2
datum: 2026-12-02
thema: 8 Vliegen en landen voelt echt
soort: techniek
licentie: onbekend (artikel op Game Developer, auteursrecht bij de auteur/uitgever; geen open licentie vermeld)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Deel 2 van een tweedelige reeks van Jacques Kerner (Avalanche Studios), gepubliceerd 2016-01-08, over hoe boten in een spel op water reageren (volgens het artikel in de context van een grote open-wereldgame). Het water is een hoogteveld, het scheepsrompje een driehoeksnet. Het behandelt onderdompeling per driehoek, opwaartse kracht, demping en slamming (inslag op het water).

## Waarom waardevol voor EL CARTEL
- Precies de opzet voor een watervliegtuig of voor landen op zee: per frame bepalen welke rompdriehoeken onder water zitten (geen, één of twee ondergedompelde driehoeken per oorspronkelijke driehoek) en de druk per driehoek langs de normaal optellen. Een grof net volstaat voor stabiel gedrag.
- Demping die meeschaalt met de verhouding ondergedompeld oppervlak tegenover totaal rompoppervlak, in lineaire en kwadratische vorm: een uitleg waarom drijvende dingen anders eindeloos stuiteren.
- Slamming: een heftige inslag stopt de beweging bijna meteen, een zachte inslag geeft niets, daartussen een overgangsfunctie (lineair, macht, sigmoïde, stap). Dat is precies wat een harde landing op water moet voelen als "klap" versus "glijden".
- Is een meetlat voor "hoe grondig is genoeg" bij water-interactie in een spel dat commercieel is gelanceerd.

## Hoe te gebruiken
Het is kennis, geen code of licentie. Lees het, bouw het zelf (formule is algemeen natuurkunde) en kopieer geen tekst of figuren. Past goed op ons waterlandingsgedrag en op eventuele boten.

## Links
- Artikel: https://www.gamedeveloper.com/programming/water-interaction-model-for-boats-in-video-games-part-2
- Deel 1 staat op dezelfde site (niet apart gecontroleerd; zoek "Water interaction model for boats in video games" van Kerner).

## Onzeker
- De formules in het artikel zijn afbeeldingen die mijn tool niet kon lezen; de samenvatting hierboven is van de tekst eromheen. Bij het bouwen de figuren zelf nalezen.
- Het gaat om boten; vliegtuigen hebben bij waterlanding extra effecten (vleugels, drijvers, aërodynamica) die het artikel niet behandelt.
- Er is geen code of demo bij.
