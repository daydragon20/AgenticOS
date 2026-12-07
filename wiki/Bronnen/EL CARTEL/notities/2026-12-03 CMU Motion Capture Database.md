---
bron: https://mocap.cs.cmu.edu/
datum: 2026-12-03
thema: 4 Realistische mensen en menigtes op het web
soort: dataset (motion capture)
licentie: eigen CMU-voorwaarden (geen standaardlicentie)
commercieel: ja (in een product opnemen mag; de data zelf doorverkopen niet)
tags: [el-cartel, bron]
---

## Wat het is
De klassieke motion-capture-verzameling van het Graphics Lab van Carnegie Mellon, gefinancierd door de NSF: duizenden opnames van echte acteurs (lopen, rennen, zitten, praten met gebaren, dragen, vechten, enz.). De ruwe data staat in ASF/AMC; een BVH-omzetting van 2548 bewegingen bestaat sinds 2010 (cgspeed, voor Daz-rigs). Het is oud, maar een klassieker die nog altijd gebruikt wordt.

## Waarom waardevol voor EL CARTEL
- NPC's op kades, markten en vliegvelden hebben veel gewone, menselijke bewegingen nodig (slenteren, wachten, dozen dragen, praten). Echte opnames geven natuurlijkere beweging dan met de hand geanimeerde cycli.
- three.js heeft een BVHLoader; na retargeting op de rig van de MPFB-mensen ([[2026-12-03 MPFB2 realistische mensen uit Blender]]) kunnen clips gedeeld worden door een hele menigte.

## Hoe te gebruiken
- Volgens de FAQ van CMU mag de data in commercieel verkochte producten zitten, maar je mag de data niet rechtstreeks doorverkopen, ook niet omgezet. Bij publicatie van resultaten vraagt CMU een vermelding van mocap.cs.cmu.edu; die zetten we sowieso in de credits.
- Clips in Blender opschonen (voetglijden, ruis), retargeten en als korte animatieclips in GLB bakken. Nooit de ruwe dataset in de game-download meeleveren.
- Meetlat voor natuurlijke beweging, niet om scenes uit na te spelen.

## Links
- Database en FAQ: https://mocap.cs.cmu.edu/ (de FAQ-pagina bevat de gebruiksvoorwaarden)
- BVH-release (Daz-vriendelijk, 2548 bewegingen): https://www.sites.google.com/a/cgspeed.com/cgspeed/motion-capture/the-daz-friendly-bvh-release-of-cmus-motion-capture-database

## Onzeker
- Het TLS-certificaat van mocap.cs.cmu.edu werd door WebFetch niet geverifieerd; de voorwaarden zijn via curl zonder certificaatcontrole gelezen.
- De BVH-release staat op MediaFire (2010); de pagina zegt dat downloads soms falen. Niet gedownload of getest.
- Kwaliteit verschilt per opname (voetglijden, oude markerdata, geen vingers en geen gezicht). Moet per clip gekeurd worden.
- De voorwaarden zijn geen standaardlicentie; voor een commerciële release is een korte juridische check verstandig.
