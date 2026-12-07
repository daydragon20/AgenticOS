---
bron: https://x.com/rewind02/status/2128186995012698488
datum: 2026-12-03
thema: 4 Realistische mensen en menigtes / 6 AI-agents die games bouwen
soort: werkwijze (X-post van één maker, 2 december 2026, met een video van 4 seconden)
licentie: geen (post); Higgsfield-uitvoer volgens plan en accountvoorwaarden, niet nagelezen
commercieel: alleen de volgorde van de stappen; het nagebouwde personage niet (merk van een ander); Higgsfield-uitvoer onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een maker laat Claude Opus 5.5 via MCP drie programma's aansturen (Higgsfield, Blender en Unreal 5) om van referentiebeelden een geriggd en geanimeerd personage te maken. Het voorbeeld is een bekend personage uit GTA 6. Dat is het merk van een ander en voor EL CARTEL dus niet bruikbaar. Alleen de volgorde van de stappen telt.

De negen stappen, in eigen woorden:
1. Referentiebeelden van voren, opzij en schuin, in A-pose met de armen los van het lijf. Controle: alle drie tonen dezelfde persoon.
2. Het model schrijft een personagespec: verhoudingen, haar, elk kledingstuk.
3. Image-to-3D via de Higgsfield-MCP, met meerdere pogingen. Het model kiest de beste GLB.
4. In Blender normals, schaal en clipping rechtzetten. Controle op schouders, heupen en knieën.
5. Automatisch riggen. Het model controleert de weights in Blender.
6. Animaties (stilstaan en wandelen), met retargeting als het skelet afwijkt.
7. Pas dan de PBR-materialen (mat leer, stof, huid met subsurface scattering).
8. Import als skeletal mesh in Unreal, met Lumen-licht.
9. Een keurscène in Unreal: grijze studio, een tweede camera en de naam van de clip op het scherm. Pas na die keuring gaat het personage een level in.

De kernregel: **eerst de vervorming controleren, dan pas materialen.** Als schouders en knieën verkeerd plooien, redt mooi leer de wandelanimatie niet.

## Waarom waardevol
- De volgorde voorkomt verspild werk. Materialen en details komen pas als het skelet goed buigt. Dat geldt ook voor de NPC's en menigtes van EL CARTEL, ongeacht welke tool het model maakt.
- De vaste keurscène (neutraal licht, vaste camera, clipnaam in beeld) is een goede poort. Elk personage wordt in dezelfde omstandigheden bekeken, en het beeld is het bewijs. Dat past bij Nathans regel "klaar = het beeld naast de referentie".
- "Meerdere pogingen genereren en de beste kiezen" is eerlijker dan hopen dat de eerste goed is.

## Hoe te gebruiken
Lat, geen mal. De volgorde en de keurscène als controlelijst naast de personagestap in `C:\Dev\3D_PIPELINE\PIPELINE.md`. Bijvoorbeeld een poort "vervormingstest geslaagd (schouders, heupen, knieën in de wandelcyclus) vóór de materialen".

Kanttekeningen voor Nathans werkregels:
- In de post keurt hetzelfde model (Opus) zijn eigen stappen. Volgens Nathans regels keurt een verse keurder op een ander model (Sonnet), liefst op het beeld van de keurscène.
- Voor image-to-3D heeft Nathan al `tripo` (eerst `--dry-run`). Higgsfield werkt met betaalde credits. Dat is een geld-poort, en de rechten op de uitvoer hangen af van het plan. Eerst kijken of het personage al bestaat: [[2026-12-03 MPFB2 realistische mensen uit Blender]], [[2026-12-02 Microsoft Rocketbox avatars]], [[2026-12-02 Quaternius Universal Animation Library]].
- Geen herkenbare echte of bestaande merkpersonages namaken.

## Links
- Post: https://x.com/rewind02/status/2128186995012698488 (X gaf 402; gelezen via de openbare spiegel api.fxtwitter.com)
- Higgsfield Blender-plugin (tabs 3D Model en Character Animation, auto-rig, credits): https://higgsfield.ai/blog/higgsfield-blender-plugin
- Kritische bespreking van de plugin: https://digitalproduction.com/2026/09/23/higgsfield-brings-ai-generation-into-blender-oh-goodey/
- Verwant: [[2026-12-03 Epic Unreal-plugin en Unreal MCP in de praktijk]] (zelfde maker, Unreal-kant), [[2026-12-03 glTF-Validator als asset-poort]]

## Foto's
Geen beeld gemeld.

## Onzeker
- Eén maker, één personage, een video van 4 seconden. Er staan geen metingen in: niet hoeveel pogingen het kostte, niet hoe lang, niet wat het kostte in credits.
- Welke tool het riggen echt doet, is niet helemaal duidelijk. De post wijst naar Higgsfield. De Higgsfield-pagina bevestigt een automatische rig in Blender (armature met weights), maar niet de hele keten van één beeld tot rig via MCP.
- Digital Production waarschuwt dat gegenereerde animatie geen productierig is, en dat precieze wijzigingen vaak betekenen dat je opnieuw genereert.
- De voorwaarden van Higgsfield over commercieel gebruik heb ik niet zelf gelezen.
