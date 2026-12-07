---
bron: https://github.com/inkle/ink
datum: 2026-12-03
thema: 10 Open-wereld-verhaal en missies
soort: bibliotheek
licentie: MIT (ink en inkjs, beide gecontroleerd via gh)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
ink is de open scripttaal van inkle (80 Days, Heaven's Vault) voor vertakte, interactieve verhalen. inkjs is de JavaScript-poort die het gecompileerde verhaal in de browser afspeelt. Gecontroleerd op 3 december 2026: ink 5.108 sterren, laatste push 16 november 2026; inkjs 676 sterren, laatste push 1 december 2026. Beide MIT, niet gearchiveerd.

## Waarom waardevol voor EL CARTEL
- Missiegesprekken, radiogesprekken met de opdrachtgever en keuzes bij aflevering kunnen als tekst in ink geschreven worden, los van de code. De game leest variabelen uit het verhaal (wie vertrouwt je, welke vracht) en zet ze terug.
- inkjs draait zonder extra engine in de browser, dus het past bij three.js zonder Unity of Godot.
- Een bewezen standaard in de industrie: de lat voor "verhaal in data, niet in code".

## Hoe te gebruiken
MIT: mag als afhankelijkheid mee, met de licentietekst. Gebruik inkjs als runtime; ink (Inky-editor of de compiler) om te schrijven. Geen verhalen van inkle overnemen. Vertakte dialoog is één deel; barks en reacties op wereldtoestand passen beter bij een regelsysteem (zie de notitie over Valve Response Rules).

## Links
- ink: https://github.com/inkle/ink
- inkjs: https://github.com/y-lohse/inkjs
- Documentatie van de taal: in de ink-repo (`Documentation/WritingWithInk.md`)

## Onzeker
- Niet zelf getest welke ink-versie de huidige inkjs volledig ondersteunt, en of compileren in de browser zelf nodig is of vooraf moet gebeuren.
- Bundelgrootte van inkjs niet gemeten.
