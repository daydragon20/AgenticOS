---
bron: https://discourse.threejs.org/t/expeditione-how-i-packed-an-interactive-3d-encyclopedia-into-1mb-and-9-draw-calls/90075
datum: 2026-12-04
thema: 11 Browsergames die indruk maken
soort: techniek (forumpost met werkwijze)
licentie: forumpost, geen licentie; gltf-transform zelf is MIT
commercieel: ja (werkwijze; geen tekst of assets overnemen)
tags: [el-cartel, bron]
---

## Wat het is
Een three.js-encyclopedie met interactieve diorama's die samen ongeveer 1 MB weegt (geometrie, texturen, shaders, geluid en code). De maker beschrijft op het forum (27-02-2026) hoe de draw calls van 168 naar 35 gingen met instancing, en daarna naar 9 met wat hij een materiaalzuivering noemt. In een latere reactie: ongeveer 30 draw calls voor een diorama met zeven geanimeerde personages.

## Waarom waardevol voor EL CARTEL
- De kernles is concreet en vaak gemist: een texture-atlas alleen verlaagt het aantal draw calls niet, want achtergebleven materiaalslots laten de exporter de geometrie toch opsplitsen. Pas als de slots weg zijn en de objecten samengevoegd, zakt het aantal.
- De werkwijze is te herhalen in onze Blender-naar-glTF-keten: statische delen bakken naar één atlas van 1k of 2k, materiaalslots verwijderen, samenvoegen, en in three.js één gebakken MeshBasicMaterial toepassen.
- Instancing van identieke meshes kan in de pijplijn met `gltf-transform instance`, gevolgd door Draco-compressie, en de maker controleerde het resultaat met Spector.js.
- Voor statische eilanddelen (rotsen, kades, ruïnes) is volledig gebakken licht een realistische route op zwakke laptops.

## Hoe te gebruiken
Als meetlat en controlelijst voor de assetpoort: na export tellen hoeveel draw calls een eilanddeel kost, en nagaan of er nog losse materiaalslots in zitten. gltf-transform (MIT) mag in de pijplijn; de werkwijze is algemeen. Niet namaken: hun diorama's zijn klein en volledig statisch gebakken, terwijl onze eilanden een bewegende zon en dag-nachtcyclus kunnen hebben, waar gebakken licht niet klopt.

## Links
- Forumpost: https://discourse.threejs.org/t/expeditione-how-i-packed-an-interactive-3d-encyclopedia-into-1mb-and-9-draw-calls/90075
- Demo: https://expeditione.fun/
- gltf-transform: https://gltf-transform.dev/
- Verwant: [[2026-12-03 meshoptimizer en gltfpack]], [[2026-12-03 Spector.js WebGL-framedebugger met MCP]], [[2026-12-03 glTF-Validator als asset-poort]]

## Onzeker
- Geen repo; de cijfers zijn de eigen meldingen van de maker en ik heb ze niet nagemeten.
- Geen frametijden of hardware genoemd, en er is geen culling toegepast.
- Gebakken licht past alleen bij een vaste lichtrichting; voor EL CARTEL moet nog blijken welke delen statisch genoeg zijn.
