---
bron: https://github.com/galaxykate/tracery
datum: 2026-12-07
thema: 10 Open-wereld-verhaal en missies
soort: bibliotheek (klassieker, code stil sinds 2015)
licentie: Apache-2.0 (LICENSE.MD in de repo bevat de volledige Apache-tekst; gh licenseInfo = apache-2.0). De npm-fork `tracery-grammar` is ISC volgens npm-metadata, niet zelf in een LICENSE-bestand nagekeken.
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Tracery is een kleine JavaScript-bibliotheek van Kate Compton die uit een grammatica van regels (JSON) willekeurige tekst bouwt. Symbolen tussen hekjes, zoals `#naam#`, worden uitgebreid; modifiers zoals `.capitalize`, `.a` en `.s` passen de uitkomst aan, en je kunt een gekozen waarde onthouden (`#[held:#naam#]verhaal#`) zodat de tekst consistent blijft. Gecontroleerd op 7 december 2026: 2.224 sterren, niet gearchiveerd, Apache-2.0.

Belangrijk: de bewering "laatste code-commit 3 november 2024" klopt niet. Die commits (3 november 2024) wijzigen alleen `readme.md`; `tracery.js` is van 10 september 2015 en de map `js/` van 22 maart 2015. De code is dus meer dan elf jaar ongewijzigd. Het is een klassieker: klein, afgerond, en nog steeds de standaard in procedurele tekst voor bots.

## Waarom waardevol voor EL CARTEL
- Bijbehorende teksten rond de wereld die niet elk een eigen schrijfwerk verdienen: vrachtlijsten en manifesten, scheepsnamen, havenmeldingen, praatjes op de radio, krantenkoppen op een prikbord. Eén grammatica per soort, en met onthouden variabelen blijven naam en lading in één bericht kloppen.
- Het sluit aan op de vorm van Doran en Parberry (opdrachten uit een grammatica van onderdelen) en vult de ink-notitie aan: ink voor de gekozen gesprekken, Tracery voor de bijrol.
- Het is één klein bestand zonder afhankelijkheden dat in de browser draait (README: `tracery.createGrammar(...)`, `createFlattened()`); geen engine, geen bouwstap nodig.

## Hoe te gebruiken
Apache-2.0: mag mee, met licentietekst en vermelding van de herkomst. Het is een patroon en een bibliotheek, geen meetlat: gebruik de syntaxis als bouwsteen, niet om gegenereerde teksten van anderen over te nemen. De README raadt het geminificeerde bestand `js/tracery.min.js` aan. Voor Node verwijst de README naar een fork van George Buckenham (https://github.com/v21/tracery, npm `tracery-grammar`, 2.8.4 van 18 november 2024).

## Links
- Repo: https://github.com/galaxykate/tracery
- README en syntaxoverzicht: https://github.com/galaxykate/tracery/blob/master/readme.md
- Node-fork: https://github.com/v21/tracery
- Verwant: [[2026-12-04 Doran en Parberry questgrammatica uit 753 quests]], [[2026-12-03 Valve Response Rules dynamische dialoog]], [[2026-12-03 ink en inkjs vertakte dialoog]], [[2026-12-07 Saints Row radio met nieuws dat de speler volgt]]

## Onzeker
- De modifiers (`.a`, `.s`, `.capitalize`) zijn voor het Engels gemaakt. Voor Nederlandse lidwoorden en meervouden moeten we eigen modifiers schrijven; dat is niet geprobeerd.
- Niet zelf gedraaid; geen test of het werkt in een huidige bundler (ESM) zonder aanpassing, omdat de bron een klassieke `<script>` is.
- Geen herhalingsbewaking: dezelfde uitkomst kan snel vaker terugkomen. Dat moet de aanroepende code vangen.
- Zonder onderhoud sinds 2015 zijn er geen patches te verwachten; veilig omdat de code klein is, maar een verwerkte fout blijft van ons.
