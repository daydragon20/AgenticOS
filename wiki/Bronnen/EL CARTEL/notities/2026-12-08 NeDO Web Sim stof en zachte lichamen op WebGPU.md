---
bron: https://github.com/scottstts/NeDO-Web-Sim
melding: https://x.com/scottstts/status/2130085353239261390
datum: 2026-12-08
thema: stof en zachte lichamen simuleren in de browser (three.js, WebGPU)
soort: bibliotheek (npm `nedo-web-sim`, versie 0.1.0) op een onderzoeksmodel
licentie: Apache-2.0 (de bibliotheek en de upstream-code zhojyu/nedo). De meegeleverde modelgewichten noemt de README van de bibliotheek ook Apache-2.0; de upstream-repo noemt geen aparte licentie voor het checkpoint
commercieel: ja (Apache-2.0: licentie- en NOTICE-bestand meegeven)
tags: [el-cartel, bron]
---

# NeDO Web Sim: stof en zachte lichamen als WebGPU-compute

## Wat het is
Een kleine bibliotheek die stof en zachte lichamen laat vervormen met compute-shaders (WGSL) op WebGPU. De kern heeft geen three.js, DOM of ML-pakket nodig; er zijn aansluitingen voor three.js `WebGPURenderer` (de gpu-data wordt rechtstreeks doorgegeven), `WebGLRenderer` (die maakt intern toch een WebGPU-apparaat en leest met één beeld vertraging terug) en puur WebGPU. Botsingen, zelfbotsing en colliders zitten erin. Three.js 0.180 of nieuwer, getest op 0.187.

- Op npm sinds 7 december 2026 (versie 0.1.0, maintainer scottstts), repo `scottstts/NeDO-Web-Sim`: 12 sterren, 10 commits. Gebundeld model: `nedo-2026-12-05`, 113.574 parameters, een omzetting van het upstream-checkpoint.
- **Upstream** is NeDO ("Neural Deformable Optimizer") van Jingyu Zhou, Chenyang Zhou, Junjie Cao, Miles Macklin en Anka He Chen. Het artikel staat op de site van de eerste auteur (zhoujingyu.com, gevonden met titel en auteurs); de code `zhojyu/nedo` heeft 1,2k sterren. Het checkpoint is zelfgesuperviseerd getraind op 15 kledingstukken en 56 bewegingssequenties (500.000 stappen, 98 minuten op een RTX 4090). De pagina noemt geen snelheidscijfers.

## Waarom waardevol
EL CARTEL draait op three.js met WebGPU. Echte stof (jassen, vlaggen, zeildoeken, een gordijn dat meebeweegt) is iets wat normaal met schijnbewegingen of een shader wordt gedaan. Dit is een bewijs dat een echte stofsimulatie in de browser kan, met open code, en als lat voor hoe zo'n simulatie hoort te worden gemeten: botsing, zelfbotsing, en een dun, snel voorwerp als testgeval.

## Hoe te gebruiken (een lat, nooit namaken)
- Alleen als het spel echt stof nodig heeft; "kunnen is geen reden om te doen". Eerst nagaan of een goedkope shader-vlag volstaat.
- Een proef alleen na Nathans OK, lokaal, in een wegwerpmap: `npm install` is een installatie. De proef meet op Nathans eigen pc (frames per seconde, het aantal hoekpunten, wat er gebeurt bij een dun voorwerp), want de makers hebben alleen op een Apple M5 gemeten.
- Meetlat voor elke eigen physics: een scenario met een botsing, een zelfbotsing en een dun, snel voorwerp, met een beeld en een telling als bewijs.

## Links
- Repo: https://github.com/scottstts/NeDO-Web-Sim
- npm: https://www.npmjs.com/package/nedo-web-sim
- Upstream: https://github.com/zhojyu/nedo
- Post: https://x.com/scottstts/status/2130085353239261390
- Verwant: [[notities/2026-12-03 vork render-engine voor agents]]

## Foto's
Geen.

## Onzeker
- Heel nieuw (één dag oud) en klein: 12 sterren, 10 commits, één maker die niet de auteur van het artikel is.
- De makers hebben alleen gemeten op Apple M5 met Chrome 158. Windows, Linux, Safari, Firefox en mobiel zijn niet getest. Of Nathans GTX 1080 Ti genoeg is, is niet nagekeken.
- Het model is op kleding getraind. Dat het "generaliseert" naar andere materialen is een bewering van de auteurs; ik heb het artikel niet gelezen.
- Dunne, snelle voorwerpen kunnen door trimesh-colliders heen vliegen (alleen de analytische colliders hebben een correctie); dat staat in de README zelf.
- WebGL werkt ook alleen als WebGPU beschikbaar is.
- Het gewichtenbestand heeft volgens de upstream-repo geen aparte licentietekst; de README van de bibliotheek zegt Apache-2.0. Niets geïnstalleerd of gedraaid.
