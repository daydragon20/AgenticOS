---
bron: https://app.cinevva.com/blog/2026-05-08-open-world-browser-part-23-avatars-and-voice
datum: 2026-12-04
bron-datum: 2026-05-08 (deel 23 van een reeks van 29, door Oleg Sidorkin, Cinevva)
thema: 4 Realistische mensen en menigtes op het web
soort: voorbeeld (devlog met demo, three.js WebGPU/TSL)
licentie: geen softwarelicentie; de pagina meldt alleen copyright van Cinevva (alle rechten voorbehouden)
commercieel: nee (niets overnemen; alleen lezen als meetlat)
tags: [el-cartel, bron]
---

## Wat het is
Een devlog uit de Cinevva-reeks "open wereld in de browser" over vijftig en meer geanimeerde figuren tegelijk in three.js met de WebGPU-renderer. Elke figuur houdt een eigen animatiemixer, maar zonder eigen skinned mesh in de scène: een "virtueel skelet" schrijft per frame zijn botmatrices in één gedeelde opslagbuffer (60 figuren x 100 botten x mat4 = 384 KB), en per stuk geometrie tekent één `InstancedMesh` met een TSL-shader de hele menigte, met de skinning in de vertex-shader. Het tweede deel gaat over ruimtelijke spraak (WebRTC, HRTF-panner, RNNoise).

## Waarom waardevol voor EL CARTEL
- Nieuw ten opzichte van de bestaande notities (animatietextuur in Render-Crowd-Of-Animated-Characters en threeSBML, impostors in Horde): hier zijn de animaties niet vooraf gebakken. Elke figuur kan dus live een eigen toestand en overgang hebben, wat telt voor mensen dichtbij op een vliegveld of kade, terwijl de draw calls toch per geometriestuk één blijven.
- Er staan meetbare getallen bij: vóór de batch kostte 50 figuren ongeveer 13 ms JavaScript per frame; het nieuwe budget start bij een ijkmeting in rust en groeit met 0,06 ms per figuur. Dat is een bruikbare lat voor een eigen menigtepoort.
- Concrete WebGPU-valkuilen die een bouwer een middag kosten: `skinIndex`/`skinWeight` hernoemen zodat three.js geen eigen skinning-node invoegt; lege `morphAttributes` wissen tegen een WGSL-fout; een eerdere omweg faalde in Safari ("vertex buffer is not big enough").

## Hoe te gebruiken
Alleen als meetlat en als lijst valkuilen: geen licentie, dus geen code of tekst overnemen. De techniek zelf (botmatrices in een opslagbuffer, skinning in TSL) is algemeen en mag zelf opnieuw bedacht worden. Het spraakdeel is voor EL CARTEL alleen van belang als er ooit multiplayer komt. Niets gedownload of uitgevoerd.

## Links
- De post: https://app.cinevva.com/blog/2026-05-08-open-world-browser-part-23-avatars-and-voice
- Demo menigte (spike 45): https://app.cinevva.com/spikes/45-avatar-network-sync/
- Overzicht van de reeks: https://app.cinevva.com/blog/2026-02-25-open-world-browser-series-guide

## Onzeker
- Geen fps en geen hardware behalve "lokale Mac"; de 0,06 ms per figuur is een budgetregel, niet een gemeten kost op een zwakke laptop.
- De bronpagina van spike 45 toonde bij ophalen geen code (waarschijnlijk via JavaScript geladen); niet gecontroleerd welke three.js-versie gebruikt is.
- Bij meer dan 60 figuren of figuren met veel botten groeit de buffer en de CPU-kost van de mixers lineair; hoe ver dat schaalt, meldt de post niet. Voor een menigte van honderden blijft een gebakken animatietextuur of impostor waarschijnlijk nodig.
