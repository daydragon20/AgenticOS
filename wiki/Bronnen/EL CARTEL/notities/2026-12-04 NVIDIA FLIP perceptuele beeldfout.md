---
bron: https://github.com/NVlabs/flip
datum: 2026-12-04
thema: 6 AI-agents die games bouwen (keuring: beeld naast referentie meten)
soort: meetinstrument (CLI, Python-pakket `flip-evaluator`, C++/CUDA, PyTorch-loss)
licentie: BSD-3-Clause (LICENSE-bestand, NVIDIA 2020-2025); meegeleverd tinyexr BSD-3, stb_image MIT
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
FLIP is NVIDIA's maat voor hoe verschillend twee gerenderde beelden er voor een mens uitzien, wanneer je ze snel na elkaar toont. Het geeft één foutgetal én een foutkaart in kleur die aanwijst waar het verschil zit. Er is een versie voor gewone beelden (LDR-FLIP, 2020) en een voor HDR-beelden (HDR-FLIP, 2021). Gebruik: `pip install flip-evaluator`, daarna `flip -r referentie.png -t test.png`.

Gecontroleerd op 4 december 2026: 672 sterren, versie 1.7, laatste code-commits in oktober 2026 (gemiddelde in dubbele precisie, Python ≥ 3.10).

## Waarom waardevol voor EL CARTEL
- Onze regel is "klaar = het beeld naast de referentie". Een pixelvergelijking (zoals pixelmatch of de pixelpoort uit Claude of Duty) telt elke verschoven pixel even zwaar; FLIP weegt wat een oog echt ziet: kleur, randen, details. Dat maakt een eerlijkere poort voor wijzigingen in licht, water, wolken en schaduw.
- De foutkaart is een beeld dat een keurder of Nathan in één blik begrijpt, en past bij de regel "bewijs met een beeld".
- Het is een gevestigde meetmaat uit de rendering (ook gebruikt in Ray Tracing Gems II), dus geen eigen bedachte drempel.

## Hoe te gebruiken
- Als meetinstrument in de keurlus: vaste camera, vaste seed, render voor en na een wijziging, FLIP-getal plus foutkaart in het rapport. Eerst ijken: een bewust slechtere variant moet hoger scoren, een identieke render 0.
- Voor HDR-renders (voor tonemapping) HDR-FLIP; voor schermbeelden LDR-FLIP.
- BSD-3: vrij te gebruiken, ook commercieel, met de copyrightregel. Het draait als hulpmiddel naast de game, niet in de game. Installatie via pip is een keuze die bij de bouwer ligt.
- FLIP vergelijkt twee beelden van dezelfde scène; het zegt niets over een foto van een echt eiland naast onze render (daarvoor SceneProof-achtige silhouet- en luminantiecijfers).

## Links
- Repo: https://github.com/NVlabs/flip
- LDR-FLIP-paper (2020): https://research.nvidia.com/publication/2020-07_FLIP
- HDR-FLIP-paper (2021): https://research.nvidia.com/publication/2021-05_HDR-FLIP
- PyPI: https://pypi.org/project/flip-evaluator/
- Verwant: [[2026-12-03 SceneProof beeld naast referentie met feiten]], [[2026-12-03 Claude of Duty harnas en eerlijke keuring]], [[2026-12-03 WorldBench three.js-werelden keuren]], [[2026-12-03 vork render-engine voor agents]], [[2026-12-04 three.js e2e-screenshottests en software-GPU in CI]]

## Onzeker
- Niet zelf gedraaid. Een drempel voor "goed genoeg" moet je zelf ijken; FLIP geeft er geen.
- Geen JavaScript-versie: in een browser-CI draai je het als Python- of C++-stap na de screenshot.
- De vork-notitie meldt dat FLIP daar in 19 gevallen faalde als kwaliteitstoets; wat daar misging, is niet nagekeken.
