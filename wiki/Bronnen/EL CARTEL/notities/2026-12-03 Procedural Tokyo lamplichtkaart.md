---
bron: https://github.com/jeantimex/tokyo/blob/master/src/world/lamplight.js
datum: 2026-12-03
thema: Duizenden lichten, nacht
soort: voorbeeld
licentie: MIT (LICENSE-bestand gelezen, Copyright 2026 Yong Su; package.json zegt ook MIT)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een open three.js-project (r186) dat Tokyo in de browser bouwt uit open data, met verkeer, treinen en dag en nacht; je kunt erover vliegen. Voor de nacht tekent het straatlampen en koplampen niet als echte lichten, maar als platte vlakjes die van bovenaf in een lichtkaart van 2048 px worden gerenderd. Overlappende lampen houden de felste waarde (max-blending), en de hoogte van het licht zit in het alfakanaal, zodat een lamp onder een viaduct het dek erboven niet verlicht. Elk naar boven gericht oppervlak leest zijn lamplicht dan uit die kaart. GitHub op 2026-12-03: 161 sterren, laatste push 2026-10-13.

## Waarom waardevol voor EL CARTEL
- Het is precies ons probleem: een stad (of havenstadje) met honderden tot duizenden lampen 's nachts, gezien vanuit de lucht, zonder per lamp een echt licht.
- Er staat een eerlijk meetdocument bij (`performance.md`): gemeten in headless Chrome op 3840x2160 met een RTX 5090. Nacht kostte bij de start 9,6 ms per frame tegen 3,6 ms overdag (straal 900 m); door de lampvlakjes in één pass en in een eigen scène te tekenen zakte dat naar 4,9 ms en later lager. Ze vergelijken elke stap met vaste referentiebeelden van twaalf zichten.
- De vondst dat de frame door de CPU wordt begrensd (te veel objecten en te veel keer door de scène lopen), niet door de GPU, is een les die ook voor ons geldt.
- Er zit ook het `@takram/three-atmosphere`- en wolkenpakket in, dat we al apart bekeken.

## Hoe te gebruiken
MIT: lezen en ideeën gebruiken mag, ook commercieel, met vermelding als we code overnemen. Gebruik het als meetlat: hoeveel ms mag nachtlicht kosten voor een hele stad, en hoe zie je het verschil tussen dag en nacht in de frametijd. Het is geen mal; onze eilanden hebben weinig viaducten, dus de tweelagen-truc voor hoogte is misschien overbodig. Let op: het werkt alleen voor licht op naar boven gerichte vlakken, niet op gevels.

## Links
- Bestand: https://github.com/jeantimex/tokyo/blob/master/src/world/lamplight.js
- Metingen: https://github.com/jeantimex/tokyo/blob/master/performance.md
- Repo: https://github.com/jeantimex/tokyo
- Demo: https://jeantimex.github.io/tokyo/

## Onzeker
- Zelf niet gedraaid of gemeten; de cijfers zijn van een zeer snelle pc (RTX 5090) en de maker schrijft zelf dat alles nog opnieuw gemeten moet worden op een rustige machine.
- De benchmarkscripts (`tools/_bench.mjs`) staan volgens de tekst niet in de repo, dus de metingen zijn niet na te spelen.
- De code past three.js-shaderstukken globaal aan (`ShaderChunk`); dat kan breken bij een nieuwe three.js-versie en werkt niet zo met WebGPURenderer/TSL.
