---
bron: https://github.com/scenario-labs/skills
melding: https://x.com/0xclayo/status/2128200841190375668 (post noemt het "3D OS"); tweede melding https://x.com/monokern/status/2128473121065677199
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: werkwijze (agent-skills voor Blender en Unreal) + betaalde generatiedienst
licentie: MIT (LICENSE in de repo); los blender-plugin van Scenario is GPL-3.0
commercieel: skills ja (MIT); beelden uit Scenario alleen op een betaald plan (gratis plan = persoonlijk en evaluatie)
tags: [el-cartel, bron]
---

## Wat het is
Een X-post noemt het "3D OS van Scenario": een open-source 3D-studio met zes afdelingen (animatie, art, modelleren, look dev en licht, werelden, pipeline). Die naam en die indeling bestaan niet in de repo. Het gaat om `scenario-labs/skills` (MIT, ~4,6k sterren, laatste update 2 dec 2026): ruim 180 agent-skills in twee soorten.

- **Scenario-skills (~86).** Beeld, video, audio, 3D-modellen (o.a. via Meshy, Rodin, Sparc3D), retexturen, skyboxes, "walkable room" en 3D-werelden met splats. Deze lopen allemaal via de online Scenario-MCP (`mcp.scenario.com`) en vragen een Scenario-account of API-sleutel. Dat kost credits. De officiële helpdesk zegt: het gratis plan geeft 50 credits per dag, API-sleutels werken er niet op, en wat je maakt mag alleen persoonlijk of ter evaluatie gebruikt worden.
- **Expert-skills (~99), lokaal, zonder Scenario-MCP.** Per programma een leider met specialisten: Blender 5.2 (15), Unreal 5.8 (10), Maya, ZBrush, 3ds Max, Unity, Godot en Roblox. Ze sturen het geïnstalleerde programma met Python-scripts (Blender in achtergrondmodus, Unreal via Editor Python, Remote Control of commandlets).

## Waarom waardevol voor EL CARTEL
Niet om de generatiedienst: die kost geld en de gratis uitvoer mag niet in een product. Wel om de manier waarop de lokale experts werk afleveren:
- **Blender-export met een echte poort** (`scenario-blender-export`). Een export telt pas als klaar als het bestand opnieuw is ingeladen en gemeten. Ze vergelijken afmeting (tot op 1 mm), aantal driehoeken, botten (één wortelbot), schaal van het skelet, shape keys, alle animaties en de texturen per materiaal. Elk verschil moet hersteld of uitgelegd worden. Ervoor komt een opleverpoort die open randen en non-manifold edges als fout telt (en zegt: retopologie, geen gaten dichten). Er is een `web`-preset voor three.js: GLB met meshopt en WebP. Die vraagt de MeshoptDecoder, en voor Blender 5.2 valt hij stil terug op een ongecomprimeerde GLB (dat staat dan in `skipped_settings`).
- **Eerlijke testverslagen.** De Blender-familie meldt 12 testsuites die headless slagen, een poort met geplante fouten, en blind gekeurde scenario's (7 van 7 gewonnen met skills tegen zonder). De Unreal-familie zegt zelf dat er nog niets in Unreal gedraaid heeft: 1.534 controles slagen alleen tegen nep-`unreal`-modules, en elke API-naam staat als "nog niet gedraaid". De blinde keuring (51 % zonder, 95 % met skills) had één keurder per scenario. Dat is de toon die Nathans regel "bestaat in code is niet werkt" vraagt.
- **Unreal world-building** behandelt World Partition, Data Layers, Level Instances, HLOD en landscape. Over PCG en water zeggen ze niets, en dat is net Unreals rol in Nathans pipeline (systemen).

