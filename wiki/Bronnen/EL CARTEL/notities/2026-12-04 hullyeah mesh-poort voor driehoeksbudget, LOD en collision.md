---
bron: https://github.com/wrong-nebula/hullyeah
vondst: https://x.com/WrongNebula/status/2128767100340900114
datum: 2026-12-04
thema: 3D-assets van een agent klaarmaken voor de engine (opschonen, driehoeksbudget, LOD, collision)
soort: tool (Rust/WASM met CLI, MCP-server en SKILL.md)
licentie: MIT OR Apache-2.0 (npm-pakket hullyeah-3d 0.3.0; README zegt hetzelfde; GitHub-API toont "Other" omdat er twee licentiebestanden zijn)
commercieel: ja (MIT of Apache-2.0, naar keuze)
tags: [el-cartel, bron]
---

# hullyeah: mesh-poort voor driehoeksbudget, LOD en collision

## Wat het is
Een nieuwe tool van dezelfde maker als Forma (`wrong-nebula`, zie [[notities/2026-12-03 Forma headless 3D-modelleren voor agents]]). De post noemt het "MeshLab + Blender + CoACD herschreven in Rust". Het is een headless motor die een mesh (`.glb`, `.obj`, `.stl`) neemt en klaarmaakt voor een engine, bedoeld om door een agent bediend te worden:
- **Opschonen:** punten samenvoegen, gaten dichten, alleen het grootste deel houden, normalen rechtzetten, niet-manifold herstellen.
- **Decimeren tot een budget:** `decimate(tris=1000)` met de klassieke QEM-methode (Garland-Heckbert).
- **LOD's:** `lod(0.5, 0.25)` maakt lagere niveaus.
- **Collision:** `decompose(max_hulls=8, ...)` splitst de vorm in convexe stukken, zoals CoACD.
- **UV en maps:** UV-atlas en het bakken van normal-, AO- en ORM-maps in de `.glb`.
- **Controles in de pijp:** `assert watertight`, `assert grounded`, `assert tris <= N`, `assert contact_islands == 1`, plus PNG-renders om te kijken.
- Uitvoer naar `.glb`, `.obj`, `.stl`, OpenUSD, Godot, MuJoCo en URDF. Geen Unreal-koppeling; `.glb` of `.obj` kan Unreal wel importeren.

Stand op 4 december: repo aangemaakt op 3 december 2026, 8 sterren, 10 commits, versie 0.3.0 op npm (`hullyeah-3d`, maker `wrongnebula`).

## Waarom waardevol
In Nathans pijplijn komen voorwerpen uit Blender, Tripo of een foto-naar-3D-model, vaak met veel te veel driehoeken en zonder bruikbare collision. Unreal kan zelf LOD's en convexe collision maken, maar **pas na de import en met de hand of via de editor**. Het waardevolle idee hier is een **poort vóór de import** die in één regel zegt of een asset klopt: waterdicht, op de grond, onder het driehoeksbudget, één stuk. Dat sluit aan op "klaar is bewijs" en op de vijf valkuilen uit [[notities/2026-12-04 Claude bestuurt Unreal via Python, vijf valkuilen (Mr omi)]] (schaal, collision).

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor de asset-poort in `3D_PIPELINE`:** elke nieuwe prop krijgt vóór Unreal een check met harde getallen: maat in centimeter, driehoeken onder het budget per soort voorwerp, waterdicht waar nodig, collision aanwezig. Kan met Blender zelf (headless, met `--python-exit-code`, zie [[notities/2026-12-04 design-os-3d-blender AGENT_OK-poort voor Blender]]) of met `glTF-Validator`.
- **De `assert`-vorm** is het nuttige ontwerp: een controle die rood of groen geeft in dezelfde regel als de bewerking.
- hullyeah zelf alleen proberen na Nathans OK en op een kopie, als de Blender-weg te traag blijkt. Gebruik dan alleen het pakket `hullyeah-3d` (met `-p hullyeah-3d` voor de MCP-server), nooit een losse naam uit een post: zie [[notities/2026-12-03 slopsquatting verzonnen pakketnamen]].
- Unreal blijft de baas voor LOD en Nanite in het spel. Dit is een voorfilter, geen vervanging.

## Links
- Repo: https://github.com/wrong-nebula/hullyeah
- SKILL.md: https://raw.githubusercontent.com/wrong-nebula/hullyeah/main/SKILL.md
- npm: https://www.npmjs.com/package/hullyeah-3d
- X-post: https://x.com/WrongNebula/status/2128767100340900114
- Verwant: [[notities/2026-12-03 glTF-Validator als asset-poort]], [[notities/2026-12-03 Agent maakt 3D-asset tot het in de engine draait]], [[notities/2026-12-03 meshoptimizer en gltfpack]], [[notities/2026-12-03 code-or-generate code tegen Tripo gemeten]]

## Foto's
Geen.

## Onzeker
- **"50x sneller" is een claim van de maker en de vergelijking is scheef.** De README meet 15,2 ms tegen ongeveer 2.009 ms voor Blender, op een Mac (arm64). Die 2 seconden zijn grotendeels het opstarten van Blender; in een lopende Blender-sessie is het verschil veel kleiner. Ook "962 KB tegen 953 MB" vergelijkt een CLI met een volledige app.
- De "1.000 van 1.000 geslaagd" en de blinde LLM-proef (11 van 12 tegen 5 van 12 met Python) zijn eigen metingen, niet onafhankelijk herhaald. Er staan wel scripts bij om ze te herhalen (`bench/`).
- Eén dag oud, 8 sterren: onderhoud en kwaliteit van de LOD's en collision op echte game-assets zijn onbekend.
- De X-post zelf kon ik niet openen; de repo heb ik gevonden via de lijst van de maker.
- Niets geïnstalleerd of gedraaid.
