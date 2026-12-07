---
bron: https://github.com/arjun988/blender-skills
melding: https://www.tiktok.com/@ai.honeycove/video/7705538531346648334 ; https://www.tiktok.com/@jackroberts____/video/7709620089582144800 ; ook nummer 8 in de lijst https://x.com/RealMarvelX/status/2128200464663564575
datum: 2026-12-03
thema: AI-agents en Blender (voorwerpen modelleren)
soort: skills (94 agent-skills voor Blender via BlenderMCP)
licentie: MIT
commercieel: ja voor de skills; wat je er in Blender mee maakt is van jou, de BlenderMCP-addon heeft zijn eigen licentie (niet nagekeken)
tags: [el-cartel, bron]
---

# Blender Skills: 94 skills, maar geen "art director" en geen bewijs dat ze werken

## Wat het is
Een pakket van 94 skills (plus ruim 175 verwijzingsbestanden) voor Cursor, Claude Code, Kiro en Codex. Gemeten op 3 december: MIT, 5.800 sterren, 518 forks, maar slechts 16 commits. Installeren = de map `.claude/skills` naar je project kopiëren. De skills sturen Blender via de BlenderMCP-addon (uv, addon, verbinden in de zijbalk, agent herstarten). De aanbieding in de Claude-marketplace was nog in beoordeling.
- De namen laten zien wat erin zit: `hard-surface`, `lowpoly-style`, `vehicle-artist`, `vegetation-artist`, `prop-artist`, `lod-pipeline`, `collision-proxy`, `asset-optimization`, `export-pipeline`, `unreal-export`, `godot-export`, `uv-workflow`, `retopology`, `qa-review`, een reeks stijlen en sfeer-skills, en spelsoort-skills zoals `genre-racing-sports` en `genre-open-world-sandbox`.
- **`blender-director`** is de leider: hij ontleedt een vraag en stuurt hem langs andere skills (bijvoorbeeld een spelklaar geweer: hard-surface, UV, materialen, optimalisatie, export). Een skill met de naam "art director" bestaat niet; de TikTok-naam klopt dus niet met de repo.
- **Beeld vergelijken in een lus:** de skill "Reference Image Matching" analyseert een foto, past de camera aan, bouwt de geometrie in lagen, materialen en licht, en eindigt met een lus van schermafbeeldingen. De README zegt niet hoeveel rondes en wie het oordeel geeft (mens, model of meting).

## Waarom waardevol
- Voor EL CARTEL zitten er skills in die op onze voorwerpen lijken: voertuigen, planten, props, driehoeksbudgetten (LOD), botsingsvormen en export. Dat is een bruikbare checklist voor Nathans Blender-voorwerpen (Blender = voorwerpen).
- De vergelijkingslus met beelden past bij "eerst een beeld, dan bouwen; klaar = het beeld naast de referentie".

## Hoe te gebruiken (een lat, nooit namaken)
- **Niet alle 94 installeren.** Een groot pakket vult de context en doet het tegenovergestelde van een minimale skill-combinatie. Lees alleen de SKILL.md van `vehicle-artist`, `vegetation-artist`, `lod-pipeline`, `collision-proxy` en `export-pipeline`, en vergelijk ze met de eigen bouwlijn: ontbreekt er een stap (bijvoorbeeld een driehoeksbudget per soort voorwerp)? Schrijf die stap zelf in de eigen poort.
- **De lus met beelden is geen keuring** als dezelfde agent zowel bouwt als vergelijkt. Een verse keurder op een ander model, blind, blijft de regel. Daar is deze repo geen bewijs voor.
- Vergelijk met [[notities/2026-12-03 Scenario skills Blender- en Unreal-experts]]: die meldt testsuites, een poort met geplante fouten en blinde keuringen; deze pagina meldt niets daarvan.
- Blender MCP voert willekeurige Python uit in Blender. Nathan heeft Blender-MCP al in `3D_PIPELINE`; een extra pakket skills uit een repo met 16 commits eerst lezen, niet blind koppelen.

## Links
- Repo: https://github.com/arjun988/blender-skills
- README: https://raw.githubusercontent.com/arjun988/blender-skills/main/README.md
- Skillmap: https://github.com/arjun988/blender-skills/tree/main/.claude/skills
- TikTok ai.honeycove: https://www.tiktok.com/@ai.honeycove/video/7705538531346648334
- TikTok jackroberts____: https://www.tiktok.com/@jackroberts____/video/7709620089582144800
- Verwant: [[notities/2026-12-03 Scenario skills Blender- en Unreal-experts]], [[notities/2026-12-03 glTF-Validator als asset-poort]], [[notities/2026-12-03 Eerst open-source zoeken, sterren en onderhoud checken]]

## Foto's
![[kijkers/beelden/tt-7705538531346648334-1.jpg]]
(Alleen een schermopname van de video met de knop "Start MCP Server" in Blender; geen gegevens.)

## Onzeker
- De TikToks heb ik niet kunnen laden. Wat de makers beweren, is niet nagegaan. De repo is wel gelezen (README en de lijst van skills, niet de inhoud van de skills).
- Het aantal sterren (5.800) tegenover 16 commits zegt niets over kwaliteit; ik vond geen test- of keuringsbewijs.
- Welke Blender-versies getest zijn, staat nergens. `qa-review` is alleen als naam gezien.
- De BlenderMCP-addon is niet bekeken (licentie, risico's). De README heeft geen veiligheidsnota.
- Niets geïnstalleerd of gedraaid.
