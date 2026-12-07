---
bron: https://github.com/Braffolk/fable5-world-demo
datum: 2026-12-03
thema: 11 Indrukwekkende browsergames
soort: open-source browserwereld (three.js WebGPU) plus werkwijze van een autonome agent
licentie: MIT (LICENSE, © 2026 Remi Sebastian Kits); de repo bevat volgens de README geen beeld-, model- of geluidsassets
commercieel: ja (code); de referentiebeelden in `reference/` niet
tags: [el-cartel, bron]
---

## Wat het is
LAAS ("oerbos" in het Ests) is een volledig procedurele open wereld van 4×4 km die in de browser draait op three.js `WebGPURenderer` met TSL en WGSL-compute. Volgens de README is ze voor ongeveer 99 % gebouwd door Claude Fable 5 in lange autonome sessies; de mens schreef alleen de brief (`PROJECT_LAAS_v2.md`). 748 sterren, MIT, met een live demo.

Let op: de kandidaat-URL `github.com/Vodkadav/minecraft3d` (nu `DaMacDev/ExpoRush`, 1 ster) is een kopie van deze repo waar een ander een voxelspel ("ExpoRush") bovenop zette; het licentiebestand daar noemt nog de oorspronkelijke maker. Deze notitie gaat over het origineel.

## Waarom waardevol voor EL CARTEL
- **De brief is van hetzelfde soort als Nathans werkregels**: een beeldlat (referentiebeelden op UE5-niveau), harde vloeren met getallen (o.a. ≥ 4 km zichtbereik, ≥ 6 boomsoorten met unieke exemplaren, 4 schaduwcascades, 60 fps op 1440p op de doelhardware) en verboden uitkomsten (zwarte schaduwen, gekloonde bomen, mist als verstopplek). Het "hoe" laat de brief open. Dat is een publiek voorbeeld van een brief die een agent een hele wereld laat bouwen.
- **Zelfkeuring van de agent**: headless Chromium met echte WebGPU via Playwright (`channel: 'chromium'`; de standaard headless-shell heeft geen GPU, en WebGPU werkt alleen op een veilige context zoals localhost), screenshots naast referentiebeelden, pixelsampling als test op "geen zwarte schaduwen", GPU-tijd per pass, en een `tools/`-map vol probes per gevonden bug.
- **Prestatielus met uitschakelen per onderdeel**: een `?ablate=`-parameter zet één systeem uit en een mediaan over veel GPU-metingen toont wat het kost. In `STATUS.md` staat zo onder meer: het terreinmateriaal kostte ~52 ms van een GPU-frame van 73,5 ms; na de pass 19–23 ms op 1080p. Lessen erbij: ablatiecijfers verouderen na elke fix, en sommige "kosten" bleken wachttijd te zijn.
- **`STATUS.md` als geheugen tussen sessies** met diagnoselogs, metingen en beslissingen, plus `DEVIATIONS.md` voor wat niet haalbaar was met de reden. Dat sluit aan bij Nathans regel "geheugen in bestanden".
- Technisch een meetlat voor een grote wereld in de browser: CDLOD-terrein, hydraulische erosie op 2048², GPU-verspreiding van vegetatie met octahedrale impostors, Hillaire-atmosfeer, volumetrische wolken met wolkschaduw.

## Hoe te gebruiken
Als meetlat voor de brief, de zelfkeuring (headless WebGPU-shots, pixelsampling, ablatie) en de structuur van `STATUS.md`. Code mag onder MIT, maar het is een boswereld, geen tropische archipel met oceaan: neem werkwijze en meetmethodes over, niet de wereld. De referentiebeelden in `reference/` (o.a. een UE5-wallpaper) zijn van derden: niet gebruiken.

## Links
- Repo (origineel): https://github.com/Braffolk/fable5-world-demo
- Live demo: https://dc5fzrbo8ssfx.cloudfront.net/laas/ (alleen desktop-Chrome met WebGPU)
- Kopie met voxelspel erbovenop: https://github.com/DaMacDev/ExpoRush (was Vodkadav/minecraft3d)
- Verwant in de notities: WorldBench three.js-werelden keuren, Mykonos Island Voxels één bouwspec met eigen assets, mrdoob Erosion kloof en gebakken radiosity, Horde octahedral impostor crowd, Tidewater tropisch eiland en oceaan in WebGPU

## Onzeker
- Alle metingen zijn op een Apple M1 Max (snelle hardware); over zwakke laptops of Intel/AMD-GPU's zegt het niets. De eigenaar vroeg 120 fps op die machine; of dat gehaald is, staat niet als eindcijfer in de README.
- Getallen als "190.000 bomen" en "een miljoen grassprieten" komen uit de README; niet zelf nagemeten. De demo antwoordt (HTTP 200) maar is niet in een browser getest.
- Geen WebGL-terugval en geen ondersteuning voor Safari, Firefox of gsm: voor EL CARTEL te smal als doelplatform.
- Laatste commit op `main` 12 juni 2026; sindsdien stil (pushedAt juli 2026). Geen probleem voor een meetlat, wel voor hergebruik van code.
