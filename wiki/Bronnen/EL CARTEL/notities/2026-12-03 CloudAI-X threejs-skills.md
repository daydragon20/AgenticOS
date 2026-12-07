---
bron: https://github.com/CloudAI-X/threejs-skills
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: skill (dertien Claude Code-skills voor three.js)
licentie: MIT (LICENSE in de repo, gh bevestigt)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Dertien markdown-skills die Claude Code de huidige three.js-API leren: fundamentals, geometrie, materialen, licht, texturen, animatie, loaders, shaders, postprocessing, interactie, prestaties, React Three Fiber en een glTF-pijplijn. Ze mikken op three r186 (laatste npm-versie is nu 0.187.0). Elke skill heeft een Quick Start, een WebGPU/TSL-deel en een lijst "Common Mistakes" met verouderde code, de huidige vervanger en de reden. Gemaakt 19 januari 2026, 4.725 sterren, laatste push 19 oktober 2026, niet gearchiveerd, geen fork.

## Waarom waardevol voor EL CARTEL
- Het concrete deel zit in de fouten-lijsten. In de skill `threejs-fundamentals` heb ik de lijst zelf gelezen: o.a. `Clock` vervangen door `Timer`, `setAnimationLoop` in plaats van een handmatige `requestAnimationFrame`, `physicallyCorrectLights` bestaat niet meer, `envMapIntensity` raakt `scene.environment` niet, `mesh.dispose()` geeft geometrie en textuur niet vrij, en `three/examples/jsm` wordt `three/addons`. Dat zijn precies de fouten waar modellen op hun trainingsdata in terugvallen.
- `threejs-performance` (ongeveer 25 kB) is ingedeeld naar wat een zwakke laptop raakt: eerst meten, draw calls, GPU-geheugen, fill rate, CPU-werk in de lus en shader-compileerpauzes. `threejs-asset-pipeline` behandelt Draco, meshopt en KTX2.
- Het README zegt dat de voorbeelden zijn gecontroleerd tegen het gepubliceerde `three@0.186.1` en de migratiegids (imports bestaan, codeblokken parsen); dat is meer dan de meeste skill-repo's.

## Hoe te gebruiken
MIT: lezen, overnemen, aanpassen mag. Maar niet blind installeren: eerst vergelijken met wat EL CARTEL al heeft (de skill-set `threejs-game-skills` staat al in de notities) en de fouten-lijsten overnemen als checklijst voor een bouwer of keurder. Installatie loopt via `npx skills add` of kopiëren naar `.claude/skills/`; dat is niet uitgevoerd. Het is een meetlat voor de bouwer, geen game-ontwerp.

## Links
- Repo: https://github.com/CloudAI-X/threejs-skills
- Skills: https://github.com/CloudAI-X/threejs-skills/tree/main/skills (o.a. `threejs-fundamentals`, `threejs-performance`, `threejs-asset-pipeline`)
- Verwant, al in de notities: threejs-game-skills (andere repo, andere insteek)

## Onzeker
- Ik heb de README, de kopjes van `threejs-performance` en de Common-Mistakes van `threejs-fundamentals` gelezen; de overige elf skills niet. De claims over versie-nummers van afgevoerde functies (Clock in r183, PCFSoftShadowMap in r182) heb ik niet tegen de three.js-bron of migratiegids gecontroleerd.
- r187 is al uit; sommige punten kunnen alweer verouderd zijn.
- De auteur is een persoon met een X-account; geen team of onderhoudsbelofte. De repo is sinds oktober stil.
- De skills zijn "claims over de API", geen game-kwaliteitsmeting: ze maken code correct, niet mooi.
- De README beweert dat prestaties "waar mogelijk gemeten" zijn; welke metingen en op welke hardware staat niet bij.
