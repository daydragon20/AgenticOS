---
bron: https://github.com/Moh4696/inkworks-skill
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: skill (Claude Code/Codex, three.js-uitlegpagina's met test- en opnametools)
licentie: MIT (LICENSE in de repo, "Copyright (c) 2026 exploraX"); meegeleverde three.js ook MIT
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Inkworks is een agent-skill die interactieve 3D-pagina's bouwt die uitleggen hoe een machine werkt (voorbeelden: een verbrandingsmotor en een fietspomp). Alles is three.js uit primitieven, in de stijl van een technische tekening: wit papier, inktlijnen en genummerde labels. Er worden geen modelbestanden en geen gegenereerde video gebruikt. Er zijn twee lay-outs: een volle pagina met grafieken en een compacte kaart voor clips. De aanleiding was een post (2 december 2026) met een B-25-motor, volgens de maker in minder dan een uur gebouwd door Opus. Bij dit bezoek had de repo 820 sterren, 97 forks en 2 commits.

## Waarom waardevol voor EL CARTEL
De uitlegstijl zelf hoort niet bij een tropische actiegame. Wel bruikbaar zijn drie werktuigen en regels rond die stijl:
- **Een virtuele klok voor de opname.** `kit/tools/record.py` vervangt in de browser `performance.now`, `Date.now`, `requestAnimationFrame`, `setTimeout` en `clearTimeout` door een eigen klok. Per frame schuift het script die klok precies 1/60 s op, voert de timers en rAF-callbacks uit en zet de CSS-animaties op de juiste tijd. Daarna maakt het een screenshot, dat via een pipe naar ffmpeg gaat (libx264, CRF 16, 60 fps). De muis is echt (Playwright `page.mouse`) en volgt een plan, en er wordt een zichtbare cursor op getekend. Zo is een trailer of een regressievideo van een three.js-scène reproduceerbaar, ook als de pc trager is dan realtime. Het werkt alleen als de game zijn tijd uit die functies haalt en nergens zelf de wandklok leest.
- **Eén variabele stuurt alles.** Elke beweging is een functie van één hoek (`state.theta`). Animatie op de wandklok is verboden in `pose()`, alleen gladstrijken met `dt` mag. Dat is hetzelfde idee als "één klok" in [[2026-12-03 MANIFEST skill één klok en manifest]], maar dan in de browser met three.js in plaats van in Blender.
- **Controle op drie schermformaten.** `smoke.py` klikt elke bediening aan in beide lay-outs op drie formaten en laat elke paginafout de test breken. `shoot.py` maakt stills op 1440x900, 1280x720 en 390x844 (telefoon). Daarnaast moet de agent het begin en het eind van een beweging bekijken, niet alleen de startstand. Dat is een concrete vloer voor menu's en HUD's in EL CARTEL.

## Hoe te gebruiken
Gebruik het als lat, nooit als mal. Lees `record.py` en `SKILL.md` als voorbeeld van een deterministische browseropname en van een smoke-test op meerdere formaten. Wie later een trailer- of keurlus voor EL CARTEL bouwt, zet als eis dat elke opname via een virtuele klok loopt en dat een herhaalde run dezelfde beelden geeft. Eventueel kan ook een korte uitlegpagina komen over het watervliegtuig of de boot in-game. Niet installeren zonder eigen proef: de skill vraagt Node 22.20+, Python-pakketten, Playwright WebKit en ffmpeg.

## Links
- Repo: https://github.com/Moh4696/inkworks-skill
- Skill: https://github.com/Moh4696/inkworks-skill/blob/main/skills/inkworks/SKILL.md
- Opnamescript: https://github.com/Moh4696/inkworks-skill/blob/main/skills/inkworks/kit/tools/record.py
- Post: https://x.com/exploraX_/status/2128152511726891075 (gelezen via api.fxtwitter.com)
- Verwant: [[2026-12-03 MANIFEST skill één klok en manifest]], [[2026-12-03 HyperFrames HTML naar video voor agents]], [[2026-12-03 cth9191 animate skill render- en keurlus]]

## Foto's
Geen.

## Onzeker
- Er zijn maar 2 commits, en 820 sterren in korte tijd zegt meer over hype dan over onderhoud. De datum van de laatste commit stond niet op de pagina.
- De claim "minder dan een uur met Opus, alleen een prompt" is niet te controleren. De B-25-pagina zit niet als voorbeeld in de repo (wel engine, pump en starter).
- Niet gedraaid: de werking van de virtuele klok heb ik alleen in de code gelezen. Of een three.js-game met fysica (Rapier/WASM, workers) zich zonder aanpassingen door zo'n klok laat sturen, is niet getest. Workers en audio hebben een eigen tijd.
- Het script gebruikt alleen WebKit. Volgens de code blijft WebKit op 1080p soms hangen en doet het daarom een nieuwe poging bij een time-out.
