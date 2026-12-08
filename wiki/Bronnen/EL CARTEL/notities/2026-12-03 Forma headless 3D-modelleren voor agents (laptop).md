---
bron: https://github.com/wrong-nebula/forma
melding: https://x.com/lxfater/status/2128425258000454011 ; https://x.com/s21walker/status/2128301033751462259 ; https://x.com/RoundtableSpace/status/2128289361842339882 (03-12, aanvulling) ; https://x.com/WrongNebula/status/2128888160260444404 (04-12, v0.4.5)
datum: 2026-12-03
thema: 6 AI-agents die games bouwen (3D-modelleren door een agent)
soort: tool (Rust-modelleerkern met CLI, MCP-server en WASM-pakket)
licentie: GPL-3.0-or-later (LICENSE in de repo; GitHub-API meldt GPL-3.0; npm-pakket forma-3d 0.4.4 ook GPL-3.0-or-later). Niet MIT, ook al zegt een post dat
commercieel: ja, met copyleft. De tool gebruiken om modellen te maken mag; de code zelf in EL CARTEL inbouwen (bv. het WASM-pakket in de game) maakt het geheel GPL
tags: [el-cartel, bron]
---

# Forma: headless 3D-modelleren voor agents

## Wat het is
Forma is een modelleerkern in Rust, gemaakt om door een agent bestuurd te worden in plaats van door een mens met een muis. De repo werd op 2 december 2026 aangemaakt en stond een dag later op ongeveer 3.100 sterren (GitHub-API, 3 dec). De post van lxfater zei "2,2k in een dag", en dat klopt ongeveer met tellingen op andere sites.

- Een agent schrijft een kort script in een eigen pijptaal ("Forma-Pipe"): blokken, booleans, afschuiningen, schalen, gaten. Randen en vlakken kies je op betekenis ("de bovenrand") en niet op een nummer dat je moet raden.
- Uitvoer: GLB, STL, 3MF, OBJ, STEP (alleen met platte vlakken) en een SVG-werktekening met maten.
- `forma render` geeft een PNG met vier aanzichten (voor, zij, boven, schuin) op de CPU, zonder GPU, in een paar milliseconden. Zo kan een agent zijn eigen werk bekijken.
- Een MCP-server met vier tools (`eval`, `inspect`, `tx`, `export`). Volgens de maker kost de beschrijving van die tools maar 789 tokens.
- Ook als npm-pakket (`forma-3d`, WASM van ongeveer 0,8 MB) en als HTTP-server.

**Cijfers van de maker** (tegen headless Blender 5.3 met `bpy`, 6 taken met exacte maten, 12 modellen van 10 labs, 67 gepaarde proeven, gekeurd met trimesh en scipy op Chamfer-afstand, IoU en waterdichtheid):
- opstarten plus GLB-export: 1.306,8 ms tegen 16,9 ms;
- tokens die de modellen schreven: 294.661 tegen 84.551 (3,5x minder);
- geslaagd: 79,1 % met `bpy` tegen 95,5 tot 100 % met Forma;
- installatie: 953 MB tegen ongeveer 1,7 MB.

De maker zet zelf eerlijk bij dat sommige modellen het met Forma slechter deden: claude-haiku-5.5 haalde 3 van 6 met Forma tegen 4 van 6 met `bpy`, en glm-5.4 3 van 6 tegen 5 van 6.

## Aanvulling 03-12: een fout installatiecommando in een post
Een post van @RoundtableSpace (± 275.000 volgers, 3 december) zegt dat je Forma kunt proberen met `npx -y forma-3d-mcp`, dat het MIT is en dat het 7 sterren heeft. Nagekeken:
- **Het commando klopt niet.** De README start de MCP-server met `npx -y -p forma-3d forma-3d-mcp`: `forma-3d-mcp` is een programma ín het pakket `forma-3d`. Zonder `-p forma-3d` zoekt npx een pakket dat `forma-3d-mcp` heet, en **dat bestaat niet op npm** (de registry gaf 404 op 3 december). Zo'n vrije naam in een post met tienduizenden lezers kan iedereen registreren, en `npx -y` installeert en draait hem dan zonder te vragen. Dat is precies de aanval uit [[notities/2026-12-03 slopsquatting verzonnen pakketnamen]].
- Het echte pakket: `forma-3d` 0.4.4, maker `wrongnebula`, repo `wrong-nebula/forma`, aangemaakt op 2 december 2026.
- **De licentie is GPL-3.0, niet MIT** (GitHub-API en npm, 3 december).
- Het aantal sterren loopt snel op: 4.060 op 3 december, met 59 open issues.
- Een tweede post (@ravisparikh, die zelf aan vork werkt) zet vork naast Forma. Vork is geen modelleerprogramma maar een renderer; zie [[notities/2026-12-03 vork render-engine voor agents]].

Les: neem een installatiecommando nooit over uit een post. Kijk het na in de README van de repo zelf en de pakketnaam in de registry (maker, repo-link, aanmaakdatum).

## Aanvulling 04-12: v0.4.5 en de belofte "tot 8,6x goedkoper"
De maker zelf (@WrongNebula, 4 december) meldt v0.4.5 met "3.5× fewer output tokens, up to 8.6× lower API cost" en "full scene support and instances". De link in de post gaat naar de echte repo `wrong-nebula/forma`. Nagekeken in de README:
- **3,5x** is 3,49x minder *completion tokens* in totaal (294.661 tegen 84.551), op reasoning-effort `low`. Dat is hetzelfde cijfer als hierboven, dus niet nieuw in v0.4.5. Het hoogste cijfer per model (15,5x) komt van één model dat maar één gepaarde taak afmaakte voor een fout.
- **8,6x** is 8,57x lagere API-kosten, **maar alleen bij reasoning-effort `none`**: 12 gepaarde taken, gemiddeld over vier modellen ($0,100 met `bpy` tegen $0,012 met Forma). Bij effort `low` is het verschil 3,05x ($0,402 tegen $0,132). "Tot 8,6x" is dus het gunstigste geval, geen gewoon cijfer.
- "Full scene support and instances" heb ik niet in de README teruggevonden. Een changelog voor v0.4.5 staat er niet; zie de GitHub-releases als je het wilt nagaan.
- De licentie is nog altijd GPL-3.0-or-later.

