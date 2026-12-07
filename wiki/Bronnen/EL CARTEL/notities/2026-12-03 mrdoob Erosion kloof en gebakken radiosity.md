---
bron: https://github.com/mrdoob/codevember-2026/tree/main/19
aanvulling: demo https://mrdoob.github.io/codevember-2026/19/ ; README https://github.com/mrdoob/codevember-2026/blob/main/19/README.md
vondst: https://x.com/mrdoob/status/2128036578539003929
datum: 2026-12-03
thema: terrein, rots en belichting in three.js
soort: open demo met uitgebreide README en tests (Codevember 2026, dag 19)
licentie: MIT (Copyright 2026 mrdoob)
commercieel: ja (MIT)
tags: [el-cartel, bron]
---

# mrdoob "Erosion": een kloof uitgesleten door vloeden, met gebakken bounce-licht

## Wat het is
De maker van three.js maakt in november elke dag een "agentic coding"-experiment (de post vermeldt #claude en #nanobanana). Dag 19 is een smalle kloof (slot canyon) waar je met een stalen bal doorheen rolt. De download is volgens de post 970 KB: bijna alles wordt bij het laden berekend. Vereist een browser met WebGPU.

**Erosie** (TSL-compute op het raster van de wand, ~940.000 cellen):
- Geen watersimulatie, maar een vereenvoudigd model van wat een vloed met rots doet: 560 stappen, elke stap een vloed van een eigen diepte. De bodem zakt in 480 stappen van de rand naar het zand.
- Snelheid volgens de formule van Manning; slijtage evenredig met snelheid tot de macht 2,5. Het hardst aan de bodem, aan de buitenbocht en op vlakken die stroomopwaarts kijken.
- Gesteentelagen hebben een hardheid: zachte lagen slijten ongeveer een derde sneller, harde een kwart trager. Zo ontstaan richels en randen. Scherpe punten slijten sneller, wat de wanden glad houdt.
- Duur: ongeveer 1,9 s op een M1. Met `?erode=` kun je meer vloeden laten lopen.

**Belichting:**
- Het bounce-licht (radiosity) wordt bij het laden gebakken op een grovere kopie (~187.000 punten) met compute shaders en three-mesh-bvh. Per ronde acht stralen per punt; zes rondes voor de bounces, daarna verfijnen tot het licht na ongeveer anderhalve minuut zuiver is. Je kunt al na twee seconden beginnen.
- De zon valt via schaduwstralen door 28 gaten in de spleet op het zand.
- Na elke ronde: uitschieters afkappen en een randbewuste filter. Langs scherpe randen wordt per kom gerekend, zodat licht niet over een graat lekt.
- In de vertex shader worden niveau en richting van het licht gelezen; SSGI per pixel voegt dichtbij licht en schaduw toe zonder dubbel te tellen; TRAA middelt over frames.

**Tests** (dat maakt deze demo bijzonder):
- `npm test` controleert de kloof in Node.
- Straaltests: vanuit elk gat moet licht de bodem halen, en geen plek in de kloof mag dichtgeslibd zijn.
- Een barsttest: geen enkele losse rand mag iets insluiten.
- Ongeveer 1.000 willekeurige standpunten en standpunten langs het pad: nergens mag een zichtbaar stuk wand weggeknipt zijn.
- De lus van de opname moet sluiten (laatste frame wijkt 4,4 % RMS af van het eerste); de geluidsmix moet −16,3 LUFS en −1,5 dBTP halen.

Cijfers: wand 2,02 miljoen driehoeken, stenen 238.000, zandtextuur 8,7 MB.

## Waarom waardevol
- **Kliffen en rotskust** voor EL CARTEL: hier zie je hoe geloofwaardige rots ontstaat uit een paar regels (hardheid per laag, slijtage naar snelheid, bocht en richting) in plaats van uit ruis alleen.
- **Gebakken licht bij het laden** in plaats van grote lightmaps te verschepen: kleine download, toch bounce-licht. Dat past bij [[notities/2026-12-03 Procedural Tokyo lamplichtkaart]] en de gebakken atmosfeer in [[Three.js cinematische technieken]].
- **De tests zijn de echte les.** Een procedurele wereld wordt hier gekeurd met getallen die elk een concrete fout vangen: licht dat niet aankomt, een gat dat dichtzit, een wand die wegvalt, een lus die niet sluit, geluid dat te luid is. Dat is Nathans "klaar is bewijs" voor gegenereerde werelden. En het komt van de maker van three.js, die het met agents bouwde.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor een procedurele kust of rotswand:** lagen met een eigen hardheid, slijtage die van de omgeving afhangt, en een test dat de speler overal door kan en niets zichtbaars wegvalt.
- **Lat voor tests van een gegenereerde wereld:** per soort fout één geautomatiseerde test, zoals hier (bereikbaarheid, zichtbaarheid vanuit ~1.000 standpunten, lichtpaden, geluidsniveau in LUFS). Neem de soorten tests over, niet de code.
- **Let op het budget:** 2 miljoen driehoeken voor één wand is voor een demo, niet voor een open wereld. Het bakken van licht duurt op een M1 al anderhalve minuut; op Nathans hardware moet het gemeten worden.

## Links
- Map dag 19: https://github.com/mrdoob/codevember-2026/tree/main/19
- Demo: https://mrdoob.github.io/codevember-2026/19/
- Hele reeks: https://mrdoob.github.io/codevember-2026/
- X-post: https://x.com/mrdoob/status/2128036578539003929
- Verwant: [[notities/2026-12-03 WorldBench three.js-werelden keuren]], [[notities/2026-12-03 Copernicus DEM hoogtedata]], [[notities/2026-12-03 ProceduralTerrains water wolken en shadercompilatie]], [[Werkwijze visuele QA]]

## Foto's
Geen.

## Onzeker
- De README zegt niet hoe het gemaakt is. Dat Claude en Nano Banana meewerkten, komt alleen uit de hashtags van de post.
- De 970 KB is de bewering uit de post; de mapgrootte heb ik niet nagekeken.
- Alleen de README gelezen, de code niet. Niet gedraaid; werkt alleen met WebGPU.
- Tijden (1,9 s erosie, ~1,5 min bakken) zijn op een M1 gemeten door de maker.
