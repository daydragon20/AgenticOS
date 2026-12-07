---
bron: https://github.com/betaflight/betaflight/blob/master/src/main/fc/rc.c
datum: 2026-12-04
thema: 8 Vliegen, besturing, camera
soort: techniek (open firmware van een vluchtcomputer)
licentie: GPL-3.0 (code nooit overnemen; alleen de wiskunde als meetlat)
commercieel: nee voor de code (GPL besmet een gesloten spel); ja voor de algemene wiskunde, zelf geschreven
tags: [el-cartel, bron]
---

## Wat het is
Betaflight is de meest gebruikte open firmware voor FPV-drones (11.859 sterren, laatste commit 04-12-2026 op `master`). In `src/main/fc/rc.c` staan vijf manieren om een stickuitslag van -1 tot 1 om te zetten in een draaisnelheid in graden per seconde: `applyBetaflightRates`, `applyRaceFlightRates`, `applyKissRates`, `applyActualRates` en `applyQuickRates`. Piloten stellen die curves al jaren af; het zijn de meest uitgeteste stickcurves die openbaar zijn.

## Waarom waardevol voor EL CARTEL
- Een gamepad-stick is kort en onnauwkeurig. Een rechte lijn van stick naar rolsnelheid maakt landen op een smalle strook of een lagune zenuwachtig. Deze curves lossen precies dat op: rustig rond het midden, snel aan de rand.
- **Actual Rates** is het helderst om af te stellen, met drie knoppen die elk één ding betekenen: gevoeligheid in het midden (rcRate × 10 graden/s), maximale snelheid bij volle uitslag (rate × 10 graden/s), en expo die bepaalt hoe snel de curve van het ene naar het andere gaat (met een vijfde macht van de uitslag). Dat past goed bij een instellingenscherm voor spelers.
- **Betaflight Rates** toont de klassieke vorm: expo als menging van x en x·|x|³, een basis van 200 graden/s × rcRate, en een "superrate"-factor 1/(1 − |x|·rate) die alleen de rand versnelt; boven rcRate 2,0 stijgt de basis extra steil (factor 14,54).
- Een vrachtvliegtuig draait veel trager dan een drone; de getallen zelf zijn dus niet over te nemen, de vorm wel. Zo krijg je per as (rol, pitch, gier) een eigen curve, en kan muis/toetsenbord een andere curve krijgen dan een gamepad.

## Hoe te gebruiken
Als meetlat en referentie voor de vorm van de curve. GPL-3.0: geen regel code kopiëren, ook niet "vertaald" naar JavaScript. De formules zijn algemene wiskunde; schrijf een eigen functie met drie parameters (middengevoeligheid, maximum, expo), toon de curve in het tuningpaneel en stel hem af met echte gamepad-tests bij landen en taxiën. Begin met Actual Rates als model, omdat de knoppen in gewone taal uit te leggen zijn.

## Links
- Bestand: https://github.com/betaflight/betaflight/blob/master/src/main/fc/rc.c (functies rond regel 180-260)
- Repo: https://github.com/betaflight/betaflight
- Verwant: [[2026-12-04 MouseFlight muis-aim zoals War Thunder]], [[2026-12-04 In-game tuningpaneel met lil-gui of Tweakpane]], [[2026-12-02 MDN Gamepad vibrationActuator]]

## Onzeker
- Drones sturen op draaisnelheid (rate mode); een vliegtuig met een vliegmodel stuurt roeren aan. Of de curve op de roeruitslag of op een gewenste draaisnelheid moet werken, hangt af van ons vliegmodel en is niet getest.
- Regelnummers verschuiven bij nieuwe commits; zoek op functienaam.
- Er zijn geen spelersmetingen in de repo; dat deze curves "goed voelen" komt uit jarenlang gebruik door FPV-piloten, niet uit een studie.
