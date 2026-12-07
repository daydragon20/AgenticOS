---
bron: https://github.com/effekseer/EffekseerForWebGL ; https://github.com/RodZill4/material-maker ; https://github.com/Auburn/FastNoiseLite
melding: https://x.com/Liyana_Coder/status/2128511281980391723
datum: 2026-12-03
thema: open bibliotheken voor een three.js-spel (effecten, texturen, ruis), getoetst tegen een lijst van tien "AAA"-repos
soort: lijst van repos, per repo nagekeken (drie nieuw bruikbaar, drie al in de vault, vier niet voor het web)
licentie: Effekseer en EffekseerForWebGL MIT; Material Maker MIT (de code; de licentie van wat je ermee maakt staat er niet bij); FastNoise Lite en FastNoise2 MIT; zie tabel voor de rest
commercieel: ja voor de drie nieuwe (MIT, copyrightregel meenemen als code in het spel zit)
tags: [el-cartel, bron]
---

# Effekseer en Material Maker uit een lijst van tien game-repos

## Wat het is
Liyana (@Liyana_Coder) zette tien GitHub-repos op een rij "om AAA-achtige games te bouwen met Claude Code en Codex". Ze zijn allemaal echt en de meeste zijn bekende klassiekers. Maar het merendeel is C++ of alleen voor Godot. EL CARTEL is een three.js-spel in de browser (WebGL en WebGPU, volgens de bestaande notities). Per repo, nagekeken via de GitHub-API op 3 december:

| Repo | Licentie | Voor EL CARTEL |
|---|---|---|
| Jolt Physics (jrouwe) | MIT | al genoteerd via de WASM-versie: [[notities/2026-12-03 JoltPhysics.js voertuig en drijfvermogen]] |
| Recast Navigation | zlib | al genoteerd via de JS-versie: [[notities/2026-12-03 recast-navigation-js navmesh en menigte-agents]] |
| meshoptimizer (zeux) | MIT | al genoteerd: [[notities/2026-12-03 meshoptimizer en gltfpack]] |
| **Effekseer** | MIT | **nieuw, bruikbaar**: deeltjeseffecten met een eigen editor en een WebGL-runtime met een three.js-voorbeeld |
| **Material Maker** (RodZill4) | MIT | **nieuw, als werktuig**: procedurele PBR-texturen uit een nodegraaf, uitvoer als PNG |
| **FastNoise2** (Auburn) | MIT | niet zelf: C++ met SIMD, geen JS-binding. Het broertje **FastNoise Lite** (MIT) heeft wel een JS/TS-versie (npm `fastnoise-lite`) |
| ozz-animation | MIT (LICENSE.md; de API zegt "NOASSERTION") | nee: C++; three.js heeft zijn eigen AnimationMixer |
| The Forge (ConfettiFX) | Apache-2.0 | nee: C++-engine voor pc, console en mobiel, niet het web |
| Terrain3D (TokisanGames) | MIT | nee: alleen Godot 4 |
| Voxel Tools (Zylann/godot_voxel) | MIT | nee: alleen Godot, en EL CARTEL heeft geen graafbaar terrein nodig |

**Effekseer.** Een editor (Windows en Mac) waarin je effecten zoals rook, vuur, explosies, waterspatten en lasers in elkaar zet, en runtimes voor veel engines. EffekseerForWebGL laadt een `.efkefc`-bestand in WASM en tekent het in hetzelfde WebGL-canvas als three.js: `context.init(renderer.getContext())`, elke frame de camera- en projectiematrix doorgeven en daarna `context.draw()` en `renderer.resetState()`. De repo is oud (2017) maar leeft nog: laatste push 30 oktober 2026, 141 sterren, versie 1.80.8. Een nieuwe runtime met WebGPU, **EffekseerForWeb**, is begonnen. Er is een voorbeeld voor three.js met WebGPU, maar met 2 sterren, 31 commits en nog geen release.

**Material Maker.** Een programma (gebouwd op Godot) waarin je texturen maakt met nodes in plaats van te schilderen, zoals Substance Designer maar gratis. Versie 1.8 kwam uit op 25 oktober 2026, met 6.400 sterren. Volgens de documentatie maakt een export een PNG per kaart (kleur, normal, ruwheid enzovoort) plus een bestand voor Godot, Unity of Unreal. Nieuw in 1.8: een trimsheet-node en automatisch opnieuw exporteren als de graaf verandert.

