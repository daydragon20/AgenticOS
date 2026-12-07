---
bron: https://bruop.github.io/exposure/
datum: 2026-12-05
bron-datum: 2019-04-19
thema: 2 Nachtlicht
soort: techniek (blogpost met shadercode)
licentie: geen codelicentie in de post; de gelinkte voorbeeldcode (fork van bgfx) bestaat niet meer (404)
commercieel: onbekend voor de code; de techniek zelf is vrij te gebruiken
tags: [el-cartel, bron]
---

## Wat het is
Bruno Opsenica beschrijft hoe een renderer zelf de belichting kiest, zoals een camera of het oog: elke frame een histogram van de helderheid van het beeld, daaruit een gemiddelde, en dat gemiddelde traag laten meebewegen (oogadaptatie). Het is een veelgeciteerde uitleg uit 2019, gebouwd in bgfx met compute-shaders. Geen metingen van rekentijd.

## Waarom waardevol voor EL CARTEL
- three.js heeft vandaag **geen** automatische belichting. Nagekeken in `mrdoob/three.js`: de oude `AdaptiveToneMappingPass` is in mei 2023 verwijderd (commit dc630b09, "Removed webgl_shaders_tonemapping"), en in de huidige postprocessing- en TSL-nodes zit niets voor auto-exposure. Belichting is een vaste `toneMappingExposure`.
- Dat wordt een probleem bij dag en nacht: er staat sinds 30-11-2026 een open PR (#35762) om de SkyMesh in echte eenheden (cd/m²) te laten stralen, inclusief schemering en nacht. Met fysische waarden ligt de nacht vele ordes van grootte onder de dag, dus moet iets de belichting meeschuiven. Dit is het bekende recept daarvoor.
- Concreet recept uit de post: 256 bakjes, bakje 0 voor (bijna) zwart en niet meegeteld, de rest log2-helderheid tussen een min en max; pass 1 in tegels van 16×16 pixels met een gedeeld histogram per werkgroep en atomaire optellingen; pass 2 met 256 threads die het gewogen gemiddelde in log(n) stappen optellen; aanpassing met `aangepast = vorige + (nieuw - vorige) * coëfficiënt`; belichting via EV100 met S = 100, K = 12,5, q = 0,65, wat neerkomt op delen door 9,6 × gemiddelde helderheid.
- Waarom een histogram in plaats van een gemiddelde via mipmaps: één felle lamp of de zon trekt een gewoon gemiddelde scheef, een histogram laat je uitschieters negeren of de mediaan nemen. Voor een nachtvlucht met landingslichten en een verlichte haven is dat precies het verschil.

## Hoe te gebruiken
Een meetlat en recept, geen code om te kopiëren (geen licentie, voorbeeldrepo weg). Bouw het zelf in TSL op WebGPU: het officiële voorbeeld `webgpu_compute_reduce.html` (bijgewerkt 27-11-2026) toont de optelstap met werkgroepen en `subgroupAdd()`. Toets: een vlucht van zonsondergang naar nacht moet zonder handmatige knop leesbaar blijven, en de cockpit mag niet "pompen" bij elke flits. Voeg de oogadaptatie toe met een aparte snelheid voor lichter en donkerder worden (het oog went sneller aan licht dan aan donker); dat staat niet in de post maar is de gebruikelijke uitbreiding.

## Links
- Post: https://bruop.github.io/exposure/
- Deel 2 (tone mapping): https://bruop.github.io/tonemapping/
- three.js-PR fysische hemel: https://github.com/mrdoob/three.js/pull/35762
- three.js-voorbeeld reductie: https://threejs.org/examples/webgpu_compute_reduce.html
- Verwant: [[notities/2026-12-04 Khronos PBR Neutral tonemapping voor tropische kleuren]], [[notities/2026-12-04 Ghost of Tsushima Purkinje-nachtkleur (Patry 2021)]], [[notities/2026-12-03 McCurdy emissive en bloom]], [[notities/2026-12-04 takram three-atmosphere hemel en luchtperspectief]]

## Onzeker
- De post geeft geen waarde voor het log-bereik en de adaptatiecoëfficiënt, en geen rekentijd.
- PR #35762 is nog open; of en wanneer three.js de hemel in cd/m² levert, is onzeker.
- De link naar deel 2 heb ik niet geopend.
- Niet getest in three.js: hoe duur twee compute-passes per frame op een zwakke laptop zijn, moet een meting tonen.
