---
bron: https://discourse.threejs.org/t/large-number-of-shadows-webgpu/91223
datum: 2026-12-03
thema: three.js lichten/nacht/clustered lighting
soort: techniek
licentie: onbekend (forumpost; geen code of licentie gepubliceerd)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een showcase-thread op het three.js-forum van Usnul (eerste post 2026-04-25, vervolg 2026-05-03) over veel schaduwwerpende lichten in zijn WebGPU-engine. Eén richtingslicht met drie CSM-cascades en 130 puntlichten schrijven alle schaduwen in één gedeeld atlas; per frame krijgt een vast budget aan updates de lichten die de meeste schermruimte beslaan. Het vervolg toont de Bistro-scène met 129 schaduwlichten.

## Waarom waardevol voor EL CARTEL
- Een concreet ontwerp voor de vraag "hoe geef je honderd lantaarns schaduw": score per licht, vast updatebudget per frame, en een inhaalmechanisme zodat elk zichtbaar licht uiteindelijk wordt bijgewerkt. Alles in één atlas, ook de zon-cascades.
- De resolutie hoort niet bij het licht maar verandert in de tijd. Voorbeeldverdeling uit de eerste post: ongeveer vijf lichten op 1024, een paar op 512, enkele op 128, veel op 64 en één op 32; onzichtbare lichten krijgen minimaal 32x32. Dat geeft een richtgetal voor een schaduwbudget van een nachtelijke haven.
- De Bistro-scène gebruikt gloeilampen, hanglampen en straatlampen als puntlichten, gevelstralers en een fietslamp als spots, en een zwakke maan als richtingslicht. Dat is de lichtsoort-verdeling van een nachtelijk dorp.
- Past bij de eerdere Shade-thread in deze map, maar dan voor schaduwen in plaats van het indelen van lichten.

## Hoe te gebruiken
Alleen als ontwerp en meetlat: er is geen code en geen licentie, dus niets over te nemen. Gebruik de beschreven aanpak (score, budget, inhalen) als lijst van vragen bij onze eigen schaduwlichten, en meet zelf.

## Links
- Thread: https://discourse.threejs.org/t/large-number-of-shadows-webgpu/91223
- Verwant: notitie "Clustered rendering WebGPU Shade cijfers" in deze map

## Onzeker
- Geen FPS-cijfers in de thread; de maker zegt alleen dat het "pretty well" draait. Hardware onbekend.
- Geen code en geen links naar de bron, alleen filmpjes en afbeeldingen; niet reproduceerbaar.
- Geen three.js-onderhouder reageerde in de thread (drie reacties, vooral bewondering).
- Het is zijn eigen engine (Shade), geen three.js; het is dus een idee, geen bouwsteen voor ons project. Een eigen render-pad voor lokale lichten staat bij hem als toekomstplan.
- De lichten in de Bistro-scène heten in de post geen lantaarns; ze worden verdeeld over lampsoorten.
