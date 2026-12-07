---
bron: https://github.com/chenjd/Render-Crowd-Of-Animated-Characters
datum: 2026-12-03
thema: 4 Realistische mensen en menigtes op het web
soort: techniek (Unity-repo, klassieker)
licentie: MIT (LICENSE in de repo, gh meldt MIT; de Asset Store-versie is een apart, betaald pakket)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een Unity-project waarin skelet-animatie vooraf wordt "gebakken" in een textuur (een animatiekaart): de vertex-shader leest daar per frame de plek van elk punt uit, zodat er geen skinning op de CPU of GPU nodig is. Samen met GPU-instancing geeft dat tienduizenden lopende figuren in een handvol draw calls. De repo dateert van 30 juli 2017 en kreeg zijn laatste commit op 28 december 2024 (Unity 2023 en URP erbij); 1.785 sterren, niet gearchiveerd, geen fork.

## Waarom waardevol voor EL CARTEL
- Het is de bekendste uitleg van het idee "animatie in een textuur" en geeft meetbare getallen: volgens de README 10.000 figuren in ongeveer 20 draw calls, en 7 draw calls met de SRP Batcher. Dat is een meetlat voor wat een menigte op een haven of strand mag kosten.
- Het idee komt terug in de drie three.js-kandidaten van dezelfde ronde (threeSBML, Horde); hier staat het in zijn kale vorm met bijbehorend artikel.

## Hoe te gebruiken
MIT: lezen en de techniek overnemen mag, ook commercieel. De code is Unity (C#, editorvenster, Unity-shaders) en dus niet bruikbaar in three.js; alleen het principe en de getallen zijn van waarde. Als meetlat, niet als mal. Niets gedownload of uitgevoerd.

## Links
- Repo: https://github.com/chenjd/Render-Crowd-Of-Animated-Characters
- Artikel (via de README): https://medium.com/chenjd-xyz/how-to-render-10-000-animated-characters-with-20-draw-calls-in-unity-e30a3036349a

## Onzeker
- Het Medium-artikel zelf heb ik niet geopend; de getallen komen uit de README.
- De 10.000-cijfers zijn de eigen demo-scène van de auteur (eenvoudige figuren, idle- of aanvalsanimatie), geen onafhankelijke meting en niet gemeten op een zwakke laptop of in een browser.
- De demo-modellen komen uit een betaald Asset Store-pakket; hun licentie valt buiten de MIT-licentie van de code.
- Animatiekaarten kosten geheugen en maken vloeiend overvloeien tussen animaties lastiger; dat staat niet in de README.
- Repo is 11 maanden stil: afgewerkt, niet verlaten, maar er komt weinig meer bij.