Wat dat betekent: de cijfers zijn echt gemeten en de methode staat erbij, maar de reclame kiest het mooiste getal. Nathans agents draaien op xhigh, niet op `none` of `low`. Hoeveel Forma bij hoge effort scheelt, is niet gemeten. Een eigen proef (zie hieronder) zou dat op Nathans eigen instelling moeten meten.

## Waarom waardevol
- **De meetmethode is de echte vondst.** Dezelfde taak met exacte maten, veel modellen, gepaarde proeven en een keuring met een script (Chamfer, IoU, waterdicht) in plaats van met het oog. Zo meet je of een 3D-agent beter wordt, en dat past bij "klaar is bewijs".
- **Zelf kijken voor je verder bouwt.** De agent rendert vier aanzichten na elke stap. In Nathans pipeline kan dat ook met Blender zelf, maar het idee "na elke stap een snel beeld met vier aanzichten" is een goede lat.
- **Voor harde, maatvaste voorwerpen** (kisten, containers, steigers, onderdelen van een dok) kan zo'n kern goedkoper zijn in tokens dan `bpy`. Dat past bij de regel "Blender = voorwerpen", maar alleen voor strakke vormen.

## Hoe te gebruiken (een lat, nooit namaken)
- Neem de proefopzet over als lat voor de eigen 3D-bouwers: een vaste set taken met maten, gemeten met een script (afmeting, waterdicht, aantal driehoeken), op twee modellen, met gepaarde proeven. Eerst een basismeting met de huidige Blender-weg.
- Pas als die meting er is, kan een proef met Forma op een kopie uitwijzen of het voor maatvaste props sneller is. Dat is een installatie: eerst Nathans OK, en het pakket eerst lezen (zie [[notities/2026-12-03 slopsquatting verzonnen pakketnamen]]; gebruik alleen `wrong-nebula/forma` en het npm-pakket `forma-3d`, en voor de MCP-server `-p forma-3d`, **nooit** een los pakket `forma-3d-mcp`).
- Meet in zo'n proef op de effort die Nathan echt gebruikt (xhigh), niet op `none`: daar komt het cijfer van 8,6x vandaan.
- Niet voor organische vormen, personages, materialen of mooie renders. De renderer is een studiovoorbeeld, niet fotorealistisch. Daarvoor blijven Blender en Unreal.
- Bouw Forma niet in de game in (GPL). Alleen als losse tool die bestanden maakt.
- Niets geïnstalleerd.

## Links
- Repo: https://github.com/wrong-nebula/forma
- README: https://raw.githubusercontent.com/wrong-nebula/forma/main/README.md
- npm `forma-3d`: https://www.npmjs.com/package/forma-3d
- Melding lxfater: https://x.com/lxfater/status/2128425258000454011
- Rendervergelijking s21walker: https://x.com/s21walker/status/2128301033751462259
- Post RoundtableSpace (fout commando en foute licentie): https://x.com/RoundtableSpace/status/2128289361842339882
- Post van de maker over v0.4.5: https://x.com/WrongNebula/status/2128888160260444404
- Verwant: [[notities/2026-12-03 Scenario skills Blender- en Unreal-experts]], [[notities/2026-12-03 Laat de doeltool keuren, versie vast in de prompt]], [[notities/2026-12-03 glTF-Validator als asset-poort]], [[notities/2026-12-03 Agent maakt 3D-asset tot het in de engine draait]], [[notities/2026-12-03 vork render-engine voor agents]]

## Foto's
Geen.

## Onzeker
- **"19 minuten in Blender tegen 16 seconden in Forma" is geen eerlijke vergelijking.** Die cijfers komen van s21walker, niet uit de repo: 240 frames van een turbineventilator, Blender met EEVEE op de CPU (1024 px, 16 samples) 1.132,6 s, Forma 16,1 s op 2048 px. Forma's renderer is een eenvoudig voorbeeldbeeld en geen EEVEE. Je vergelijkt dus twee verschillende soorten beeld.
- Alle benchmarkcijfers zijn van de maker zelf en een dag oud. Een recensent mat via npm ongeveer 0,12 s tegen 0,83 s (ongeveer 7x), veel minder dan 77x. Niet zelf gemeten.
- De repo is heel jong: 5 open issues en 28 open pull requests op 3 december 's ochtends, 59 open issues later die dag. README en About noemen een andere grootte (1,2 tegen 1,7 MB). Hoe goed het onderhouden wordt, is nog niet te zeggen.
- Of Forma UV's, materialen of skeletten kan maken, heb ik niet gevonden. Voor game-assets is dat belangrijk. Waarschijnlijk niet: het is een B-rep-kern voor vormen.
- Dat `forma-3d-mcp` vrij is, geldt op 3 december; iemand kan de naam later registreren (de maker zelf of een aanvaller). Daarom altijd `-p forma-3d`.
- Aanvulling 04-12: de video van 65 seconden bij de post van de maker heb ik niet bekeken. Of v0.4.5 al op npm staat, heb ik niet nagekeken.
- Ik heb niets gedraaid.
