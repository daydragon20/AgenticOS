---
bron: https://github.com/movsim/traffic-simulation-de
datum: 2026-12-04
thema: 3 Voertuigen
soort: repo
licentie: GPL-3.0 (gecontroleerd via GitHub-metadata)
commercieel: nee (code niet overnemen; formules wel, die zijn wetenschappelijk gepubliceerd)
tags: [el-cartel, bron]
---

## Wat het is
De JavaScript-broncode achter traffic-simulation.de, de bekende browsersimulatie van Martin Treiber (een van de bedenkers van het Intelligent Driver Model). `js/models.js` bevat het IDM en varianten (ACC, CACC) voor volgen en remmen, en MOBIL voor rijstrookwissels; de andere bestanden bouwen er scenario's mee (oprit, afrit, kruispunt, verkeerslichten). Gemeten op 2026-12-04: 1058 sterren, niet gearchiveerd, laatste push 29-10-2026; de laatste wijziging aan `models.js` zelf is van 05-08-2026.

## Waarom waardevol voor EL CARTEL
- De open wereld heeft wegen en havens; vrachtwagens en auto's die de speler vanuit de lucht ziet, moeten geloofwaardig optrekken, volgen en remmen. IDM doet dat met vijf parameters per bestuurder, goedkoop genoeg voor honderden voertuigen op een wegengraaf.
- Concrete beginwaarden uit de code: wenssnelheid 30 m/s, tijdsafstand 1,3 s, minimale tussenruimte 2 m, maximale versnelling 1 m/s², comfortabele remvertraging 2 m/s². Vrachtwagens krijgen in zulke modellen typisch een lagere `a` en hogere `T`.
- MOBIL beslist over inhalen met een veiligheidsgrens (`bSafe`), een beleefdheidsfactor `p` en een drempel `bThr`: handig voor tweevaksbanen tussen havens.
- De site zelf is een levende meetlat: zet onze verkeerslaag naast het oprit-scenario en kijk of files op dezelfde manier ontstaan en oplossen.

## Hoe te gebruiken
GPL-3.0: geen code kopiëren naar EL CARTEL. Alleen de formules gebruiken (IDM en MOBIL zijn gepubliceerd in vakliteratuur) en de parameters als ijkpunt; eigen implementatie schrijven en die tegen de simulatie vergelijken. Het is een 1D-model langs een rijstrook, geen voertuigfysica: het stuurt de snelheid langs een pad, de wielen en vering blijven bij de rij-engine.

## Links
- Repo: https://github.com/movsim/traffic-simulation-de
- Modellen: https://github.com/movsim/traffic-simulation-de/blob/master/js/models.js
- Demo: https://traffic-simulation.de
- Verwant: [[2026-12-03 ngraph.path A-ster padzoeker]], [[2026-12-03 Voertuigfysica in three.js cannon-es Jolt en Rapier]], [[2026-12-04 NPC-dagroutines Gothic en Life Island]]

## Onzeker
- De recente commits (oktober 2026) zijn vooral vertalingen en navigatie; de modelcode zelf is minder vaak gewijzigd.
- De MOBIL-variant in de code heeft volgens het eigen commentaar "op dit moment geen beleefdheid"; voor het volledige model is de oorspronkelijke publicatie nodig.
- Niet gemeten hoeveel voertuigen dit in de browser draait naast onze render; de site zelf rendert in 2D-canvas.
- De vermelding dat de formules vrij te gebruiken zijn, steunt op het feit dat ze gepubliceerd zijn, niet op een uitspraak van de auteurs.
