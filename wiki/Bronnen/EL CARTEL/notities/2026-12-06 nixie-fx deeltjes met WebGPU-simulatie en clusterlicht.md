---
bron: https://github.com/azakhary/nixie-fx
datum: 2026-12-06
thema: three.js deeltjes/VFX met licht, WebGPU-compute
soort: bibliotheek
licentie: MIT (LICENSE-bestand van 1073 bytes in de root aanwezig; GitHub meldt MIT)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een open runtime voor deeltjes en VFX voor three.js (en PixiJS) die effecten afspeelt die in de NixieFX-editor gemaakt zijn, met één deterministische simulatie en adapters per renderer. Jong project: aangemaakt 15-08-2026, 118 commits, release 0.1.25 van 05-11-2026 (zachte deeltjes, clusterlicht en GPU-simulatie), 35 sterren, 8 forks, niet gearchiveerd, geen fork.

## Waarom waardevol voor EL CARTEL
- Het enige deeltjesproject uit de zoektocht dat de deeltjes ook licht laat geven met een clusterpas. Uit `docs/gpu-simulation.md`: de clusterpas projecteert de lichtgrenzen en pakt de lichtindexen op de GPU, zonder iets naar de CPU terug te kopiëren, en laat maximaal 64 GPU-lichten toe. Vuur, vonken en vuurtorenschijnsel in de nacht zijn daar dichtbij.
- Echte capaciteitscijfers (in de docs, niet in het README): CPU-deeltjes 4096 per effect; GPU 1 tot 262.144 slots per emitter, 96 bytes per slot, dus 24 MiB state bij 262.144 slots en 0,375 MiB bij 4096. Vereist native WebGPU met zeven storage-buffers; de WebGL2-terugval van `WebGPURenderer` kan geen compute. Er is een expliciete CPU-terugval (1024 deeltjes) in plaats van een stille verkleining.
- Het lichtbudget van de scène is een gedeeld plafond: spellichten gaan eerst, daarna CPU-effecten, daarna GPU-effecten. Dat idee (één budget, voorrang voor de wereld) is ook voor ons eigen lichtbeleid een bruikbare meetlat.
- Het meldt batching-regels per draw (bijv. zes aansluitende emitterdraws met drie texturen worden één draw).

## Hoe te gebruiken
MIT: als bibliotheek bruikbaar. Maar eerst naast three.quarks leggen (zie notitie "three.quarks deeltjes- en VFX-bibliotheek"): quarks is ouder en breder; nixie-fx is interessant om te kijken hoe GPU-deeltjes plus licht zijn aangepakt. Het is een meetlat voor ons eigen deeltjessysteem, geen ontwerp om na te bouwen.

## Links
- Repo: https://github.com/azakhary/nixie-fx
- GPU-simulatie en clusterlicht: https://github.com/azakhary/nixie-fx/blob/main/docs/gpu-simulation.md
- Site en editor: nixiefx.com, nixiefx.com/editor/
- Installatie: `npm install nixie-fx three`

## Onzeker
- Niet gemeten op onze hardware; het README en de docs bevatten geen fps of frametijden, alleen capaciteiten en limieten.
- De editor is mogelijk niet open: het README noemt alleen de runtime open-source en zegt niets over de licentie van de editor of van effectbestanden. Zonder editor is het onduidelijk hoe handig de runtime op zichzelf is.
- Eén (of weinig) auteurs, vier maanden oud, 35 sterren; stabiliteit van de API (versie 0.1.x, het GPU-formaat is al "format 2") is onbekend.
- Of de clusterpas voor deeltjes ook meedoet met de wereldlichten van ons spel is niet nagegaan.
