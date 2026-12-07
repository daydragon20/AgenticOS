---
bron: https://github.com/pmndrs/detect-gpu
datum: 2026-12-04
thema: 9 Prestaties op zwakke laptops
soort: bibliotheek
licentie: MIT (LICENSE-bestand in de repo)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
`@pmndrs/detect-gpu` deelt de GPU van de speler in een tier 0 tot 3 in, op basis van benchmarkscores per GPU-model (fps, genormaliseerd op resolutie). Zo kies je bij de eerste start verstandige grafische standaarden. 1.227 sterren, MIT, actief: code-wijzigingen in april 2026 en wekelijkse releases tot eind november 2026.

## Waarom waardevol voor EL CARTEL
- Een vaste drempel: tier 1 vanaf 15 fps, tier 2 vanaf 30, tier 3 vanaf 60 (aan te passen per desktop en mobiel). Tier 0 bij geen WebGL, een geblokkeerde driver of < 15 fps: dan een eerlijke "te zwak"-melding.
- Het resultaat zegt hoe het tot stand kwam (`BENCHMARK`, `FALLBACK`, `BENCHMARK_FETCH_FAILED`, `BLOCKLISTED`, `WEBGL_UNSUPPORTED`). Dat past bij de regel dat elke stap ok, leeg of fout meldt: een `FALLBACK` is een gok, geen meting.
- SwiftShader (softwarerendering) wordt sinds april 2026 als `BLOCKLISTED` herkend: belangrijk, want een schoollaptop met uitgeschakelde GPU-versnelling valt anders stil terug op de CPU.
- De benchmarkdata kun je zelf hosten (`benchmarksURL`), zonder externe CDN tijdens het spelen.

## Hoe te gebruiken
MIT: mag in het spel. Gebruik het alleen voor de standaardinstellingen bij de eerste start, gevolgd door een korte eigen meting en een keuzemenu voor de speler. Combineer met de les uit de pixelRatio-draad: één keer meten en kiezen, niet continu schakelen.

## Links
- Repo: https://github.com/pmndrs/detect-gpu
- Demo: https://pmndrs.github.io/detect-gpu/
- npm: https://www.npmjs.com/package/@pmndrs/detect-gpu
- Databron-probleem: https://github.com/pmndrs/detect-gpu/issues/132
- Verwant: [[notities/2026-12-02 three.js forum pixelRatio op basis van fps]]

## Onzeker
- De databron (gfxbench.com) stopte met bijwerken in december 2025; de bibliotheek leest nu een gearchiveerde CSV. GPU's van na eind 2025 krijgen dus een `FALLBACK`-tier, geen meting.
- Benchmarks meten een algemene 3D-test, niet onze scène; een tier zegt niets over fill-rate bij hoge DPR of over shadercompilatie.
- De pakketnaam veranderde van `detect-gpu` naar `@pmndrs/detect-gpu` (alleen ESM); oude voorbeelden online gebruiken de oude naam.
