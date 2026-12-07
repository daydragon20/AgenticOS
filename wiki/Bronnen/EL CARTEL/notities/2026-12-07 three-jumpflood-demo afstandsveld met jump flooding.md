---
bron: https://github.com/gkjohnson/three-jumpflood-demo
datum: 2026-12-07
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist
soort: code-voorbeeld (three.js WebGLRenderer, Jump Flood Algorithm met tekenafstand)
licentie: MIT (LICENSE-bestand aanwezig, "Copyright (c) 2025 Garrett Johnson"); de modellen in de demo vallen er niet onder (herkomst in de README)
commercieel: ja (code, met copyrightregel); de demomodellen niet
tags: [el-cartel, bron]
---

## Wat het is
Een kleine three.js-demo (113 sterren, laatste commit 3 december 2025, code in `index.js`, 904 regels) van Garrett Johnson, de maker van three-mesh-bvh. Ze laat zien hoe de Jump Flood Algorithm (JFA) in realtime een afstandsveld uit een silhouet maakt, en tekent daarmee gloed, omtrek, streepjes en stippen rond een model. Het afstandsveld heeft een teken: negatief binnen het masker, positief erbuiten.

## Waarom waardevol voor EL CARTEL
- Een kustlijn is hetzelfde probleem: een masker (land boven zeeniveau) waarvan je per pixel de afstand tot de rand wilt. Dat afstandsveld stuurt schuim, ondiep-water-kleur, golfdemping en kielzog-fade. Een tekenafstand geeft meteen "meters uit de kust" aan beide kanten (landzijde: strand, zeezijde: schuimrand).
- De implementatie is klein en leesbaar. Opbouw uit de code: twee `WebGLRenderTarget`s van type `FloatType` met `NearestFilter` als ping-pong; een zaadpass die het masker in het doel schrijft (elke pixel bewaart de coördinaat van het dichtstbijzijnde zaad plus de afstand); daarna een lus met stap = `min(max(breedte, hoogte), dikte)`, per ronde `ceil(stap * 0.5)`, tot de stap 1 is. In elke ronde kijkt een pixel naar zichzelf en de acht buren op afstand `stap`.
- Voor een vaste archipel hoef je dit maar één keer te doen (bij het laden of in een bakstap): een bovenaanzicht van het hoogteraster, JFA, en het afstandsveld als textuur bewaren. Dat kost dan geen frametijd tijdens het vliegen.
- Verwante, al aanwezige notities gebruiken kustafstand voor schuim (scottstts kustbranding, WaterThreeJS, Sea of Thieves schuim); dit is de ontbrekende bouwsteen om die afstand zelf te maken in plaats van te raden.

## Hoe te gebruiken
MIT: de code mag worden gelezen, geport en gebruikt, met de copyrightregel erbij. Het is een meetlat en een werkend voorbeeld voor onze eigen bakstap, niet iets om als geheel over te nemen: de demo is gebouwd voor silhouetten op het scherm, wij hebben een masker in wereldcoördinaten en willen meters. Zet pixels om naar meters met de grootte van één texel. De modellen uit de demo niet gebruiken (eigen licenties via Sketchfab en NASA, zie README).

## Links
- Repo: https://github.com/gkjohnson/three-jumpflood-demo
- Demo: https://gkjohnson.github.io/three-jumpflood-demo/ (gaf HTTP 200)
- De README verwijst naar het artikel "The quest for very wide outlines" van Ben Golus (niet door mij geopend)
- Algemene uitleg: https://en.wikipedia.org/wiki/Jump_flooding_algorithm

## Onzeker
- Geen tijden in de repo of README. Dat een bakstap van bijvoorbeeld 1024 x 1024 ongeveer tien rondes nodig heeft (log2 van de grootte) is mijn rekensom, niet gemeten.
- Ik heb de demo niet zelf gedraaid, alleen de code gelezen en gecontroleerd dat de pagina bestaat.
- JFA geeft een goede benadering van de afstand, geen exacte. Dat is algemene kennis over het algoritme, niet uit de repo; voor schuim ruim voldoende, voor botsing niet.
- De README noemt zelf verbeterpunten (lagere precisie texturen, half-float). `FloatType` RGBA is zwaar op een zwakke iGPU als je het elke frame op schermgrootte draait; bakken omzeilt dat.
- WebGLRenderer; voor WebGPURenderer moet de pass opnieuw geschreven worden (compute of TSL).
- Een tweede kandidaat (een WebGPU-notebook van Ricky Reusser over JFA, 2020) is afgewezen: geen code op de pagina, geen cijfers.
