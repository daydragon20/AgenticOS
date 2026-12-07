---
bron: https://github.com/directed-games/directed-desert
aanvulling: https://github.com/directed-games/directed-lighting ; https://x.com/jgrebski/status/2128520261607493776
datum: 2026-12-03
thema: three.js-terrein en licht (WebGPU), duinen en zandvlakten
soort: bibliotheek (open source, brand-nieuw) + X-artikel van de maker
licentie: MIT voor beide repo's (LICENSE van directed-desert gelezen: Copyright 2026 IDNN Productions; directed-lighting: MIT volgens README en repo-pagina)
commercieel: ja (MIT, copyrightmelding bewaren)
tags: [el-cartel, bron]
---

# directed-desert en directed-lighting: terreinclipmap en lichtkit voor three.js, alleen WebGPU

## Wat het is
**directed-desert** is een bibliotheek voor three.js r187 die een begaanbare zandzee tekent. De duinen worden eerst "gebakken" uit een windfysicamodel (FFT-zaad plus een continuümmodel met presets voor dwarsduinen, barchans, lineaire en stervormige duinen). Daarna tekent een clipmap-terrein (geschreven in TSL, het shader-systeem van three.js) de duinen met schaduw, rimpels, stuivend zand, rotsen, gras, struiken en bomen. Er zitten geen texturen of modellen in; alles komt uit code en een seed.

**directed-lighting** is een los lichtpakket van dezelfde makers: lichtkits, globale verlichting, hybride raytracing, GPU-lightmaps, volumetrisch licht en nabewerking voor een bestaande three.js-game. Het werkt naast de eigen lichten en materialen van het spel. De functie `rig.check()` meldt problemen met voorgestelde oplossingen.

Wat ik zelf nagekeken heb (3 december 2026):
- Beide repo's zijn MIT. De bewering "zou MIT zijn" klopt.
- directed-desert is pas aangemaakt op 2 december 2026 (23:16 UTC), de laatste push was 3 december. 35 commits, 0 sterren, 0 issues. directed-lighting: 84 commits, 11 sterren, 1 open issue.
- De 10 tot 20 seconden voor het bakken staat in de README ("ongeveer 15 tot 20 seconden", daarna gecachet). Een snelle modus (`mode: 'fast'`) duurt volgens INTEGRATION.md ongeveer 55 ms bij 1024 x 1024 cellen; voor de volledige fysicamodus staat geen tijd.
- **Er is geen WebGL-pad.** De docs zeggen letterlijk dat het er niet is: de bake gebruikt WebGPU-compute. Een browser met een echte WebGPU-adapter is nodig.
- Geen npm-pakket: installeren gaat via GitHub met een vastgepinde commit. Vereist exact `three@0.187.x`.
- Het X-artikel is van @jgrebski en zegt dat het met Claude (Fable 5.2) en Google Neon is gebouwd. Dat is zijn eigen mededeling.

## Waarom waardevol
Voor EL CARTEL zijn de duinen zelf niet het punt: het zijn tropische eilanden. De bibliotheek is wel een goede lat voor drie dingen:
- **Een groot terrein dat dichtbij fijn en ver weg grof is.** Het clipmap-voorbeeld haalt een zicht van 8 km, met cellen tot 3 cm in de fijnste ring, en tekent het volgens de makers in ongeveer 0,95 ms bij 1440p op hun eigen machine (hun meting, niet de onze). Dat is precies de vraag bij vliegen op hoogte én rijden op de grond.
- **Terrein dat begaanbaar is zonder aparte physics-bibliotheek.** `heightAt(x, z)`, `normalAt` en `sampleChunk(x0, z0, size, res)` geven op de CPU dezelfde hoogte als het getekende oppervlak (volgens de docs binnen een centimeter). Daar kun je rijden, lopen en landen op laten steunen.
- **Het terrein bijsturen met maskers.** `flatMask` houdt cellen op één hoogte (voor wegen of een stad), `bedrock` geeft een eigen ondergrond, `rebakeRegion` past een cirkel aan. Dat is hoe je een eiland met een vlakke haven zou sturen. Een strand, kustlijn of zandbank hebben de docs niet als voorbeeld; dat zou eigen werk zijn met maskers en bedrock.

## Hoe te gebruiken (een lat, nooit namaken)
Niets installeren vanuit deze notitie. Nathans pipeline zegt: terrein, zee, vegetatie en licht zijn systemen (Unreal), voorwerpen zijn Blender. Dit gaat over de three.js-kant van EL CARTEL.
1. Lees `INTEGRATION.md` en de README als vergelijking naast de eigen terrein- en zandcode van EL CARTEL: hoe de kijkafstand in ringen is verdeeld, hoe `warmRender` shaders tijdens het laden voorbereidt (anders valt er een frame tot een seconde weg), en hoe de CPU-hoogtevraag overeenkomt met wat getekend wordt.
2. Meet eerst of Nathans doelbrowsers WebGPU hebben. Is het spel voor iedereen in de browser bedoeld, dan is "geen WebGL-pad" een harde grens. Dan blijft het een referentie, geen onderdeel.
3. Wil iemand het toch proberen: één wegwerpproef op een apart testscherm, met een vastgepinde commit, en de framekosten naast het eigen terrein leggen. Een aparte three-versie (r187) kan botsen met de versie van het spel.
4. Voor directed-lighting: gebruik de lijst van wat het doet (globale verlichting, volumetrisch licht, `rig.check()`) als checklist voor het licht van het spel, ook als je het pakket niet neemt. De pakketten die het erbij haalt (`three-mesh-bvh`, `three-gpu-pathtracer`) kosten extra gewicht; dat is niet gemeten.

## Links
- https://github.com/directed-games/directed-desert
- https://github.com/directed-games/directed-lighting
- https://raw.githubusercontent.com/directed-games/directed-desert/main/INTEGRATION.md
- Bericht van de maker: https://x.com/jgrebski/status/2128520261607493776
- Verwant: [[2026-12-03 threejs-devtools-mcp]]

## Foto's
![[kijkers/beelden/x-2128520261607493776.jpg]]
Het beeld is een schermafdruk van het X-artikel van @jgrebski met een kaal duinlandschap in warme kleuren. Het is de maker zijn eigen openingsbeeld.

## Onzeker
- Alle prestatiecijfers (0,95 ms, 0,25 ms voor 3.000 windpluimen, 55 ms voor de snelle bake) komen uit de docs van de maker. Niets is op Nathans machine gemeten.
- De tijd van de volledige fysicamodus staat nergens; de 15 tot 20 seconden uit de README horen bij zijn demo-instelling en machine.
- Een strand of zandbank staat niet in de docs. Of de maskers hier netjes voor werken, is niet geprobeerd.
- De repo is één dag oud: de API kan nog breken, er is één maker, en er zijn geen sterren of gebruikers die het getest hebben.
- Welke browsers WebGPU ondersteunen en of dat voor Nathans spelers genoeg is, heb ik niet nagezocht.
- Of directed-lighting veilig op een gewone telefoon of laptop draait, staat niet in de pagina; er is geen hardwareminimum genoemd.
