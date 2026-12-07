---
bron: https://arxiv.org/abs/2503.03326
datum: 2026-12-03
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist in real-time
soort: techniek (wetenschappelijk artikel, JCGT 2025, vol. 14 nr. 1, p. 70-115)
licentie: artikel op arXiv en JCGT; geen open codelicentie, geen code gepubliceerd
commercieel: ja (alleen de methode; tekst en figuren niet overnemen)
tags: [el-cartel, bron]
---

## Wat het is
Algis, Bramas, Darles en Aveneau beschrijven een volledig realtime oceaankader voor games en effecten: een Tessendorf-FFT-oppervlak in drie cascades, krachten van het water op drijvende voorwerpen (per driehoek: onder water, half of erboven; drijfvermogen plus water- en luchtweerstand) en omgekeerd golven die het voorwerp in het water maakt, via een 2D-golfvergelijking met eindige differenties rond de romp. Ingediend maart 2025, herzien april 2025, met een latere correctie van een tekenfout op p. 79.

## Waarom waardevol voor EL CARTEL
- Het voegt toe wat Kerner en Tidewater niet hebben: het kielzog. Een masker van waar de romp het water snijdt, dat hoger wordt met de snelheid, voedt een klein golfrooster (512 x 512) rond het voorwerp. Voor een watervliegtuig dat taxiet, landt of opstijgt is een zichtbaar spoor achter de drijvers het verschil tussen "zweeft boven een textuur" en "ligt in het water".
- Concrete GPU-kosten per stap (RTX 2070 Super, CUDA): oceaan 1,55 ms; water op voorwerp 1,53 ms voor één voorwerp, 8,27 ms voor tien; kielzog 0,34 ms voor één, 2,49 ms voor tien; totaal 3,41 ms en 12,30 ms. Dat is een budgetwaarschuwing: de koppeling kost evenveel als de hele oceaan, en schaalt met het aantal drijvende dingen.
- Het artikel zegt eerlijk wat niet kan (hoogteveld dus geen brekende golven, vlakke bodem, oneindig diep water): goed om te weten voor we het naast de kust gebruiken.

## Hoe te gebruiken
Als recept en meetlat. Alleen het kielzog (de goedkoopste stap, 0,34 ms) en alleen voor het toestel van de speler is een redelijke eerste proef in TSL; de krachten op de romp doen we al met de aanpak van Kerner. Geen code beschikbaar, dus zelf schrijven; tekst en figuren niet kopiëren.

## Links
- arXiv: https://arxiv.org/abs/2503.03326
- JCGT-pdf: https://jcgt.org/published/0014/01/05/paper.pdf
- Leesbare HTML-versie: https://ar5iv.labs.arxiv.org/html/2503.03326
- Verwant: [[2026-12-02 Kerner waterinteractie boten deel 2]], [[2026-12-03 Tidewater tropisch eiland en oceaan in WebGPU]]

## Onzeker
- De tijden komen van een desktop-GPU uit de middenklasse met CUDA; op een Iris Xe in de browser ligt het eerder vijf tot tien keer hoger (schatting, niet gemeten).
- Ik heb het artikel via arXiv/ar5iv gelezen; de JCGT-projectpagina gaf geen inhoud terug, dus aanvullend materiaal (video, code) is niet nagekeken.
- Het model rekent geen lift: het glijden van een drijver op de redan zit er niet in (zie daarvoor de JSBSim-drijversystemen).
- In de tabel tellen de driehoeken van de tien voorwerpen op tot 3.970, het artikel zegt 4.135: kleine slordigheid in de bron.
