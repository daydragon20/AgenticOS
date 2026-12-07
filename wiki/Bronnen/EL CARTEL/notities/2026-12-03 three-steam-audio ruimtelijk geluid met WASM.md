---
bron: https://github.com/kwaa/three-steam-audio
datum: 2026-12-03
thema: 12 Geluid
soort: bibliotheek (beta)
licentie: Apache-2.0 (LICENSE-bestand aanwezig); de onderliggende Steam Audio van Valve is ook Apache-2.0
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
three-steam-audio brengt Valves Steam Audio, gecompileerd naar WebAssembly, naar three.js (en react-three-fiber). Het draait in een AudioWorklet en doet: HRTF-binauraal geluid, afstandsdemping, luchtabsorptie (verre geluiden worden doffer), richtingsgevoeligheid, afscherming van geluid door gebouwen en terrein via stralen tegen je meshes, materialen met eigen dempingswaarden, en reflecties en galm via een parametrisch effect dat in een aparte worker rekent. Er is een documentatiesite, voorbeelden en een openbaar plan.

## Waarom waardevol voor EL CARTEL
- Het is de enige gevonden bibliotheek die in de browser doet wat Steam Audio in grote engines doet. Voor EL CARTEL: een motor die achter een berg of gebouw dof wordt, een geluid dat bij afstand hoogfrequent verliest, een hangaar die anders klinkt dan open lucht.
- Past op de wens dat geluid meetbaar goed is, niet "de PannerNode erop gooien". Deze bibliotheek is de lat voor wat ruimtelijk geluid in een browser kan, ook als EL CARTEL maar een deel gebruikt (bijvoorbeeld alleen afscherming en luchtabsorptie).
- Heeft een controlefunctie voor mogelijkheden (`detectCapabilities()`), dus een nette terugval is mogelijk.

## Hoe te gebruiken
Apache-2.0: gebruiken mag met behoud van licentie en vermelding; "Steam" is een handelsmerk van Valve. Eerst een korte proef met één bron en één bergmesh, en meten wat de AudioWorklet en de stralen kosten op een zwakke laptop. Het is een meetlat voor ruimtelijk geluid, geen eis om dit te gebruiken.

## Links
- Repo: https://github.com/kwaa/three-steam-audio
- Docs: https://three-steam-audio.pages.dev
- Steam Audio (Valve): https://github.com/ValveSoftware/steam-audio

## Onzeker
- Correctie op de bewering van de zoeker: cross-origin isolation (COOP/COEP) is niet verplicht maar aanbevolen. Zonder die headers valt de bibliotheek terug op postMessage voor besturingsupdates (docs, "Getting Started").
- Jong en klein: gemaakt in juni 2026, drie bètaversies, laatste release v0.1.0-beta.3 op 10 augustus 2026, 7 sterren, één auteur. Geen enkele meting van CPU-kosten of geheugengebruik gevonden.
- Convolutie- en hybride reflecties worden niet ondersteund; alleen het parametrische effect.
- Het bouwen uit bron vraagt Nix en emscripten; de npm-installatie zou dat overslaan, maar de grootte van het WASM-bestand heb ik niet gemeten.
- Of het met een vliegtuigmotor op hoge snelheid goed klinkt (Doppler, snelle bronnen), is niet getest; de docs noemen daar niets over.
