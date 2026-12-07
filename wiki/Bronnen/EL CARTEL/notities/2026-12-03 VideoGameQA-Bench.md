---
bron: https://arxiv.org/abs/2505.15952
datum: 2026-12-03
thema: 6 AI-agents die games bouwen (keuring)
soort: paper en dataset (benchmark voor visuele spel-QA)
licentie: paper CC BY-NC-ND 4.0 (arXiv-badge); dataset op Hugging Face CC BY 4.0 (kaart); website-repo asgaardlab/videogameqa-bench CC0. De games in de beelden zijn van derden.
commercieel: onbekend (dataset CC BY ja; beelden van derden en paper NC-ND nee)
tags: [el-cartel, bron]
---

## Wat het is
Een benchmark van Taesiri, Ghildyal, Zadtootaghaj, Barman en Bezemer om te meten hoe goed visie-taalmodellen bij het testen van spelbeeld helpen. 3.436 voorbeelden (2.236 beelden, 1.200 video's) uit meer dan 800 games en 9 synthetische scènes, verdeeld over negen taken: visuele eenheidstests, UI-tests, visuele regressie, glitch-detectie op beeld en op video (o.a. clipping), een naald-in-hooiberg-taak en bugrapporten. Eerste versie 21 mei 2025, v2 op 18 december 2025.

## Waarom waardevol voor EL CARTEL
- Het is de meest concrete maat die ik vond voor hoeveel je een model als "blinde keurder" van beeld kunt vertrouwen. Beste scores op de projectpagina: visuele regressie slechts 45,2 %, UI-tests 40 %, naald in een lange video 36 %; glitch-detectie op beeld 82,8 %, clipping 87,8 %, glitch op video 78,1 %. Slecht scorende taken zijn precies degene waarbij je zou willen dat een model verschillen tussen twee builds ziet.
- Dat steunt onze regels "niemand keurt eigen werk", "keur blind met een nulpaar" en "ijk de keurder op gevallen met een bekende uitkomst": een keurder die glitches vindt, mist subtiele regressies.
- De taken zelf (clipping, regressie, bugrapport) geven een lijst om een eigen ijkset van EL CARTEL-beelden mee op te bouwen (bekende fouten erin, nulparen erbij).

## Hoe te gebruiken
Alleen lezen en als meetlat; de dataset is 33,4 GB en dus voor ons veel te groot (opslagregel: boven 5 GB vragen; niet downloaden). De beelden zijn schermopnames uit andermans games, dus niet hergebruiken. De licenties spreken elkaar tegen (zie boven); neem aan dat alleen de bevindingen en de taakindeling vrij te gebruiken zijn. Het is geen mal.

## Links
- Paper: https://arxiv.org/abs/2505.15952
- Projectpagina: https://asgaardlab.github.io/videogameqa-bench/
- Dataset: https://huggingface.co/datasets/taesiri/VideoGameQA-Bench
- Repo van de site: https://github.com/asgaardlab/videogameqa-bench

## Onzeker
- De scores komen van modellen uit 2025 (GPT-4, GPT-4o, Gemini 2.5 Pro, o4-mini). Modellen van eind 2026 scoren vermoedelijk hoger; de getallen zijn dus eerder een ondergrens en tonen welke taken moeilijk zijn, niet wat nu kan.
- Alleen de abstract, de projectpagina en de dataset-API/kaart zijn gelezen, niet het hele paper; de score-tabel heb ik van de projectpagina gehaald en niet naast de paper gelegd.
- Het gaat om beeld van bestaande (vooral 2D- en 3D-)games, niet om een tropische open wereld met vliegen; overdracht naar EL CARTEL is niet aangetoond.
- De licentie van de dataset (CC BY) botst met die van het paper (NC-ND); niet uitgezocht wat geldt voor de onderliggende beelden.
- Eén onderzoeksgroep (Asgaard Lab); geen onafhankelijke herhaling gezien.
