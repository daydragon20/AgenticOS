---
bron: https://github.com/takram-design-engineering/three-geospatial/tree/main/packages/atmosphere
datum: 2026-12-04
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist in real-time
soort: bibliotheek
licentie: MIT (LICENSE in packages/atmosphere en package.json, Copyright 2024 Shota Matsuda)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
`@takram/three-atmosphere` (versie 0.19.1) is een three.js-implementatie van Bruneton's vooraf berekende atmosferische verstrooiing: een fysisch juiste hemel, zon- en hemellicht, en een `AerialPerspective`-effect dat verre voorwerpen laat vervagen in de blauwe lucht. Het zit in dezelfde repo als de al geziene wolkenbibliotheek (three-geospatial, 1.805 sterren, MIT, laatste code-commit in dit pakket 27-05-2026), maar het is een apart pakket met een eigen taak.

## Waarom waardevol voor EL CARTEL
- Luchtperspectief is wat een archipel vanuit de cockpit groot doet lijken: eilanden op 20 km moeten blauwer en vager zijn dan die op 2 km. Dit pakket doet dat fysisch, afhankelijk van zonnestand en hoogte, in plaats van met een vaste `scene.fog`.
- Drie belichtingswijzen, elk met een eerlijke afweging: alles in nabewerking (goed voor grote schaal, alleen Lambert), gewone three.js-lichten met `SunDirectionalLight` en `SkyLightProbe` (werkt met standaardmaterialen en schaduwen), of gemengd met een masker.
- Er is een apart WebGPU/TSL-pad (`@takram/three-atmosphere/webgpu`, three ≥ 0.182) dat de meervoudige verstrooiing met Hillaire's LUT berekent en tussen camera en voorwerp raymarcht om precisiefouten weg te werken. In de Storybook staan o.a. verhalen "cruising altitude" en "non-geospatial", precies onze situatie.
- Draait zonder React: React/R3F zijn optionele peer-afhankelijkheden, de README verwijst naar een vanilla-voorbeeld. De WebGL-versie vraagt wel het `postprocessing`-pakket.
- De LUT-texturen (transmissie, verstrooiing, irradiantie, ook als `.bin`) staan mee in `assets/` onder dezelfde MIT-licentie, of je genereert ze bij het laden met `PrecomputedTexturesGenerator`.
- De zonrichting volgt uit een datum: een dag-nachtcyclus is dan één parameter.

## Hoe te gebruiken
MIT: mag in het spel, met behoud van de copyrightregel. Eerst als meetlat: één eiland met en zonder `AerialPerspective` vanop 1.000 m naast elkaar leggen en op een zwakke laptop meten. Let op: de referentiekader is vast ECEF (aardgecentreerd); voor een spelwereld rond de oorsprong zet je `worldToECEFMatrix` (de README toont hoe met `Ellipsoid.WGS84.getNorthUpEastFrame`). Kijk ook naar de bestaande wolkennotitie: beide pakketten zijn bedoeld om samen te werken. De oorspronkelijke C++/GLSL-referentie van Bruneton (BSD-3) is alleen achtergrond.

## Links
- Pakket: https://github.com/takram-design-engineering/three-geospatial/tree/main/packages/atmosphere
- WebGPU-documentatie: https://github.com/takram-design-engineering/three-geospatial/blob/main/packages/atmosphere/WEBGPU.md
- Storybook (WebGL): https://takram-design-engineering.github.io/three-geospatial/?path=/story/atmosphere-atmosphere--basic
- Storybook (WebGPU): https://takram-design-engineering.github.io/three-geospatial-webgpu/
- npm: https://www.npmjs.com/package/@takram/three-atmosphere
- Oorspronkelijke methode: https://github.com/ebruneton/precomputed_atmospheric_scattering
- Verwant: [[notities/2026-12-02 takram three-clouds volumetrische wolken]]

## Onzeker
- Geen prestatiecijfers in de README van dit pakket; de kosten van `AerialPerspective` op een zwakke laptop zijn niet gemeten.
- De WebGPU-versie heet zelf nog "work in progress"; de WebGL-architectuur gaat later in het archief.
- De nabewerkingsbelichting ondersteunt geen transparantie (water!) in de gemengde modus; hoe dat samengaat met onze oceaan moet een proef uitwijzen.
- Storybook-demo's niet zelf gedraaid.

## Aanvulling 2026-12-05: sterren en maan zitten er al in
Nagekeken in de broncode van `packages/atmosphere`:
- **Sterren:** het pakket levert `assets/stars.bin` mee: richting, magnitude en kleur (zwarte straler) van de 9.096 sterren uit de Yale Bright Star Catalog v5, ruwweg alles wat je met het blote oog ziet. In WebGPU zet je ze aan met `skyNode.showStars = true`; de WebGL-versie heeft een `Stars`-component. Een grotere catalogus is voor een hemel vanaf de grond niet nodig.
- **Maan:** `getMoonDirectionECI(datum)` en `getSunDirectionECI(datum)` (via de bibliotheek `astronomy-engine`) en in WebGPU een `MoonNode` met eigen kleur- en reliëftextuur, belicht door de zon. Daardoor ontstaat de maanfase vanzelf. Laatste wijziging aan `MoonNode` 14-05-2026.
- **HYG (afgewezen als dubbel, 2026-12-05):** de HYG-sterrencatalogus v4.4 (juli 2026, ~120.000 sterren, CC BY-SA 4.0) staat nu op https://codeberg.org/astronexus/hyg (de GitHub-repo is gearchiveerd). Download zonder account, maar het bestand is 13,6 MB gzip, en voor het blote oog (magnitude < 6,5) heb je alleen het deel nodig dat al in `stars.bin` zit. ShareAlike zou bovendien de afgeleide databestanden raken. Alleen gebruiken als het spel ooit sternamen of een telescoop nodig heeft.
- Voor tijden (zonsondergang, schemering, maanopkomst) en de maanfase als getal: [[notities/2026-12-05 suncalc zon- en maantijden voor de spelklok]]. Voor de belichting tussen dag en nacht: [[notities/2026-12-05 bruop auto-exposure met luminantie-histogram]].
