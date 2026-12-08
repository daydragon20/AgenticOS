---
bron: https://github.com/voyager-so/vork
site: https://vork.world/
melding: https://x.com/ravisparikh/status/2128539481343148086
datum: 2026-12-03
thema: AI-agents die beeld en video maken (trailer, video's), naast Remotion en HyperFrames
soort: tool (Rust-renderer op Vulkan en Metal met CLI, skill en SDK's voor Python en TypeScript)
licentie: vork Preview License (Copyright 2026 Nullframe, Inc.), source-available, geen open source. Gratis tijdens de "research preview", ook commercieel; latere versies mogen betalend worden
commercieel: ja voor wat je rendert ("we claim no rights" op scènes en beelden); niet verkopen, niet aangepast verspreiden, niet als dienst voor anderen aanbieden
tags: [el-cartel, bron]
---

# vork: een render-engine die een agent bestuurt

## Wat het is
vork is een renderer voor 3D, effecten en motion graphics, gemaakt om door een agent zoals Claude Code gebruikt te worden. De agent schrijft een scène als code (`scene.json`, of via de Python- of TypeScript-SDK), rendert een voorbeeld (`preview.png`), bekijkt dat beeld, past de scène aan en rendert pas op het einde in eindkwaliteit. Video gaat via FFmpeg. Er is een CLI (`vork init`, `vork render`) en een installeerbare skill.

- Aangemaakt op 5 november 2026, ± 2.300 sterren, 22 commits, laatste push 3 december (GitHub-API).
- Draait op Apple Silicon (macOS 15+), Linux met een recente NVIDIA- of AMD-gpu, en Windows met een recente NVIDIA-gpu. Een Vulkan-gpu moet **ray queries** ondersteunen. Zonder geschikte gpu kun je renderen op "vork cloud".

**De post** van Ravi Parikh (hij werkt zelf aan vork) zegt dat vork "niet alleen modelleert" maar ook fotorealistisch path-tracet, en "veel sneller dan Blender" is. Hij citeert de post van WrongNebula over Forma.

**Wat de repo zelf meet** (`benchmarks/RESULTS.md`, NVIDIA L4 in de cloud): zeven filmpjes van 240 frames op 1080p, vork in eindkwaliteit (8 samples met OIDN-ontruising) tegen Blender 5.2.1 EEVEE. vork was **1,1 tot 2,3 keer sneller** (bv. 35,1 s tegen 48,1 s; 92,2 s tegen 213,5 s). 2D-export (logo, staafgrafiek) was 6 tot 13 keer sneller dan Remotion, maar trager bij zware schaduwkaarten.

De makers schrijven er zelf eerlijke kanttekeningen bij:
- het zijn "andere werkwijzen, geen gelijke kwaliteit": zachtere randen, korreliger scherptediepte, vlekken op muren;
- de tijden zijn anders afgebakend: bij vork telt opstarten en laden mee, bij Blender niet; drivers en kloksnelheden zijn niet vastgezet;
- een vroegere kwaliteitstoets (FLIP) faalde in 19 gevallen;
- oudere cijfers van 14 tot 36 keer sneller kwamen uit een andere build en tellen niet.

## Waarom waardevol
- **Niet voor het spel zelf.** EL CARTEL draait in three.js in de browser; vork rendert offline beelden. Het past bij een trailer, promobeelden of video's (zoals de ETF-video's die nu met Remotion gemaakt worden).
- **De werklus is de les:** scène als code, goedkoop voorbeeld, het beeld zelf bekijken, aanpassen, en pas dan duur renderen. Dat is "eerst een beeld, dan bouwen" in een tool gegoten.
- **De benchmarkpagina is een goede lat voor eerlijk meten.** Ze zegt wat wel en niet meetelt, welke hardware, hoeveel herhalingen, waar de kwaliteit verschilt en welke oude cijfers niet meer gelden. Zo hoort een eigen vergelijking eruit te zien.

## Hoe te gebruiken (een lat, nooit namaken)
- Lat voor elke render-agent (Remotion, HyperFrames, Blender): goedkoop voorbeeld, zelf bekijken, pas dan eindkwaliteit. En een vergelijking is pas eerlijk met dezelfde afbakening van de tijd en een kwaliteitstoets ernaast.
- Een proef met vork alleen na Nathans OK en alleen lokaal: het is een installatie (installer van vork.world), en vork cloud kan geld kosten (de prijs staat niet in de README). Eerst nagaan of de gpu van Nathans pc de vereiste Vulkan-ray queries heeft.
- Niet bouwen op iets dat later betalend kan worden zonder terugvalweg. Remotion en HyperFrames blijven de vaste keten (zie [[notities/2026-12-03 HyperFrames HTML naar video voor agents]] en [[notities/2026-12-03 Remotion Skills en animatierepo-lijsten]]).
- Niets geïnstalleerd.

## Links
- Repo: https://github.com/voyager-so/vork
- Licentie: https://raw.githubusercontent.com/voyager-so/vork/main/LICENSE
- Benchmarks: https://github.com/voyager-so/vork/blob/main/benchmarks/RESULTS.md en https://github.com/voyager-so/vork/blob/main/benchmarks/2d-export.md
- Site: https://vork.world/
- Post: https://x.com/ravisparikh/status/2128539481343148086
- Verwant: [[notities/2026-12-03 Forma headless 3D-modelleren voor agents]], [[notities/2026-12-03 vk_gltf_renderer referentie-pathtracer voor glTF]], [[notities/2026-12-03 inkworks skill virtuele klok en framegetrouwe opname]], [[Meten wat er echt gebeurt]]

## Foto's
Geen. (De post heeft een video van 4 s; niet bekeken.)

## Onzeker
- **"Modelleren" klopt niet met de repo.** De README spreekt van scènes, licht, 2D-vormen, tekst en video samenvoegen, niet van meshes maken, booleans of het importeren van glTF of OBJ. De post zegt het wel; het is de bewering van iemand die aan vork werkt.
- **"Veel sneller dan Blender"** is volgens de eigen cijfers 1,1 tot 2,3 keer sneller dan EEVEE bij lagere kwaliteit, en zonder vergelijking met Cycles. Of vork echt path-tracet, zegt de benchmarkpagina niet; de README noemt ray tracing.
- Volgens de vault heeft Nathans pc een GTX 1080 Ti. Of die in Vulkan de vereiste ray queries ondersteunt, heb ik niet nagekeken; anders blijft alleen vork cloud over, met onbekende prijs.
- Telemetrie staat niet in de README; de code heb ik niet gelezen. Niets gedraaid.
