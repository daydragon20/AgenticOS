---
bron: https://www.audiokinetic.com/en/blog/practical-implementation-leveraging-wwise-to-replicate-a-real-radio-in-saints-row
datum: 2026-12-07
thema: 12 Geluid (radio)
soort: techniekartikel van de maker (Volition, Wwise)
licentie: © Audiokinetic en de auteur; alleen lezen. Wwise zelf is commerciële middleware
commercieel: niet van toepassing (patroon, geen code)
tags: [el-cartel, bron]
---

## Wat het is
Brendon Ellis (senior technical audio designer, Volition) beschrijft op het Audiokinetic-blog (7 april 2023) hoe de radio van Saints Row (2022) werkt. Elk station is een zender (een object onder de oorsprong van de wereld dat altijd speelt) en elke auto een ontvanger; zo lopen twee auto's op hetzelfde station altijd synchroon. De afspeellijst van een station is een volgorde van losse elementen (liedjes, reclame, dj-praat, weer, stationsroep, nieuws) die een ontwerper in een tabel plaatst.

## Waarom waardevol voor EL CARTEL
- Het nieuws volgt de speler. Volgens het artikel speelt het systeem een nieuwsbericht in de eerstvolgende vrije plek "if and only if a newscast was unlocked by completing a piece of gameplay", omdat het bericht over de daden van de speler gaat. Voor een vrachtpiloot: een bulletin over de levering die je gisteren deed, een wereldgebeurtenis die jij veroorzaakte, of een prijsstijging op het eiland waar je net vandaan komt. Dat geeft de wereld een stem die reageert, zonder dat er een tweede systeem nodig is.
- Ontwerpregels die de radio echt laten klinken: een vaste volgorde zodat er niet te veel reclames achter elkaar komen, geen outro direct gevolgd door een intro, geen stationsroep tussen twee reclames; een uitgang-markering in elk liedje zodat de dj precies op een maatmoment stopt met praten; sidechain-compressie op de dj-stem zodat die door de muziek heen komt; één vaste "klaar"-markering per element zodat de code maar op één melding hoeft te luisteren.
- Het synchroon-blijven ("alsof het doorging toen jij niet luisterde") is goedkoop in te bouwen met één klok per station in plaats van elke auto zijn eigen speler. In een browser is dat een `AudioContext`-tijd per station en een afspeellijst die uit die klok volgt; bij een cockpitradio in een vliegtuig is dat hetzelfde idee.

## Hoe te gebruiken
Als ontwerpmeetlat: de structuur (zender en ontvanger, elementen in een tabel, nieuws alleen na ontgrendelde gebeurtenis, één klok) is van toepassing; de code is dat niet, want Wwise draait niet in de browser en er is geen broncode. Niets namaken van hun stations, namen of teksten. De technische keuze voor Web Audio of een eigen mixer staat los hiervan; het eerder genoteerde radiostem-AudioWorklet (modular-av) kan de stem op de radio leveren.

## Links
- Artikel: https://www.audiokinetic.com/en/blog/practical-implementation-leveraging-wwise-to-replicate-a-real-radio-in-saints-row
- Verwant: [[2026-12-04 modular-av radiostem in een AudioWorklet]], [[2026-12-03 Hitman Elusive Targets tijdgebonden missies]]

## Onzeker
- De pagina geeft een 403 aan automatische aanvragen (ook bij andere URL-vormen); ik heb de volledige tekst gelezen via een Wayback-kopie van 18-01-2026 van dezelfde pagina. Datum en auteur staan daar op de pagina zelf.
- Er staan geen getallen over het aantal stations, elementen of CPU-winst in; "tientallen miljoenen" permutaties gaat over botsinggeluiden, niet over de radio.
- Het is het verslag van de maker zelf, zonder meting of vergelijking met het oude systeem; "meest realistische radio" is zijn oordeel.
