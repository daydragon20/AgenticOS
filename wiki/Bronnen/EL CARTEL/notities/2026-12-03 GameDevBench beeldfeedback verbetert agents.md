---
bron: https://arxiv.org/abs/2602.11103 (repo https://github.com/waynchi/gamedevbench, site https://waynechi.com/gamedevbench)
datum: 2026-12-03
bron-datum: arXiv v1 2026-02-11, v2 2026-06-30; ICML 2026; repo laatste commit 2026-10-19
thema: 6 AI-agents die games bouwen (keuring)
soort: paper en benchmark (333 taken in de Godot-engine)
licentie: paper CC BY 4.0 (arXiv); repo Apache-2.0 (LICENSE)
commercieel: ja (paper en code); de taken komen uit web- en videotutorials van derden
tags: [el-cartel, bron]
---

## Wat het is
Een benchmark van CMU en Princeton (Chi, Donahue en anderen) die meet hoe goed coderende agents taken in een echte spelengine afmaken. 333 taken, afgeleid uit web- en videotutorials, allemaal in Godot 4.4.1 (exact die versie voor officiele runs): 2D-graphics en animatie 33,3 %, 3D-graphics en animatie 26,7 %, interface 20,1 %, spellogica 19,8 %. De taken vragen om shaders, sprites en animaties, dus om meekijken naar beeld, en zijn gemiddeld ruim drie keer zo groot als eerdere softwarebenchmarks. Dit zijn dus tutorial-taken ("maak deze shader", "los deze animatie op"), geen complete spellen en geen open wereld.

Resultaten: de beste combinatie in de paper loste 53,8 % op; gemiddeld over de geteste agents lag het slagingspercentage op spellogica-taken op 51,4 % en op 2D-graphics op 33,0 %. De twee eenvoudige terugkoppelmethoden, beeld en video van het draaiende spel aan de agent geven, verhoogden GPT-5.4 van 41,1 % naar 52,0 %. De README van de repo noemt latere scores boven 70 % voor nieuwere modellen; die cijfers staan niet in de paper en zijn niet door mij nagelopen.

## Waarom waardevol voor EL CARTEL
- Het is een gemeten onderbouwing van onze regel "eerst een beeld, dan bouwen" en "test de echte weg": dezelfde agent komt ruim 10 procentpunt verder als hij het draaiende resultaat kan zien. Dat geeft een getal om een bouwer te overtuigen beeld mee te geven, naast [[2026-12-03 VideoGameQA-Bench]] (hoeveel je een model als keurder van beeld kunt vertrouwen) en [[2026-12-03 Wat AI-gamebouwen kostten en waar ze faalden]] (de praktijkervaring).
- Eerlijk over de grens: 2D-graphics-taken lukken veel minder vaak dan gameplay-logica. Dat past bij wat wij zien: visuele kwaliteit is waar agents het zwakst zijn.
- Een lijstje taakcategorieen (shader, animatie, UI, logica) dat we kunnen gebruiken om een eigen set kleine, controleerbare taken voor EL CARTEL op te bouwen, met bekende uitkomsten.

## Hoe te gebruiken
- Alleen lezen en als meetlat voor de werkwijze; niet downloaden of draaien (Godot 4.4.1 nodig, andere versie geeft andere resultaten, taken worden als zip-bestanden uitgeleverd). Licenties: paper CC BY 4.0, code Apache-2.0; de tutorialtaken zelf blijven van de oorspronkelijke makers.
- Geen aanwijzing dat de uitkomst voor three.js geldt: andere engine, kleinere taken. Gebruik het cijfer als richting, niet als belofte.

## Links
- Paper: https://arxiv.org/abs/2602.11103
- Repo: https://github.com/waynchi/gamedevbench
- Site met ranglijst: https://waynechi.com/gamedevbench

## Onzeker
- Het is niet nagegaan of de visuele-feedbackmethoden precies "beeld" of "video" van een draaiend spel zijn; de samenvatting op arXiv zegt alleen "image and video-based feedback".
- Ik heb de volledige paper niet gelezen, alleen de arXiv-samenvatting en de README van de repo; de verhouding 3D-taken is uit de README, de rest uit de abstract.
- Eén benchmark in één engine; of het effect bij andere taken en modellen even groot blijft, is niet getoetst.