## Waarom waardevol
- **Effecten zijn een gat.** De vault heeft notities over water, wolken, licht en menigtes, maar bijna niets over explosies, rook uit een uitlaat, opspattend water bij het landen van het watervliegtuig of mondingsvuur. Effekseer is de bekende open keten daarvoor: een echte editor voor de vorm, en een kleine runtime in het spel.
- **Material Maker past bij "kies de tool die er het beste in is".** Procedurele texturen (beton, roest, verweerd hout, golfplaat op de steigers) worden zo herhaalbaar en aanpasbaar, en de PNG-kaarten passen in een three.js-`MeshStandardMaterial`. Met de trimsheet-node kun je één atlas maken voor gebouwen, wat draw calls spaart.
- **FastNoise Lite** is de bekende ruisbibliotheek als er in JavaScript terrein of variatie moet komen. Alleen de kleine JS-versie past, niet FastNoise2.

## Hoe te gebruiken (een lat, nooit namaken)
- **Effekseer:** eerst een proef in een wegwerppagina. Eén effect (waterspat) in een lege three.js-scène, en meet frametijd en draw calls met en zonder het effect op een schoollaptop. Pas daarna beslissen. Let op: de WebGL-runtime deelt een WebGL-context. Draait EL CARTEL op de WebGPURenderer, dan blijft alleen de nog onrijpe EffekseerForWeb over. Ga na welke renderer het spel nu echt gebruikt voor je iets kiest.
- **Lat voor een effect:** een explosie of waterspat moet er van dichtbij goed uitzien en mag de frame niet merkbaar zwaarder maken. Dat meet je, je ziet het niet.
- **Material Maker:** als werktuig naast Blender, niet in het spel. Een nieuwe textuur is pas klaar als hij in de echte scène naast de referentie staat (en naast een CC0-textuur van hetzelfde materiaal, zie [[notities/2026-12-02 ambientCG]] en [[notities/2026-12-02 Poly Haven]]). Gebruik waar het kan eerst bestaande CC0-texturen.
- **FastNoise Lite:** alleen als er code nodig is die ruis maakt. three.js heeft zelf ook `SimplexNoise` in de addons.
- Niets geïnstalleerd of gedownload.

## Links
- Effekseer: https://github.com/effekseer/Effekseer
- EffekseerForWebGL: https://github.com/effekseer/EffekseerForWebGL
- EffekseerForWeb (WebGPU, vroeg): https://github.com/effekseer/EffekseerForWeb
- Material Maker: https://github.com/RodZill4/material-maker en https://www.materialmaker.org/
- Exportdocumentatie: https://rodzill4.github.io/material-maker/doc/export.html
- Release 1.8 (CG Channel): https://www.cgchannel.com/?p=179645
- FastNoise Lite: https://github.com/Auburn/FastNoiseLite
- FastNoise2: https://github.com/Auburn/FastNoise2
- Post: https://x.com/Liyana_Coder/status/2128511281980391723
- Verwant: [[notities/2026-12-03 JoltPhysics.js voertuig en drijfvermogen]], [[notities/2026-12-03 recast-navigation-js navmesh en menigte-agents]], [[notities/2026-12-03 meshoptimizer en gltfpack]], [[notities/2026-12-03 Eerst open-source zoeken, sterren en onderhoud checken]]

## Foto's
![[kijkers/beelden/x-2128511281980391723.jpg]]
Het begin van de post: "10 insane repos" met Jolt Physics en Terrain3D bovenaan.

## Onzeker
- "AAA-stijl" is een woord van de post. Dat Jolt in Horizon Forbidden West en Death Stranding 2 zit, staat wel in de README van Jolt. Maar een bibliotheek maakt een spel niet AAA.
- Effekseer: de licentie van de voorbeeldeffecten (ResourceData, TestData) heb ik niet gelezen; MIT gaat over de code. Hoe groot de WASM-runtime is, staat er niet bij. Of het samengaat met het post-processing van EL CARTEL (bloom, tonemapping) is niet getest.
- Material Maker: de licentie voor wat je maakt en voor de bibliotheek van de community op materialmaker.org staat niet op de site. Normaal hoort wat je zelf maakt bij jou, maar materialen uit de community-bibliotheek eerst nagaan. Welke normal-mapconventie de export heeft (OpenGL of DirectX) heb ik niet gecontroleerd; three.js verwacht OpenGL.
- Sterren zijn momentopnames. Niets gedraaid.
