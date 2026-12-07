---
bron: https://forum.playcanvas.com/t/vortelli-s-pizza-delivery-a-3d-open-world-driving-game/33735
datum: 2026-12-03
thema: 11 Browsergames
soort: devlog / showcase (PlayCanvas, niet three.js)
licentie: geen vermeld; geen broncode gedeeld, alleen ideeën en cijfers te leren
commercieel: onbekend (alleen de ideeën, geen code of assets)
tags: [el-cartel, bron]
---

## Wat het is
Een showcasepost op het PlayCanvas-forum (8 november 2023) van de maker van "Vortelli's Pizza Delivery", een open-wereld-rijspel in de browser dat op Poki staat. De wereld is in eilanden (chunks) gesneden, verbonden door bruggen; een triggerzone op elke brug laadt de volgende chunk en laadt de vorige uit. De maker noemt eigen cijfers: een harde bovengrens van 5 MB voor de eerste download, uiteindelijk 58 requests voor 2,14 MB, en Draco-meshcompressie die de modelbestanden met bijna 70 % verkleinde.

## Waarom waardevol voor EL CARTEL
- Een echte, nog levende lat voor een browserspel dat zijn wereld in stukken laadt: Poki toont het spel met laatste update december 2025 en een score van 4,2 uit 277.000 stemmen (zelf nagekeken). Het is dus geen vergeten demo.
- Concreet budget om tegen te meten: eerste download onder 5 MB, 58 requests. De maker kreeg die grens uit een Poki-lezing ("onder 5 MB is uitstekend"). EL CARTEL kan zijn eigen startdownload hiertegen leggen.
- Het eilandpatroon past bij een archipel: elk eiland een apart bestand, pas laden als de speler eraan komt. Bij een vliegspel is de snelheid hoger, dus de trigger moet veel verder vooruit liggen dan een brug voor een auto.
- Eerlijke foutmelding uit de praktijk: op sommige toestellen valt er bij het laden een paar frames weg, en een kleine groep spelers zag een blauw scherm zonder wereld; uitzetten van realtime-schaduwen leek dat op te lossen. Dat zijn precies de randgevallen om in een eigen test mee te nemen.
- Schaalcijfers van het spel zelf (8 miljoen plays, 6 miljoen in de eerste 30 dagen) laten zien dat een eenvoudig, strak spel op weinig megabytes een groot publiek haalt.

## Hoe te gebruiken
Als meetlat voor laadbudget en chunk-indeling, niet als bouwplan. Er is geen broncode, dus niets over te nemen en niets na te maken. Draco bestaat ook voor three.js (DRACOLoader), maar controleer dat zelf; EL CARTEL gebruikt mogelijk liever meshopt (zie de notitie over meshoptimizer en gltfpack).

## Links
- Draad: https://forum.playcanvas.com/t/vortelli-s-pizza-delivery-a-3d-open-world-driving-game/33735
- Spel op Poki: https://poki.com/en/g/vortellis-pizza-delivery
- Basis waarop het gebouwd is: PlayCanvas Vehicle Physics-demo (developer.playcanvas.com/en/tutorials/vehicle-physics/)

## Onzeker
- De cijfers (2,14 MB, 58 requests, -70 %) komen van de maker zelf en zijn niet onafhankelijk gemeten; het bericht zegt niets over texturen of geluid.
- De draad is van november 2023; het spel is daarna bijgewerkt, maar of de huidige download nog 2,14 MB is, heb ik niet gemeten.
- Er staat geen aantal chunks in en niet of het laden asynchroon gebeurt.
- Het is een autospel in een stadskaart, geen vliegspel; de vertaling naar een archipel is mijn afleiding.
