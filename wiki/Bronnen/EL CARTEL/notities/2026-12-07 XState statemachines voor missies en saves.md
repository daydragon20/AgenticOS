---
bron: https://github.com/statelyai/xstate
datum: 2026-12-07
thema: 10 Open-wereld-verhaal en missies
soort: bibliotheek (samengevoegd met een patroonartikel: Brad Woods, 02 code patterns)
licentie: MIT (gh licenseInfo = mit; package.json van xstate en npm zeggen ook MIT). Het artikel van Brad Woods noemt geen licentie: alleen kennis, geen code overgenomen.
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
XState is een TypeScript-bibliotheek voor toestandsmachines, statecharts en actoren. Gecontroleerd op 7 december 2026: 30.617 sterren, niet gearchiveerd, MIT, laatste npm-versie xstate 5.33.5 van 6 december 2026, en dezelfde dag een 6.0.0-beta.11 (hoofdtak op GitHub heet `next`). Het kernpakket heeft in package.json geen dependencies.

Het artikel van Brad Woods (maart 2025, zelf gemarkeerd als "decay", een prototype dat afbreekt met "to be continued") bouwt een ruimtespel in three.js met XState. Het patroon: één `gameMachine` met twee toestanden (ruimte en locatie), en per locatie een eigen `locationMachine` die met `invoke` start en stopt zodra je de toestand binnengaat of verlaat. De UI mag direct naar de kindmachine sturen. three.js-objecten (Vector3, Mesh) zitten bewust niet in de machine, omdat die niet serialiseerbaar zijn; de machine zegt wat er moet gebeuren, three.js hoe. In de `onFrame`-lus leest de scène de toestand (`moving`) en stuurt een gebeurtenis (`destinationReached`) terug.

## Waarom waardevol voor EL CARTEL
- Een missie is van nature een toestandsmachine: aangenomen, vracht geladen, onderweg, bijna te laat, afgeleverd of mislukt. Bij een open wereld lopen er meerdere tegelijk. Per actieve missie een `invoke`d kindmachine is precies de schaal die we nodig hebben, en `gameMachine` blijft klein.
- Opslaan: volgens de officiële pagina over persistentie geeft `actor.getPersistedSnapshot()` de interne toestand terug als JSON-bare gegevens, en `createActor(logic, { snapshot })` zet hem terug. Aangeroepen en gespawnde actoren worden recursief mee bewaard. Dat past naast de Dexie-notitie (versioned schema) voor de eigenlijke opslag.
- De scheiding "machine bepaalt wat, three.js doet hoe" betekent dat missielogica zonder renderer getest kan worden (eigen conclusie, niet door ons uitgeprobeerd). Dat sluit aan op de eis dat klaar een bewijs is, geen melding.

## Hoe te gebruiken
MIT: als afhankelijkheid mee, met de licentietekst. Neem de stabiele v5 (`latest`), niet de v6-beta. Houd `context` serialiseerbaar (geen THREE-objecten, geen functies, alleen ids en getallen die naar een scène-object verwijzen). Het artikel is een patroonvoorbeeld voor onze eigen opzet, geen code om over te nemen en geen meetlat voor spelgevoel.

Let op de eigen waarschuwing uit de docs: verandert de machine, dan past een oude snapshot misschien niet meer. De docs noemen event sourcing (gebeurtenissen opslaan en opnieuw afspelen) als minder gevoelige weg. Bij ons betekent dat: een versienummer in elke save en een migratiestap, zoals in de Dexie-notitie.

## Links
- Repo: https://github.com/statelyai/xstate
- Docs persistentie: https://stately.ai/docs/persistence
- Artikel: https://garden.bradwoods.io/notes/game-dev-journal/02-code-patterns (volgende deel in de reeks heet "03 persistence", niet gelezen)
- Verwant: [[2026-12-07 Dexie.js IndexedDB-saves met versioned schema en upgrade]], [[2026-12-03 Hitman Elusive Targets tijdgebonden missies]], [[2026-12-03 ink en inkjs vertakte dialoog]], [[2026-12-04 Doran en Parberry questgrammatica uit 753 quests]]

## Onzeker
- Niet zelf gedraaid: geen meting van bundelgrootte, geen meting met honderden gelijktijdige actoren (dorpen, schepen), dus of dit bij een open wereld snel genoeg blijft is niet bewezen.
- De docs-pagina over persistentie zegt niets over vertraagde overgangen (`after`, voor missies met een tijdslimiet) bij herstel; dat moeten we zelf proberen.
- v6 is in beta en kan breken; hoe groot het verschil met v5 is, is niet nagegaan.
- Het artikel is dun (een kubus die naar een punt vliegt), met één auteur en geen licentie. Het patroon staat ook in de XState-docs; de waarde zit in de scheiding met three.js, niet in meer.
- Een eenvoudig ECS of platte objecten volstaan misschien voor eenvoudige missies; XState loont pas bij echte vertakking en parallelle doelen.
