---
bron: https://hackernoon.com/how-i-built-a-multiplayer-3d-driving-world-in-threejs-with-no-bundler
datum: 2026-12-06
thema: 11 Browsergames die indruk maken
soort: meting van de maker (artikel van 23-11-2026 plus de repo met de code erachter)
licentie: MIT (repo benryandev/copilot-check, LICENSE-bestand aanwezig; three.js zelf is ook MIT)
commercieel: ja (alleen de technieken en getallen; de code is MIT, maar het hele project is een fansite voor een handelsplatform)
tags: [el-cartel, bron]
---

## Wat het is
Ben Ryan beschrijft hoe hij "Strike Drive" bouwde: een bestuurbare 3D-kaart in three.js r170, zonder bundler of buildstap, met 31 losse ES-modules. Het artikel meet wat er op een telefoon en op een vertraagde laptop gebeurt en hoe hij van 12-19 fps naar 60 fps kwam. De repo (`ecosystem/js/freeze.js` en `merge.js`) bevat de beschreven technieken echt, met dezelfde getallen in de commentaarkop.

## Waarom waardevol voor EL CARTEL
- **Statische objecten bevriezen.** three.js berekent elke frame voor elk object de lokale matrix (`matrixAutoUpdate`). Volgens de code kostte dat bij 2.770 objecten 2,4 ms per frame op een M5 met uitgeschakelde JIT, wat lijkt op Safari in Lockdown Mode. Een eilandenwereld met duizenden vaste props (palmen, hutten, boeien, steigers) zit in hetzelfde geval; na het bouwen zet je `matrixAutoUpdate = false` voor alles wat niet beweegt, en je markeert wat wel beweegt (vliegtuig, boten).
- **Vaste meshes per materiaal samenvoegen** met `mergeGeometries`: een district van tweehonderd dozen en cilinders werd één mesh per materiaal. Artikel: objecten van "2,770" naar ongeveer 1.550 en draw calls van "over 600" naar ongeveer 200 op de drukste plek (gemeten door de maker, geen hardware genoemd voor de draw calls). De code laat transparante, bewegende, geïnstantieerde en geskinde meshes bewust met rust, wat de juiste uitzonderingslijst is.
- **Meten met JIT uit** om kleine herhaalde kosten zichtbaar te maken, en **kwaliteit omlaag op basis van geteld aantal trage frames, niet gemiddelde**.
- **WebGL tegen WebGPU, zelfde wereld en zelfde three.js-versie, alleen de renderer omgewisseld** op een laptop die 4x vertraagd was: JIT uit, hoog 27 ms (WebGL) tegen 38 ms (WebGPU); laag 21 tegen 29 ms; JIT aan (alleen JS-tijd) hoog 4,1 tegen 5,7 ms, laag 2,8 tegen 3,8 ms. Conclusie van de maker: WebGPU ongeveer 40% trager en meer haperingen. Dit is een meting op één dag, met eigen effecten omgezet naar vlakke kleuren, en gaat over zijn scène, niet over de onze.
- Telefoon, recente iPhone, drukste plek: 12-19 fps, na minder JS per frame en een telefoon-kwaliteitsstand 44-56 fps, na bevriezen en samenvoegen 60 fps.

## Hoe te gebruiken
Als meetlat voor onze eigen frametijdtabel en als checklist voor de bouwfase van de archipel: eerst meten hoeveel objecten en draw calls de wereld heeft, dan bevriezen en samenvoegen, daarna opnieuw meten met dezelfde route. De code is MIT en mag als voorbeeld worden gelezen, maar we bouwen onze eigen versie die rekening houdt met LOD, instancing en onze eigen bewegende onderdelen; niet namaken. De WebGPU-cijfers zijn geen reden om WebGPU af te wijzen, alleen een reden om het zelf op onze scène te meten.

## Links
- Artikel: https://hackernoon.com/how-i-built-a-multiplayer-3d-driving-world-in-threejs-with-no-bundler
- Repo: https://github.com/benryandev/copilot-check (map `ecosystem/js/`: `freeze.js`, `merge.js`)
- Demo: https://strikedrive.xyz/
- Verwant: [[2026-12-04 Alpenwelt Ski Resort Tycoon draw calls 2900 naar 260]], [[2026-12-04 Expeditione 9 draw calls met materiaalzuivering]], [[2026-12-03 Low Sun 60 fps op iPhone met instancing en SDF]], [[2026-12-03 Felix Yang meettabel voor een snelle 3D-webscène]]

## Onzeker
- **Het is een cryptoproject.** De repo heet `copilot-check` en is een tool om Hyperliquid-wallets te beoordelen voordat je ze kopieert op Strike (handel met hefboom). Strike Drive is een fansite voor dat platform, en het artikel is deels promotie ("Awwwards nominee"). Alleen de renderlessen zijn gebruikt; we linken niets naar handel of wallets en nemen geen API's of tekst over.
- De draw-call-aantallen (600 naar 200) en het 60 fps op de telefoon staan alleen in het artikel; de repo bevat de technieken, maar ik heb de scène niet zelf gedraaid.
- Het artikel noemt niet welke laptop gebruikt is (alleen "4x vertraagd"), en het is één dag testen.
- De repo is een momentopname van 11-11-2026; de maker zegt dat nieuwer werk privé is tot half december. Laatste codewijziging: 11-11-2026.
