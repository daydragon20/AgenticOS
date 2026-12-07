---
bron: https://github.com/makehumancommunity/mpfb2
datum: 2026-12-03
thema: 4 Realistische mensen en menigtes op het web
soort: tool (Blender-extensie, mensgenerator)
licentie: code GPLv3 (LICENSE.CODE.md), assets CC0 1.0 (LICENSE.ASSETS.md), output vrij volgens LICENSE.md sectie D
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
MPFB2 is de opvolger van MakeHuman als extensie in Blender (vanaf Blender 4.2). Je stelt met schuifregelaars een realistisch mens samen (lichaamsbouw, leeftijd, afkomst, gezicht), met huid, haar, kleding, rig, poses en expressies, en exporteert dat. 823 sterren, laatste push 26-11-2026, niet gearchiveerd.

## Waarom waardevol voor EL CARTEL
- Volgens de 3D-pipeline is Blender de plek voor voorwerpen en personages: MPFB2 geeft daar een realistisch basismens in plaats van een cartoonfiguur of een zelfgemaakt poppetje.
- Met één basismesh en veel varianten (lengte, gewicht, huidskleur, kleding) maak je een hele bevolking voor havens, markten en landingsbanen, allemaal met dezelfde rig. Dat past bij instancing en gedeelde animaties voor menigtes.
- Een MPFB-avatar is in TalkingHead al als CC0-voorbeeld gebruikt (zie [[2026-12-03 TalkingHead lipsync en gezichtsanimatie]]): de keten Blender naar GLB naar three.js met gezichtsanimatie is dus al door anderen gelopen.

## Hoe te gebruiken
- Alleen als bouwtool in Blender; de GPL-code komt niet in het spel. De assets zijn CC0 en het makersteam claimt niets op exports, renders of opgeslagen modellen, dus commercieel gebruik van de GLB's mag.
- Exporteren naar GLB, daarna verkleinen met [[2026-12-03 meshoptimizer en gltfpack]] en keuren met [[2026-12-03 glTF-Validator als asset-poort]].
- Het is een meetlat en vertrekpunt, geen eindkwaliteit: huidshaders, haar en kleding moeten in three.js opnieuw beoordeeld worden naast een referentiebeeld.

## Links
- Repo: https://github.com/makehumancommunity/mpfb2
- Docs en FAQ: https://static.makehumancommunity.org/mpfb.html
- Licentie: LICENSE.md, LICENSE.ASSETS.md, LICENSE.CODE.md in de repo

## Onzeker
- Extra assetpakketten (meer kleding, huiden, haar) komen van de MakeHuman-site; of elk los pakket ook CC0 is, is niet per pakket gecontroleerd. Sommige gemeenschapsassets kunnen CC-BY zijn.
- Polycount en draw calls van een standaardmens met kleding en haar zijn niet gemeten; voor menigtes op een schoollaptop zijn LOD's of impostors nodig.
- Realisme van huid en haar in de browser is niet getest; "realistisch in Blender-render" is niet "realistisch in WebGL".
