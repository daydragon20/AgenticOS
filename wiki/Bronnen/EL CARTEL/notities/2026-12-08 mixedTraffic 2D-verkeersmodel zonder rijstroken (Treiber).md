---
bron: https://github.com/MTGermany/mixedTraffic
datum: 2026-12-08
thema: 3 Voertuigen
soort: repo
licentie: GPL-3.0 (LICENSE-bestand, toegevoegd 2024-05-07; gecontroleerd via GitHub)
commercieel: nee (code niet overnemen; de gepubliceerde modelformules wel als idee)
tags: [el-cartel, bron]
---

## Wat het is
De JavaScript-broncode van Martin Treibers browsersimulatie voor "gemengd verkeer": auto's, vrachtwagens en fietsen/scooters op een volledig tweedimensionaal wegdek zonder vaste rijstroken (het MTM, "Mixed Traffic flow Model", gepubliceerd in Physica A 2018). `js/models.js` bouwt een zijwaartse snelheids- en ontwijklaag bovenop het bekende IDM/ACC-volgmodel; `js/road.js` houdt de voertuigen en randen (obstakels, muren, smalle doorgangen) bij. De repo is van dezelfde auteur als de al bewaarde traffic-simulation.de (1D, rijstroken). 17 sterren, niet gearchiveerd; laatste commit 2026-04-30, inhoudelijke modelcorrectie op 2026-04-24.

## Waarom waardevol voor EL CARTEL
- Havenwegen, markten en smalle eilandwegen met scooters en vrachtwagens door elkaar zijn precies waar rijstrookmodellen niet werken. MTM laat zien hoe voertuigen langs elkaar schuiven, een smalle doorgang delen en vastlopen of oplossen.
- Concrete beginwaarden uit `sim_main.js`: zijwaartse verzwakkingsschalen 0,20 m (langs) en 0,40 m (dwars) voor voertuig-voertuig, 0,15 m en 0,20 m voor voertuig-rand; maximale hoek met de wegas tan = 0,3; langsinteractie bij volledig zijwaartse positie teruggebracht met factor 0,1; vrachtwagens krijgen een rechtsbias 0,8.
- Een bruikbare meetlat voor "ziet mijn NPC-verkeer er vanuit de lucht geloofwaardig uit": het project levert beginsituaties (twee rijbanen met vier auto's naast elkaar, een ritssluiting, grote obstakels) die je naast een eigen verkeerslaag kunt leggen.

## Hoe te gebruiken
GPL-3.0: geen code naar EL CARTEL kopiëren. De onderliggende formules staan in het artikel (https://doi.org/10.1016/j.physa.2018.05.086, ook arXiv 1805.05076) en mogen als idee voor een eigen implementatie dienen. Het is een 2D-vlakmodel; voor wegen op heuvels, kustwegen en wegennetten met kruispunten blijft het IDM/MOBIL-model van traffic-simulation.de de praktischer basis.

## Links
- Repo: https://github.com/MTGermany/mixedTraffic
- Demo: https://www.mtreiber.de/mixedTraffic/ (bereikbaar, HTTP 200 gemeten op 2026-12-08)
- Model: https://github.com/MTGermany/mixedTraffic/blob/master/js/models.js
- Artikel: https://arxiv.org/abs/1805.05076
- Verwant: [[2026-12-04 traffic-simulation.de IDM en MOBIL verkeersmodel]]

## Onzeker
- Voor een vliegspel dat verkeer vooral van grote afstand toont, is dit waarschijnlijk meer detail dan nodig; de waarde zit in een gemeten "zo hoort het eruit te zien", niet in directe inbouw.
- Het model is ontworpen voor lage snelheden en dichte stromen; snelwegverkeer valt buiten de bedoeling.
- Het README is ruw (er staat een TODO-bestand en een mail-bestand in de repo); parameterwaarden zijn door de auteur gekozen voor de demo, niet voor een bepaald land of wegtype.
- Niet gedraaid: de getallen komen uit de broncode, niet uit een meting in de browser. Rekentijd per voertuig is niet gemeten.
