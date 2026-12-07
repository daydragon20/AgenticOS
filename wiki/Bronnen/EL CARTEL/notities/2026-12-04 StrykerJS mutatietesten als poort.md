---
bron: https://github.com/stryker-mutator/stryker-js
datum: 2026-12-04
thema: 6 AI-agents die games bouwen (keuring: tests die echt iets vangen)
soort: testgereedschap (mutation testing voor JavaScript en TypeScript)
licentie: Apache-2.0 (LICENSE-bestand gecontroleerd)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
StrykerJS bouwt automatisch kleine fouten in je code (mutanten). Het maakt bijvoorbeeld van `>` een `>=`, laat een `if`-tak vallen of draait een teken om. Daarna draait het je tests en telt hoeveel mutanten de tests vangen. Het resultaat is een mutatiescore met een HTML-rapport per regel. Er zijn runners voor Vitest, Jest, Mocha, Jasmine, Karma, Cucumber en TAP, plus een TypeScript-checker. Gecontroleerd op 4 december 2026: 3.472 sterren, versie 10.1.1 (23 oktober 2026), codecommits op de dag zelf.

## Waarom waardevol voor EL CARTEL
- Nathans werkregels vragen "gevangen mutanten" als bewijs, en "tests en mutanten zwak je nooit af". Tot nu toe moest een agent die mutanten zelf bedenken, en een bouwer die dat doet, bedenkt makkelijke. Stryker maakt ze mechanisch en telt ze. Dat is een meetlat die de bouwer niet zelf schrijft.
- Agents schrijven graag tests die groen zijn maar niets vangen, zoals een test die alleen kijkt of een functie bestaat. Een lage mutatiescore op vliegfysica, missietoestand of opslaan en laden laat dat zien, met de precieze regel waar een fout onopgemerkt blijft.
- De score kan een harde poort zijn. Met `thresholds.break` stopt Stryker met exitcode 1 onder een gekozen score (standaard staat `break` uit; `high` 80 en `low` 60 zijn alleen kleuren in het rapport).

## Hoe te gebruiken
- Apache-2.0: vrij te gebruiken als ontwikkelgereedschap, het komt niet in de game.
- Richt het op de pure logica, niet op het renderen: vliegmodel, schade, missiestappen, economie, opslag. Mutanten in shader- of three.js-scènecode zeggen weinig, want die vang je met beeld (zie [[2026-12-04 NVIDIA FLIP perceptuele beeldfout]]).
- Begin met een basismeting van de huidige tests. Zet `break` net onder die score, zodat het alleen strenger kan worden, en verhoog stap voor stap.
- Gebruik de incrementele modus (`--incremental`): die hergebruikt eerdere resultaten als de code en de bijbehorende tests niet veranderd zijn, en hervat een onderbroken run. Een volledige run is traag: standaard gebruikt Stryker alle kernen op één na (n-1), op een machine met 4 of minder kernen allemaal. Meld het als zware klus bij de Wachter.
- Een overlevende mutant is geen opdracht om de test aan te passen tot hij slaagt. Hij is een vraag aan een verse keurder: is dit een echt gat, of een gelijkwaardige mutant zonder gedragsverschil?

## Links
- Repo: https://github.com/stryker-mutator/stryker-js
- Docs: https://stryker-mutator.io/docs/stryker-js/introduction/
- Configuratie (thresholds, concurrency, ignoreStatic): https://stryker-mutator.io/docs/stryker-js/configuration/
- Incrementele modus: https://stryker-mutator.io/docs/stryker-js/incremental/
- Verwant: [[2026-12-03 Osmani ambitie is het knelpunt van je agent]], [[2026-12-03 WorldBench three.js-werelden keuren]], [[2026-12-03 Superpowers werkwijze-plugin]], [[2026-12-03 Rage Quit Test opslaan en herladen]]

## Onzeker
- Niet zelf gedraaid op EL CARTEL. Welke testrunner EL CARTEL gebruikt, en hoe lang een run duurt, is niet gemeten.
- De incrementele modus ziet alleen wijzigingen in gemuteerde bestanden en testbestanden. Wijzigingen in afhankelijkheden of snapshots ziet hij niet: draai af en toe een volledige run.
- Gelijkwaardige mutanten (zonder echt gedragsverschil) drukken de score. 100 % is daardoor meestal geen redelijk doel. Kies de drempel op basis van de basismeting, niet op gevoel.
