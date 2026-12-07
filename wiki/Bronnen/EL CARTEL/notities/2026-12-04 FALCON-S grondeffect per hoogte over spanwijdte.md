---
bron: https://arxiv.org/abs/2609.06046
datum: 2026-12-04
thema: 8 Vliegen en landen
soort: paper (arXiv, september 2026)
licentie: CC BY 4.0 (de paper); code nog niet vrijgegeven
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
FALCON-S (El Hariry, Lima, Orsula, Geist, Olivares-Mendez; arXiv 2609.06046, ingediend 05-09-2026) is een simulator om de besturing van vaste-vleugeldrones vlak boven de grond te testen, met zes vrijheidsgraden, Dryden-turbulentie en een grondeffectmodel. Het grondeffect is een gesloten formule uit de lifting-line-theorie van Phillips en Hunsaker (Journal of Aircraft, 2013): lift en weerstand buiten grondeffect worden vermenigvuldigd met factoren die afhangen van hoogte gedeeld door spanwijdte (h/b), taps toelopen en slankheid van de vleugel.

## Waarom waardevol voor EL CARTEL
- Een watervliegtuig scheert bij elke landing en start vlak boven het water. Grondeffect geeft het "zweven" bij de flare dat spelers kennen; geen van de bestaande notities (JSBSim Twin Otter, MSFS primer, Phil Crowther) dekt het.
- De vorm is goedkoop: lift × (1 + µL(h/b)), weerstand × (1 − µD(h/b)) × (1 + µL(h/b))². Twee factoren per frame, geen stromingsberekening. Dat past op een zwakke laptop.
- Tabel IX geeft meetbare doelen voor drie toestellen. Benodigde stuwkracht voor horizontale vlucht daalt bij h/b = 0,25 met 16,6 tot 25,4 %, bij h/b = 0,5 met 6,6 tot 9,0 %, bij h/b = 1 met 2,3 tot 2,8 %, en is bij h/b = 2 bijna weg (0,5 tot 0,6 %). Voor een toestel met 20 m spanwijdte betekent dat: merkbaar onder ongeveer 10 m, verwaarloosbaar boven 40 m.
- De paper laat zien dat het vliegtuig dezelfde baan vliegt maar minder stuwkracht nodig heeft. Dat is een nuttige ontwerpregel: grondeffect hoort te voelen als "het vliegtuig wil niet zakken", niet als een sprong.

## Hoe te gebruiken
De paper (CC BY 4.0) mag gelezen en geciteerd worden met naamsvermelding. De code is nog niet vrijgegeven ("Code will be released upon publication"), dus er is niets over te nemen. Gebruik de formulevorm en tabel IX als meetlat: schrijf een eigen eenvoudige grondeffectfactor in JS en controleer dat de stuwkrachtdaling per h/b in dezelfde orde valt. Niet namaken: de simulator zelf (Torch, NVIDIA Warp, leeralgoritmes) is niets voor de browser.

## Links
- Abstract: https://arxiv.org/abs/2609.06046
- PDF: https://arxiv.org/pdf/2609.06046 (sectie III-B formule, sectie V-E en tabel IX metingen)
- Bron van de formules: W. F. Phillips e.a., "Lifting-line predictions for induced drag and lift in ground effect", Journal of Aircraft, 2013
- Verwant: [[2026-12-03 JSBSim Twin Otter en drijver-hydrodynamica]], [[2026-12-03 MSFS Flight Model Physics primer]], [[2026-12-03 Phil Crowther three.js vliegsim]]

## Onzeker
- De exacte functies µL en µD staan niet in de paper, alleen in de nog niet gepubliceerde repo en in Phillips 2013 (achter een betaalmuur). Een eigen benadering moet dus tegen tabel IX worden geijkt.
- De drie toestellen zijn kleine drones en een grondeffectprototype, geen vrachtwatervliegtuig. De orde van grootte per h/b is wel algemeen, de precieze procenten niet.
- De paper noemt vliegen boven water als toekomstig werk; over water specifiek (golven, spray) zegt ze niets.
