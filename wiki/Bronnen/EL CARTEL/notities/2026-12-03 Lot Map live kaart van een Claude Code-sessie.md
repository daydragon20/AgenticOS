---
bron: https://github.com/alexeyw/lot-map
vondst: https://www.instagram.com/thevibefounder/reel/DgSgIYVywEV/
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: tool (Claude Code-plugin om een sessie te bekijken)
licentie: MIT
commercieel: ja
tags: [el-cartel, bron]
---

# Lot Map: een live kaart van een Claude Code-sessie

## Wat het is
Lot Map (alexeyw, MIT, ~1,2k sterren) is een plugin voor Claude Code. Naast de chat toont ze een live kaart van wat de sessie doet: toolaanroepen, modelstappen, hooks, skills en subagents lichten op terwijl ze gebeuren. Een ring rond het midden vult zich naarmate het contextvenster voller raakt. Een rode stip met een getal toont fouten of weigeringen tot je volgende bericht. Openen met `/lot-map`; installeren via de plugin-marketplace.

Wat ze volgens de README niet doet: geen netwerkverkeer, geen bestanden lezen, geen processen starten en geen model aanroepen. Ze houdt alleen de sessie bij, behalve de naam van het laatste model per map. Ze schrijft geen code en heeft geen geschiedenis over sessies heen.

Let op: Claude Code geeft de plugin de **volledige invoer** van elke toolaanroep, met commando's en bestandsinhoud. De README zegt dat ze daar alleen namen uit haalt. De hooks laten alles ongewijzigd door.

## Waarom waardevol
- Nathan werkt met veel subagents en lange runs, en zijn regel is "boven ± 300k context rond je af en draag je over". Een ring die de context toont, en een teller van fouten en weigeringen, maken dat zichtbaar zonder een log te lezen.
- Het raakt ook "elke stap meldt ok, leeg of fout; nooit een stille fout". Een rode stip bij een weigering is precies zo'n melding.
- Het is een lat voor Nathans eigen statuspagina: één kijkpunt, gewone taal, en zien wat de machine doet.

## Hoe te gebruiken (een lat, nooit namaken)
- Als lat voor de statuspagina of de Wachter: welke vijf dingen wil Nathan live zien bij een run? (context, fouten, welke subagent, welke skill, welk model)
- Wil Nathan het zelf proberen: eerst op een gewone, interactieve sessie, niet op een autonome run. Elke plugin en hook is een cachemisser en kost context (zie de notitie over verbruik). Meet met `/usage` vóór en na.
- Nathans werkregels zeggen "een nooit-regel hoort in een hook". Een plugin met hooks die alle tool-invoer ziet, moet dus eerst gelezen worden. De code is MIT en open, maar ik heb ze niet nagekeken.
- Niets geïnstalleerd.

## Links
- Repo: https://github.com/alexeyw/lot-map
- Marketplace-vermelding: https://claudemarketplaces.com/plugins/alexeyw-lot-map
- Instagram-reel: https://www.instagram.com/thevibefounder/reel/DgSgIYVywEV/
- Verwant: [[notities/2026-12-03 skill-creator en grilling uit vijf Claude-skills]] (verbruik, plugins als cachemisser), [[notities/2026-12-03 claude-code-setup automatisering-advies]], [[De Wachter]]

## Foto's
Geen.

## Onzeker
- De reel heb ik niet gezien; Instagram gaf geen tekst. De koppeling van de reel aan deze repo komt van de naam "Lot Map" en de melding van de kijker.
- Gebouwd en getest op macOS met Claude Code 2.1.321. Windows werkt "volgens gebruikers", maar dat is niet getest.
- Een site van derden noemt Lot Map betaald, een andere gratis. De repo is MIT en noemt geen prijs.
- Of de plugin echt niets doorstuurt, heb ik niet in de code nagekeken; dat is de bewering uit de README.
