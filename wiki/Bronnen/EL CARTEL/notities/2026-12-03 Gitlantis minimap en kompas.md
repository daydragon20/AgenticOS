---
bron: https://github.com/liltrendi/gitlantis
datum: 2026-12-03
thema: Kaart/minimap in open-wereldgames
soort: voorbeeld
licentie: Apache-2.0 (LICENSE-bestand gelezen; GitHub toont "Other" omdat de kop niet standaard is)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Gitlantis is een VS Code-extensie die een projectmap als zee toont: je vaart met een boot in three.js (via React Three Fiber) langs vuurtorens (mappen) en boeien (bestanden). Er zit een minimap in met een kompas, en de broncode van beide is open. GitHub-metadata gemeten op 2026-12-03: 502 sterren, niet gearchiveerd, laatste push 2026-03-27 (de laatste commit die ik zag is van 2025-10-14).

## Waarom waardevol voor EL CARTEL
- Het is een klein, leesbaar voorbeeld van een minimap in een zee-wereld met een boot, dichter bij onze archipel dan een stadsspel.
- De minimap is een tweede orthografische camera, 50 eenheden boven de boot, die in een scissor-viewport van 120x120 px in de hoek rendert. Een schakelaar maakt hem schermvullend. Klikken op de minimap schiet een straal door die camera en opent het geraakte object.
- Er is een apart kompas-onderdeel naast de minimap (`ui/compass`, `hooks/useBoat/compass`), als vergelijking voor onze eigen kompasband bij het vliegen.
- Laat zien hoe weinig er nodig is voor een werkende "kaart nu" en waar de grens ligt: dit is een live overzicht rond de speler, geen wereldkaart met zoomniveaus.

## Hoe te gebruiken
Apache-2.0: code mag gelezen en hergebruikt worden, met behoud van licentie en vermelding. Het is een meetlat voor "wat is het minimum", geen mal: een tweede render van de hele scène is voor een open wereld te duur, dus daar moet een eigen oplossing komen (kaart als vooraf gebakken textuur, of een lichte laag met alleen eilanden en markers). Nooit de opzet namaken.

## Links
- Repo: https://github.com/liltrendi/gitlantis
- Minimap-hook: https://github.com/liltrendi/gitlantis/blob/main/src/browser/hooks/useMinimap/index.ts
- Extensie: https://marketplace.visualstudio.com/items?itemName=brian-njogu.gitlantis
- Site van de maker: https://gitlantis.brayo.co

## Onzeker
- Ik heb de extensie niet gedraaid en geen frametijd gemeten; alleen README en code gelezen.
- De kaart rendert dezelfde scène een tweede keer; de kosten daarvan zijn niet gemeten en groeien met de scène.
- Het is een hobbyproject met één auteur, in een kleine wereld; of de aanpak op een groot eilandenrijk standhoudt is onbekend.
- De README noemt het kompas als eigen onderdeel; hoe het precies met de camera meedraait heb ik niet uitgelezen.
