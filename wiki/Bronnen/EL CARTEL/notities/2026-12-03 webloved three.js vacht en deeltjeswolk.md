---
bron: https://threejs.org/docs/api/en/materials/MeshPhysicalMaterial.html (de officiële documentatie van het materiaal)
melding: https://www.tiktok.com/@webloved/video/7691673841256369430 (vacht) ; https://www.tiktok.com/@webloved/video/7685861608068844822 (deeltjeswolk)
datum: 2026-12-03
thema: three.js-technieken voor vacht en een zwevende deeltjeswolk
soort: twee TikTok-demonstraties van één maker; de waarden zijn zijn bewering
licentie: geen code of repo gevonden; three.js zelf MIT
commercieel: technieken zijn algemeen; er is niets overgenomen
tags: [el-cartel, bron]
---

# webloved: vacht met sheen en een wolk van 40.000 punten

## Wat het is
Twee korte filmpjes van dezelfde maker (de ondertitel verwijst naar een Claude-cursus in zijn profiel). Ik kon de video's niet laden en er is geen transcript. Wat hieronder staat, komt uit de beschrijving die de kijkers meegaven en is niet nagegaan:
- **Vacht (video 1):** `MeshPhysicalMaterial` met roughness 0,9, sheen 1 en sheenRoughness 0,5, een HDR-omgeving, een hoofdlicht (sterkte 2) en een randlicht (1,5), geen omgevingslicht en een gloeiend oog met bloom.
- **Wolk (video 2):** 40.000 punten in een doos, bewogen met curl-ruis (drie metingen), teruglopen aan de randen van de doos (wrap) en een puntgrootte die van de diepte afhangt.

## Controle tegen de bron
- **Sheen bestaat echt.** De documentatie noemt sheen als laag voor stof en vacht, met intensiteit van 0 tot 1 (standaard 0), sheenRoughness (standaard 1) en een tint `sheenColor` die **standaard zwart is**. Met een zwarte tint is er geen zichtbaar effect, dus "sheen 1" alleen is niet genoeg: er moet ook een sheenColor staan. Dat noemt de bewering niet.
- De documentatie waarschuwt dat dit materiaal per pixel duurder is dan de andere. Voor veel dieren of planten tegelijk moet dat gemeten worden.
- **Curl-ruis met wrap** is een gewone techniek voor zwevende deeltjes, in three.js ook als GPU-berekening mogelijk (het officiële voorbeeld met aantrekkingsdeeltjes in TSL is het beginpunt). Een kant-en-klaar voorbeeld met curl-ruis in TSL vond ik niet.
- Wat "drie metingen" precies zijn (de curl vraagt een veldgradiënt), staat niet in de beschrijving.

## Waarom waardevol
- **Wolk:** een kleine, goedkope laag omgevingsdeeltjes (stof, stuifmeel, spuitwater, insecten, as) die rond de camera blijft, past bij vliegen, varen en rijden. Door de punten aan de randen van een doos rond de camera terug te laten komen, blijft de dichtheid gelijk zonder nieuwe deeltjes aan te maken. Een puntgrootte naar diepte geeft hoogte in het beeld.
- **Vacht:** voor dieren of kleding op het eiland een goedkoop alternatief voor echte haren; alleen als er dieren in het spel komen.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor omgevingsdeeltjes:** een vast aantal punten (bijvoorbeeld 40.000 als beginpunt), gemeten in milliseconden per frame op Nathans pc, met controle dat er geen zichtbare sprong is bij het teruglopen aan de rand.
- **Lat voor vacht:** een proef met sheen mét sheenColor, naast een foto van het echte dier, op het driehoeks- en pixelbudget.
- De waarden uit de video zijn beginpunten, geen feiten. Eerst een beeld van een echt dier of echte lucht zoeken, dan afstellen.
- Niets installeren.

## Links
- Video vacht: https://www.tiktok.com/@webloved/video/7691673841256369430
- Video wolk: https://www.tiktok.com/@webloved/video/7685861608068844822
- Documentatie MeshPhysicalMaterial: https://threejs.org/docs/api/en/materials/MeshPhysicalMaterial.html
- Verwant: [[notities/2026-12-03 mrdoob Erosion kloof en gebakken radiosity]], [[notities/2026-12-03 Codevember 2026 spite en akella reeksen]]

## Foto's
![[kijkers/beelden/tt-7691673841256369430-1.jpg]]
(Alleen een schermopname van de video met een laptop; geen gegevens te lezen.)

## Onzeker
- Alle getallen komen uit de beschrijving van de kijkers; de video's kon ik niet laden. Of de maker hetzelfde zegt, weet ik niet.
- Er is geen repo of code. Wat er in beeld te zien was, kan ik niet beoordelen.
- Niets gedraaid. De bewering is alleen op het bestaan van de sheen-eigenschappen gecontroleerd.
