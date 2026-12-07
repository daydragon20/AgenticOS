---
bron: https://github.com/videlais/simple-qbn
datum: 2026-12-03
thema: 10 Open-wereld-verhaal en missies
soort: bibliotheek
licentie: MIT (LICENSE-bestand aanwezig, gecontroleerd via gh; auteur Dan Cox, 2021)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
SimpleQBN is een kleine JavaScript-bibliotheek voor "quality-based narrative": een verhaalkaart (storylet) is pas beschikbaar als de toestand van de wereld aan zijn voorwaarden voldoet, bijvoorbeeld `$health < 80` of `$hasKey == true`. Je maakt een toestand, kaarten met voorwaarden en een deck, en vraagt het deck welke kaarten nu beschikbaar zijn. Er zijn twee varianten: handmatig, en een reactieve die zichzelf bijwerkt als de toestand verandert. Werkt in de browser (bundels van ongeveer 20 en 29 kB) en in Node.

## Waarom waardevol voor EL CARTEL
- Een vrachtpiloot-open-wereld heeft geen vast scenario nodig maar opdrachten die opduiken naargelang wat de speler heeft gedaan (reputatie, lading, brandstof, welke eilanden bezocht). Dat is precies wat storylets doen.
- Eén paar regels voorwaarden per opdracht in plaats van een vertakte boom: makkelijk door een agent te schrijven, en eenvoudig te testen (zet toestand, kijk welke kaarten verschijnen).
- Aanvulling op de bestaande notities over ink en Valve Response Rules: dit is de kleinste variant, zonder eigen scripttaal.
- Actief onderhouden: laatste commit 2 december 2026, GitHub-release v1.5.5 van 28 juni 2026, MIT, twee afhankelijkheden (quis voor de voorwaarden, uuid).

## Hoe te gebruiken
MIT: gebruiken mag. Kleine bibliotheek, dus eerst een proef met vijf opdrachten en dan beslissen. Als meetlat: een eigen opdrachtensysteem hoeft niet meer te kunnen dan "voorwaarde op toestand geeft beschikbaar". Eigen opdrachtteksten en balans komen van EL CARTEL zelf.

## Links
- Repo: https://github.com/videlais/simple-qbn
- Npm: https://www.npmjs.com/package/simple-qbn
- Expressietaal (zelfde auteur): https://github.com/videlais/quis

## Onzeker
- Klein project: 10 sterren, één auteur, geen gepubliceerde metingen of demo van een echt spel. De testdekking van de badge heb ik niet nagekeken.
- npm lag achter: de laatste npm-versie is 1.5.3 (maart 2026) terwijl de repo op 1.5.5 staat; installeer desnoods van GitHub.
- Het geeft geen verhaalinhoud, geen opdrachtgenerator en geen "verhaalbogen"; alleen beschikbaarheid. De twee architecturen kunnen niet gemengd worden.
- Past alleen als EL CARTEL opdrachten wil kiezen op toestand; bij een vast verhaal is het overbodig.
