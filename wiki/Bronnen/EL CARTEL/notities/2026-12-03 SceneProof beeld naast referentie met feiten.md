---
bron: https://github.com/ReyJ94/SceneProof
datum: 2026-12-03
bron-datum: release v0.8.1 op 2026-08-27; laatste commit 2026-11-03 (repo aangemaakt 2026-07-24)
thema: 6 AI-agents die games bouwen (beeld en keuring)
soort: opdrachtregel-tool voor agents (rendert React en three.js uit broncode, met bewijs)
licentie: MIT (LICENSE-bestand, copyright 2026 ReyJ94)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een CLI (Bun 1.4 of nieuwer, lokale Chrome) die een three.js-scène of React-component rechtstreeks uit de broncode rendert en daar het bewijs naast legt: de boom met stabiele ID's, grenzen, materialen, lichten en camera's. Voor three.js-werk heeft het `scout` (vier cameravoorstellen: context, bronnauwkeurig detail, dichtbij, ander perspectief), `render` en `render-region` (een stukje opnieuw renderen op apparaatschaal in plaats van een bestaand beeld uitsnijden), `matrix` (varianten in één contactvel), `sheet` (benoemde PNG's met pad, afmetingen en sha256 in één blad) en tijdlijnen met opgeslagen frames, een APNG en een bewegingskaart. Met een meegeleverde referentie berekent het silhouet-, luminantie- en pixelverschillen, met het masker en de overlays erbij zodat je kunt zien of het juiste onderwerp is vergeleken. Elke render meldt of WebGL of WebGPU is gebruikt en welke adapter; WebGPU faalt hard in plaats van stil terug te vallen. 43 sterren, MIT, actief.

## Waarom waardevol voor EL CARTEL
- Onze regel is "klaar = het beeld naast de referentie, niet een groene poort". Hier is een tool die dat in een vaste vorm giet: één blad met `context`, `detail`, `before` en `reference`, plus getallen voor wat verschilt. Het README zegt zelf dat het geen oordeel velt ("facts, not a made-up verdict") en dat een pixelverschil tussen een context- en een detailbeeld alleen ruis is: dat sluit aan bij blind keuren met een nulpaar.
- De "nooit stil terugvallen"-houding sluit aan op onze regel "elke bron of stap meldt ok, leeg of fout": een WebGPU-render die niet op WebGPU draaide, is een foute meting.
- Aanvulling op [[2026-12-03 cth9191 animate skill render- en keurlus]] (mens keurt per ronde) en [[2026-12-03 Claude of Duty harnas en eerlijke keuring]] (pixelpoort tegen een eigen basismeting): SceneProof is de variant met een externe referentie.

## Hoe te gebruiken
- MIT: vrij te gebruiken als tool; installeren is een keuze van Nathan (het draait via `bun add --global github:...`, dus buiten npm, en vraagt Bun). Eerst alleen de aanpak overnemen: een vast "bewijsblad" per keuring en silhouet- en luminantiecijfers naast een referentiefoto van een echt eiland, haven of vliegtuig.
- Geen mal voor ons beeld: het levert metingen, het oordeel blijft bij de keurder, en de referentie moet zelf rechtenvrij zijn.

## Links
- Repo: https://github.com/ReyJ94/SceneProof
- Skill: https://github.com/ReyJ94/SceneProof/blob/main/skills/sceneproof/SKILL.md
- Release v0.8.1: https://github.com/ReyJ94/SceneProof/releases

## Onzeker
- Ik heb niets uitgevoerd en geen uitvoer gezien. De README noemt geen metingen aan de kwaliteit van de silhouet- of luminantiecijfers.
- Het draait een scène uit een "fixture" (een fabrieksfunctie die `{ scene, camera }` teruggeeft), dus een bestaand spel met eigen opstartcode moet daarvoor eerst herschreven of ingepakt worden. Voor een heel open-wereldspel is niet nagegaan hoe zwaar dat is.
- Een persoon, 43 sterren, de doelgroep is vooral React.
- Overlap met [[2026-12-03 paprika3d three.js MCP en speeltest]]: dat leest de levende scène, dit rendert uit bron; de twee sluiten elkaar niet uit.
