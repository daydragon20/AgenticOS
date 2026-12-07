---
bron: https://x.com/OdinLovis/status/2128258505010462997
aanvulling: https://x.com/OdinLovis/status/2127503576696287687; demo https://low-sun-five.vercel.app/
datum: 2026-12-03
thema: 5 Prestaties in de browser (mobiel)
soort: techniek (meetlat; geen broncode)
licentie: geen code gepubliceerd; demo en posts alleen bekijken
commercieel: n.v.t. (alleen het idee)
tags: [el-cartel, bron]
---

# Low Sun: 60 fps op een iPhone met instancing en SDF

## Wat het is
Low Sun is een browsergame van Lovis Odin (technical artist bij fal.ai): rijden op een open weg, met als doel de grootste crash. Gemaakt met Claude en fal, volgens de maker. In de tweede post legt hij uit hoe het 60 fps haalt op een iPhone:
- rauwe WebGL2 met eigen shaders, geen engine;
- één box-mesh die ~5.900 keer getekend wordt, in **één instanced draw call** (de hele wereld);
- verkeersauto's als signed distance functions, geraymarched in de shader met hoogstens 64 stappen;
- alleen de **18 dichtste auto's** worden geraymarched; verder weg is een auto 3 instanced boxen;
- de auto van de speler is één mesh van 133k driehoeken, die live in de vertex-shader deukt.

Zijn samenvatting: minder data, meer rekenwerk.

## Waarom waardevol voor EL CARTEL
- Het is een harde lat voor mobiel: een hele rijwereld in één draw call. In deze map staat al dat draw calls de grote kost zijn (Codrops: van 1.421 naar 25).
- LOD op aantal in plaats van op afstand alleen: de N dichtste krijgen de dure weergave, de rest een goedkope. Dat werkt ook voor verkeer, boten in een haven of NPC's.
- Schade in de vertex-shader, zonder nieuwe geometrie, is een goedkope weg naar deuken na een crash. Dat sluit aan bij de crash-notities hieronder.

## Hoe te gebruiken (een lat, nooit namaken)
- Lat: tel de draw calls van één EL CARTEL-scène op een gsm, en kijk welk deel in instancing kan (gebouwen, rotsen, verkeer). Meet met stats-gl vóór en na.
- Proef voor verkeer: een budget van N dure voertuigen dicht bij de speler, de rest als goedkope instances. Meet fps met en zonder.
- EL CARTEL gebruikt three.js, geen rauwe WebGL2. Neem het principe over, niet de aanpak zonder engine.
- Er is geen code, dus niets over te nemen.

## Links
- Uitleg: https://x.com/OdinLovis/status/2128258505010462997
- Eerste post: https://x.com/OdinLovis/status/2127503576696287687
- Demo: https://low-sun-five.vercel.app/
- Verwant: [[notities/2026-12-02 Codrops Sixty Frames for the Record]], [[notities/2026-12-02 InstancedMesh2 instanced-mesh]], [[notities/2026-12-02 Speedmaxxing crash en replay]], [[notities/2026-12-03 Dagor War Thunder voertuigschade]], [[notities/2026-12-03 stats-gl GPU-tijd meten]]

## Foto's
Geen.

## Onzeker
- De 60 fps op een iPhone is de bewering van de maker. Welk iPhone-model, staat er niet bij; ik heb de demo niet op een toestel gemeten.
- De demopagina toont alleen een titel en een score, zonder credits of uitleg. De video's heb ik niet bekeken.
- Dat het gemaakt is "met Claude en fal" zegt niet hoeveel hij zelf schreef. De maker werkt bij fal.ai.
- SDF-raymarching per auto kost veel per pixel. Op een groot scherm met veel auto's dichtbij kan dat omslaan; daarom het plafond van 18.
