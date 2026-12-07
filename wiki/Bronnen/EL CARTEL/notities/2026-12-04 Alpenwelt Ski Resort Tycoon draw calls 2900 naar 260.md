---
bron: https://discourse.threejs.org/t/ski-resort-tycoon-game-built-with-three-js/95567
datum: 2026-12-04
thema: 11 Browsergames die indruk maken
soort: techniek (forumpost met meting)
licentie: forumpost, geen licentie; geen code beschikbaar, alleen feiten gebruiken
commercieel: ja (feiten en aanpak; geen tekst overnemen)
tags: [el-cartel, bron]
---

## Wat het is
Een speelbaar three.js-tycoonspel (een skigebied in de Alpen) met grote, drukke vergezichten, op het forum gepost op 19-10-2026. De maker meldt dat een drukke kijkhoek van bijna 2.900 draw calls naar ongeveer 250 tot 280 ging, bij zo'n 4 miljoen driehoeken in beeld. Het spel draait op r186 met WebGLRenderer.

## Waarom waardevol voor EL CARTEL
- Een vergelijkbaar probleem: een open landschap van bovenaf, met veel losse gebouwen, bomen en bewegende objecten (liften), net als onze eilanden met dorpen, palmen en havens vanuit de cockpit.
- De aanpak is concreet en controleerbaar: gebouwen per materiaal samengevoegd in BatchedMeshes, bomen en liftstoeltjes als InstancedMesh, en eigen shader-patches voor dalmist, sneeuw en licht in plaats van extra lichten.
- Een tweede, onafhankelijke meting dat WebGPURenderer bij duizenden objecten met gedeelde materialen trager is (40 tot 50% op de CPU, r185, RTX 2070 Super). Die oorzaak (issue #30560) staat al in [[2026-12-03 WebGPURenderer trager bij veel meshes]]; dit bevestigt het in een echt spel.
- Een getal om tegen te meten: ongeveer 260 draw calls voor een vol landschapsbeeld.

## Hoe te gebruiken
Als meetlat: tel met Spector.js of stats-gl de draw calls van een EL CARTEL-eilandbeeld en zet ze naast deze 260. Gebruik de indeling "batch per materiaal, instance per herhaald model" als controlelijst. Er is geen code vrijgegeven; niets namaken, het spel speelt op de grond met een andere camera.

## Links
- Forumpost: https://discourse.threejs.org/t/ski-resort-tycoon-game-built-with-three-js/95567
- Speelbaar: https://alpenwelt-tycoon.com
- Issue: https://github.com/mrdoob/three.js/issues/30560
- Verwant: [[2026-12-03 Spector.js WebGL-framedebugger met MCP]], [[2026-12-03 stats-gl GPU-tijd meten]], [[2026-12-04 three.ez batched-mesh-extensions LOD en BVH]]

## Onzeker
- Geen fps- of frametijdcijfers, en maar één GPU genoemd; hoe het op een schoollaptop loopt is onbekend.
- Ik heb het spel niet zelf gespeeld of de draw calls nagemeten.
- Het hele spel staat volgens de maker in één HTML-bestand van meer dan 200.000 regels; geen voorbeeld van goede code-indeling.
