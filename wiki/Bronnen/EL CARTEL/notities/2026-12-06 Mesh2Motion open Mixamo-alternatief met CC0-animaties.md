---
bron: https://github.com/Mesh2Motion/mesh2motion-app
datum: 2026-12-06
bron-datum: laatste codecommit 29 november 2026 (3880 sterren, 11 bijdragers, niet gearchiveerd, geen fork); projectsite zegt dat het eind 2023 begon
thema: 4 Realistische mensen en menigtes op het web
soort: repo (webtool voor auto-rigging en animaties, TypeScript met Vite) plus bijbehorende assetrepo
licentie: code MIT (LICENSE-MIT.MD, Copyright 2025 Scott Petrovic); alle modellen, rigs en animaties CC0 (LICENSE-CC0.MD). GitHub toont "Other" omdat er twee licentiebestanden zijn. De assetrepo Mesh2Motion/mesh2motion-assets is CC0-1.0 en bevat daarnaast mappen met derde CC0-pakketten (Kaykit, Quaternius, psx-lowpoly), elk met een eigen License.txt.
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een webapp (live op app.mesh2motion.org, ook lokaal te draaien met `npm install` en `npm run dev`) waarin je een eigen 3D-model laadt, er een skelet in past en daarna uit een bibliotheek animaties kiest die je als GLB meeneemt. Het is bedoeld als open alternatief voor Mixamo. De meegeleverde skeletten zijn mens, vogel, vos (met variaties als kat, hond, paard en panda), paard, draak, spin, slang, kaiju en haai (de projectsite noemt ook vissen). Er is geen account of abonnement nodig; de site zegt dat de animaties met de hand zijn geanimeerd en dat een deel van de menselijke animaties van Quaternius komt. In de assetrepo staat ook een map met motion-capture-bewerkingen (BVH-opnames die op het eigen skelet zijn geretarget).

## Waarom waardevol voor EL CARTEL
- De Gaussian-VRM-notitie noemt Mixamo als animatiebron maar die telt niet mee (Adobe-account). Dit is de vrije vervanger, met code én animaties onder een licentie die commercieel gebruik toestaat.
- In de repo staan 250 menselijke animatiebestanden. Ik heb de bestandsnamen gelezen: er zitten werkanimaties bij die bij een haven passen (fishing-cast, fishing-reel, fishing-catch, hammering, shovel-dig, texting-walk, idle-talkingphone, sitting-talking, walk-relaxed, walk-carry, driving, idle-rail), naast veel gevecht en fantasy die wij niet nodig hebben. De site zegt "meer dan 170 animaties", dus het getal in de repo (250 bestanden, inclusief rest-pose en varianten met root motion) en op de site loopt uiteen.
- Het vogelskelet heeft negen animaties (flap, glide, take-off, land, hop, walk, idle, death, rest-pose) en twee variaties, meeuw en adelaar. Zeemeeuwen en pelikanen boven een tropische haven is precies het soort levende achtergrond dat EL CARTEL mist.
- Een skeleton dat door honderden animaties gedeeld wordt past bij menigten: één skelet, veel figuren (zie de Quaternius- en retargeting-notities).

## Hoe te gebruiken
- Als gereedschap en als bron van animaties voor figuren die wij zelf maken: het model door de tool halen en de GLB-animaties in three.js afspelen. CC0 betekent geen bronvermelding nodig, maar noteer de bron toch in de credits.
- Controleer per bestand de herkomst voor je een animatie bundelt. De derde-partijpakketten in de assetrepo hebben hun eigen License.txt (ook CC0 volgens de repo, maar lees het zelf).
- Nooit namaken: de eigen modellen van Mesh2Motion zijn laag-polygoon (de menselijke basis is ongeveer 530 KB, de psx-figuren ongeveer 280 tot 420 KB). Voor EL CARTEL zijn ze een rig-test, geen eindmodel; de realistische figuren komen van elders (Rocketbox, MPFB2) en worden dan met de tool gerigd of geretarget.
- Niet nodig om de repo te forken: gebruik de live app of draai lokaal.

## Links
- Repo: https://github.com/Mesh2Motion/mesh2motion-app
- Live app: https://app.mesh2motion.org/
- Projectsite: https://mesh2motion.org/
- Assets (Blender-bronnen en mocap): https://github.com/Mesh2Motion/mesh2motion-assets
- Vrije licenties: LICENSE-CC0.MD en LICENSE-MIT.MD in de root van de app-repo

## Onzeker
- Niet gedraaid of getest: ik weet niet hoe goed het automatisch passen van het skelet is op een realistisch model, en of de handgemaakte animaties natuurlijk genoeg zijn voor een realistische menigte. Het gaat om één ontwikkelaar die het naast zijn werk bouwt; de README zegt het zelf ("nights and weekends").
- De README zegt dat alleen GLB/GLTF wordt geladen, de projectsite zegt ook FBX en DAE. Welke van de twee klopt, heb ik niet nagegaan.
- Herkomst van de mocap-animaties: de map "raw captures" bevat BVH-bestanden (onder meer fishing-cast, golf-drive); de bron en licentie van die opnames heb ik niet gevonden. Wie ze gebruikt, moet dat eerst zelf nagaan.
- Er zijn geen releases of versietags in de repo; de repo verandert dagelijks (laatste week: API voor animaties, CI-bouw). Pin dus een commit als we iets overnemen.
- Het aantal vogel- en diertypes dat nuttig is voor ons: vogel en haai (water) zijn denkbaar, de rest niet.
