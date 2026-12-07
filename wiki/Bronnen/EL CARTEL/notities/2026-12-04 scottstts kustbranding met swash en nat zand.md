---
bron: https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills/blob/main/skills/threejs-spectral-ocean/references/coastal-breaker-and-swash-ocean.md
datum: 2026-12-04
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist
soort: skill met referentie en voorbeeld (three.js WebGPU/TSL)
licentie: MIT (LICENSE in de repo, copyright 2026 Scott Sun)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een agent-skill (`threejs-spectral-ocean`) uit een three.js-skillpakket met 1077 sterren. De referentie `coastal-breaker-and-swash-ocean.md` beschrijft de overgang van open water naar nat en droog zand als één gekoppeld systeem: golfveld, kustlijn als afstandsveld, een bewegende waterlijn (swash), schuim met geheugen en de zandkleur. Het voorbeeld `coastal-breaker-ocean` bouwt dat in WebGPU/TSL, met losse bronbestanden voor golfveld, kust, swash-keten en schuim. De skill zelf werd het laatst gewijzigd op 27-11-2026; de repo kreeg nog een push op 04-12-2026.

## Waarom waardevol voor EL CARTEL
- Het is het stuk dat de al goedgekeurde bronnen niet dekken: WaterThreeJS geeft een schuimband op waterdiepte, linegel geeft de keuzetabel, web-ocean de open zee. Dit beschrijft hoe de waterlijn zelf heen en weer schuift over het strand en hoe nat zand overgaat in droog.
- De swash is geen veersysteem maar een keten van segmenten die elk hun watervolume bewaren (256 kustkolommen van 64 knopen, 4 substappen, wrijving 0,3, snelheid begrensd op 6 m/s). Het document legt uit waarom een gewone veerketen faalt: dan stapelt water zich op terwijl de knopen er netjes uitzien. Dat is een concrete valkuil.
- Concrete getallen om tegen te ijken: strandhelling 0,15, water tegen zand gemengd tussen 2,5 en 9 cm waterkolom, lichtdemping onder water `exp(-(0,25; 0,04; 0,02) × padlengte)`, schuim op twee velden (wereld 512 × 512 over ±80 m rond de camera, strookschuim 128 × 256 langs de kust).
- Het schrijft de volgorde per frame voor, inclusief een bewuste vertraging van één frame tussen GPU-golfveld en CPU-swash. Wie die omdraait krijgt een naad op de overgang.
- Er zijn kijkmodi (normalen, schuimvelden, kustlijn, draadmodel) en een vaste camerastand voor vergelijkbare beelden. Dat past bij "beeld naast de referentie" als poort.

## Hoe te gebruiken
MIT: code en tekst mogen gebruikt worden, ook commercieel, met de copyrightregel erbij. Gebruik het als meetlat voor het strandbeeld bij een aanlegplaats en als bron van startwaarden en valkuilen, niet als iets om over te nemen in zijn geheel. Voor EL CARTEL is een vliegtuigcamera het gewone beeld; de volle keten is waarschijnlijk alleen nodig op een paar stranden waar je aanlegt. Kies per kustdeel of de goedkope schuimband (WaterThreeJS, linegel) volstaat en meet eerst.

## Links
- Repo: https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills
- Referentie: `skills/threejs-spectral-ocean/references/coastal-breaker-and-swash-ocean.md`
- Voorbeeldcode: `skills/threejs-spectral-ocean/examples/coastal-breaker-ocean/` (`source/chain.js`, `coast.js`, `foam.js`, `wave-field.js`, `ocean.js`)
- Galerijversie: `example-gallery/examples/threejs-spectral-ocean/coastal-breaker-ocean/`
- Verwant: [[2026-12-03 WaterThreeJS tropische ondiepte en kustschuim]], [[2026-12-03 linegel water-optics en sky-haze skills]], [[2026-12-02 web-ocean WebGPU oceaan met schuim]]

## Onzeker
- Alleen WebGPU/TSL voor dit voorbeeld (de FFT-oceaan in dezelfde skill heeft wel een WebGL2-terugval). Op Intel Iris Xe is WebGPU niet vanzelf veilig, zie [[2026-12-03 Intel Iris Xe hangt bij WebGPU indirect draw]].
- Zwaar: een rooster van 512 × 512 cellen, vijf golfvelden van 256², twee schuimvelden die elk frame heen en weer worden gekopieerd. Geen fps of GPU-tijd gemeld; niet zelf gedraaid.
- De kust is gebakken voor één strook van ±384 m; een archipel met veel eilanden vraagt een eigen oplossing per kust.
- De twee zandtexturen in `assets/coastal-breaker-ocean/` hebben geen eigen licentiebestand; ga uit van de repo-MIT, maar controleer dat eerst.
- Het golfveld is uitdrukkelijk geen echt zeespectrum maar een bandkam; voor open zee verwijst de skill naar zijn eigen FFT-voorbeeld.
