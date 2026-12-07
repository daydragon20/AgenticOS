---
bron: https://github.com/ssundaram21/dreamsim
datum: 2026-12-04
thema: 6 AI-agents die games bouwen (keuring: beeld naast referentie meten)
soort: meetinstrument (Python-pakket `dreamsim`, PyTorch) plus paper (NeurIPS 2023) en dataset NIGHTS
licentie: code MIT (LICENSE-bestand, copyright 2023 Sundaram, Tamir, Fu, Zhang); licentie van de gewichten en van NIGHTS niet apart vermeld
commercieel: onbekend (code ja; gewichten en dataset niet bevestigd)
tags: [el-cartel, bron]
---

## Wat het is
DreamSim is een maat voor hoe gelijk twee beelden voor een mens lijken. Het kijkt niet naar losse pixels maar naar indeling, houding, voorwerpen en kleur. Het model bestaat uit kenmerken van CLIP, OpenCLIP en DINO, bijgesteld op ongeveer 20.000 drietallen beelden waarover mensen het eens waren (de dataset NIGHTS, gemaakt met Stable Diffusion). Installeren met `pip install dreamsim`; de gewichten laden bij het eerste gebruik. Laatste commit 24 november 2025, 637 sterren, pakketversie 0.2.1.

Gecontroleerd in het paper (arXiv 2306.09344, tabel 5, testset van NIGHTS): DreamSim valt in **96,2 %** van de gevallen samen met het menselijk oordeel. Ter vergelijking: LPIPS 70,7 %, DISTS 86,0 %, DINO 90,1 %, PSNR 57,1 % en SSIM 57,3 %. De README geeft voor de nieuwere modelversies een bijgewerkte tabel. Daar haalt het ensemble 96,2 % op de testset, en de enkele modellen 93,6 tot 95,9 %.

## Waarom waardevol voor EL CARTEL
- Het vult precies het gat dat [[2026-12-04 NVIDIA FLIP perceptuele beeldfout]] openlaat. FLIP vergelijkt twee renders van **dezelfde** scène, pixel voor pixel zoals een oog het ziet. DreamSim vergelijkt beelden die niet uitgelijnd zijn, op inhoud: lijkt onze haven op de referentiefoto van een Caribisch haventje, lijkt dit eiland op het conceptbeeld?
- De regel "klaar = het beeld naast de referentie" krijgt zo een getal naast het oordeel van de keurder. Een vaste set van referentie- en gamebeelden kan meegaan in elke keurronde: daalt de score na een wijziging, dan kijkt een mens.
- De retrieval-functie kan uit een map screenshots de beelden halen die het meest op een referentie lijken. Zo vindt de keurder snel de zwakste of de beste hoek.

## Hoe te gebruiken
- Als hulpmiddel naast de game (Python), nooit in de game. De code is MIT.
- IJk eerst, volgens de werkregels:
  - referentie tegen zichzelf geeft 0;
  - een bewust slechtere render (geen water, grijze lucht) moet verder af liggen dan de goede;
  - een nulpaar (twee willekeurige foto's) geeft de bovengrens.
- Gebruik het als signaal, niet als poort. Het paper zegt dat DreamSim sterk op voorwerpen op de voorgrond let en minder op de achtergrond. Licht, mist en water in de verte kunnen dus te weinig meetellen. Daarvoor blijven FLIP en [[2026-12-03 SceneProof beeld naast referentie met feiten]].
- De enkele modellen zijn volgens de README ongeveer drie keer sneller dan het ensemble: die zijn genoeg voor een keurlus.

## Links
- Repo: https://github.com/ssundaram21/dreamsim
- Paper: https://arxiv.org/abs/2306.09344
- Projectpagina: https://dreamsim-nights.github.io/
- PyPI: https://pypi.org/project/dreamsim/
- Verwant: [[2026-12-04 NVIDIA FLIP perceptuele beeldfout]], [[2026-12-03 SceneProof beeld naast referentie met feiten]], [[2026-12-03 WorldBench three.js-werelden keuren]], [[2026-12-03 VideoGameQA-Bench]]

## Onzeker
- Niet zelf gedraaid. Het model is getraind op beelden van 224 bij 224 pixels uit een beeldgenerator, niet op gamescreenshots. Of het goed onderscheid maakt tussen "realistisch" en "bijna realistisch" in een game, moet de ijking tonen.
- De licentie van de gedownloade gewichten en van de NIGHTS-data staat nergens apart. De onderliggende backbones hebben elk hun eigen licentie. Voor intern keuren is dat geen probleem, voor iets wat je verspreidt wel.
- Het draait op PyTorch. Op een laptop zonder NVIDIA-GPU kan het traag zijn, maar dat heb ik niet gemeten.
- Er staat geen drempel voor "gelijk genoeg" in de bron. Die moet je zelf ijken.
