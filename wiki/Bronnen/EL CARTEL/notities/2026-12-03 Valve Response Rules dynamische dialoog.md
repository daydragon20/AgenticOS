---
bron: https://cdn.fastly.steamstatic.com/apps/valve/2012/GDC2012_Ruskin_Elan_DynamicDialog.pdf
datum: 2026-12-03
thema: 10 Open-wereld-verhaal en missies
soort: techniek
licentie: onbekend (presentatie van Valve; techniek vrij te gebruiken, slides niet kopiëren)
commercieel: ja (alleen de techniek)
tags: [el-cartel, bron]
---

## Wat het is
De GDC 2012-talk van Elan Ruskin (Valve), op GDC Vault getiteld "AI-driven Dynamic Dialog through Fuzzy Pattern Matching". Valve host de slides met sprekersnotities als PDF (143 pagina's). Het is het systeem achter de reacties van personages in The Orange Box, Left 4 Dead, Portal en Dota. De Valve-wiki-pagina Response Rules gaf een 403; de inhoud is via deze Valve-PDF en GDC Vault gecontroleerd.

## Waarom waardevol voor EL CARTEL
- Een eenvoudig, snel model voor barks en reacties: de game bouwt een vraag uit sleutel-waardeparen (feiten over de wereld), de database zoekt de regel waarvan de criteria het best passen, en het antwoord is een zin, een animatie of een script.
- Scoring: tel de criteria die kloppen; de meest specifieke regel wint, gelijke scores kies je willekeurig. Een algemene zin is zo altijd de terugvaloptie, en specifieke zinnen gaan voor.
- Geheugen: personages sturen een tabel met wat ze al zagen of zeiden mee, zodat ze niet herhalen en running gags mogelijk zijn. Willekeur als criterium (bijvoorbeeld kans onder 30) om zinnen niet te vaak te laten vallen.
- Snelheid: met verdeling in emmers van rond de vijftig regels met gemiddeld acht criteria kost een opzoeking minder dan een microseconde (volgens de slides).
- Voor EL CARTEL: de radio-opdrachtgever, de verkeersleiding en NPC's op de landingsbaan kunnen reageren op vracht, weer, schade en eerdere vluchten zonder een woud van if-else, en schrijvers voegen zinnen toe zonder code.

## Hoe te gebruiken
De techniek zelf nabouwen mag (ideeën zijn vrij); de slides, zinnen en video's niet overnemen. Combineer: ink voor geschreven gesprekken, een regelsysteem zoals dit voor barks.

## Links
- Slides (Valve): https://cdn.fastly.steamstatic.com/apps/valve/2012/GDC2012_Ruskin_Elan_DynamicDialog.pdf
- GDC Vault: https://gdcvault.com/play/1015528/AI-driven-Dynamic-Dialog-through
- Valve-wiki (gaf 403): https://developer.valvesoftware.com/wiki/Response_Rules
- Bespreking: https://emshort.blog/2012/03/16/gdc-2012-talk-on-dynamic-dialogue/

## Onzeker
- De microseconde-claim geldt voor C++ in Valve's engine; in JavaScript niet gemeten, al is het aantal regels bij ons klein genoeg dat het waarschijnlijk niet uitmaakt.
- De Valve-wiki zelf kon ik niet lezen.
