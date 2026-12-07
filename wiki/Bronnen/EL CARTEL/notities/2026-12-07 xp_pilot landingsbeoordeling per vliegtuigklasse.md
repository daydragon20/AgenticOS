---
bron: https://github.com/rwellinger/xp_pilot
datum: 2026-12-07
thema: 8 Vliegen en landen voelt echt
soort: repo (broncode en drempels van een landingsbeoordeling)
licentie: GPL-3.0 (LICENSE in de repo en licentiekop in de bronbestanden)
commercieel: nee voor de code (GPL); de getallen en de werkwijze zijn alleen meetlat
tags: [el-cartel, bron]
---

## Wat het is
`xp_pilot` is een X-Plane 12-plugin die vluchten logt en elke landing beoordeelt (BUTTER, GREAT, ACCEPTABLE, HARD, WASTED). 10 sterren, laatste code-commit 11-11-2026 (vluchtsamenvattingen, release 1.10.x), dus actief. De waarde zit in `src/landing_detector.cpp` en `src/flight_logger_logic.hpp`: een volledig uitgewerkte, leesbare beoordelingslogica met drempels, en geen vaag gevoel. Dit is ook de gekozen sterke bron voor de landingsbeoordeling; twee verwante repo's staan als vergelijking onderaan.

## Waarom waardevol voor EL CARTEL
- De drempels in de README (dalingssnelheid bij aanraking, in voet per minuut, "fpm") per klasse, in de volgorde butter / great / acceptable / hard (daarboven WASTED): ultra_light 75/150/250/400, light_ga 100/200/300/500, medium_ga 125/250/350/600, turboprop 150/275/400/650, vlj 200/350/500/750, heavy_jet 250/400/600/850. Dit is een kant-en-klare tabel die we kunnen afzetten tegen wat een watervliegtuig voelt als "zacht" of "hard".
- Een tweede maat naast de daling: verticale versnelling met grenzen 1,4 / 1,7 / 2,1 / 2,6 G voor alle klassen, en de slechtste van de twee beslist. In de code staat de verantwoording: 2,1 G als "harde landing" en 2,6 G als "ernstig" volgens de gangbare conventie bij vluchtdata-bewaking, de twee zachtere stappen daaronder geïnterpoleerd. Dit vangt een vliegtuig dat vlak neerploft: lage daling, hoge G.
- Meetdetails die je zelf makkelijk fout doet: de daling wordt afgeleid uit een venster van 30 hoogtemonsters (gladder dan de ruwe dataref, die piekt als de veerpoot indrukt), de G-waarde is een gemiddelde over dezelfde 30 monsters, en op 50 voet hoogte (15,24 m) staat een "poort" die de daling op dat punt interpoleert tussen de twee beelden eromheen. Een codecommentaar legt uit waarom: bij 20 beelden per seconde en 700 fpm beslaat één beeld ongeveer 3 voet, genoeg om de waarde scheef te trekken.
- Een zijwind geeft een mildere beoordeling: de daling wordt gedeeld door 1 + (zijwind/30 kn) x 0,4, dus tot 40% ruimer bij 30 kn, en half zo veel bij lichte wind; bij windstil nul. Klimmen bij de aanraking telt altijd als slechtste. Bij stuiteren telt de hardste klap, niet de zachte laatste; een terugsprong van minder dan 5 voet hoogte telt als stuiter, een hogere als aparte touch-and-go.
- Voor een vrachtspel is dit direct een schademodel: vracht en rompslijtage kunnen aan dezelfde twee getallen hangen. Voor een drijver komt dat net anders uit dan voor wielen, dus de tabel moet bij ons opnieuw worden afgeregeld.

## Hoe te gebruiken
GPL-3.0: de code niet kopiëren of vertalen in een gesloten spel. Gebruik de drempels en de redenering als meetlat en om te leren: eigen kleine beoordelaar, eigen drempels, afgeregeld op ons vliegmodel met de drijvers. De bron van de getallen noemt de auteur niet; het zijn keuzes van één ontwikkelaar, geen gemeten waarheid.

## Ook bekeken (SAMEN in deze notitie)
- **RenanMsV/landing_rate** (https://github.com/RenanMsV/landing_rate): FlightGear-add-on in Nasal, GPL-3.0 (LICENSE aanwezig), 15 sterren, laatste code-commit 11-10-2025 (PR #14), dus ouder dan een jaar maar geen twee. Rangen bad / acceptable / good / very-good / excellent, met `min-fpm` als ondergrens per rang: de code loopt van slecht naar goed en neemt de eerste rang waarvan de absolute daling de ondergrens haalt (dus bij L: 300 of meer is bad, 50 tot 100 is very-good; de ondergrens van excellent is niet gelezen). Voorbeeldwaarden per ICAO-wervelcategorie: L 300/200/100/50, M 400/300/200/100, H en J 600/400/200/100; een zweefvlieger (ask21-jsb) 120/80/50/35. In de code staat "need better data" bij de categorieën, en gebruikt wordt de ruwe aangegeven stijg/daalsnelheid, dus zonder het venster en de G-grens van xp_pilot. Nuttig alleen als tweede vergelijking en voor het idee dat het vliegtuig zelf een hint kan meegeven.
- **cpuwolf/XTouchDownRecorder**: afgekeurd, zie het antwoord (alleen gecompileerde .xpl-bestanden, geen broncode).

## Links
- Repo: https://github.com/rwellinger/xp_pilot
- README (tabel en G-grenzen): https://github.com/rwellinger/xp_pilot#aircraft-profiles
- Bron: https://github.com/rwellinger/xp_pilot/blob/main/src/landing_detector.cpp en https://github.com/rwellinger/xp_pilot/blob/main/src/flight_logger_logic.hpp
- Vergelijking: https://github.com/RenanMsV/landing_rate
- Verwant: [[2026-12-04 JSBSim FGLGear landingsgestel als veer en demper]], [[2026-12-03 JSBSim Twin Otter en drijver-hydrodynamica]]

## Onzeker
- Geen gemeten waarheid: de drempels zijn niet bij de bron verantwoord, behalve de 2,1 en 2,6 G uit de codecommentaar.
- Gemaakt voor X-Plane met wielstellen. Voor een watervliegtuig zijn "aanraken" en "stuiteren" op water anders dan op beton; de bijbehorende drempels zijn dus niet zomaar bruikbaar.
- De klasse "ultra_light" tot "heavy_jet" is voor verkeersvliegtuigen en GA gekozen; een Caravan of Otter op drijvers valt ertussen.
- Alleen de README, `landing_detector.cpp` en `flight_logger_logic.hpp` zijn gelezen, niet de hele repo.