## Hoe te gebruiken (een lat, nooit namaken)
- Leg de export-controle naast de eigen asset-poort uit [[notities/2026-12-03 glTF-Validator als asset-poort]]: ontbreekt het opnieuw inladen en het meten van afmeting, driehoeken, botten en animaties? Dan is dat de lat. Schrijf het zelf, kopieer de scripts niet.
- Hun manier van melden (getest, niet getest, aantal keurders) als voorbeeld voor rapporten van eigen 3D-bouwers.
- Niets installeren en de Scenario-MCP niet koppelen: die kost geld en heeft een account nodig (poort voor Nathan). Wil Nathan een skill echt proberen, lees dan eerst de SKILL.md en de scripts. Ze draaien Python in Blender en Unreal, en een pakket van 180 skills is groot (zie [[notities/2026-12-03 slopsquatting verzonnen pakketnamen]]: een verzonnen pakketnaam verspreidde zich juist via LLM-geschreven skills).
- Voor modellen uit een beeld heeft Nathan al `tripo` (CLAUDE.md). Scenario's 3D-generatie voegt daar alleen een betaalde tussenlaag aan toe.

## Aanvulling 03-12: tweede melding (monokern)
Een tweede X-post (@monokern) brengt dezelfde repo opnieuw als "3D OS", nu met **zeven** afdelingen (animatie, art, modelleren, look dev en licht, werelden, pipeline, expert tools), aan te roepen als `/3D-OS`, en de belofte dat Claude Code van één schets via alle afdelingen tot een game-klaar asset gaat. Gecontroleerd op 3 december: de README noemt geen skill met de naam "3D-OS". Het dichtst in de buurt komt `scenario-3d` (tekst of beeld naar 3D, retexturen, remeshen, GLB/FBX), en die loopt via de betaalde Scenario-MCP. De "schets naar game-asset"-belofte is dus vooral de generatiedienst, niet de gratis lokale experts. Niets aan het oordeel hierboven verandert. De link in de post is `github.com/scenario-labs/skills`, dus geen namaakrepo.

## Links
- Repo: https://github.com/scenario-labs/skills
- README: https://raw.githubusercontent.com/scenario-labs/skills/HEAD/README.md
- Blender-export: https://github.com/scenario-labs/skills/tree/main/skills/dcc/blender/scenario-blender-export
- Blender-familie: https://github.com/scenario-labs/skills/tree/main/skills/dcc/blender
- Unreal-familie: https://github.com/scenario-labs/skills/tree/main/skills/game-engines/unreal
- Organisatie (ook een Unreal-plugin, MIT, en een Blender-plugin, GPL-3.0): https://github.com/scenario-labs
- Prijzen en gratis plan: https://help.scenario.com/en/articles/pricing-plans/
- Melding: https://x.com/0xclayo/status/2128200841190375668 en samenvatting https://digg.com/ai/kfasdkkw
- Tweede melding: https://x.com/monokern/status/2128473121065677199
- Verwant: [[notities/2026-12-03 glTF-Validator als asset-poort]], [[notities/2026-12-03 meshoptimizer en gltfpack]], [[notities/2026-12-03 threejs-game-skills]], [[notities/2026-12-03 Forma headless 3D-modelleren voor agents]]

## Foto's
![[kijkers/beelden/x-2128200841190375668.jpg]]

## Onzeker
- De X-post zelf gaf HTTP 402. Ik las alleen het screenshot en een samenvatting op Digg, die "zes afdelingen en 80 skills" zegt. In de repo vond ik die indeling en dat aantal niet. Het lijkt de eigen indeling van de poster.
- Of de Scenario-MCP via OAuth op het gratis plan werkt, staat nergens. De helpdesk zegt alleen dat API-sleutels een betaald plan vragen. De prijzen van betaalde plannen verschillen per site. Kijk op de officiële pagina.
- Ik las de README's en de SKILL.md van de export, niet de Python-scripts. Ik heb niets gedraaid. De Unreal-skills zijn getest op macOS met Apple Silicon, niet op Windows.
- Het aantal skills heeft een hulpmodel uit de README geteld. Het kan een paar afwijken.
- De video van monokern (55 s) heb ik niet bekeken; alleen de tekst van de post.
