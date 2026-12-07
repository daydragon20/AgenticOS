---
bron: https://github.com/Noniv/web-ocean
datum: 2026-12-02
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist in real-time
soort: repo
licentie: MIT (LICENSE-bestand aanwezig, gecontroleerd via gh)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een real-time oceaanrenderer op WebGPU, zonder engine, in één klein HTML-bestand. Zes FFT-golfcascades, een CDLOD-oppervlaktemesh, glinstering van de zon, een fysisch gebaseerde zonsondergangslucht met wolken en een vrije camera. De auteur zegt dat de code met Claude Code (Opus 5.5) is geschreven. Aangemaakt 2026-10-16, laatste push 2026-10-17, 1.221 sterren.

## Waarom waardevol voor EL CARTEL
- Schuim is hier "blijvend": het wordt geplaatst waar de totale Jacobiaan van het oppervlak omklapt, vervalt daarna in de tijd, drijft mee met de wind en breekt op tot strepen. In de code (`js/wgsl/sim.js`) zie je de opbouw: een schuimdrempel en vervalsnelheid per cascade, plus een camera-gecentreerde, toroïdaal geadresseerde schuimkaart van 1024 bij 1024 (README: twee kaarten, 128 m en 1 km breed).
- Een procedurele bellentextuur (Worley-randen, "kaas"-schuim) geeft het schuim structuur. Dat is het verschil tussen een witte vlek en schuim dat er van dichtbij echt uitziet.
- Dit is een meetlat voor hoe goed oceaanwater in een browser kan zijn, vooral vanuit een laag vliegtuig boven een eilandengroep.
- Het toont ook dat één kleine file dit haalt: de ondergrens voor wat "goed genoeg" betekent.

## Hoe te gebruiken
MIT: ideeën én code mogen gebruikt worden met behoud van de licentietekst. Maar het is WebGPU met eigen WGSL, geen three.js: niet kopiëren, wel als meetlat en als bron van de Jacobiaan-schuimaanpak (naast het artikel van Dupuy en Bruneton). Eventueel zelf overzetten naar TSL na een eerlijke proef op een zwakke laptop.

## Links
- Repo: https://github.com/Noniv/web-ocean
- Demo (volgens README): https://ocean-noniv.vercel.app/
- Schuimcode: https://github.com/Noniv/web-ocean/blob/main/js/wgsl/sim.js
- Achtergrond: [[2026-12-02 Dupuy Bruneton ocean whitecaps]]

## Onzeker
- Alleen 2 commits en één dag werk; weinig getest op verschillende gpu's. De README noemt zelf dat je op laptops de dedicated gpu moet kiezen: prestaties op zwakke laptops niet gemeten.
- Door AI geschreven; correctheid van de natuurkunde niet zelf nagekeken. De demo is niet door mij gedraaid.
- WebGPU alleen in recente Chrome; Safari/Firefox niet nagegaan.
- Dat 1.221 sterren in korte tijd komt, zegt iets over hype, niet over duurzaamheid van onderhoud.
