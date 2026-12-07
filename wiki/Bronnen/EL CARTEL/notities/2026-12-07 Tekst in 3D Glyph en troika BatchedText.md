---
bron: https://github.com/pmndrs/text
datum: 2026-12-07
thema: 1 kaart
soort: bibliotheken, vergelijking (pmndrs Glyph en troika-three-text met BatchedText)
licentie: beide MIT (LICENSE-bestanden en GitHub-gegevens gelezen)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Twee manieren om veel tekst in een three.js-wereld te zetten (havennamen, eilandnamen, labels op de kaart, borden), met als vraag: hoeveel draw calls kost een label?

1. **pmndrs Glyph** (`@pmndrs/glyph`, repo pmndrs/text, 419 sterren, aangemaakt 22-07-2026, commits tot 06-12-2026). Een tekstmotor met Rust/Wasm-opmaak (HarfRust), lettertypen die vooraf in een `.font.glb` worden gebakken (bitmap, MSDF of Slug-vectoren), en gegroepeerd tekenen. Draait op three.js `WebGPURenderer` (WebGPU en de WebGL2-terugval); de klassieke `WebGLRenderer` wordt expliciet niet ondersteund. Staat zelf als "pre-release".
2. **troika-three-text** (repo protectwise/troika, 2010 sterren, versie 0.54.0, 6,27 miljoen downloads in de week 30-11 tot 06-12-2026, commits in november 2026). Standaard SDF-tekst met een eigen worker. Standaard is elke `Text` een eigen mesh en dus een eigen draw call. Maar de broncode heeft sinds oktober 2024 `BatchedText` (`src/BatchedText.js`, gemarkeerd `@experimental`): voeg `Text`-objecten toe als kinderen, ze worden samen in één draw call getekend, via een datatexture van 32 floats per lid.

## Waarom waardevol voor EL CARTEL
- De zorg uit het three.js-forum klopt voor gewoon gebruik: bij 100+ aparte `Text`-objecten zijn er 100+ draw calls (thread 90287, 11-03-2026; thread 72117, 29-09-2024, waar met N exemplaren ook N draw calls kwamen). Het antwoord bestaat al in troika: `BatchedText`. In de README van troika-three-text staat het niet (0 treffers voor "batch"), maar de broncode, een test (`__tests__/BatchedText.test.js`) en een voorbeeld (`troika-examples/text-batched`) staan er, en er zijn reparaties op 02-11-2026 (leden met `visible=false` verbergen) en 28-11-2026 (glyphkleuren behouden).
- Glyph meet zelf: in zijn eigen testverslag (draft, 22-11-2026, Apple M4, headless Chrome met WebGPU) kost een volledig beeld 2,95 tot 3,96 ms (mediaan per stap, inclusief opnieuw indelen na een breedteverandering) bij een alinea van 14.850 tot 21.600 tekens, met 2 tot 3 draw calls. Dat is de gewenste orde van grootte: duizenden tekens, enkele draws. Het zegt niets over duizenden losse kleine labels.
- Beide hebben iets wat de ander mist: Glyph geeft per teken positie en afmetingen (`glyphs()`, `measure()`), contouren van tekens, uitlijning rond vormen en een nette plaatsing van veel stijlen; troika werkt met de klassieke renderer en een grote gebruikersbasis.
- Past bij de kaart: labels moeten bij uitzoomen verdwijnen of samenvallen (zie Mapbox-labelplaatsing en supercluster): de tekstbibliotheek tekent, de plaatsing blijft ons eigen werk.

## Hoe te gebruiken
Beide MIT. Gebruik als vergelijking: één testscène met 200 korte labels van drie tot twaalf tekens (een eilandnaam), drie varianten: losse troika-`Text`, troika-`BatchedText`, Glyph met één `TextGroup`. Meet draw calls (Chrome-DevTools of stats-gl), CPU-tijd voor het bijwerken van tien labels per seconde, en de laadtijd van het lettertype. De keuze hangt af van de renderer: staat EL CARTEL op `WebGPURenderer`, dan valt troika nu af (zie Onzeker) en is Glyph de kandidaat; blijft het op `WebGLRenderer`, dan is troika-`BatchedText` de enige van de twee.

## Links
- Glyph: https://github.com/pmndrs/text (README, `benches/`, `.agents/docs/planning/benchmark-main-vs-0.2.0-2026-11-22.md`)
- troika: https://github.com/protectwise/troika, docs https://protectwise.github.io/troika/troika-three-text/, bron https://github.com/protectwise/troika/blob/main/packages/troika-three-text/src/BatchedText.js
- Forum: https://discourse.threejs.org/t/90287 en https://discourse.threejs.org/t/72117
- Verwant: [[2026-12-04 Mapbox labelplaatsing met kandidaatposities]], [[2026-12-03 supercluster kaartpunten per zoomniveau]], [[2026-12-03 Xbox richtlijn 102 contrast voor HUD en minimap]], [[2026-12-03 three.js ClusteredLighting addon]]

## Onzeker
- Glyph is pre-release: de stabiele npm-versie is 0.1.0 (3.771 downloads in de week), 0.2.0 bestaat alleen als canary (06-12-2026) en wordt in de README al als de bedoelde stand beschreven. Het gaat sneller dan ik kan bijhouden; de API kan nog veranderen. Het geciteerde testverslag staat als "draft" en is door een AI-agent geschreven; niet door mij herhaald.
- `TextGroup` maakt in 0.2 standaard een batchgrens per groep (meer draws dan in 0.1); met `batching="shared"` kom je terug op het oude gedrag. De werkelijke kosten per label zijn niet gemeten.
- troika-`BatchedText`: `@experimental`, vereist WebGL2 of float-textures, en troika ondersteunt `WebGPURenderer` nog niet: PR #393 ("WebGPURenderer support", 28-09-2026) staat open; oudere issues (#264, #338) zijn gesloten als duplicaat en #359 (TSL) staat open.
- Geen eigen metingen gedaan; ook de kwaliteit bij kleine tekens op een lage resolutie is niet bekeken (SDF en MSDF zijn bij kleine formaten zwakker dan een bitmap-lettertype).
- three-msdf-text (6 sterren) is niet opgenomen; geen metingen of gebruik gevonden.
