---
bron: https://x.com/pushmatrix/status/2128134429767794828
aanvulling: https://github.com/increasinglyHuman/poqpoq-sundial (forum: https://discourse.threejs.org/t/sundial-paged-virtual-sun-shadows-for-three-js-webgpurenderer-mit-on-npm/94912)
hoofdpost-draad: https://x.com/pushmatrix/status/2128134410180448618
datum: 2026-12-03
thema: 5 Prestaties in de browser (licht en schaduw); 11 browsergames die indruk maken
soort: techniek (post zonder code) + bibliotheek (Sundial, MIT)
licentie: post alleen lezen; Sundial MIT
commercieel: ja (Sundial); de techniek van pushmatrix alleen als idee
tags: [el-cartel, bron]
---

# Virtuele schaduwkaarten voor de zon

## Wat het is
Daniel Beauchamp (@pushmatrix, Distinguished Engineer bij Shopify) zocht harde schaduwen voor een toon-look op mobiel. Gebakken schaduwtexturen werden te groot of te wazig, en cascaded shadow maps (CSM) waren te duur. Zijn oplossing is een **virtual shadow map**:
- de wereld is één groot virtueel raster van kleine tegels;
- compute-shaders in WebGPU bepalen welke tegels de camera ziet;
- alleen nieuw zichtbare tegels worden gerenderd, de rest blijft in de cache op de GPU.

Hij noemt ongeveer 0,1 ms op desktop en 1 ms op mobiel. Er is een video, maar geen code.

Het idee komt uit Unreal (Virtual Shadow Maps). Voor three.js bestaat er een open uitwerking: **Sundial** (`@poqpoq/sundial`, MIT). Dat zijn "paged" zonneschaduwen voor de WebGPURenderer, met een eigen kern en adapters voor three.js en Babylon.js. Eigen meting op een Intel Xe-LPG iGPU (1600 × 900, MSAA), frametijd in ms:

| Instelling | Dorp | Overzicht | Bos |
|---|---|---|---|
| Geen schaduw | 3,84 | 3,96 | 3,53 |
| CSMShadowNode 3 × 2048² | 7,08 | 6,76 | 6,62 |
| CSMShadowNode 4 × 4096² | 10,77 | 9,92 | 9,98 |
| Sundial | 6,43 | 6,69 | 5,89 |

Grenzen volgens de maker: alleen WebGPU, alleen één zonlicht, getest tegen r186 met een smalle versie-range (het gebruikt interne delen van three.js), morph targets werpen geen schaduw, en bij dicht bladerdak is het iets trager dan CSM.

## Aanvulling 03-12: de hoofdpost van dezelfde draad (skategame van Shopify)
De schaduwpost hierboven is een antwoord in een draad. De eerste post van die draad (2 december 2026, ruim 300.000 keer bekeken) zegt:
- een skategame die in de browser draait op **4K en 120 fps**, ook op mobiel, en **kleiner dan 20 MB**;
- **drie maanden werk**, met **alle 3D-assets met de hand gemaakt**;
- daarna volgt een draad met de technische uitleg van hoe Shopify het bouwde.

Volgens een samenvatting op Digg hoort de game bij de Black Friday-globe van Shopify voor 2026, kun je met vrienden spelen, en gebruikt hij WebGPU met HDR. Dezelfde ploeg bouwde eerder de flipperkast-globe (2025, three.js met react-three-fiber, natuurkunde in 2D met rapier2D) en Horizon Drive (bijna alles geïnstanced).

Wat dat voor EL CARTEL betekent: het is een lat voor wat een kleine ploeg in de browser haalt, en het zegt er eerlijk bij dat het drie maanden handwerk was en geen agentwerk. Een agent-gebouwde wereld meet zich dus tegen 20 MB, 120 fps en één consequente look.

## Waarom waardevol voor EL CARTEL
- Een archipel van boven gezien heeft een grote schaduwafstand nodig: palmen, havens en boten, gezien vanuit een vliegtuig. CSM wordt daar duur of wazig. Een virtuele kaart rendert alleen wat verandert.
- Een harde, scherpe schaduw past bij een gestileerde look en bij laag tropisch zonlicht.
- Sundial geeft eerlijke cijfers naast CSM, met een basismeting zonder schaduw. Dat is precies hoe Nathan wil meten.
- De skategame geeft een lat voor grootte en frametijd van een complete browsergame.

## Hoe te gebruiken (een lat, nooit namaken)
- Lat: schaduwkost per frame onder 1 ms op een gsm (bewering van pushmatrix) en ongeveer 2-3 ms extra op een iGPU (Sundial), naast een scène zonder schaduw.
- Lat voor het geheel: totale downloadgrootte en fps van EL CARTEL naast "onder 20 MB, 120 fps, ook op mobiel". Eerst meten wat EL CARTEL nu downloadt.
- Eerst meten wat EL CARTEL nu doet: welke schaduwtechniek, hoeveel ms (stats-gl), en hoe scherp op 500 m en op 5 m.
- Pas daarna een proef met Sundial op een kopie van de eilandscène. Alleen als EL CARTEL al op WebGPU draait. Lees eerst de notitie dat de WebGPURenderer trager kan zijn bij veel meshes.
- Niets geïnstalleerd.

## Links
- Post (schaduw): https://x.com/pushmatrix/status/2128134429767794828
- Hoofdpost van de draad: https://x.com/pushmatrix/status/2128134410180448618
- Samenvatting skate-park: https://digg.com/ai/yfdewjfb
- Flipperkast-globe 2025: https://shopify.engineering/2025-bfcm-live-globe
- Sundial: https://github.com/increasinglyHuman/poqpoq-sundial
- Forum met de meting: https://discourse.threejs.org/t/sundial-paged-virtual-sun-shadows-for-three-js-webgpurenderer-mit-on-npm/94912
- Unreal, het origineel: https://dev.epicgames.com/documentation/en-us/unreal-engine/virtual-shadow-maps-in-unreal-engine
- Verwant: [[notities/2026-12-03 Usnul schaduwatlas met frame-budget]], [[notities/2026-12-03 WebGPURenderer trager bij veel meshes]], [[notities/2026-12-03 stats-gl GPU-tijd meten]], [[notities/2026-12-03 linegel water-optics en sky-haze skills]], [[notities/2026-12-02 Slow Roads web.dev case study]]

## Foto's
Geen.

## Onzeker
- pushmatrix: 0,1 ms en 1 ms zijn zijn eigen cijfers, zonder toestel of scène. Geen code, dus niet te controleren.
- Volgens het three.js-forum mist WebGPU "multi-draw", waardoor elke tegel een aparte render is. Dat kan duur worden als veel tegels tegelijk nieuw zijn, bijvoorbeeld bij snel vliegen.
- Sundial: de forumpost is van 1 oktober 2026 en getest op r186. Of het werkt met de three.js-versie van EL CARTEL, is niet nagekeken. Het README met RTX-cijfers heb ik niet gelezen. Mobiele cijfers ontbreken.
- De pagina van Unreal heb ik niet opnieuw geopend; die dient alleen als achtergrond.
- Skategame: 4K, 120 fps en 20 MB zijn de eigen woorden van de maker, zonder toestel. De andere posts van de draad (behalve de schaduwpost) heb ik niet kunnen lezen, en een technisch artikel van Shopify over de skategame vond ik niet. Of de game nog speelbaar is na Black Friday, is niet nagekeken.
