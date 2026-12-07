---
bron: https://github.com/jangtrinh/design-os-3d-blender
vondst: https://x.com/hsianghui/status/2128644811091857472
datum: 2026-12-04
thema: 3D-pipeline met agents (Blender laten keuren)
soort: MCP-server en agent-skill voor Blender 5.2 (mechanische onderdelen, 3D-print-poort)
licentie: PolyForm Shield 1.0.0 (source-available, geen open-sourcelicentie)
commercieel: gebruik ja, ook betaald werk; verboden is een product leveren dat concurreert met de software of met producten van de maker
tags: [el-cartel, bron]
---

# design-os-3d-blender: een agent laat Blender zelf keuren

## Wat het is
Een MCP-server met een bijhorende skill van Jang Trinh. Een coding agent stuurt daarmee een lokale, headless Blender 5.2 om onderdelen op maat (in millimeter) te modelleren, te renderen en te controleren. De X-post noemt de repo `jangtrinh/design-os`, maar dat is een andere repo van dezelfde maker (een design-CLI voor web, Figma en SwiftUI). De juiste repo is `jangtrinh/design-os-3d-blender`: 126 sterren, 84 commits, 7 open issues op het moment van bezoek.

De vier tools:
- `blender_runtime_status`: wordt eerst aangeroepen. Meldt of er een Blender 5.2 te vinden is en welke Python er draait.
- `query_blender_knowledge`: zoekt in een meegeleverde kennisbank over `bpy` 5.2 (de map `knowledge/`), zodat de agent niet uit zijn geheugen gokt welke API er bestaat.
- `validate_part_spec`: controleert een `spec.json` voordat er iets gebouwd wordt: eenheden in mm, doelmaten, tolerantie en minimale wanddikte.
- `execute_blender_pass`: draait een headless pass in Blender en leest daarna één regel uit: `AGENT_OK` of `AGENT_FAIL`.

**Het AGENT_OK-contract.** Elke pass eindigt met één machineleesbare regel die het oordeel geeft. Een exit-code alleen telt niet als oordeel. De productiepoort kijkt naar manifold-geometrie (gesloten, zonder losse randen), wanddikte en de maten binnen de vastgelegde grenzen. Export gaat naar STL en glTF.

De README zegt zelf waar het niet voor is: organisch beeldhouwen, game-personages met een volledige rig, en vouwwerk. Daarvoor verwijst de maker naar andere repos.

## Waarom waardevol
- **Het oordeel als één vaste regel in de uitvoer** past bij Nathans regels "nooit een stille fout" en "bestaat in code is niet werkt". Het lost een echt Blender-probleem op: draait een Python-script via de commandolijn en gooit het een fout, dan stopt Blender standaard toch met exit-code 0. Pas met `--python-exit-code <n>` geeft Blender een andere code (Blender-handleiding en de discussie op bf-committers uit 2015). Een bouwer die alleen op de exit-code let, ziet dus groen bij een gecrasht script. Dezelfde valkuil staat in de notitie over obsidian-skills (een CLI die 0 geeft bij een fout).
- **Eerst de spec keuren, dan pas bouwen**: dezelfde volgorde als de poort van img2threejs in [[notities/2026-12-03 Vijf open repos voor 3D uit een foto]], maar dan met harde getallen (mm, tolerantie, wanddikte).
- **Een eigen API-kennisbank per Blender-versie** pakt de bekende fout aan dat een model functies uit een oudere `bpy` gebruikt. Zie ook [[notities/2026-12-03 Laat de doeltool keuren, versie vast in de prompt]].
- Voor EL CARTEL zijn de props (kisten, meubels, bootonderdelen, gevels) harde voorwerpen. De print-checks zelf zijn niet nodig, maar dezelfde soort poort werkt voor game-assets: driehoeksbudget, schaal, oorsprong, naamgeving.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor elke Blender-stap in de 3D-pipeline:** het script schrijft als laatste regel `AGENT_OK <getallen>` of `AGENT_FAIL <reden>`, en de bouwer leest alleen die regel. Ontbreekt de regel, dan telt het als fout. Daarnaast altijd `--python-exit-code 1` meegeven. Test het met een mutant: een script dat halverwege crasht, moet `FAIL` geven, niet stil groen.
- **Lat voor een asset-brief:** een `spec.json` met maten in meters, driehoeksbudget, oorsprong en exportpad, die gekeurd wordt voor de bouw begint. Voor game-assets vervang je wanddikte en manifold door budget, schaal en naamgeving. Of je manifold toch meeneemt voor wat moet kunnen breken of drijven, is een keuze voor de bouwer.
- Niet installeren. De pipeline heeft al een Blender-koppeling. De licentie laat eigen gebruik toe, maar een eigen afgeleid hulpmiddel verspreiden of verkopen kan botsen met de noncompete-clausule.

## Links
- Repo: https://github.com/jangtrinh/design-os-3d-blender
- Licentie: https://github.com/jangtrinh/design-os-3d-blender/blob/main/LICENSE (PolyForm Shield: https://polyformproject.org/licenses/shield/1.0.0)
- Privacy: https://github.com/jangtrinh/design-os-3d-blender/blob/main/PRIVACY.md
- Andere repo met de naam uit de post: https://github.com/jangtrinh/design-os
- Blender, `--python-exit-code`: https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html en https://lists.blender.org/pipermail/bf-committers/2015-December/046375.html
- X-post: https://x.com/hsianghui/status/2128644811091857472
- Verwant: [[notities/2026-12-03 Laat de doeltool keuren, versie vast in de prompt]], [[notities/2026-12-03 Agent maakt 3D-asset tot het in de engine draait]], [[notities/2026-12-03 glTF-Validator als asset-poort]], [[notities/2026-12-03 Forma headless 3D-modelleren voor agents]], [[notities/2026-12-03 Scenario skills Blender- en Unreal-experts]]

## Foto's
Geen.

## Onzeker
- **Niets gedraaid.** Hoe streng de manifold- en wanddiktecontrole is (welke drempels), staat niet op de hoofdpagina. Ik las de README, PRIVACY.md en LICENSE, niet de scripts zelf.
- **Privacy:** PRIVACY.md belooft "zero telemetry" en geen netwerkaanroepen. Dat is een verklaring van de maker, niet door mij nagekeken in de code.
- **Blender 5.2:** de tool vraagt precies die versie. Welke Blender-versie Nathans pipeline draait, heb ik niet nagekeken. Of Nathans eigen Blender-scripts `--python-exit-code` al gebruiken, ook niet.
- **`--python-exit-code`:** de Engelse handleidingpagina gaf 403. Het gedrag komt uit de zoeksamenvatting van de handleiding (andere taalversies) en de mailinglijst van 2015, niet uit een eigen proef.
- **Licentie:** PolyForm Shield noemt ook gratis producten op een ander platform "concurrerend". Voor eigen gebruik in EL CARTEL is dat geen probleem; voor iets dat Nathan zou uitbrengen als hulpmiddel wel. Dat is juridisch, dus een vraag voor Nathan.
- **De post** spreekt over `design:os` en geeft als repo-naam de verkeerde (`jangtrinh/design-os`). De link in de post zelf (t.co) wijst wel naar de juiste repo.
- **Installatie-instructies** in de README (`/plugin marketplace add`, `pip install .`, `uv run design-os-3d-blender`): niet uitgevoerd. Het PyPI-pakket heb ik niet opgezocht.
