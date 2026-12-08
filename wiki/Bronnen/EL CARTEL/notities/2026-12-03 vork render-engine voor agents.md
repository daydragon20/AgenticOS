---
bron: https://github.com/voyager-so/vork
site: https://vork.world/
melding: https://x.com/ravisparikh/status/2128539481343148086
melding-0.9: https://x.com/ravisparikh/status/2130092320196595811
datum: 2026-12-03
bijgewerkt: 2026-12-08
thema: AI-agents die beeld en video maken (trailer, video's), naast Remotion en HyperFrames; sinds 0.9 ook physics
soort: tool (Rust-renderer op Vulkan en Metal met CLI, skill en SDK's voor Python en TypeScript)
licentie: vork Preview License (Copyright 2026 Nullframe, Inc.), source-available, geen open source. Gratis tijdens de "research preview", ook commercieel; latere versies mogen betalend worden (opnieuw gelezen 2026-12-08, ongewijzigd)
commercieel: ja voor wat je rendert ("we claim no rights" op scènes en beelden); niet verkopen, niet aangepast verspreiden, niet als dienst voor anderen aanbieden
tags: [el-cartel, bron]
---

# vork: een render-engine die een agent bestuurt

## Wat het is
vork is een renderer voor 3D, effecten en motion graphics, gemaakt om door een agent zoals Claude Code gebruikt te worden. De agent schrijft een scène als code (`scene.json`, of via de Python- of TypeScript-SDK), rendert een voorbeeld (`preview.png`), bekijkt dat beeld, past de scène aan en rendert pas op het einde in eindkwaliteit. Video gaat via FFmpeg. Er is een CLI (`vork init`, `vork render`) en een installeerbare skill.

- Aangemaakt op 5 november 2026, ± 2.300 sterren, 22 commits, laatste push 3 december (GitHub-API). Op 8 december staat 0.9.0 (7 december) als laatste release.
- Draait op Apple Silicon (macOS 15+), Linux met een recente NVIDIA- of AMD-gpu, en Windows met een recente NVIDIA-gpu. Een Vulkan-gpu moet **ray queries** ondersteunen. Zonder geschikte gpu kun je renderen op "vork cloud".

**De post** van Ravi Parikh (hij werkt zelf aan vork) zegt dat vork "niet alleen modelleert" maar ook fotorealistisch path-tracet, en "veel sneller dan Blender" is. Hij citeert de post van WrongNebula over Forma.

**Wat de repo zelf meet** (`benchmarks/RESULTS.md`, NVIDIA L4 in de cloud): zeven filmpjes van 240 frames op 1080p, vork in eindkwaliteit (8 samples met OIDN-ontruising) tegen Blender 5.2.1 EEVEE. vork was **1,1 tot 2,3 keer sneller** (bv. 35,1 s tegen 48,1 s; 92,2 s tegen 213,5 s). 2D-export (logo, staafgrafiek) was 6 tot 13 keer sneller dan Remotion, maar trager bij zware schaduwkaarten.

De makers schrijven er zelf eerlijke kanttekeningen bij:
- het zijn "andere werkwijzen, geen gelijke kwaliteit": zachtere randen, korreliger scherptediepte, vlekken op muren;
- de tijden zijn anders afgebakend: bij vork telt opstarten en laden mee, bij Blender niet; drivers en kloksnelheden zijn niet vastgezet;
- een vroegere kwaliteitstoets (FLIP) faalde in 19 gevallen;
- oudere cijfers van 14 tot 36 keer sneller kwamen uit een andere build en tellen niet.

## Aanvulling 8 december: versie 0.9.0 en de physics-bewering

**Wat 0.9.0 echt bevat** (GitHub-release van 7 december, samenvatting van de makers):
- Aparte simulatiemodules: `sim/rigid` (starre lichamen), `sim/soft` (vervormbare lichamen) en `sim/smoke` (rook). Er is een rigid-body-voorbeeld (`vork help examples`, de "drop").
- Modelleren in beperkte zin: bevel en boolean (`vork help geo/bevel`, `geo/boolean`). Dat maakt mijn eerdere opmerking hieronder deels achterhaald.
- Positionele inverse kinematica, animatie-retargeting en export van een rig.
- Interactief renderen (RGBA8-previews, progressief renderen, ray queries) en een toon-look waarbij de directe belichting in banden wordt gekwantiseerd.
- Breuken: instellingen hernoemd (`settings.samples` en `settings.seed` worden `sampling`, `settings.denoise` wordt `reconstruct`), rookonderdelen hernoemd, en scènes van 0.8.0 met geluid moeten opnieuw gerenderd worden.

**De bewering in de post van 8 december** (Ravi Parikh): "tot 3,2 keer sneller dan Blender Bullet", getoond met een sloopkogel tegen een gebouw van meer dan 10.000 bakstenen en een lawine van onregelmatige rotsen. In een antwoord zegt hij dat de oplosser ook nauwkeuriger is, beter met dunne voorwerpen zoals kaarten en munten en minder laat "doorvallen" door elkaar.

**Gecontroleerd:** die 3,2 keer staat nergens in de repo. De README, de release-notities en de benchmarkmap meten alleen render-snelheid (tegen EEVEE, Remotion, HyperFrames en fframes); het woord Bullet komt er niet in voor, en de scène "Blocks in sunlight" (47,1 s tegen 88,1 s, 1,87 keer) is een rendertest, geen physics-test. In de post staat ook geen hardware, geen aantal herhalingen en geen instelling van Bullet. Dus: **ONBEVESTIGD**, het is de bewering van een medewerker. Dat 0.9.0 starre lichamen heeft, is wel bevestigd.

**Licentie opnieuw gelezen (8 december):** dezelfde Preview License. Gratis tijdens de research preview, ook commercieel en binnen bedrijven; geen open source; eigen gebruik aanpassen en ongewijzigd delen mag; verkopen, verhuren, een gewijzigde versie verspreiden of vork als gehoste dienst aanbieden mag niet zonder schriftelijke toestemming; de uitvoer is van jou; latere versies kunnen andere, ook betaalde voorwaarden krijgen, maar je rechten op de versie die je hebt blijven staan. De tekst heeft geen versienummer of ingangsdatum.

**Voor EL CARTEL:** vork bakt physics offline, voor een trailer of promobeeld (instorting, puin). Het spel zelf draait in de browser en heeft een eigen physics-engine nodig die in realtime draait; vork is dat niet. Wat wel bruikbaar is, zijn de testscènes als lat voor elke physics die Nathan kiest of laat bouwen: een grote stapel (10.000 stenen) met vaste seed, en een kaart of munt op een vloer die niet door het oppervlak mag zakken (doorvallen is het klassieke gebrek). Meet dat in het eigen spel, met een beeld en een telling. Tempo: van 0.5 (10 november) tot 0.9 (7 december) kwamen tien releases in vier weken, met hernoemde instellingen; bouw er niets op zonder de versie vast te zetten.

## Waarom waardevol
- **Niet voor het spel zelf.** EL CARTEL draait in three.js in de browser; vork rendert offline beelden. Het past bij een trailer, promobeelden of video's (zoals de ETF-video's die nu met Remotion gemaakt worden).
- **De werklus is de les:** scène als code, goedkoop voorbeeld, het beeld zelf bekijken, aanpassen, en pas dan duur renderen. Dat is "eerst een beeld, dan bouwen" in een tool gegoten.
- **De benchmarkpagina is een goede lat voor eerlijk meten.** Ze zegt wat wel en niet meetelt, welke hardware, hoeveel herhalingen, waar de kwaliteit verschilt en welke oude cijfers niet meer gelden. Zo hoort een eigen vergelijking eruit te zien. De physics-post is het tegenvoorbeeld: een getal zonder hardware of methode.

## Hoe te gebruiken (een lat, nooit namaken)
- Lat voor elke render-agent (Remotion, HyperFrames, Blender): goedkoop voorbeeld, zelf bekijken, pas dan eindkwaliteit. En een vergelijking is pas eerlijk met dezelfde afbakening van de tijd en een kwaliteitstoets ernaast.
- Een proef met vork alleen na Nathans OK en alleen lokaal: het is een installatie (installer van vork.world), en vork cloud kan geld kosten (de prijs staat niet in de README). Eerst nagaan of de gpu van Nathans pc de vereiste Vulkan-ray queries heeft.
- Niet bouwen op iets dat later betalend kan worden zonder terugvalweg. Remotion en HyperFrames blijven de vaste keten (zie [[notities/2026-12-03 HyperFrames HTML naar video voor agents]] en [[notities/2026-12-03 Remotion Skills en animatierepo-lijsten]]).
- Niets geïnstalleerd.

## Links
- Repo: https://github.com/voyager-so/vork
- Releases (0.9.0): https://github.com/voyager-so/vork/releases
- Licentie: https://raw.githubusercontent.com/voyager-so/vork/main/LICENSE
- Benchmarks: https://github.com/voyager-so/vork/blob/main/benchmarks/RESULTS.md en https://github.com/voyager-so/vork/blob/main/benchmarks/2d-export.md
- Site: https://vork.world/
- Post: https://x.com/ravisparikh/status/2128539481343148086
- Post over 0.9 en physics: https://x.com/ravisparikh/status/2130092320196595811
- Verwant: [[notities/2026-12-03 Forma headless 3D-modelleren voor agents]], [[notities/2026-12-03 vk_gltf_renderer referentie-pathtracer voor glTF]], [[notities/2026-12-03 inkworks skill virtuele klok en framegetrouwe opname]], [[Meten wat er echt gebeurt]]

## Foto's
Bij de physics-post (8 december): een spiraal van gekleurde dominostenen, uit de video van de post.

![[kijkers/beelden/x-2130092320196595811.jpg]]

(De eerste post, van 3 december, heeft een video van 4 s; niet bekeken.)

## Onzeker
- **"Modelleren" klopt maar half met de repo.** De README van 3 december sprak van scènes, licht, 2D-vormen, tekst en video samenvoegen. Sinds 0.9 zijn er bevel en boolean, dus een beetje geometrie; meshes importeren staat nog steeds niet in de release-notities. De post zegt "modelleert"; het is de bewering van iemand die aan vork werkt.
- **"Veel sneller dan Blender"** is volgens de eigen cijfers 1,1 tot 2,3 keer sneller dan EEVEE bij lagere kwaliteit, en zonder vergelijking met Cycles. Of vork echt path-tracet, zegt de benchmarkpagina niet; de README noemt ray tracing.
- **"3,2 keer sneller dan Blender Bullet" en "nauwkeuriger"** zijn niet gemeten in de repo; zie boven.
- Volgens de vault heeft Nathans pc een GTX 1080 Ti. Of die in Vulkan de vereiste ray queries ondersteunt, heb ik niet nagekeken; anders blijft alleen vork cloud over, met onbekende prijs.
- Telemetrie staat niet in de README; de code heb ik niet gelezen. Niets gedraaid.
