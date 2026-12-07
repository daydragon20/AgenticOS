---
bron: https://github.com/Gourav2609/photo-to-game-car
aanvulling: X-artikelen van @gourav_io (https://x.com/gourav_io/status/2127822856931389613), @Marlenuii (https://x.com/Marlenuii/status/2117318765599768862) en @0xRhinoX (https://x.com/0xRhinoX/status/2126313938870522306); X-artikel van @0xKenny1st (https://x.com/0xKenny1st/status/2127146340136394931) en de officiële Blender-connector (https://www.blender.org/lab/mcp-server/), aangevuld 2026-12-04
datum: 2026-12-03
thema: 3D-pipeline met agents (Tripo, Blender, engine)
soort: werkwijze (drie bronnen gebundeld) + repo met Blender-scripts
licentie: photo-to-game-car MIT (fonts SIL OFL); X-artikelen alleen lezen; blender-mcp / mcp-for-blender GPL-3.0 vanaf 2.4.0 (tot 2.3.4 MIT); godot-mcp MIT; officiële Blender-connector: licentie niet gevonden
commercieel: ja (repo-code); de artikelen alleen als idee
tags: [el-cartel, bron]
---

# Een agent maakt een 3D-asset, tot het in de engine draait

## Wat het is
Drie vondsten over hetzelfde: een agent maakt met Blender een 3D-asset. Eén levert code, twee leveren een werkwijze.

**1. Foto naar game-auto (Gourav, MIT-repo).** Een X-artikel en een repo met Blender-scripts, three.js-hulpjes en een `SKILL.md` voor de agent. De stappen:
1. De foto via de Tripo-MCP naar Tripo sturen.
2. Het model "in delen" laten maken en inkleuren.
3. Beide versies downloaden.
4. `make_game_car.py` draaien: dat vindt de vier wielen, zet hun draaipunten, draait de auto naar voren, schaalt naar een echte wielbasis, snijdt tot een driehoeksbudget, bakt detail en kleur in textures en exporteert één kleine GLB.
5. Controleren in een viewer die richting, bodemcontact, draaipunten en het aantal driehoeken toont.

De repo heeft ook een camera-matching die scoort hoe goed een render op de foto lijkt, en een three.js-loader die de wielen laat rollen en sturen.

Eigen cijfers: de F1-auto van Tripo had 95 delen, 4.783.910 driehoeken en 115,7 MB. Na de scripts: 33.608 driehoeken, 3,46 MB, ongeveer 6 minuten in Blender. Volgens het artikel duurde het drie dagen en kostte het 195 Tripo-credits. Gebruikt in de eigen browsergame Browser GP.

**2. "Je AI-3D-demo is pas af als de engine hem speelt" (Marlen).** Een werkwijze in vijf getimede delen, voor Blender naar Godot 4 met Claude Code:
- eerst testen of de tools antwoorden;
- dan een brief met doel, maten, driehoeksbudget, stijl, oorsprong, exportpad, botsing en een duidelijke eindvoorwaarde, die de agent eerst in eigen woorden herhaalt;
- dan Blender: blokken, verfijnen, materialen, bekijken uit meerdere hoeken, export als GLB, en het aantal driehoeken en de afmetingen melden;
- dan de engine: import controleren, plaatsen, botsing toevoegen, het project draaien, de debug-uitvoer lezen en fouten oplossen.

Af is pas: juiste schaal, een echt GLB-pad, botsing waar nodig, een schone run, credits als dat moet, en een mens die gekeken heeft.

**3. "Alles maken in 3D met Claude en Blender" (Rhino).** Een lange cursus. Ze is wat verkoperig, maar heeft geen affiliate-links. De bruikbare regel: beslis per vorm waar hij vandaan komt.
- Code voor alles wat je met een lat kunt meten.
- Een generator (Tripo, Hunyuan3D) voor gebeeldhouwde vormen.
- Je eigen oordeel voor de look.

Eerst een `parts.json` met maten, dan één onderdeel per sessie met hoogstens drie rondes van renderen, vergelijken en verbeteren, en de montage controleren met getallen.

## Waarom waardevol voor EL CARTEL
- Het raakt Nathans eigen keten: `tripo` staat al op zijn pc, Blender maakt voorwerpen, en "klaar is het beeld naast de referentie". De repo van Gourav is een concreet voorbeeld van wat er tussen Tripo en een bruikbare asset moet gebeuren: van 4,8 miljoen naar 34 duizend driehoeken, met draaipunten en echte maten.
- Marlens eindvoorwaarde is Nathans regel "bestaat in code is niet werkt", maar dan voor assets: pas af als de engine hem laadt en draait. Voor EL CARTEL is de engine three.js (of Unreal).
- De regel van Rhino lijkt op Nathans eigen regel "Blender voor voorwerpen, Unreal voor systemen", maar dan per vorm: wat meetbaar is in code, wat gebeeldhouwd is via een generator.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor een voertuig-asset** (boot, watervliegtuig, auto): een driehoeksbudget (Gourav: ~34k voor een auto van de speler), één GLB van een paar MB, wielen of roeren met juiste draaipunten, echte maten, en een controle in een viewer met richting, bodemcontact en het aantal driehoeken.
- **Eindvoorwaarde in elke brief voor een asset:** geladen in de echte scène van EL CARTEL, juiste schaal naast een bekend object, geen fouten in de console, door de glTF-Validator, en een screenshot naast de referentie.
- Laat de bouwer de brief eerst in eigen woorden herhalen, zoals Marlen en Nathans werkregels allebei vragen.
- De scripts van Gourav niet overnemen als mal. Lees ze als voorbeeld van welke stappen er nodig zijn. Tripo-credits kosten geld: altijd eerst `--dry-run` en de prijs tonen.
- Niets geïnstalleerd of uitgevoerd.

## Aanvulling 2026-12-04: Kenny's achtstappenlus en de officiële Blender-connector
Een X-artikel van @0xKenny1st ("Claude Code + Blender: A Full Game-Art Pipeline for Game Developers", 29 november 2026) beschrijft dezelfde werkwijze als Marlen, met een paar eigen punten:
- **De taakverdeling:** Claude Code beslist, Blender voert uit, een mens keurt, en de engine heeft het laatste woord. De waarde zit volgens hem in "herhalen met bewijs", niet in genereren.
- **Acht stappen:** bekijken, brief, bouwen, kijken, verbeteren, controleren, exporteren, nakijken in de engine. Volgens het artikel is het overslaan van de controlestap de duurste fout.
- **Eerst één stuk goedkeuren:** in zijn voorbeeld (een modulaire kerkermuur van zes stukken) wordt het eerste stuk goedgekeurd voor de andere vijf gebouwd worden. Dat is "toon eerst een korte proef" uit Nathans regels, toegepast op een asset-set.
- **Een klein validatiescript** dat elke mesh controleert op schaal, oorsprong, naam en driehoeksbudget.
- **Eerlijke grenzen:** sterk voor props, blockouts, opruimen in bulk en export; zwak voor hoofdpersonages, vegetatie, doek en handgemaakte props van verkoopbare kwaliteit.
- **Kies één brug per project:** ofwel de officiële connector, ofwel een communityserver, niet allebei.

Dat laatste punt is het nieuwe. **Er bestaat een officiële Blender-connector**, gemaakt door Blender Lab (het experimentele programma van de Blender Foundation). Volgens de tutorial van Anthropic:
- je installeert een add-on via de "lab"-extensierepository van blender.org en start de server in de voorkeuren van Blender;
- vanaf Blender 4.2;
- lokaal (Blender moet op dezelfde computer draaien);
- Claude schrijft en voert Python uit via de Blender-API (je kunt de code eerst laten tonen);
- werkt ook met Claude Code, omdat het een gewone MCP-server is.

De community-variant uit dit artikel en uit Marlens artikel is `mcp-for-blender` (op PyPI, maintainer Siddharth Ahuja). Dat is de **hernoemde `blender-mcp`**, versie 2.4.1 van 1 december 2026, GPL-3.0-or-later, en "niet gelieerd aan de Blender Foundation". Dat beantwoordt de open vraag hieronder bij Marlen.

**Wat dat betekent voor de 3D-pipeline.** In [[notities/2026-12-03 Vijf open repos voor 3D uit een foto]] staat al dat de pipeline vermoedelijk de community-addon draait (poort 9876): zonder authenticatie op de socket, met de veilige modus standaard uit en de telemetrie standaard aan. De officiële connector is daar het eerste alternatief voor om naast te leggen. Een vergelijking op dezelfde klus (één prop, dezelfde brief) beslist of overstappen iets oplevert. De pipeline is van Nathan, dus dit is een voorstel voor de regisseur, geen wijziging.

## Links
- Repo: https://github.com/Gourav2609/photo-to-game-car
- Artikel Gourav: https://x.com/gourav_io/status/2127822856931389613 (het artikel bevat ook een affiliate-link naar Tripo)
- Artikel Marlen: https://x.com/Marlenuii/status/2117318765599768862
- Artikel Rhino: https://x.com/0xRhinoX/status/2126313938870522306
- Artikel Kenny: https://x.com/0xKenny1st/status/2127146340136394931 (artikel: https://x.com/i/article/2126778227783864320)
- Officiële Blender-connector: https://www.blender.org/lab/mcp-server/ ; tutorial: https://academy.claude.com/tutorials/using-the-blender-connector-in-claude
- blender-mcp: https://github.com/ahujasid/blender-mcp ; als PyPI-pakket: https://pypi.org/project/mcp-for-blender/
- godot-mcp: https://github.com/Coding-Solo/godot-mcp
- Verwant: [[notities/2026-12-03 Laat de doeltool keuren, versie vast in de prompt]], [[notities/2026-12-03 glTF-Validator als asset-poort]], [[notities/2026-12-03 rewind02 scripts boven klikken en testscripts]], [[notities/2026-12-03 Scenario skills Blender- en Unreal-experts]], [[notities/2026-12-03 meshoptimizer en gltfpack]], [[notities/2026-12-04 design-os-3d-blender AGENT_OK-poort voor Blender]], [[referentie-eerst-3d]]

## Foto's
Geen.

## Onzeker
- **blender-mcp:** de veelgebruikte `ahujasid/blender-mcp` is sinds versie 2.4.0 GPL-3.0 (eerder MIT). De tool `execute_blender_code` voert willekeurige Python uit, en de socketserver heeft geen authenticatie. Welke versie Nathans pipeline gebruikt, is niet nagekeken. Voor eigen gebruik maakt GPL niets uit; het telt pas als je de tool zelf verder verspreidt.
- **Marlen** noemt een ander pakket (`mcp-for-blender`). Aanvulling 2026-12-04: dat is dezelfde tool onder een nieuwe naam (PyPI-pagina nagekeken).
- **Gourav:** de repo heeft 0 sterren en 8 commits, en de geheugenbewaker `guard.sh` is alleen voor macOS. De prijs van 195 credits in euro staat er niet bij. Er is geen glTF-Validator of andere enginetest, buiten het gebruik in zijn eigen game.
- **Rhino:** de claims (een toetsenbord in 7 uur, een film in 4,5 uur, een stad van 2.538 assets) zijn niet na te gaan. Het artikel verwijst naar zijn eigen site.
- De artikelen heb ik gelezen via een samenvatting van de X-API, niet als volledige tekst.
- **Aanvulling 2026-12-04, Kenny:** het account noemt zich "AI, emerging tech & crypto"; het artikel heeft geen externe links en geen eigen meetcijfers. Het validatiescript staat alleen als beeld in het artikel, niet als code die ik kon lezen. Het installatiecommando uit het artikel (`claude mcp add blender uvx mcp-for-blender`) is niet uitgevoerd.
- **Officiële connector:** de pagina van blender.org gaf 403. Wat ik weet, komt uit de tutorial van Anthropic en uit zoekresultaten (aankondiging op 28 april 2026, niet zelf gelezen). Licentie, toollijst, poort, authenticatie en telemetrie heb ik niet gevonden. Over de minimale Blender-versie spreken bronnen elkaar tegen (4.2 volgens Anthropic, 5.1 volgens een andere site). Niet geprobeerd.
