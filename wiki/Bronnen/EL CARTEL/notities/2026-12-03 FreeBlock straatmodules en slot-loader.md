---
bron: https://github.com/ZeshenTian/freeblock
aanvulling: https://x.com/zeshen_tian/status/2128481883822698592 ; https://raw.githubusercontent.com/ZeshenTian/freeblock/main/docs/SLOTS.md
datum: 2026-12-03
thema: modulair bouwen van een stadsblok in three.js (GLB-modules in slots)
soort: open-source repo (dag 1 en 2 van 30), patroon voor modulair bouwen
licentie: MIT voor code, docs, skills en de .glb-modellen van dag 1 en 2 (zo staat het in de README)
commercieel: ja volgens de README, maar de herkomst van de modellen is niet aangetoond
tags: [el-cartel, bron]
---

# FreeBlock: een straat met slots waarin je winkelmodules (GLB) zet

## Wat het is
FreeBlock is een open-source 3D-straatblok in de browser van @zeshen_tian. Elke dag komt er een onderdeel bij, gepland voor 30 dagen. Dag 1 en 2 staan er. De repo heeft 2 sterren en 15 commits.
- **Dag 1:** vier `.glb`-modules, een browserviewer in three.js en een AI-skill (`web-3d-world`).
- **Dag 2 (v0.1.5):** een werkbank waar je winkels in "slots" wisselt, GLB's erin sleept die zichzelf passend maken, en een losse loader.
- **De loader** staat in `client/world/slot-loader.js`: een klasse `StreetSlotLoader` met onder andere `loadBaseStreet()`, `mountModule(slotId, bron)`, `unmountSlot()`, `setSlotTransform()` en `exportManifest()`. De spec staat in `docs/SLOTS.md`.
- **`street-slots.json`** hoort bij de basisstraat (`mod_base_street.glb`) en beschrijft elk slot. Per slot de id, de kant van de straat, de positie, de draaiing rond Y (meestal plus of min 90 graden), de afmetingen (breedte, diepte, hoogte in meter), de proxy-knopen die vervangen worden en de standaardmodule. Het bestand zelf stond niet in de lijst op de repopagina; de beschrijving komt uit de docs. De aanpassingen per slot zijn `rotYDeg`, `offsetX`, `offsetZ` en `scaleMultiplier`.
- **Inpassen:** de functie `autoFitToSlot` neemt de omhullende doos van het model, zet het op de grond (laagste punt op 0), centreert het in X en schaalt het gelijkmatig tot het in breedte x diepte x hoogte past. Coördinaten: glTF, +Y omhoog, meters, de oorsprong in het midden van de drempel aan de gevel.

## Waarom waardevol
EL CARTEL wil bouwen op tropische eilanden. Het slotpatroon is een nette, kleine oplossing voor een echt probleem: modules van verschillende makers (of van de Blender-pijplijn) laten passen zonder ze met de hand te verschuiven.
- Een slot is een afgesproken doos met een oorsprong. Dat is dezelfde gedachte als een pivot-afspraak voor gevels, steigers, hutten en havenhuisjes.
- De manifest-export (`exportManifest`) zet de uitkomst van het uitlijnen in een JSON die je kunt bewaren. Dat is bruikbaar als "bewijs" dat een module past.
- Geheugen netjes opruimen bij het wisselen (`unmountSlot` en `dispose`) is iets wat veel eerste bouwsels vergeten.

## Hoe te gebruiken (een lat, nooit namaken)
Niets installeren of draaien vanuit deze notitie.
1. Leg de slotafspraak naast de pivot- en afmetingsregels van de assets uit de Blender-pijplijn van EL CARTEL. Ontbreekt er een afspraak (oorsprong, richting van de straatkant, eenheid), dan is dit de lat om die te schrijven.
2. Neem de gedachte over, niet de code of de straat: een basisscène met benoemde openingen en een JSON die vastlegt wat erin hoort.
3. Voor bouwen in het spel (spelers plaatsen gebouwen) geeft het patroon een idee voor snappen aan plekken. Of dat past bij het bouwsysteem van EL CARTEL moet het spel zelf bepalen.
4. De modellen van FreeBlock niet in het spel gebruiken zolang de herkomst onbekend is (zie Onzeker).

## Links
- Repo: https://github.com/ZeshenTian/freeblock
- Slotspecificatie: https://raw.githubusercontent.com/ZeshenTian/freeblock/main/docs/SLOTS.md
- Bericht: https://x.com/zeshen_tian/status/2128481883822698592
- Verwant: [[2026-12-03 threejs-devtools-mcp]]

## Foto's
Geen beeld gemeld.

## Onzeker
- **Rijden is nog niet af.** De intro zegt dat je over de avenue rijdt, maar de roadmap zet het voertuig en het verkeer op dag 8. Dat is gepland, niet gebouwd.
- **AI-burgers:** de README noemt "Zero API Keys Needed" voor dag 2. Welke AI-dienst voor de karakters komt, staat niet; stem is gepland voor dag 16.
- **Herkomst van de modellen:** de maker noemt het "100% original", zonder bewijs. `ASSETS.md` werd genoemd maar niet gelezen. De map `public/worlds/assets/mercer` heeft geen vermelde maker. MIT op een bestand zegt niets over wie het gemaakt heeft of of het uit AI komt.
- **WebGPU en WebGL:** WebGPU is de hoofdweg. Met `?backend=webgl2` kan een WebGL2-terugval getest worden; of die goed werkt is niet geprobeerd.
- De repo is nog heel jong en kan veranderen; een dag later kan het anders zijn.
- Het volledige `street-slots.json` en de code van `slot-loader.js` heb ik niet gelezen, alleen de docs.
