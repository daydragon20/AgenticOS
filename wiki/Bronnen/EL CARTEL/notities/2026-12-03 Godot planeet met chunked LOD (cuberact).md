---
bron: https://github.com/cuberact/godot-cuberact-planet-chunked-lod
melding: https://x.com/dextune/status/2128459245612056908 (X-post @dextune, 3 december 2026)
datum: 2026-12-03
thema: terrein op grote schaal (vliegen over eilanden): chunked LOD, horizon-culling, origin shifting
soort: lesrepo (Godot 4.6, GDScript, twee shaders) met een uitgebreide README-uitleg
licentie: MIT (repopagina en Godot Asset Library)
commercieel: ja (MIT); de technieken zijn bovendien algemeen
tags: [el-cartel, bron]
---

# Een planeet met chunked LOD, uitgelegd stap voor stap (cuberact)

## Wat het is
Een leerproject van de maker cuberact: een planeet ter grootte van de aarde (standaard straal 6.378 km) waar je van de ruimte tot op de grond naartoe vliegt. Alles in GDScript voor Godot 4.6, plus een terrein-shader en een atmosfeer-shader. Er is geen C++, geen extensie en geen plugin nodig. Bij het bezoek had de repo 161 sterren, 19 forks en 2 commits. De README is de echte waarde: ze legt elke techniek uit.

Het is geen three.js-code. Wat bruikbaar is, zijn de ideeën en de getallen.

## De technieken, met de getallen uit de README
- **Kubus naar bol.** Een kubus met zes vlakken, elk een quadtree. Een "gespherificeerde" formule geeft gelijkmatiger vlakjes dan gewoon normaliseren.
- **Splitsen en samensmelten op hoekgrootte.** Een chunk splitst als zijn grootte gedeeld door de afstand tot de camera boven een drempel komt. Standaard 10 graden (instelbaar van 5 tot 45), maximaal 2 tot 20 niveaus. De drempels worden per niveau vooraf berekend.
- **Hysterese tegen geflikker.** Samensmelten gebeurt bij een drempel die 0,1 graad groter is dan die van splitsen: een dode zone, zodat een chunk niet heen en weer springt.
- **Een budget per beeld.** Standaard maximaal 8 splitsingen per frame, één teller voor de hele boomwandeling. Samensmelten is niet beperkt.
- **Kleine, herbruikbare mazen.** Elke chunk is een raster van 17 bij 17 punten. Bij splitsen worden 81 van de 289 punten (ongeveer 28 procent) van de ouder overgenomen; bij samensmelten wordt alles van de kinderen hergebruikt.
- **Kijkkegel- en horizon-culling.** Een omhullende doos uit 5 punten van de chunk, radiaal uitgebreid met de terreinhoogte. Horizon-culling vergelijkt de hoek tot de chunk met een horizonhoek die uit de hoogte van de camera volgt (alleen in woorden beschreven, zonder formule).
- **Randen tegen scheuren.** Elke chunk heeft langs zijn randen een strook driehoeken die naar het midden van de planeet hangt (skirts), zodat scheuren tussen buren van verschillend detailniveau niet zichtbaar zijn. De maker noemt dit zelf een eenvoudiger vervanger van geomorphing.
- **Origin shifting.** De camera en de planeet schuiven samen zodat de camera dicht bij (0, 0, 0) blijft; kommagetallen worden onnauwkeurig boven ruwweg 10.000 eenheden. Een vaste drempel geeft de README niet.
- **Chunk-pool.** Chunks worden uit een stapel hergebruikt in plaats van steeds nieuw aangemaakt.
- **Shaders.** De hoogte komt uit ruis in de vertex-shader, in vier lagen (continentaal, bergen met "ridged" ruis, detail, micro). De kleurtrap heeft 14 banden uit 10 kleuren. Verlichting is eenvoudig Lambert. De atmosfeer is een ray-march van verstrooiing op een bol.

## Waarom waardevol
EL CARTEL laat de speler vliegen, varen en rijden over tropische eilanden. Dat vraagt drie dingen die deze repo allemaal uitlegt:
- **Ver kijken zonder dat het zwaar wordt:** weinig driehoeken ver weg, veel dichtbij, en wat achter de horizon ligt niet tekenen. Op een zee met eilanden is horizon-culling extra winst.
- **Geen trilling ver van het midden:** de wereld verschuiven in plaats van de camera ver weg te sturen. Bij snelle vliegtuigen over een grote kaart komt dat vanzelf.
- **Geen flikkering of gaten bij het wisselen van detail:** hysterese en randen zijn precies de twee kleine regels die zulke systemen laten werken.

De README past bovendien bij Nathans regel "Unreal = systemen": terrein is daar een systeem. Voor de browserspel zelf is deze uitleg de lat voor het three.js-terrein.

## Hoe te gebruiken (een lat, nooit namaken)
- Leg de lijst hierboven naast het terreinplan van EL CARTEL: welke van de acht punten heeft het spel al, welke ontbreekt? Alleen wat ontbreekt en zichtbaar iets verbetert, komt in een brief.
- Een eiland is geen planeet. Eerst meten of een platte quadtree (zonder kubus-naar-bol) volstaat; de kubus is alleen nodig bij een bolvormige wereld.
- Eigen metingen vooraf afspreken: milliseconden per frame op Nathans pc, het aantal chunks en driehoeken, en een proef die van hoog naar laag vliegt zonder zichtbare sprong of gat. De README geeft zelf geen framesnelheden, dus er is niets om tegen te meten.
- De repo niet downloaden of draaien; ze is Godot, en Nathan werkt niet in Godot. De README lezen volstaat.
- Vergelijk de origin-shift-stap met die van [[notities/2026-12-03 golden-line eindeloze treinrit in three.js WebGPU]] (1.024 m), een werkend voorbeeld in three.js.

## Links
- Repo en README: https://github.com/cuberact/godot-cuberact-planet-chunked-lod
- README (ruwe tekst): https://raw.githubusercontent.com/cuberact/godot-cuberact-planet-chunked-lod/main/README.md
- Godot Asset Library: https://godotengine.org/asset-library/asset/4942
- Melding: https://x.com/dextune/status/2128459245612056908
- Verwant: [[notities/2026-12-03 golden-line eindeloze treinrit in three.js WebGPU]], [[notities/2026-12-03 webloved three.js vacht en deeltjeswolk]]

## Foto's
Geen foto gemeld. (De X-post heeft één afbeelding; die heb ik niet gebruikt.)

## Onzeker
- **Geen metingen.** De README noemt geen framesnelheden of benchmarks, alleen dat de CPU-aanpak "snel genoeg" is. Of dit op een gewone pc soepel loopt, is onbekend.
- **Versie.** De README gaat over Godot 4.6; de Asset Library-pagina noemt Godot 4.3 en versie 1.0.0. Welke klopt, heb ik niet nagegaan, en het doet er voor onze lat niet toe.
- **Horizon-formule en origin-drempel** staan niet in de README; ik heb de code niet gelezen.
- **De maker zegt zelf:** de ruis is "bewust basaal" en het project gaat over het LOD-systeem, niet over mooi terrein. Voor eilanden die er echt uitzien (kust, strand, riffen) levert deze repo dus niets.
- Instance-uniforms zijn volgens de maker onbetrouwbaar op WebGL; die waarde zit daarom in de vertexdata. Dat is een Godot-kwestie, maar het waarschuwt dat per-chunk-waarden in de mesh horen als iets in de browser niet goed gaat.
- Het aantal sterren en commits komt van één bezoek op 3 december 2026.
- Niets gedraaid, niets geïnstalleerd.
