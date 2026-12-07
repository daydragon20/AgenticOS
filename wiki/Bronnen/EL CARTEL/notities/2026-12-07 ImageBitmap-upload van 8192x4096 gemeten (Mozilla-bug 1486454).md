---
bron: https://bugzilla.mozilla.org/show_bug.cgi?id=1486454
datum: 2026-12-07
thema: 9 Prestaties op zwakke laptops
soort: meting (bugrapport met tijden per browser en toestel, 2018-2025)
licentie: geen aparte licentie; alleen getallen en feiten overgenomen, geen tekst of code
commercieel: n.v.t.
tags: [el-cartel, bron]
---

## Wat het is
Mozilla-bug 1486454, "Uploading ImageBitmap to texture with gl.texImage2D() is slow", geopend 27 augustus 2018, nog steeds status NEW (prioriteit P3, bijgewerkt 22 september 2025). Het gaat over de tijd dat de hoofdtaak geblokkeerd is als een grote JPG of PNG als textuur naar de GPU gaat. Er zit een meetpagina achter (een three.js-voorbeeld van Takahiro Aoyagi, gelinkt vanuit three.js-issue #11746) die elke 5 seconden een textuur verwisselt en de "Texture uploading time [ms]" meet. Ik heb de cijfers uit de Bugzilla-REST-API gehaald (opmerkingen letterlijk) in plaats van uit een samenvatting.

## Waarom waardevol voor EL CARTEL
Grote textures (lucht, kaart, eilandtextuur, hdri) zijn de gewone oorzaak van een haperende eerste seconde. De cijfers hier laten zien hoe groot de schok is en wat `createImageBitmap` oplost (decoderen buiten de hoofdtaak) en wat niet.

Gemeten, opmerking 20 (22 april 2025, Mozilla-medewerker; Ryzen 7950X3D met Radeon RX 9070 XT, twee 4K-schermen van 240 Hz). Elke regel: min / max / gemiddeld (ms) / aantal runs.
- Chrome 135.0.7049.96, 8192x4096 JPG (4,4 MB): gewone afbeelding 135,00 / 142,70 / 137,91 / 13; ImageBitmap 44,70 / 52,30 / 46,15 / 13.
- Chrome 135, 2048x2048 PNG (4,5 MB): afbeelding 40,12 gemiddeld; ImageBitmap 4,82 gemiddeld.
- Edge 135: 8192x4096 afbeelding 133,54 gemiddeld, ImageBitmap 45,02; 2048x2048 afbeelding 40,01, ImageBitmap 4,96.
- Firefox Nightly 139.0a1 (15 april 2025): ImageBitmap 8192x4096 gemiddeld 47,32 (66 runs); 2048x2048 gemiddeld 6,58. De gewone afbeelding gaf 142 ms de eerste keer en daarna 3-4 ms gemeld, terwijl de melder zichtbare haperingen zag: de gemelde tijd is daar dus onbetrouwbaar.
- Zijn conclusie: bij 240 Hz is alles boven 4,17 ms een hapering.

Oudere toestellen (nuttig als grove ondergrens van "zwak"):
- Opmerking 1 (27 aug 2018, Windows, toestel niet genoemd): 8192x4096 Chrome ImageBitmap 165 ms, Firefox 500 ms.
- Opmerking 7 (24 jan 2019): Chrome ImageBitmap 8192x4096 gemiddeld 88,57 ms; Firefox 217-225 ms.
- Opmerking 16 (28 feb 2019, GTX 1080 Ti): Chrome ImageBitmap 8192x4096 gemiddeld 249,28 ms bij RGB en 123,29 ms bij RGBA.

## Hoe te gebruiken
Als meetlat voor het textuurbudget: één 8192x4096-upload is zelfs op een snelle machine van 2025 nog ongeveer drie frames (46 ms) en op een eerdere generatie een stuk meer. Dus: één textuur per frame uploaden of kleiner (2048 kost 5 ms met ImageBitmap tegen 40 ms zonder), de uploads op het laadscherm doen (`renderer.initTexture`, zie de McCurdy-notitie), en grote beelden als KTX2 (gpu-gecomprimeerd, geen decodering op de CPU) leveren in plaats van JPG of PNG. three.js heeft een `ImageBitmapLoader`; welke loader van ons pakket er in welke browser voor kiest, is niet nagekeken. Test de eigen asset: laat de test van Aoyagi (of een eigen `performance.now()` rond de eerste render) draaien op de zwakste laptop.

## Links
- Bug: https://bugzilla.mozilla.org/show_bug.cgi?id=1486454 (REST: https://bugzilla.mozilla.org/rest/bug/1486454/comment)
- Three.js-issue met de oorspronkelijke test: https://github.com/mrdoob/three.js/issues/11746
- Verwant in de vault: McCurdy texture formats WebGL WebGPU

## Onzeker
- De meetpagina tijdt alleen de blokkering rond `texImage2D`, niet het hele traject (netwerk, decodering in de browser, mipmaps). Wat "Image" precies meetelt (lazy decoding bij de eerste upload) volgt uit de redenering, niet uit de bug.
- De toestellen verschillen per opmerking (2018-2019 en 2025), dus de getallen zijn geen reeks op één machine. Het zwakste toestel hier is een GTX 1080 Ti van 2019, nog altijd sterker dan een school-iGPU: een echte zwakke laptop is niet gemeten.
- Mijn schatting "ongeveer drie frames" is een rekensom (46 ms bij 16,7 ms per frame).
- De RGB/RGBA-bevinding (opmerking 16) is van 2019 en geldt voor een meetpagina met `gl.RGB`; of three.js nu wel RGBA gebruikt, is niet nagekeken.
- Twee andere kandidaten bij dit thema zijn afgewezen: de Chrome-pagina over het opslaan van AI-modellen met de Cache API of OPFS (laatst bijgewerkt 12 juni 2024, geen tijden, gaat over AI-modellen; `Cache-Control: immutable` plus versie in de URL is al standaard) en een three.js-draad over KTX2-artefacten (2024, vectorplattegronden, geen getallen, de keuze UASTC tegenover ETC1S staat al in de McCurdy-notitie).
