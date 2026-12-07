---
bron: https://github.com/spite/codevember-2026
melding: https://x.com/thespite/status/2127541445884018842 ; https://x.com/akella/status/2128476776074768684 (dag 24 Nest)
aanvulling: https://github.com/akella/codevember-2026 ; https://github.com/akella/codevember-2026/tree/main/24-nest ; demo https://akella.github.io/codevember-2026/24/
datum: 2026-12-03
thema: three.js-experimenten met coding agents, procedurele bomen en bladeren
soort: twee open reeksen van 30 three.js-schetsen (Codevember 2026)
licentie: spite: code MIT, met uitzonderingen per dag (dag 19 geluidssample CC BY-NC 4.0 = niet commercieel; dag 25 schedelmodel CC BY 4.0). akella: geen licentie vermeld, dus alle rechten voorbehouden; het Botaniq-model uit dag 24 wordt bewust niet meegeleverd
commercieel: spite: de code ja, per dag de assets nakijken; akella: nee, alleen bekijken en leren
tags: [el-cartel, bron]
---

# Codevember 2026 bij spite en akella: dezelfde 30 opdrachten, andere makers

## Wat het is
Drie bekende three.js-makers doen in november 2026 elk dezelfde lijst van 30 dagopdrachten (Fold, Shatter, Melt, ... Dissolve). De reeks van mrdoob staat al in [[notities/2026-12-03 mrdoob Erosion kloof en gebakken radiosity]]. Hier zijn de andere twee:

- **Jaume Sanchez Elias (spite).** Eén schets per dag, platte ES-modules zonder bouwstap; bij een push naar `main` wordt een verkleinde kopie op GitHub Pages gezet. Eén gedeelde render-keten op WebGL2: PBR-materialen, zachte schaduwen, ambient occlusion, bloom en AgX-tonemapping. De README zegt openlijk dat het meeste met AI is geschreven en door hem is gestuurd, nagekeken en bewerkt, met Claude Code en Antigravity (modellen: Claude Opus 5.5, Claude Fable 5.2 en drie Gemini 4-varianten). Per dag staat welke tool is gebruikt. Er horen uitlegpagina's bij, maar op 3 december stond er nog "Still to come".
- **Yuri Artiukh (akella).** Vite, het scaffold-gereedschap `ssam` en een GitHub Actions-bouwstap naar Pages. De post van dag 24, "Nest" (titel "nest: under the beeches"), noemt een procedureel bos van 362 KB download en ongeveer 5 miljoen driehoeken in beeld, ook met een herfst- en een winterversie. De map `24-nest` laat zien hoe: bomen, bladeren en bast worden in code gemaakt (`beechgen.ts`, `foliage.ts`), zonder meshbestanden; het nest zelf bestaat uit ongeveer 6.000 tot 7.700 draden rond een SDF-kom; het licht komt van een zonnekaart voor bladeren (deep opacity), dieptekaarten, omgevingslicht uit een panorama en GTAO; een tweede scène gebruikt ReSTIR met een SVGF-achtig filter, op three.js WebGPU. Daarnaast liggen er Blender-scripts (headless Cycles voor panorama's) en Node-gereedschap om te profileren en te filmen (`profile.mjs`, `film.mjs`, `flicker.mjs`, `raystats.mjs`).

## Waarom waardevol
- **Vegetatie zonder meshbestanden.** Bomen en bladeren uit code geven een kleine download. Voor tropische eilanden (palmen, struiken, jungle) is dat de vraag waar EL CARTEL op moet antwoorden: hoeveel kilobyte kost een bos, en hoeveel driehoeken haalt de gpu van de speler?
- **Eerlijk werken met agents.** spite zet bij elke dag welk model en welke tool het deed, en benoemt de assets die niet MIT zijn. Dat is dezelfde herkomstregel die Nathan voor assets wil.
- **Meten hoort bij het werk.** akella heeft profiel-, flikker- en straaltelling-scripts naast de demo; dat past bij [[notities/2026-12-03 WorldBench three.js-werelden keuren]].
- **Dag 17 "Kelp"** (reuzenkelpbos gezien vanaf het rif, omhoog naar de zon) is de enige opdracht in beide reeksen die dicht bij onderwater op tropische eilanden komt. Ik heb de code niet gelezen.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor een bos:** een vast budget in kilobyte en driehoeken, gemeten op Nathans pc, met een test op flikkering van bladeren tijdens het bewegen. Neem de aanpak (alles uit code, per seizoen een variant), niet de code of de beuk.
- **Bij spite mag de code gelezen en hergebruikt worden (MIT)**, maar kijk per dag naar de README voor het geluid en de modellen. Bij akella alleen leren: zonder licentie niets kopiëren.
- Niets installeren; de demo's zijn om te bekijken.

## Links
- spite: https://github.com/spite/codevember-2026
- spite, hele reeks: https://spite.github.io/codevember-2026
- akella: https://github.com/akella/codevember-2026 en index https://akella.github.io/codevember-2026
- Dag 24 Nest: https://github.com/akella/codevember-2026/tree/main/24-nest
- Posts: https://x.com/thespite/status/2127541445884018842 en https://x.com/akella/status/2128476776074768684
- Verwant: [[notities/2026-12-03 mrdoob Erosion kloof en gebakken radiosity]], [[notities/2026-12-03 WorldBench three.js-werelden keuren]]

## Foto's
Geen.

## Onzeker
- De 362 KB en de 5 miljoen driehoeken komen uit de post van akella; ik heb ze niet nagemeten. De demo-pagina van dag 24 gaf bij het ophalen alleen een titel; de README is gelezen, de code niet. Het is geen palmenbos, maar beuken.
- De post van spite zelf gaf geen tekst (alleen X-gegevens); ik las zijn repo. De uitlegpagina's stonden er nog niet.
- Of dag 24 WebGPU nodig heeft: de README noemt three.js WebGPU. Bij spite noemt de README geen dag die WebGPU vraagt (hoofdketen is WebGL2).
- Niets gedraaid. Welke dagen er nu nog meer bij zijn gekomen, heb ik niet nagekeken.
