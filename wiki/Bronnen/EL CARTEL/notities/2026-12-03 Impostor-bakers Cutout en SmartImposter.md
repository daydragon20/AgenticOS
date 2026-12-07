---
bron: https://github.com/JiltedValkyrie/cutout
aanvulling: https://github.com/SamG-Coder/SmartImposter-WebGPU (demo https://samg-coder.github.io/SmartImposter-WebGPU/)
vondst: https://x.com/JiltedValkyrie/status/2128309677792358501; https://x.com/SamGCoder/status/2128416772558831656
datum: 2026-12-03
thema: 4 Realistische mensen en menigtes op het web (en vegetatie op afstand)
soort: tool (impostor-bakker) + techniek (meetlat voor bossen op afstand)
licentie: Cutout MIT (met NOTICE); SmartImposter-code MIT, de Megascans-plantdata in het pakket valt er niet onder
commercieel: ja voor de code; de Megascans-data niet zonder eigen licentie
tags: [el-cartel, bron]
---

# Impostor-bakers: Cutout en SmartImposter

## Wat het is
Twee vondsten van dezelfde dag, allebei over impostors: een ver object wordt vervangen door een plat beeld uit de juiste hoek.

**Cutout** (Jilted Valkyrie, VFX-engineer, MIT). Een klein Python-commando (numpy en Pillow) dat een mesh rondom fotografeert en de beelden in een RGBA-atlas (PNG) zet. Je kiest de hoeken met `rings`: per ring een hoogte en een aantal beelden. Het voorbeeld met een hele bol geeft 58 beelden: in een atlas van 512 × 512 is dat 64 px per beeld. Er komen ook een `.kit.json` uit (kijkrichting en plaats van elk beeld), een `.report.json` met statistieken en een OBJ ter controle.
- Er zit **geen shader** bij. De engine moet zelf het juiste beeld kiezen (vast, rond één as, naar de camera, of volgens de kijkrichting).
- Geen octahedrale indeling, geen glTF-export, geen mipmaps en geen compressie.
- 1 commit, 8 sterren: vers en klein.

**SmartImposter-WebGPU** (SamG, MIT). Geen three.js maar Rust met `wgpu`, gecompileerd naar WebAssembly. Een bos van miljoenen bomen, met per afstand een andere techniek:
- tot 50 m: echte meshes;
- tot een kruin van 2 px: een impostor die in de fragment-shader door **gebakken diepte uit 144 kijkhoeken per boom** marcheert;
- kleiner dan 2 px: punten, getekend met een compute-shader;
- zonneschaduw via een 2,5D-raster, en één tijdelijke pass (TAA bij beweging).

Surfels en Gaussian splats zijn geprobeerd en verloren. Eigen meting op 1920 × 1080 met een RTX 5080 (Edge 158): ~1 miljoen bomen haalt 82 fps in het zwaarste beeld, ~16 miljoen haalt 61 fps.

## Waarom waardevol voor EL CARTEL
- De eilanden willen duizenden palmen en struiken tot aan de horizon, gezien vanuit een vliegtuig. Impostors zijn daar de grootste winst. Deze map heeft al twee three.js-varianten (three.ez octahedral-impostor en Horde). Cutout is een bakker zonder runtime; SmartImposter toont hoe ver je kunt gaan.
- SmartImposter is vooral een **meetlat**: afstanden per techniek (50 m, 2 px), 144 hoeken met diepte in plaats van een plat beeld, en eerlijke cijfers per aantal bomen. Het toont ook dat punten onder 2 px goedkoper zijn dan impostors.
- Cutout laat zien hoe klein een bakker kan zijn. Dat is handig om een atlas te maken van een palm uit Blender.

## Hoe te gebruiken (een lat, nooit namaken)
- Lat voor een eigen vegetatie-LOD: hoeveel bomen zichtbaar bij 60 fps op Nathans 1080 Ti en op een zwakke laptop, met de afstandsgrenzen per techniek uitgeschreven zoals SmartImposter doet.
- Een proef met Cutout: één palm uit Blender bakken en dan in three.js met het materiaal van three.ez tonen. Kijk naar de overgang tussen mesh en impostor bij laag zonlicht. Het idee lenen mag (MIT, met de copyright-regel en de NOTICE); de Megascans-bomen uit SmartImposter niet.
- SmartImposter is WebGPU in Rust: de architectuur lezen, de code niet overzetten naar three.js.
- Niets uitgevoerd of geïnstalleerd.

## Links
- Cutout: https://github.com/JiltedValkyrie/cutout
- SmartImposter-code: https://github.com/SamG-Coder/SmartImposter-WebGPU
- SmartImposter-demo (WebGPU nodig): https://samg-coder.github.io/SmartImposter-WebGPU/
- Posts: https://x.com/JiltedValkyrie/status/2128309677792358501 en https://x.com/SamGCoder/status/2128416772558831656
- Verwant: [[notities/2026-12-03 three.ez octahedral-impostor]], [[notities/2026-12-03 Horde octahedral impostor crowd]], [[notities/2026-12-03 EZ-Tree procedurele bomen met LOD]], [[notities/2026-12-02 InstancedMesh2 instanced-mesh]]

## Foto's
Geen.

## Onzeker
- De demo's en video's heb ik niet bekeken, en niets gedraaid.
- Cutout: de datum van de enige commit staat niet op de pagina. Werkt het op Windows? Zeer waarschijnlijk (gewoon Python), maar niet getest.
- SmartImposter: alleen eigen metingen op één snelle GPU; het "verschil met de ray-traced referentie" (11,41 niveaus) is een eigen maat. Hoe het op mobiel of op een 1080 Ti loopt, staat er niet. 3 sterren.
- Of 64 px per beeld scherp genoeg is voor een palm die je vanuit een laag vliegend vliegtuig ziet, is niet getest.
