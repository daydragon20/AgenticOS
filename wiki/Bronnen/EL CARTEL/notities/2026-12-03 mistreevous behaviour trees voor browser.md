---
bron: https://github.com/nikkorn/mistreevous
datum: 2026-12-03
thema: 10 Verhaal en missies
soort: bibliotheek (TypeScript, browser en Node)
licentie: MIT (LICENSE-bestand in de repo; package.json zegt ook MIT)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een kleine behaviour-tree-bibliotheek in TypeScript die zonder engine in de browser draait (versie 4.3.1, geen runtime-afhankelijkheden, ook als los `mistreevous.min.js`). Je beschrijft gedrag in JSON of in een korte eigen taal (MDSL) en de boom roept functies op je eigen object aan. Er is een online editor en visualiser om bomen te tekenen en stap voor stap te volgen.

## Waarom waardevol voor EL CARTEL
- Missielogica en NPC-gedrag (havenmeester, douaneboot, concurrerende piloot) kun je als leesbare boom schrijven in plaats van als kluwen `if`-code: sequenties, keuzes, herhalen, wachten.
- Nuttig voor een open wereld: "guards" die een lange actie afbreken als een voorwaarde verandert (bv. een achtervolging stopt als je buiten bereik vliegt), asynchrone acties met promises, levenscyclus-callbacks bij start en einde van een knoop.
- Een eigen `random`-functie maakt alles reproduceerbaar met een seed, en `getDeltaTime` laat de boom op speltijd lopen in plaats van op de wandklok. Dat past bij testbare, herhaalbare missies en bij een pauzeknop.
- `getTreeNodeDetails()` en `onNodeStateChange` geven per knoop de toestand: bruikbaar voor een debugpaneel of een test die de missiestappen nakijkt.
- Onderhouden: laatste commit op `master` op 29 november 2026 (fix voor "lotto"-knopen met gewicht 0), 149 sterren, niet gearchiveerd. Vult een gat naast Yuka (dat FSM en doelen heeft, maar geen behaviour trees).

## Hoe te gebruiken
MIT: mag in de game, met de licentietekst erbij. Gebruik `step()` vanuit de eigen gameloop met speltijd als delta, en houd de bomen als data (JSON) naast de missiedefinities. Geen voorbeeldbomen uit de README overnemen als ontwerp; het is gereedschap, het missieontwerp blijft eigen werk.

## Links
- Repo: https://github.com/nikkorn/mistreevous
- npm: https://www.npmjs.com/package/mistreevous
- Online editor en visualiser: https://nikkorn.github.io/mistreevous-visualiser/index.html?example=sorting-lunch
- Verwant in de notities: Yuka game-AI voor three.js, ink en inkjs vertakte dialoog, simple-qbn storylets

## Onzeker
- Geen prestatiecijfers voor honderden bomen per frame; niet gemeten.
- Vooral één onderhouder; de laatste release (4.3.1) is van juli 2025, de commit van november 2026 staat nog niet in een release.
- Niet getest in een three.js-project; de bibliotheek heeft niets met rendering te maken, dus dat zou geen probleem moeten zijn.
