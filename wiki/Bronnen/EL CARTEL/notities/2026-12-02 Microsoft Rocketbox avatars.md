---
bron: https://github.com/microsoft/Microsoft-Rocketbox
datum: 2026-12-02
thema: Realistische mensen en menigtes op het web
soort: bibliotheek
licentie: MIT (LICENSE.md in de repo, copyright 2020 Microsoft; README noemt de licentiewijziging van november 2020)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een bibliotheek van 115 geriggde mensfiguren (volwassenen, kinderen, beroepen) die Microsoft in 2020 onder MIT vrijgaf, plus 417 animaties (april 2022), gezichtsblendshapes (visemes, FACS, ARkit) en ook een map met dieren. Elk figuur komt in vier detailniveaus (hipoly, midpoly, lowpoly, ultralowpoly), de bestanden zijn FBX met texturen. De repo is gearchiveerd (alleen-lezen); de laatste commit is van 2 oktober 2022.

## Waarom waardevol voor EL CARTEL
- Het is een klassieker: de README noemt zichzelf de standaard in onderzoekslabs voor menigtesimulatie en sociale VR. De licentie is ruim (MIT, geen "alleen onderzoek" meer), wat bij mensenfiguren zeldzaam is.
- De vier meegeleverde LOD-niveaus per figuur zijn precies wat een menigte op een haven of strand nodig heeft: dichtbij het zware net, ver weg het ultralaag net. Je hoeft die ketens niet zelf te bouwen.
- Texturen zijn volgens de README te mixen tussen figuren, wat variatie in een menigte goedkoop maakt.
- Als meetlat: laat zien welk niveau van realisme, rig en polygoonaantal een gratis standaardmens heeft. Een eigen figuur moet daar minstens overheen.

## Hoe te gebruiken
MIT: vrij te gebruiken, ook commercieel, copyrightregel meenemen. Geen "namaken": dit is bruikbaar materiaal of meetlat, geen stijlmal. De repo is Unity-gericht (import-script voor de 3ds Max-materialen); voor three.js moet je FBX naar glTF omzetten en de materialen (haar-transparantie) zelf nakijken. De repo is ongeveer 4,1 GB groot (gh meldt 4.110.641 KB): niet volledig klonen. Haal een paar figuren op met een sparse checkout, en vraag eerst Nathan (opslagregel: boven 2 GB eerst kijken, boven 5 GB vragen). Niets gedownload tijdens deze keuring.

## Links
- Repo: https://github.com/microsoft/Microsoft-Rocketbox
- Aankondiging: https://www.microsoft.com/en-us/research/blog/microsoft-rocketbox-avatar-library-now-available-for-research-and-academic-use/
- Paper (Frontiers in Virtual Reality, DOI 10.3389/frvir.2020.561558): https://www.frontiersin.org/articles/10.3389/frvir.2020.561558/abstract

## Onzeker
- Gearchiveerd en vier jaar stil: er komen geen fixes meer. Ik beoordeel het als klassieker; de zoeker had "laatste update juni 2022", de feitelijke laatste commit is 2 oktober 2022 (alleen README).
- Het zijn figuren uit ongeveer 2010-2020 in zakelijke en alledaagse kleding. Hoe ze er naast het beeld van EL CARTEL uitzien (tropisch, stedelijk, jaren-zeventig of anders), is niet getest.
- Het zijn bestanden voor 3ds Max en Unity; of de FBX's zonder gedoe in three.js laden (skelet, T-pose, materialen), heb ik niet geprobeerd.
- Of de huidskleur- en kledingdiversiteit past bij een tropische setting, heb ik niet nagekeken.
- Het skelet is een eigen Biped-achtig skelet; hergebruik van andere animatiebibliotheken (zoals Quaternius UAL) vraagt retargeting, niet getest.
