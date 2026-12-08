---
bron: https://github.com/projectfluent/fluent.js
datum: 2026-12-07
thema: 10 Open-wereld-verhaal en missies
soort: bibliotheek (lokalisatie, JavaScript/TypeScript)
licentie: Apache-2.0 (gh licenseInfo = apache-2.0; npm @fluent/bundle zegt ook Apache-2.0)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
fluent.js is de JavaScript-uitvoering van Project Fluent (van Mozilla): een taal voor vertaalbestanden (`.ftl`) waarin elke taal zelf bepaalt hoe een zin in elkaar zit. Gecontroleerd op 7 december 2026: 1.010 sterren, niet gearchiveerd, Apache-2.0. Laatste codecommit op `main` 10 januari 2026 (Intl.Locale intern, Vitest); pushedAt van mei 2026 komt uit een andere tak. De laatst uitgebrachte versie van `@fluent/bundle` is 0.19.1 van 2 april 2025, dus wat op `main` staat is nog niet uitgebracht. De bundle gebruikt `Intl.DateTimeFormat`, `Intl.NumberFormat` en `Intl.PluralRules` (README).

## Waarom waardevol voor EL CARTEL
- Meervouden en keuzes zitten in de vertaling, niet in code. Een select-expressie kiest op een waarde, met een verplichte standaardvariant (`*`); bij getallen kan de sleutel de CLDR-categorie zijn (`one`, `few`, `other`...). Zo kan "1 kist" of "12 kisten", of een radioregel die per stemming iets anders zegt, in het vertaalbestand staan en niet in `if`-ketens.
- Een fout in één vertaling breekt niet het geheel: de README zegt dat syntaxfouten per bericht gemeld worden.
- Als de game in Nederlands en Engels (of meer) komt, zijn missieteksten met variabelen (`{$lading}`, `{$haven}`) de plek waar het snel uit de hand loopt. Dit is de bewezen manier om dat gescheiden te houden.

## Hoe te gebruiken
Apache-2.0: mag mee met licentietekst. Alleen als we echt meer dan één taal willen; voor één taal is gewone tekst met een kleine hulpfunctie genoeg. De ink-notitie en Tracery leveren de tekst; Fluent regelt hoe die per taal wordt opgebouwd. Pak `@fluent/bundle` (los te gebruiken, geen DOM nodig), niet de React- of DOM-pakketten.

## Links
- Repo: https://github.com/projectfluent/fluent.js
- Bundle-README: https://github.com/projectfluent/fluent.js/blob/main/fluent-bundle/README.md
- Syntaxgids selectors: https://projectfluent.org/fluent/guide/selectors.html
- Verwant: [[2026-12-03 ink en inkjs vertakte dialoog]], [[2026-12-07 Tracery tekstgrammatica voor radio en vrachtlijsten]]

## Onzeker
- Niet zelf gedraaid; geen bundelgrootte gemeten en geen test in onze bundler.
- Het eigen werk van `main` (onder meer een ESM-only tak) is niet uitgebracht; of de volgende release onze import breekt, is niet nagegaan.
- Of EL CARTEL meer dan één taal krijgt, staat niet vast; zonder die eis is dit onnodig zwaar. Het meest bruikbare is de selector-aanpak, die je ook zonder de bibliotheek kunt kopiëren als idee.
- Het artikel over selectors beschrijft Engels; of een Nederlandse zin met geslacht en lidwoorden er goed in past, is niet bekeken (Nederlands kent maar `one` en `other`, volgens CLDR uit eigen kennis, niet bij de bron gecontroleerd).
