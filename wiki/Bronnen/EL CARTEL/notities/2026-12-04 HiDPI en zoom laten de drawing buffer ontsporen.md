---
bron: https://discourse.threejs.org/t/hidpi-fractional-scaling-performance-pitfalls-and-best-practices/87114
datum: 2026-12-04
thema: 9 Prestaties op zwakke laptops
soort: werkwijze
licentie: forumposts zonder licentie; het codevoorbeeld staat in de three.js-handleiding (MIT, three.js-repo)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een draad op het three.js-forum (21 tot 25 september 2025) over hoe de gewone opzet `setPixelRatio(devicePixelRatio)` plus `setSize(innerWidth, innerHeight)` een renderbuffer kan maken die groter is dan het fysieke scherm. De draad leidde tot een samengevoegde aanvulling van de officiële handleiding (PR #31942, 26-09-2025) en een gesloten issue over browserzoom (#31943).

## Waarom waardevol voor EL CARTEL
- Twee concrete valkuilen die precies op laptops opduiken. Eén: bij fractionele schaal (bv. 150 %) klopt breedte × DPR niet meer met de echte pixels, wat extra GPU-last, lagere fps en meer stroomverbruik geeft. Twee: zoom verandert de DPR na het laden; gkjohnson toont een voorbeeld waarin het canvas 14.400 px breed wordt waar 3.600 px juist was.
- De three.js-handleiding (`manual/en/responsive.html`, sectie "HD-DPI: Limiting maximum drawing buffer size") geeft nu een kort codevoorbeeld: begrens het totaal aantal pixels (standaard 3840 × 2160) en schaal breedte en hoogte met de vierkantswortel terug.
- Aanvullende raad uit de draad: de DPR voor fill-rate-gebonden scènes begrenzen (rond 1,5 genoemd) en `setPixelRatio` opnieuw aanroepen in de resize-handler, omdat de DPR bij zoom wijzigt.

## Hoe te gebruiken
Overnemen als vaste regel in onze renderer-opzet: pixelplafond plus DPR-plafond, en de DPR opnieuw lezen bij elke resize. De handleidingcode is MIT (three.js). Meetlat: op een laptop met 150 % schaal en browserzoom 80 % moet de drawing buffer nooit boven het plafond uitkomen; log `renderer.getDrawingBufferSize()` in de prestatie-HUD.

## Links
- Draad: https://discourse.threejs.org/t/hidpi-fractional-scaling-performance-pitfalls-and-best-practices/87114
- Handleiding-PR (samengevoegd): https://github.com/mrdoob/three.js/pull/31942
- Zoom-issue: https://github.com/mrdoob/three.js/issues/31943
- Handleiding: https://threejs.org/manual/#en/responsive
- Verwant: [[notities/2026-12-02 three.js forum pixelRatio op basis van fps]]

## Onzeker
- Geen fps- of ms-metingen in de tekst; de metingen van de vraagsteller staan in een spreadsheet en beeld die niet leesbaar waren.
- gkjohnson kon het probleem op macOS niet nabootsen en vermoedt dat het vooral Linux treft (DPR naar boven afgerond); hoe Windows met 125/150 % schaal zich gedraagt, is niet in de draad gemeten.
- Het zoom-issue werd gesloten zonder wijziging in de three.js-voorbeelden; de oplossing ligt bij onze eigen code.
