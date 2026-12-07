---
bron: https://github.com/dgreenheck/ez-tree
datum: 2026-12-03
thema: 9 Prestaties op zwakke laptops
soort: bibliotheek (three.js, npm `@dgreenheck/ez-tree`)
licentie: MIT (LICENSE in de repo)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een procedurele bomengenerator voor three.js van Dan Greenheck, als bibliotheek en als webapp om bomen te maken en als GLB of PNG te exporteren. Met `generateLODs()` bouwt hij dezelfde boom op meerdere detailniveaus in een `THREE.LOD`; standaard wisselt hij op 100 en 250 eenheden naar ongeveer 40% en 20% van de driehoeken. Laatste push 16-07-2026, 1.806 sterren.

## Waarom waardevol voor EL CARTEL
- Alle niveaus komen uit hetzelfde skelet, dus het silhouet springt niet bij het wisselen. Ze delen één schors- en één bladmateriaal, zodat wind op elk niveau blijft werken.
- `tree.createGeometry(detail)` geeft losse geometrie op elk detailniveau, voor een eigen LOD- of instancing-systeem. Zo kan EL CARTEL dichtbij echte geometrie tonen en verder weg overgaan op de al goedgekeurde octahedrale impostors.
- Presets voor struiken (bush 1-3) en loofbomen; bruikbaar voor eilandbegroeiing die geen palm is.

## Hoe te gebruiken
MIT: vrij te gebruiken, ook commercieel, met de copyrightregel. Als meetlat voor "hoe een LOD-boom moet wisselen" en eventueel als generator voor struiken. Eerst nagaan of de stijl past bij een (semi-)realistisch tropisch eiland.

## Links
- Repo: https://github.com/dgreenheck/ez-tree
- Webapp: https://eztree.dev (gaf HTTP 200)
- LOD-uitleg: README, kopje "Levels of Detail (LODs)"

## Onzeker
- Geen palmen: de presets zijn es, esp, eik, den, struiken en een leiboom. Een palm (één stam met grote bladeren) past niet vanzelf in een vertakkende generator; de belangrijkste tropische boom moet dus elders vandaan komen.
- De stijl van de voorbeeldbomen is eerder netjes-gestileerd dan fotorealistisch; niet naast een referentie gelegd.
- De LOD-percentages zijn de bewering uit de README; niet zelf gemeten, en de fps-winst op een schoollaptop is onbekend.
- Exporteren na `generateLODs()` zet alle niveaus in één GLB; let op bestandsgrootte.
