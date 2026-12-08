---
bron: https://github.com/wrong-nebula/bonedry
melding: https://x.com/NotInYourFeed/status/2130108851483705345
datum: 2026-12-08
thema: 3D-pijplijn voor agents (rigging, headless renderen, geometrie)
soort: bibliotheken en CLI's (Rust, ook als WebAssembly en MCP-server)
licentie: BoneDry: README zegt MIT of Apache-2.0, alleen LICENSE-MIT gelezen (copyright 2026 wrong-nebula). Jolteon: MIT (copyright 2026 Jolteon contributors). Manifold: Apache-2.0. CadQuery: Apache-2.0. OpenSCAD: GPL-2.0 met CGAL-uitzondering. FreeCAD-MCP: MIT
commercieel: ja voor BoneDry, Jolteon, Manifold, CadQuery en FreeCAD-MCP (met licentietekst); OpenSCAD als gereedschap ja, maar GPL telt als je de code opneemt
tags: [el-cartel, bron]
---

# BoneDry en Jolteon (en wat er van de rest van de 3D-stack overblijft)

## Wat het is
De post (oorspronkelijk van @kenonews, doorgegeven door NotInYourFeed) kon ik niet openen; de repos zelf wel. De dirigent vroeg vooral: bestaan BoneDry en Jolteon, en wat is de licentie?

**Beide bestaan** en komen van dezelfde organisatie, wrong-nebula, met nog vier andere kleine engines (Sculta, het vroegere Forma; Hullyeah; Rootcause; Clipen; zie ook [[notities/2026-12-03 Forma headless 3D-modelleren voor agents]]). Op hun site wrong.systems staan ze als "OSS" zonder licentietekst; de licentie staat alleen in de repo.

- **BoneDry** (`wrong-nebula/bonedry`, 60 sterren, 13 commits): headless engine voor rigging, kinematica, stof en procedurele animatie, in Rust. CLI, WebAssembly (1,95 MB) en een MCP-server met vier tools. Procedurele rigs, skinning, inverse kinematica (2-bone, SDLS, FABRIK), XPBD-stof en -haar. Importeert en exporteert glTF 2.0 `.glb` met skins en morph targets; ook USD, URDF, MJCF, Spine, Godot en Unity. Er is een strikte controlemodus (`eval --strict`).
- **Jolteon** (`wrong-nebula/jolteon`, 153 sterren, 18 commits): headless 3D-renderer in Rust. Laadt glb, gltf, obj, stl, usda en hdr (en een benadering van `.blend`). Drie motoren (`realtime`, `fast`, `pt` voor path tracing), cpu-build zonder gpu, WebAssembly van ± 479 KB, PNG tot 4K en EXR met Cryptomatte, MCP-server met vier tools en een "strict"-modus die renders controleert. Installeren vraagt Rust (`cargo build`).
- **Manifold** (Apache-2.0, ± 2,5k sterren): geometriebibliotheek die gegarandeerd geldige, "dichte" meshes oplevert bij booleaanse bewerkingen. Heeft een npm-pakket `manifold-3d` (JS/WebAssembly). De pagina noemt three.js niet.
- **CadQuery** (Apache-2.0, 6,2k sterren): parametrische CAD in Python op de OCCT-kern. Exporteert STEP, DXF, STL, VRML, AMF en 3MF; glTF staat niet op de pagina. **OpenSCAD** (GPL-2.0, 10,8k sterren): een model als script; leest en schrijft STL en OFF. **FreeCAD-MCP** (MIT, 3,6k sterren): bestuurt FreeCAD vanuit een MCP-client; vraagt FreeCAD en een addon.

## Waarom waardevol
- **Jolteon** kan een glb zonder Blender of gpu naar een beeld renderen en heeft een eigen controlemodus. Dat is bruikbaar als snelle blik van een keurder op een asset vóór het in het spel gaat ("eerst een beeld"). Maar het is niet het beeld van het spel: de uiteindelijke controle blijft de render in de eigen three.js-scène naast de referentie.
- **BoneDry** is interessant omdat een rig automatisch gecontroleerd kan worden (`--strict`) en omdat het retargeting en IK beschrijft in één klein pakket. Voor EL CARTEL alleen relevant zodra er rigs of bewegende figuren komen; Nathans pijplijn laat Blender voorwerpen doen en `tripo` kan al rigs maken.
- **Manifold** is nuttig als in de browser of in een script geometrie gesneden of samengevoegd moet worden zonder kapotte meshes; Blender kan dat ook, dus alleen bij runtime-bouw.
- **CadQuery, OpenSCAD en FreeCAD-MCP** doen harde, mechanische vormen met precieze maten. Voor spelassets missen ze UV's, materialen en laag-poly-keuzes, dus er komt een omzetting bij; Blender met bpy doet hetzelfde met die dingen erbij. Geen toevoeging.

## Hoe te gebruiken (een lat, nooit namaken)
- Lat voor de keurder: een asset eerst headless als beeld bekijken, met een telling van wat de loader vond (meshes, materialen, skins), en dat als bewijs bewaren.
- Lat voor een rig-test: een vaste pose en een vaste beweging, uitkomst als getal of beeld, en een controlemodus die faalt zodra iets niet klopt.
- Een proef alleen na Nathans OK en lokaal: `npx -y bonedry-3d` en `cargo build` zijn installaties en halen code binnen. De MCP-servers pas aansluiten na lezen van de code.

## Links
- https://github.com/wrong-nebula/bonedry en https://raw.githubusercontent.com/wrong-nebula/bonedry/main/LICENSE-MIT
- https://github.com/wrong-nebula/jolteon en https://raw.githubusercontent.com/wrong-nebula/jolteon/main/LICENSE
- https://wrong.systems/
- https://github.com/elalish/manifold
- https://github.com/CadQuery/cadquery
- https://github.com/openscad/openscad
- https://github.com/neka-nat/freecad-mcp
- Post: https://x.com/NotInYourFeed/status/2130108851483705345

## Foto's
Geen.

## Onzeker
- **Alle snelheidsgetallen zijn van de makers zelf**, op één Mac (Apple M1 of arm64) en niet nagemeten: "BoneDry 39,6 keer sneller dan Blender", "Jolteon 30,2 keer sneller dan EEVEE en 15,3 keer dan Cycles", koude start 348 ms tegen 5,3 s voor Blender. Koude start meet vooral kleine programma's, niet beeldkwaliteit.
- BoneDry's proef met een taalmodel (24 pogingen, 12 per kant, 75 procent tegen 33,3 procent) is te klein om iets te bewijzen en gebruikt een eigen taal (BoneDry-Pipe).
- Jolteon: de Blender-import vlakt mix- en add-shaders af tot één oppervlak, dus het beeld kan afwijken van Blender; bakes zijn beperkt tot 512 × 512.
- Heel jong (een paar commits, weinig sterren, nog niet door anderen getest). In de BoneDry-repo vond ik geen apart Apache-bestand, terwijl de README "MIT of Apache-2.0" zegt. Telemetrie is niet vermeld en niet nagekeken. Niets geïnstalleerd of gedraaid; Windows niet getest.
