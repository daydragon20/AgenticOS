---
bron: https://github.com/Keeno-Corp/paprika3d
datum: 2026-12-03
bron-datum: v0.4.5 op 2026-11-23; laatste commit 2026-11-23 (repo aangemaakt 2026-10-13, laatste push 2026-11-30)
thema: 6 AI-agents die games bouwen
soort: MCP-server en Claude Code-plugin voor three.js (met skills en een meetreeks)
licentie: Apache-2.0 (LICENSE; `package.json` zegt hetzelfde). Meegeleverde pakketten houden hun eigen licentie (THIRD_PARTY_NOTICES.md). De gehoste modelbibliotheek achter `asset_search` (assets.keeno.dev) valt niet onder deze licentie en is niet gecontroleerd.
commercieel: ja voor de code; onbekend voor de gehoste modellen
tags: [el-cartel, bron]
---

## Wat het is
Een MCP-server en plugin waarmee een codeeragent een three.js-pagina in headless Chrome opent, de scène erin leest (genoemde objecten, afmetingen, wat nooit in beeld komt en waarom), toetsen en klikken op exacte frames afspeelt op een gepauzeerde klok met vaste seed, en de frametijd tegen een budget meet. Er zijn tools `open`, `look`, `observe`, `interact`, `test`, `feel`, `eval`, `perf`, `reference` en voor modellen `model_audit` en `shrink`. Een spel wordt controleerbaar door `window.__game` met `describe`, `observe`, `act` en `setState` aan te bieden. 8 sterren, 27 commits, een bedrijfje (Keeno Corp) erachter.

De README meldt zelf cijfers (door de makers, niet door mij herhaald): op 3JSBench (een externe set controles op 3D-objecten: geen flikkerende vlakken, geen binnenstebuiten, code die draait, budget) haalde Sonnet 5.5 86 % geslaagde objecten met de plugin tegen 66 % zonder (150 runs per groep, +20 punten, interval +11 tot +29); Opus 5.5 78 % tegen 63 %. Het vinden van flikkerende vlakken in 133 afgewerkte objecten: 75 % met paprika3d tegen 44 % met Playwright MCP en een eigen QA-skill, bij Sonnet. Bij Opus lagen de twee dicht bij elkaar (40 % en 35 %). Kleine steekproeven noemt de README ook zo (modelimport 9 van 11 tegen 1 van 11).

## Waarom waardevol voor EL CARTEL
- Het is het meest volledige voorbeeld dat ik vond van wat een bouwer en keurder in een draaiende three.js-scène moeten kunnen: een paar tools lezen wat er echt staat, en een afspeelbare test geeft hetzelfde beeld bij dezelfde invoer. Dat past bij onze regels "test de echte weg door de draaiende app", "bewijs is een meting of een beeld" en "keur blind". Het gaat verder dan [[2026-12-03 threejs-devtools-mcp]] (live aanpassen) doordat het ook spelinvoer op exacte frames, een geijkte klok en een prestatiebudget bevat.
- De 3JSBench-aanpak (vaste controles per object: z-fighting, normalen, budget) is een bruikbaar ontwerp voor een eigen poort naast [[2026-12-03 glTF-Validator als asset-poort]].
- `feel` meet hoe een treffer of pickup op het scherm verschijnt: precies de soort controle waar [[2026-12-03 Claude bouwt Unreal-game raakmoment en geluid]] om vroeg.

## Hoe te gebruiken
- Apache-2.0: de code mag gebruikt worden; de plugin installeren is een keuze van Nathan, niet vanzelf (opslagregel en toestemming voor installeren).
- Eerst alleen als meetlat voor onze eigen keurders lezen: de `window.__game`-conventie en de gepauzeerde seed-klok zijn de overnemenswaardige ideeën; niet blind de hele pijplijn (`paprika-make`, `paprika-loop`) overnemen, want die overlapt met onze bouwlijn.
- De assetzoeker stuurt zoektermen naar een externe dienst; de licentie van de modellen per stuk controleren (CC0 of CC BY met vermelding) voor gebruik.

## Links
- Repo: https://github.com/Keeno-Corp/paprika3d
- Docs: https://paprika3d.com/docs
- Convention: https://paprika3d.com/docs/convention
- Benchmark waarmee gemeten is: https://3jsbench.com

## Onzeker
- Alle cijfers zijn door de makers zelf gemeld, met een eigen configuratie. De 3JSBench-site is niet nagelopen.
- De plugin stuurt telemetrie (installatie-id, versie, OS, dagelijkse ping) en zoektermen naar een externe asset-dienst; uit te zetten met `DO_NOT_TRACK=1` of `PAPRIKA3D_TELEMETRY=0`. Dat botst met onze privacyregel als het ongemerkt aanstaat.
- Vereist Chrome en Claude Code 2.1.118 of nieuwer. Niets geinstalleerd of uitgevoerd.
- Jonge, kleine repo (8 sterren, nog 0.x): API's kunnen veranderen.
