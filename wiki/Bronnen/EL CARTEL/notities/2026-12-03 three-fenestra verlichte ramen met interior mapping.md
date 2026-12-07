---
bron: https://github.com/codedgar/three-fenestra
datum: 2026-12-03
thema: 2 Duizenden lichten en nacht
soort: bibliotheek (shader)
licentie: MIT (LICENSE-bestand gelezen, ook in package.json)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een npm-pakket (`three-fenestra`, versie 0.3.0, voor 1.0) met een `InteriorMappingMaterial`: een subklasse van `MeshStandardMaterial` die achter een plat raamvlak een nagemaakte kamer tekent via een goedkope straalberekening (interior mapping, voorgesteld door Joost van Dongen in 2008). Daarbovenop een optionele PBR-voorlaag voor gordijnen en vuil glas. Werkt in gewoon three.js en in React Three Fiber. GitHub op 2026-12-03: 83 sterren, standaardtak `master`, laatste commit 2026-06-18, niet gearchiveerd.

## Waarom waardevol voor EL CARTEL
- Verlichte ramen 's nachts zonder per raam een licht of een model: de README zegt dat per-raam-lichten (aan of uit, warm of koud, helderheid) op de GPU uit een zaad per raam komen, zonder CPU-werk per raam.
- Instanced-modus: duizenden ramen in één `InstancedMesh`, één materiaal, één draw call. Het voorbeeld `examples/instanced` toont een gevel met 640 ramen. Een stad of havenfront bij nacht kan zo geloofwaardig lijken zonder dat het veel kost.
- Uniforms voor een dag-nachtregelaar (je levert de regelaar) en een LOD-overgang die op afstand terugvalt op een vlakke afbeelding. Past bij vliegen op hoogte, waar van dichtbij detail telt en van ver alleen een lichtje.
- Een gordijn dat 's nachts nog warm licht doorlaat (een transmissieterm) is een mooi detail voor een tropisch stadje.
- Aanvulling op de lichtnotities: "three.js ClusteredLighting addon" en "three-cluster-lights" gaan over echte lichten; dit gaat over de schijn van lichten, dat is veel goedkoper.

## Hoe te gebruiken
MIT: als bibliotheek opnemen mag, ook commercieel, met de licentieregel erbij. Het pakket levert twee starteratlassen (`starter/rooms.webp`, `starter/overlay.webp`); eerst kijken of die genoeg zijn of dat we eigen kamers moeten maken, en de licentie van die afbeeldingen apart nakijken voor ze in het spel gaan. Eerst een proef op één gebouw in een kopie van de scène.

## Links
- Repo: https://github.com/codedgar/three-fenestra
- Demo: https://three-fenestra.codedgar.com
- Voorbeelden in de repo: `examples/minimal`, `examples/instanced`

## Onzeker
- Er staan geen eigen prestatiecijfers in de README; "duizenden ramen in één draw call" is een claim van het ontwerp, niet door mij gemeten, en de demo draaide ik niet.
- Het is een `MeshStandardMaterial` met aangepaste shader; hoe het zich gedraagt onder `WebGPURenderer` (waar andere bronnen over oordelen dat het trager is bij veel meshes) en met de nieuwste three.js is niet nagegaan. Peer-afhankelijkheid is three >= 0.150.
- Voor 1.0, één auteur, laatste push in juni 2026; onderhoud daarna onzeker.
- De starteratlassen hebben in de repo geen aparte licentietekst die ik gevonden heb; ik ga ervan uit dat ze onder de MIT-licentie vallen maar heb dat niet bevestigd.
- Interior mapping werkt het best op vlakke ramen op een recht vlak; een gebouw met schuine of gebogen ramen vraagt een eigen oplossing.
