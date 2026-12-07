---
bron: https://www.intel.com/content/www/us/en/support/articles/000102979/graphics.html
datum: 2026-12-03
thema: 9 Prestaties op zwakke laptops
soort: probleemmelding (supportartikel van de fabrikant, laatst nagekeken 02-07-2026)
licentie: supportpagina van Intel, geen open licentie; alleen de feiten gebruiken
commercieel: ja (feiten; geen tekst overnemen)
tags: [el-cartel, bron]
---

## Wat het is
Intel erkent een bekend probleem: een geldige, eenvoudige WebGPU-toepassing die *indirect draw calls* gebruikt, laat de geïntegreerde Iris Xe- en UHD 770-GPU hangen op Windows 11. De driver kan geen command allocator aanmaken en het apparaat valt weg (DXGI_ERROR_DEVICE_REMOVED). Er is geen oplossing of vaste driverversie; Intel zegt later terug te kijken. Het artikel noemt ook 27 verwante producten, waaronder oudere UHD- en Iris Plus-chips.

## Waarom waardevol voor EL CARTEL
- Iris Xe is zowat de standaard-GPU van een school- of kantoorlaptop: precies ons zwakste doelapparaat. Een spel dat daar vastloopt, verliest die speler meteen.
- In three.js is indirect tekenen opt-in: de WebGPU-backend roept `drawIndirect`/`drawIndexedIndirect` alleen aan als een geometrie een indirect-buffer krijgt (`BufferGeometry.setIndirect`; voorbeelden `webgpu_struct_drawindirect` en de meshlet-pijplijn). Het risico ontstaat dus pas als wij GPU-culling of meshlets met indirect tekenen inbouwen, bijvoorbeeld voor vegetatie of verre eilanden.
- Een verloren apparaat moet het spel opvangen (`device.lost`) en terugvallen, anders ziet de speler een bevroren beeld.

## Hoe te gebruiken
Als regel en test: gebruik geen indirect tekenen zonder schakelaar; detecteer een Intel-iGPU (adapterinfo) en val daar terug op gewoon instancing of WebGL; vang `device.lost` op met een melding en herstart van de renderer. Test elke nieuwe GPU-techniek op een echte Iris Xe-laptop voor ze standaard aangaat.

## Links
- Intel-artikel 000102979: https://www.intel.com/content/www/us/en/support/articles/000102979/graphics.html
- three.js WebGPU-backend (indirect-aanroepen): https://github.com/mrdoob/three.js/blob/dev/src/renderers/webgpu/WebGPUBackend.js
- Verwant: [[2026-12-03 WebGPURenderer trager bij veel meshes]]

## Onzeker
- Het artikel noemt geen browser en geen driverversie; of Chrome/Dawn er intussen een omweg voor heeft, heb ik niet gevonden.
- Titel zegt "UHD 700", de tekst zegt "UHD770": welke UHD-chips precies geraakt worden, is onduidelijk.
- Niet zelf nagebootst; of het ook bij three.js' eigen indirect-pad hangt, is onbevestigd.
