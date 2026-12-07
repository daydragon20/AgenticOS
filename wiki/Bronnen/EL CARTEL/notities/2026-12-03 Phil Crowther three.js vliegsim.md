---
bron: https://discourse.threejs.org/t/simplified-flight-model/15058?page=3
datum: 2026-12-03
thema: 8 Vliegen en landen voelt echt
soort: voorbeeld (speelbare three.js-vliegsim met eigen vliegmodule)
licentie: CC BY-NC-SA 3.0 (in de kop van jsm/Flight.js, GrdWtr.js en Ocean.js; geen LICENSE-bestand in de repo)
commercieel: nee
tags: [el-cartel, bron]
---

## Wat het is
Phil Crowther, die zegt meer dan 500 uur op kleine vliegtuigen te hebben, bouwt al sinds 2017 een vliegsimulator in three.js. In de forumdraad (pagina 3, juli 2024 tot juni 2025) post hij de overstap naar WebGPU, luchtdichtheid die verandert met hoogte en temperatuur, een stampend vliegdekschip, motorgeluid en een WO II-gevechtsscenario. De code staat in de repo `PhilCrowther/Aviation` (laatste push 22-11-2026): een `Flight`-module, een iFFT-oceaan en een speelbare demo met een FM2 Wildcat boven zee.

## Waarom waardevol voor EL CARTEL
- Het is een werkende, speelbare browservliegsim in three.js boven een oceaan met eilanden: de dichtste meetlat voor "hoe voelt vliegen in de browser". Dertig seconden spelen zegt meer dan een artikel.
- Het vliegmodel is half-realistisch en leesbaar: liftcoëfficiënt, geïnduceerde weerstand (CL² / (π · AR · e)), parasitaire weerstand per klep, landingsgestel, remklep, rolweerstand op gras (0,08; beton 0,02), maximale hellingshoek uit de maximale lift bij die snelheid. Dat is het soort model dat op een zwakke laptop past.
- In de draad: de besturing heeft vertraging in en uit, rollen gaat bewust traag ("historisch juist"), en je moet snelheid opbouwen voor een looping. Precies de punten waarop een arcade-model faalt.

## Hoe te gebruiken
CC BY-NC-SA 3.0: niet-commercieel en "gelijk delen". De code mag niet in EL CARTEL als dat ooit verkocht wordt, en wie hem overneemt, moet zijn eigen werk onder dezelfde licentie zetten. Dus: spelen en de opbouw leren (welke krachten, welke volgorde), niet kopiëren. De natuurkundige formules zelf zijn algemeen en mag je los toepassen.

## Links
- Forumdraad: https://discourse.threejs.org/t/simplified-flight-model/15058
- Repo: https://github.com/PhilCrowther/Aviation (vliegmodule in `jsm/Flight.js`, water-grid in `jsm/GrdWtr.js`)
- Speelbare demo: https://philcrowther.github.io/Aviation/fsim_FM2_ocean_gpu_gh.html (gaf HTTP 200)
- Verwant: de Birdybird-notitie gebruikt Crowthers oceaan als basis

## Onzeker
- WebGPU-demo: of hij op een schoollaptop draait of netjes terugvalt op WebGL2, is niet getest.
- Geen watervliegtuig: landen op water ontbreekt; er is wel landen op een dek.
- Lastig te lezen code (eigen afkortingen zoals `CfLift`, `ACPAdj`), en de getallen voor invoervertraging staan niet in de draad.
- De demo niet zelf gespeeld; het gevoel is dus nog niet beoordeeld.

## Aanvulling 2026-12-05
Bron: https://discourse.threejs.org/t/simulating-ocean-waves-using-ifft/47986 (draad van Crowther zelf, 13-15 februari 2023; geen licentie vermeld, alleen als meetlat). Het enige wat de draad toevoegt, zijn zijn eigen waarnemingen over de tegelgrootte van een herhalende golftextuur, gezien vanuit de cockpit:
- tegel van 800 m: scherp dicht bij het water, herhaling zichtbaar boven ongeveer 500 ft;
- 1.600 m: iets vaag dicht bij het water, herhaling boven ongeveer 2.500 ft;
- 3.200 m: vaag dicht bij het water, herhaling boven ongeveer 10.000 ft.
Zijn opbouw toen: een meeschuivend raster van 16 x 16 vlakken met elk 256 x 256 segmenten, en verder weg alleen een normal map op een plat vlak. Waarom het telt voor EL CARTEL: een watervliegtuig vliegt van 0 tot een paar duizend voet, dus één tegelgrootte is nooit genoeg. Dit is de concrete onderbouwing voor golfcascades (meerdere schalen tegelijk), zoals web-ocean en Tidewater al doen. Onzeker: oogwaarnemingen, geen metingen; de code is van 2023 (r150) en intussen vervangen door zijn iFFT-oceaan in `PhilCrowther/Aviation`; geen fps-cijfers in de draad.
