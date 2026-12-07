---
bron: https://poki.com/blog/how-we-made-cannon-clash-load-fast-and-boosted-conversion
datum: 2026-12-05
thema: 11 Browsergames die indruk maken
soort: postmortem (Elanra Studios op de Poki-blog, 11 november 2024, PlayCanvas)
licentie: © Poki / de auteur, geen open licentie
commercieel: ja (getallen en werkwijze als meetlat; tekst niet kopiëren)
tags: [el-cartel, bron]
---

## Wat het is
Een postmortem van Leonidas Maliokas (Elanra Studios) over hoe hun 3D-browserspel Cannon Clash snel laadt op Poki. Eindresultaat: een download van 2,4 MB in 76 verzoeken en 81 % van de bezoekers die echt begint te spelen in Poki's "Web Fit"-test. Het spel is in PlayCanvas (WebGL) gemaakt, niet in three.js.

## Waarom waardevol voor EL CARTEL
- **Gemeten winst per stap, op echte bestanden:** een GLB ging met Draco van 3,88 MB naar 387 KB (bijna 10 keer kleiner); een spritesheet van een explosie met Basis van 406 KB naar 46,3 KB; botsingsmodellen in Blender vereenvoudigd van 9,5K naar 437 polygonen.
- **Een lat voor de eerste minuut:** Poki noemt in het artikel meer dan 70 % "speelbereid" solide en meer dan 80 % uitzonderlijk. Dat is een meetbaar doel voor de start van EL CARTEL, naast de 10 seconden uit de Poki-eisen.
- **Werkwijze die naar three.js vertaalt:** alleen kritieke assets vooraf, de rest na de start; modellen samen in één GLB en UI in één spritesheet (minder verzoeken); alle materialen in het eerste beeld renderen zodat shaders vooraf compileren, en minder unieke materialen; geen startmenu maar meteen spelen (playtests toonden dat spelers direct wilden beginnen), nieuwe systemen pas golf na golf uitgelegd.
- Voor een open-wereld-vliegspel is het startpakket de moeilijkste poort; dit is een spel dat die poort met getallen haalde.

## Hoe te gebruiken
Als meetlat: tel bytes en verzoeken van de eerste download, meet hoeveel testspelers binnen de eerste minuut echt vliegen, en zet onze stappen naast deze lijst. In three.js zijn de equivalenten Draco of meshopt (`gltfpack`, zie de meshoptimizer-notitie), KTX2/Basis-texturen en `renderer.compileAsync`. Geen tekst of afbeeldingen van de blog overnemen.

## Links
- Blog: https://poki.com/blog/how-we-made-cannon-clash-load-fast-and-boosted-conversion
- Verwant: [[2026-12-04 Poki eisen en WebGPU-aandeel juni 2026]], [[2026-12-03 Vortelli pizza-bezorgspel eilandchunks en 5 MB]], [[2026-12-03 meshoptimizer en gltfpack]]

## Aanvulling 07-12-2026: Mouse Trouble (Ryan Fitzpatrick, three.js)
Devlog van 13-04-2026 (https://ryanfitzpatrickio.pages.dev/blog/mouse-trouble/, speelbaar op mouse.ryanfitzpatrick.io; geen repo, geen licentie, dus alleen ideeën). Zelfde splitsing als hierboven, nu in three.js: vóór het eerste beeld alleen de geriggde muis-GLB en de keuken (JSON-indeling) blokkeren, met een procedurele muis van capsule en bol als noodgeval; de rest (props, kat, roofdier, geluid) laadt daarna, elk model één keer en dan geïnstanced. Instellingen die er letterlijk staan: texturen opnieuw naar WebP op 512 bij 512, kwaliteit 72; meshopt-compressie met 14-bit posities, 10-bit normalen en 12-bit UV's; de meshopt-decoder lazy geïmporteerd; geluid mono AAC op 72 kbps; Vite zonder code-splitting. Bruikbaar als startinstelling voor onze assetketen naast `gltfpack`. Onzeker: de post geeft geen megabytes, laadtijden of fps (de "acht" en "twee seconden" zijn voorbeelden), dus de winst is niet gemeten; het is een jamspel met één kamer.

## Onzeker
- Er is geen "voor"-totaal: alleen de eindgrootte en losse voorbeelden per bestand. Hoeveel elke stap aan de 81 % bijdroeg, staat er niet; het is één spel, geen vergelijkende test.
- Laadtijden in seconden worden niet gegeven.
- Cannon Clash is een klein arenaspel met golven, geen open wereld; 2,4 MB is voor EL CARTEL alleen haalbaar voor het startpakket, niet voor de hele archipel.
- PlayCanvas regelt minificatie en concatenatie zelf; in een three.js-build moet je dat met de eigen bundler doen.
