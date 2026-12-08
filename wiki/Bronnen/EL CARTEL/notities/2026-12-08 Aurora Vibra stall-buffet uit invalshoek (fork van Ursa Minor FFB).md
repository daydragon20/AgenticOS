---
bron: https://github.com/chegevarko1982/aurora-vibra (bestand src/wt_link/rumble.rs); de opgegeven repo https://github.com/rtroncoso/ursa-minor-ffb bevat dit NIET
datum: 2026-12-08
thema: 8 Vliegen en landen voelt echt: flight model, camera, haptiek
soort: techniek (open Rust-code met constanten en tests; haptiek voor een vluchtstick)
licentie: MIT (LICENSE: Troncoso 2025 en chegevarko1982 2026)
commercieel: ja (MIT, met behoud van de licentietekst)
tags: [el-cartel, bron]
---

## Wat het is
Aurora Vibra is een kleine Rust-app die trillingsmotoren van WinWing-vluchtsticks aanstuurt met telemetrie uit sims. Het is een fork van `rtroncoso/ursa-minor-ffb`; de hier beschreven stall-buffet zit alleen in de fork (War Thunder-koppeling), niet in de opgegeven upstream (daar is "stall" gewoon het stall-waarschuwingsvlak uit MSFS, een aan/uit-waarde). De fork is van 18 juni 2026, 3 sterren, rumble-code laatst gewijzigd 20 augustus 2026, laatste push 28 november 2026. Ik heb de repo ondiep geclonet en de constanten en tests gelezen; niets uitgevoerd.

## Waarom waardevol voor EL CARTEL
Het is een concreet, geteste patroon voor "overtrek-waarschuwing die je voelt" dat 1-op-1 op gamepad-rumble (`vibrationActuator`, zie MDN-notitie) past, met echte getallen in plaats van "een trilling bij stall":
- **Stalldrempel per vliegtuig en klepstand**: schone vleugel 19,9 graden invalshoek (Bf 109 F-4 als voorbeeld), landingsstand 15-17 graden; de drempel schuift lineair mee met de kleppen (0-100 %).
- **Voor de stall**: een gladde, lineair groeiende trilling over de laatste 4,9 graden invalshoek onder de drempel (0 naar vol).
- **Op de drempel**: eenmalig een korte "klik" van 0,25 s met een sinusvorm, piek 1,5 keer de gewone sterkte; daarna in de stall een blokgolf van 5 Hz (50 % uit, 50 % vol; de "zaagtand" in de naam is in de code een blokvorm). Zo voel je de twee fasen als verschillend karakter, niet alleen als sterker/zwakker.
- **Herbewapening met hysterese**: de klik komt pas opnieuw nadat de invalshoek 3 graden onder de drempel is gezakt; anders hergaat hij bij trillende invalshoek elk fractie van een seconde en wordt het een brom.
- Veiligheidsgrens: niets onder 40 km/u aangeduide snelheid (geen gerammel tijdens taxiën).
- In de repo zit een testscript voor het verloop (naderen, stall, herstel, drie rondes) en een replaytest die opgenomen War Thunder-sessies afspeelt; die opnames staan niet in de repo (te groot, in .gitignore), dus die test slaat zonder ze over.

## Hoe te gebruiken
Als ontwerpschets voor ons stall-effect (gamepad en eventueel camera-schud) en als meetlat voor de vorm: eerst gladde opbouw, dan een duidelijke klik, dan een ritmische puls, met hysterese. De getallen zijn voor een Bf 109 in War Thunder; voor ons vliegtuig leiden we de drempel af uit ons eigen vliegmodel (zie YASim/MSFS-notities). MIT staat hergebruik van de code toe, maar die is Rust voor HID en dus onbruikbaar in de browser; neem het patroon, schrijf het zelf in JavaScript.

## Links
- Fork met de code: https://github.com/chegevarko1982/aurora-vibra
- Constanten: `src/wt_link/rumble.rs` (regels 38-70), profiel `src/wt_link/aero_profiles.rs`, test `src/bin/test_stall.rs`
- Forumpost van de auteur (4 augustus 2026): https://forum.warthunder.com/t/utility-aurora-vibra-haptic-vibration-feedback-for-winwing-joysticks-throttles-in-war-thunder-flight-sims/344753
- Upstream (zonder dit effect): https://github.com/rtroncoso/ursa-minor-ffb
- Verwant in de vault: MDN Gamepad vibrationActuator, Ravenwhisp haptiek-systeem

## Onzeker
- Het is een kleine hobbyfork (3 sterren), de commentaar staat grotendeels in het Russisch. De getallen komen uit een persoonlijke gebruikerstest, niet uit onderzoek naar wat spelers als realistisch ervaren. Een gamepadmotor (ongelijk dubbel) voelt anders dan een stickmotor.
- De forumpost zegt "5 Hz zaagtand", de code doet een blokgolf; ik volg de code.
- De 4,9 graden komen in de code letterlijk "uit een voorbeeld van de gebruiker"; er is geen metingenbron voor die breedte.
- Voor de upstream-repo klopt de oorspronkelijke bewering (invalshoek, pre-stall, hysterese) niet; wie die URL opent, ziet alleen de boolean.
