---
bron: https://github.com/DmitriyGolub/threejs-devtools-mcp
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: MCP-server (ontwikkeltool)
licentie: MIT (LICENSE-bestand aanwezig)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een MCP-server waarmee een AI-agent een draaiende three.js-scene in de browser kan bekijken en live aanpassen: objecten, materialen, shaders, texturen, animatie, prestaties en geheugen, plus screenshots, frame-opnames en Playwright-hulpen. Volgens de README 69 tools, zonder wijzigingen aan het project, voor gewone three.js en React Three Fiber, op WebGL- en WebGPU-renderer. 141 sterren, laatste push 14-10-2026, ook op npm en in het MCP-register.

## Waarom waardevol voor EL CARTEL
- De werkregels zeggen: test de echte weg door de draaiende app. Deze server laat een bouwer of keurder in de levende scene kijken (hoeveel draw calls, welk materiaal, welke textuur vreet geheugen) in plaats van te gokken uit de code.
- Screenshots en frame-opnames geven het beeld als bewijs dat de werkregels vragen.
- Prestatie- en geheugentools sluiten aan bij het thema prestaties op zwakke laptops, naast [[2026-12-03 stats-gl GPU-tijd meten]].

## Hoe te gebruiken
- MIT: mag vrij gebruikt worden. Het is een ontwikkeltool, komt niet in het spel.
- Toevoegen aan de MCP-config van de bouwer en keurder van EL CARTEL; live-wijzigingen zijn proeven, de echte wijziging gaat daarna in de code met een test.
- Meetlat voor wat een agent in een three.js-scene moet kunnen zien; niet blind alle 69 tools openzetten (contextkosten).

## Links
- Repo: https://github.com/DmitriyGolub/threejs-devtools-mcp
- npm: `threejs-devtools-mcp`
- Cursor-gids: docs/cursor-setup.md in de repo

## Onzeker
- Niet geïnstalleerd of getest; de claims (69 tools, geen projectwijzigingen nodig) komen uit de README.
- Draait via `npx` en haalt dus code van npm: voor installatie de versie vastzetten en de broncode bekijken (toeleveringsketen).
- Hoe het de pagina binnenkomt (injectie via Playwright of een browserextensie) en of dat werkt met de Browser-pane of Chrome van Nathan, is niet nagekeken.
- 69 tooldefinities kosten context bij elke sessiestart; het effect daarvan is niet gemeten.
