---
bron: https://discourse.threejs.org/t/bird-flight-simulator-with-webcam-gesture-control-three-js-mediapipe/90749
datum: 2026-12-02
thema: AI-agents die games bouwen
soort: voorbeeld
licentie: eigen code MIT (LICENSE in https://github.com/pmmathias/birdybird); meegeleverde Ocean3.js en Ocean4.js zijn CC BY-NC-SA 3.0 (niet-commercieel), en volgens het LICENSE-bestand erft een uitrol die ze erin houdt die beperking
commercieel: nee
tags: [el-cartel, bron]
---

## Wat het is
Een browserspel waarin je als ooievaar over een procedurele wereld vliegt, gebouwd door Mathias Leonhardt met Claude Code (forumpost van 3 april 2026, bijgewerkt in mei; repo `pmmathias/birdybird` van 18 april 2026, laatste commit 21 mei 2026, 4 sterren). Besturing met telefoonkanteling, webcamhouding (armen als vleugels) of toetsenbord. Onderdelen: WebGPU met WebGL2-terugval, een iFFT-oceaan op basis van Phil Crowthers Ocean3/Ocean4, een eiland met een terreinshader van zes lagen, een instanced bos met per-cluster culling, en wolken.

## Waarom waardevol voor EL CARTEL
- Het is het dichtstbijzijnde openbare voorbeeld van wat EL CARTEL doet: laag vliegen boven een eiland en een zee in de browser, met open code en een Playwright-keuring.
- Het repo-bestand `perf-report.md` (vastgelegd op 27 april 2026) is een echte meting: vijf scenario's (boven land, boven zee, laag over zee, onder water, in het bos) op 1280 x 720, gemiddeld 40 tot 50 beeldjes per seconde, p95 tussen ongeveer 27 en 38, 681 tot 15.266 draw calls en 4,7 tot 8,3 miljoen driehoeken. Dat is een meetlat om aan voorbij te gaan: zelfs deze demo loopt niet soepel.
- De meetmethode zelf is de moeite waard: per scenario elk subsysteem (water, bos, wolken, huizen, terrein) uitzetten en kijken hoeveel beeldjes per seconde dat scheelt, daarna rangschikken. Zo vind je de echte rem in plaats van te gokken.
- Vluchtideeën die in de post staan: grondeffect (extra lift binnen 5 m van het oppervlak), reproduceerbare werelden met `?seed=N`, en een mobiele kalibratiestap voor de kantelsensor.
- Het bos komt van de forumgebruiker red-reddington (dezelfde die de "One Draw Call"-post schreef); de README noemt ongeveer drie keer meer beeldjes per seconde door het bos in clusters te splitsen. Dat is een gemeten argument voor culling per cluster.

## Hoe te gebruiken
Alleen lezen, spelen en meten; niet kopiëren. De eigen code is MIT, maar zolang Ocean3/4 erin zit, is een uitrol niet-commercieel. Voor EL CARTEL is dat een reden om de oceaancode niet over te nemen; het is een meetlat voor "hoe ver komt een hobbydemo". Niets gedraaid of geïnstalleerd tijdens deze keuring.

## Links
- Forumpost: https://discourse.threejs.org/t/bird-flight-simulator-with-webcam-gesture-control-three-js-mediapipe/90749
- Spelen: https://pmmathias.github.io/birdybird/
- Repo: https://github.com/pmmathias/birdybird
- Blog van de auteur: https://ki-mathias.de/en/flight-simulator.html

## Onzeker
- De hardware achter de prestatiecijfers staat niet in de regels die ik las; ik heb alleen het begin van het rapport gelezen. In het rapport staan twee blokken met koppen "WebGL2 (default)" en "WebGPU", maar het eerste blok meldt als renderer "WebGPU", dus de labeling lijkt niet te kloppen. Gebruik de cijfers als ruwe indicatie.
- Ik heb het spel niet gespeeld en het ziet er in mijn oordeel niet naar uit als een hoog-realistisch beeld; een forumlid noemde het een techdemo.
- De repo is sinds mei stil (ruim 6 maanden), voor dit doel niet erg: het is een voorbeeld, geen afhankelijkheid.
- Het bos is volgens de README gemaakt met L-systemen (eigen vorm), niet met palmen of tropische planten.
- Ik heb de "ground effect" en andere vluchtregels niet nagelezen in de code; ze staan alleen in de post.
