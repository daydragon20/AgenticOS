---
bron: https://github.com/cl0nazepamm/speedball
datum: 2026-12-08
thema: 2 Lichten en nacht
soort: bibliotheek
licentie: MIT (LICENSE-bestand, gecontroleerd via GitHub)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
`speedball-gi` (npm, versie 0.13.0): een addon voor three.js `WebGPURenderer` die dynamische diffuse globale verlichting berekent met een probe-rooster, BVH-straaltracing (via `three-mesh-bvh`) en temporele filtering. Draait op WebGPU of op de WebGL2-terugval van de WebGPU-renderer (niet op de klassieke `WebGLRenderer`). Aanmaken met `installSpeedballGI({renderer, scene, camera, intensity, divisions, rays, cascades})` en elk frame `gi.update()`. Aangemaakt 2026-07-01, 26 sterren, laatste commit 2026-11-16 (ondersteuning voor three r187); de demo-pagina is bereikbaar.

## Waarom waardevol voor EL CARTEL
- Een directe meetlat voor "hoe ver komt dynamisch indirect licht in three.js": een zon en lichten die bewegen, met daglicht dat een haven of binnenruimte vult zonder gebakken lichtkaart. Naast de officiële `LightProbeGrid` is dit een tweede, sterker dynamische aanpak om tegen te leggen.
- De documentatie noemt zelf een grens die voor een archipel telt: grote werelden en gescheiden eilanden verspillen probes zonder handmatig ingestelde grenzen. Dat bevestigt dat globale verlichting voor een open wereld lokaal moet worden toegepast (haven, hoofdstad, interieurs) met eigen grenzen via `setBounds`, niet over alle eilanden.
- De demo (Sponza) heeft een sleepbare zon (azimut en hoogte) met een Preetham-lucht, en de bibliotheek heeft zon-extractie en een SH-9-luchtinjectie: een bewegende zon is er dus. Een volledige dag-nachtcyclus staat nergens in de README of de documentatie; dat is een aanname uit de zonbediening.
- De wijzigingenlijst bevat getallen, bv. een Sponza-herbouw die van 225-575 ms naar 13-29 ms per structurele wijziging ging, en 8 ms slechtste frame bij transformaties. Dat geeft een idee van waar hikjes zitten (herbouwen), niet van normale framekosten.

## Hoe te gebruiken
MIT: mag direct mee in het spel, met behoud van de licentietekst. Gebruik het als proef in een afgebakend gebied (één haven, één gebouw) en meet daar de framekosten op het zwakste doeltoestel; niet als vervanging van gebakken verlichting voor de hele wereld. Het is een bouwsteen, geen kant-en-klare nachtoplossing: lichtbronnen, lucht en kleur blijven eigen werk.

## Links
- Repo: https://github.com/cl0nazepamm/speedball
- Demo: https://cl0nazepamm.github.io/speedball/
- Geavanceerde documentatie en beperkingen: https://github.com/cl0nazepamm/speedball/blob/master/docs/ADVANCED.md
- Changelog: https://github.com/cl0nazepamm/speedball/blob/master/docs/CHANGELOG.md
- Verwant: [[2026-12-04 three.js LightProbeGrid indirect licht]]

## Onzeker
- Vastgezet op three r185 tot en met r187 (`>=0.185.0 <0.188.0`); raakt revisiespecifieke WebGPU/TSL-API's, dus elke three-update kan het breken.
- Het project is jong (5 maanden), heeft één ontwikkelaar en 26 sterren; levensduur onzeker.
- De getallen uit de wijzigingenlijst noemen het toestel niet en zijn geen frametijd in een normale speelsituatie; er is geen meting op een middenklasse-laptop of telefoon gevonden. De tweecascade-modus werkt volgens de documentatie alleen op Chromium met WebGPU en vraagt meer straalbudget.
- Alleen standaard/fysieke materialen zijn het doel; transmissie en uitzonderlijke node-grafen zijn benaderingen. Dat kan voor water en glas een beperking zijn.
- Niet zelf gedraaid in een browser; alles komt uit README, documentatie, changelog en de demo-broncode.
