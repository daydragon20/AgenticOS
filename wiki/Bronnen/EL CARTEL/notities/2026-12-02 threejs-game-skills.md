---
bron: https://github.com/majidmanzarpour/threejs-game-skills
datum: 2026-12-02
thema: AI-agents die games bouwen
soort: skill
licentie: MIT (LICENSE in de repo, copyright 2026 Majid Manzarpour; de betaalde API's die optioneel worden aangeroepen hebben eigen voorwaarden)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Tien agent-skills voor Claude Code, Codex en Antigravity om three.js-browsergames te bouwen: een regisseur-skill (`threejs-game-director`) die de rest per fase laadt, plus gameplay, graphics, VFX, UI, debug/profiler, QA/release, en drie generatoren (Tripo 3D, Gemini-beeld, ElevenLabs-geluid, alle drie optioneel). Repo van 14 juni 2026, 3330 sterren, laatste commit 27 november 2026. Het zijn gewone markdown-bestanden, scripts en een Vite-sjabloon met Playwright-tests.

## Waarom waardevol voor EL CARTEL
Vooral de meetlat-kant, niet de bouwkant. Concreet in de repo gezien:
- **Bewijsmanifest** (`evidence-manifest.md`, `check_evidence.py`): je verklaart vooraf welke schermen en toestanden je vastlegt, en een checker faalt als een capture ontbreekt of een rapport niet bij de run hoort. Past op "klaar is bewijs, geen melding".
- **Deterministische testhaken**: `__THREE_GAME_TEST_HOOKS__` met `seed()`, `setState(naam)` en `setPausedForScreenshot(paused)`, plus `__THREE_GAME_DIAGNOSTICS__`. Een benoemde toestand moet door het spel bevestigd worden, anders faalt de capture.
- **Canvas-inspector**: meet kleurentropie, dominant-kleuraandeel, randdichtheid en lichtcontrast en geeft drempels (bijv. entropie onder ongeveer 3,0 of randdichtheid onder 0,04 wijst op een lege of primitieve scène).
- **Visuele scorekaart** met tien categorieën (0 tot 3), drie ijkfoto's als anker, harde afkeurpunten (bijvoorbeeld mist of gloed als vervanging van gemaakte geometrie) en drempels voor "premium" en "showcase".
- **Bot-playtest**: meet voortgang, `softlockWindows` en tijd tot eerste fout, en draait de bot op twee reactiesnelheden om te zien of moeilijkheid echt bestaat.
- **Valkuil gedocumenteerd**: headless Chromium zonder GPU rendert op SwiftShader en geeft nutteloze fps-cijfers; het rapport bevat een `gpu`-blok om dat te herkennen.

## Hoe te gebruiken
MIT: lezen, overnemen en aanpassen mag. Als meetlat: de ideeën (manifest, haken, ijkfoto's, twee-snelheden-bot) kun je in de eigen keuringslus van EL CARTEL zetten; niet de hele skill-set blind installeren. De installatie loopt via `npx skills add` of `install.sh`, dat heb ik niet uitgevoerd. De generatoren vragen betaalde sleutels (Tripo, Gemini, ElevenLabs): valt onder de geldpoort en Gemini-beeld werkt volgens Nathans eigen notitie niet op zijn account, dus die skill laten staan.

## Links
- Repo: https://github.com/majidmanzarpour/threejs-game-skills
- Visuele scorekaart: https://github.com/majidmanzarpour/threejs-game-skills/blob/main/skills/threejs-aaa-graphics-builder/references/visual-scorecard.md
- Bewijsmanifest: https://github.com/majidmanzarpour/threejs-game-skills/blob/main/skills/threejs-game-director/references/evidence-manifest.md
- Bot-playtest: https://github.com/majidmanzarpour/threejs-game-skills/blob/main/skills/threejs-qa-release/references/playtest-bot.md
- Voorbeeldspellen genoemd in de README: ridgedrift.netlify.app, starshipdogfight.netlify.app, tidesinger.netlify.app (niet bekeken)

## Onzeker
- Ik heb de skills niet gedraaid en de tests niet uitgevoerd; claims zoals "80 runs" en "74 Python- en 48 inspector-tests" komen uit de commitberichten van de auteur.
- De scorekaart eindigt bij "gestileerd showcase" en meet geen fotorealisme; de lat van EL CARTEL ligt hoger. Er is niets voor vliegen, terrein, oceaan of open wereld.
- De scorekaart wordt door de agent zelf toegepast: dat is eigen werk keuren, wat onze werkregels verbieden. De ijkfoto's en de checker zijn te hergebruiken, het oordeel moet een andere keurder geven.
- De drie voorbeeldspellen heb ik niet geopend, dus ik weet niet hoe goed het resultaat eruitziet.
- De repo is vijf maanden oud en verandert snel (actieve commits met Opus 5.5-afstemming); wat vandaag klopt kan binnen weken veranderen.
