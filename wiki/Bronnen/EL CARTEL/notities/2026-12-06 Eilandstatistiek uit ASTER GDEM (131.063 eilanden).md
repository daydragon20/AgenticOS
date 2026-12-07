---
bron: https://zenodo.org/records/19375887
datum: 2026-12-06
bron-datum: Zenodo-record 1 april 2026 (v1); paper arXiv 2512.16659, versie 2 van 28 mei 2026, verschenen in Geophysical Research Letters 53 (2026)
thema: 5 Open asset-bibliotheken
soort: dataset (één csv van 25,6 MB) plus paper
licentie: record CC BY 4.0 (Zenodo); paper CC BY 4.0 (arXiv). De GitHub-repo mattoline/island-dems bevat alleen een kopie van dezelfde csv, zonder LICENSE- of README-bestand: gebruik de Zenodo-licentie.
commercieel: ja (met bronvermelding)
tags: [el-cartel, bron]
---

## Wat het is
Een tabel met 131.063 echte eilanden, gemeten uit het wereldwijde hoogtemodel ASTER GDEM v3 (30 m per pixel). Per eiland staan er 18 getallen: onder meer oppervlakte, volume, omtrek en hoogste punt, plus dezelfde waarden na een pixel erbij of eraf (om de meetfout te schatten). Het is een enkel bestand zonder account te downloaden (HEAD en download gaven 200, 25.611.101 bytes), en het hoort bij een peer-reviewed paper over hoe die grootheden met elkaar schalen.

## Waarom waardevol voor EL CARTEL
- Een geloofwaardige archipel is vooral een kwestie van verhoudingen: hoeveel kleine eilanden, hoe hoog worden ze, hoe grillig is de kust. Dit zijn gemeten verdelingen in plaats van onze gok. Ik heb zelf de csv doorgerekend (mediaan van het hoogste punt per grootteklasse):
  - 0,1 tot 1 km²: 23 m, 1 tot 10 km²: 47 m, 10 tot 100 km²: 107 m, 100 tot 1000 km²: 374 m.
  - Van de eilanden van 10 tot 100 km² blijft 47 % onder 100 m hoogte; 90 % van de 1-tot-10-km²-eilanden blijft onder 203 m.
  - De omtrek wordt grilliger naarmate een eiland groter wordt: omtrek gedeeld door de wortel van de oppervlakte is mediaan 6,5 voor kleine eilanden, 9,2 bij 10 tot 100 km² en 10,6 bij 100 tot 1000 km².
- Het paper geeft de schaalwetten: volume groeit met oppervlakte^1,28 (±0,03) en omtrek met oppervlakte^0,52 (±0,01). Mijn eenvoudige kleinste-kwadratenfit op de csv geeft 1,22 en 0,55: dezelfde richting.
- Mediaan oppervlakte 0,07 km², grootste eiland Nieuw-Guinea met 774.589 km² en 4833 m: dat rekende ik na uit de csv en het klopt met het paper.
- Het vult de Copernicus-notitie aan: die geeft vorm van één echt eiland, deze geeft de verdeling over duizenden.

## Hoe te gebruiken
- Als meetlat voor de eilandgeneratie: tel de eilanden van onze archipel per grootteklasse en leg hun hoogte en kustgrilligheid naast deze verdelingen. Niet namaken: er zijn geen coördinaten, dus je kunt geen echte eilanden terugvinden.
- Licentie: CC BY 4.0, dus bronvermelding (Oline 2026, DOI 10.5281/zenodo.19375887; en het paper). De onderliggende ASTER GDEM is een NASA/METI-product; het paper noemt het zonder beperking.
- Het csv-bestand heeft geen kopregel en geen documentatie in de repo. Mijn kolomindeling is afgeleid uit de waarden, niet uit een beschrijving: kolom 1 pixelaantal, kolom 4 hoogste punt in meters, kolom 6 oppervlakte in m², kolom 10 volume in m³, kolom 12 omtrek in m. De controle tegen de getallen van het paper (Nieuw-Guinea, mediaan, totale oppervlakte 7,27 miljoen km²) klopte, dus ik vertrouw de indeling, maar de officiële beschrijving staat in de aanvullende informatie van het paper en die heb ik niet kunnen openen.

## Links
- Dataset: https://zenodo.org/records/19375887
- Paper: https://arxiv.org/abs/2512.16659 (Self-Affine Scaling of Earth's Islands)
- Kopie in GitHub: https://github.com/mattoline/island-dems (alleen de csv, 1 ster, laatste commit 13 december 2025)
- ASTER GDEM-bron: genoemd in het paper (NASA/METI/AIST/Japan Spacesystems en het ASTER Science Team, 2018)

## Onzeker
- Niet tropisch gefilterd: de 131.063 eilanden komen uit alle klimaten tussen 60 °Z en 83 °N, en veel liggen vlak bij een continent (het paper zegt dat zelf). Een tropische vulkaanarchipel (steil, hoog) zal hoger uitvallen dan deze mediaan. Zonder coördinaten kan ik dat niet apart nemen.
- ASTER GDEM v3 is een oppervlaktemodel met ruis: bomen, wolkenresten en kustpixels kunnen de hoogste punten en omtrekken vertekenen. Eilanden kleiner dan 0,01 km² zijn weggelaten omdat de resolutie te grof is.
- De bron is één auteur (Matthew Oline, Universiteit van Chicago) met co-auteurs; het record had op het moment van keuren 163 weergaven en 48 downloads. De kwaliteit rust op het peer-reviewde paper.
- Het hoogste-punt-tegen-oppervlakte-verband past volgens het paper maar matig bij de theorie (staartgedrag klopt niet): gebruik de ruwe medianen, niet de theoretische formule.
- Niets gedownload buiten de csv zelf; geen eilandvorm, alleen getallen.
