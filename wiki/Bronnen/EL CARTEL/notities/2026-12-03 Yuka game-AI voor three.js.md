---
bron: https://github.com/Mugen87/yuka
datum: 2026-12-03
thema: 10 Open-wereld-verhaal en missies
soort: bibliotheek (klassieker, onderhoud stil)
licentie: MIT (LICENSE-bestand aanwezig, gecontroleerd via gh)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Yuka is een JavaScript-bibliotheek voor game-AI van Mugen87 (Michael Herzog op GitHub), ook een zeer actieve bijdrager aan three.js (6.361 commits in three.js volgens de contributorlijst). Ze is onafhankelijk van een 3D-engine en bevat: spelentiteiten, toestandsmachines, doelgestuurde agents (goals en evaluators), sturingsgedrag (steering) met een voertuigmodel, navmesh en grafen met zoekalgoritmen, waarneming met kortetermijngeheugen, triggers, fuzzy logic, een berichtensysteem en opslaan/laden via JSON. Er zijn voorbeelden voor eerste-persoonsgedrag, navmesh en doelen.

## Waarom waardevol voor EL CARTEL
- Voor verkeer en tegenstanders in de archipel: boten die een route varen, vliegtuigjes die uitwijken, patrouilles met een eenvoudige doelenlijst, allemaal zonder zelf een AI-kader te schrijven.
- Klein en zonder afhankelijkheden: de gepubliceerde versie 0.7.8 is ongeveer 120 kB (31 kB gzip) volgens Bundlephobia, en werkt als ES-module.
- Doelgestuurd ontwerp met evaluators is de lichte tegenhanger van de zware GOAP uit de Ubisoft-postmortem (zie de notitie daarover).
- Navmesh en een pad-algoritme zitten erin, maar een archipel van eilanden heeft eerder behoefte aan een graaf van zeeroutes; ngraph.path (eigen notitie) is een alternatief.

## Hoe te gebruiken
MIT: gebruiken mag, ook commercieel, met behoud van de licentietekst. Beschouw het als een bibliotheek om in te trekken of als lijst van patronen om aan te toetsen, niet als iets om één op één na te bouwen. Test eerst op een kleine proef (een paar boten met steering) en meet de kosten per frame, voor je het in de hoofdbouw zet.

## Links
- Repo: https://github.com/Mugen87/yuka
- Docs: https://mugen87.github.io/yuka/docs/
- Voorbeelden: https://mugen87.github.io/yuka/examples/
- Npm: https://www.npmjs.com/package/yuka

## Onzeker
- Dit is geen actief onderhouden project: de laatste echte commit op de hoofdtak is van 16 januari 2023 en de laatste npm-versie (0.7.8) van 17 september 2022. De "laatste push 1 december 2026" van de zoeker is een dependabot-tak (cross-spawn), geen nieuwe code. Ik neem het toch op als klassieker (1.469 sterren, MIT, geen afhankelijkheden), maar reken niet op bugfixes of antwoord op vragen: er staan zes open issues en één dependabot-pull request open; de nieuwste gebruikersvraag is van mei 2025, over berichten, en een van juli 2024 over Rapier-fysica.
- Ik heb geen metingen van Yuka in een vliegspel gezien; of het op honderden agents per frame goed schaalt, is onbevestigd.
- De bibliotheek is gebouwd rond aardse beweging (voertuigmodel, navmesh); vliegende agents in 3D moet je zelf uitwerken.
