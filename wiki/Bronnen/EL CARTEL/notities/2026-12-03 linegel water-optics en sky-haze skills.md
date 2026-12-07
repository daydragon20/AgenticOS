---
bron: https://github.com/linegel/threejs-complete-set-of-skill
datum: 2026-12-03
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist
soort: skill (agent-skills voor three.js WebGPU/TSL)
licentie: ISC (LICENSE in de repo en per skill-map)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een pakket van 25 agent-skills voor three.js met WebGPU en TSL. Drie ervan raken thema 7: `threejs-water-optics` (begrensd en kustwater), `threejs-sky-atmosphere-and-haze` (lucht, hoogtemist, aerial perspective) en `threejs-volumetric-clouds`. Elke skill begint met een keuzetabel: welk watermodel of luchtmodel is het goedkoopste dat het gevraagde effect nog echt levert, en wanneer is het ongeldig. Repo aangemaakt juli 2026, laatste push 24-09-2026, 19 sterren, met een demosite op GitHub Pages.

## Waarom waardevol voor EL CARTEL
- De water-skill splitst kustwater op in duidelijke keuzes: statische bodem met lichtdemping, een voorgeschreven golffase langs de kust (een afstandsveld tot de kustlijn), lineaire hoogtevelden, tot ondiep-waterrekenen met droogvallen. Voor een archipel waar je met een watervliegtuig op ondiep water landt, is dat precies de vraag "hoeveel water-simulatie heb ik echt nodig". Het meeste spel kan waarschijnlijk met de goedkoopste twee takken.
- Er is een referentie voor ondiep water: Beer-Lambert-demping, Fresnel en breking, caustics, schuim en natte zandranden, elk als apart stuk.
- De sky-skill zegt expliciet: voor een regionale lucht met afstands- en hoogtemist volstaat `SkyMesh` plus TSL-mist; de duurdere Hillaire- of Bruneton-varianten pas als de zon en camera dat vragen. Dat is een goede vloer voor zwakke laptops.
- Het is een aanvulling op de al goedgekeurde `web-ocean` (open zee, FFT) en takram-wolken: dit gaat over de kust en de keuze ertussen, niet over nog een oceaan.

## Hoe te gebruiken
ISC: lezen, overnemen en aanpassen mag, ook commercieel, met de copyrightregel erbij. Gebruik het als beslisboom en meetlat voor de waterbouwer, niet als kant-en-klaar water. Laat een bouwer de tabel in §1 van de water-skill invullen voor EL CARTEL (welke observaties, welk budget) voor hij water bouwt.

## Links
- Repo: https://github.com/linegel/threejs-complete-set-of-skill
- Skills: `skills/threejs-water-optics/` (met `references/coastal-water-system.md`), `skills/threejs-sky-atmosphere-and-haze/`, `skills/threejs-volumetric-clouds/`
- Demo's: https://linegel.github.io/threejs-complete-set-of-skill/ (o.a. water-integration-surface, sky-atmosphere-haze-demo)

## Onzeker
- Alles is WebGPU/TSL. Een terugval naar WebGL staat in een aparte skill die alleen op uitdrukkelijk verzoek ingaat; voor schoollaptops zonder goede WebGPU is dat een echte beperking (zie ook de notitie over WebGPURenderer die trager is op veel meshes).
- De tekst is zwaar en formeel ("eigenaar per toestand", acceptatiepoorten); een bouwer kan erin verdrinken. Alleen de relevante kopjes lezen, zoals de skill zelf zegt.
- Demo's niet zelf gedraaid of gemeten; geen fps-cijfers op zwakke hardware gezien.
- Kleine repo (19 sterren), twee maanden geen push; onduidelijk of het onderhouden blijft.
