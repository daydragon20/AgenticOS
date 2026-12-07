---
bron: https://www.cse.chalmers.se/~uffe/clustered_shading_preprint.pdf
datum: 2026-12-06
thema: three.js duizenden lichten/nacht/clustered lighting (oorspronkelijk artikel)
soort: onderzoeksartikel (klassieker)
licentie: onbekend (preprint van de auteurs, High Performance Graphics 2012; geen gebruikslicentie gevonden; alleen lezen en citeren, geen overname)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Het oorspronkelijke artikel (10 bladzijden, Ola Olsson, Markus Billeter en Ulf Assarsson, Chalmers, 2012) dat clustered shading voorstelt: beeldpunten met gelijke eigenschappen (positie in 3D en eventueel normaal) worden in clusters gegroepeerd, en elk cluster krijgt alleen de lichten die het raken. Tiled shading groepeert alleen op 2D-schermpositie. Het is de bron achter de clustered-aanpakken in onze andere notities (three.js `ClusteredLighting`, `three-cluster-lights`, Shade); het artikel zelf was nog niet vastgelegd.

## Waarom waardevol voor EL CARTEL
Cijfers uit de PDF zelf (gelezen met pypdf, bijschrift Figuur 1 en Tabel 2):
- Scène met ongeveer 2400 lichten (Necropolis, uit de Unreal Development Kit): 17 ms voor hun methode (2,3 ms clusteren, 1,5 ms lichtindeling, 5,6 ms shading) tegen 26 ms voor tiled shading (1,0 ms indeling en 17,7 ms shading). De rest van de frametijd gaat naar de G-buffers en naar het tekenen van de lichtbollen.
- Lichtindeling schaalt met het aantal lichten (Tabel 2): bij 32 lichten 0,71 ms (geclusterd) tegen 0,24 ms (tiled); bij 1024 lichten 0,73 tegen 0,51 ms; bij 32.768 lichten 1,42 tegen 9,31 ms; bij 1.048.576 lichten 5,73 tegen 341,56 ms. Bij 1 miljoen lichten meldt het artikel meer dan 35 fps.
- Kruispunt tussen tiled en geclusterd: hoogstens ongeveer 2000 lichten; bij weinig lichten is geclusterd iets duurder in indeling, maar de frametijd varieert minder met het gezichtspunt. Bij Sponza met 10.000 willekeurige lichten: Deferred 97,1 ms en TiledForward 23,6 ms.
- Voor ons: wie in EL CARTEL een eilandnacht met een paar honderd lichten wil, ziet hier waarom de winst pas bij veel lichten groot wordt; en de meetlat voor "lichtindeling in ms per aantal lichten" is nu een primair getal in plaats van een forumpost.

## Hoe te gebruiken
Alleen als meetlat en achtergrond: het is een artikel, geen code, en er is geen licentie om tekst of figuren over te nemen. Gebruik de getallen om de metingen van onze eigen clustered-proef te beoordelen (vergelijk verhoudingen, niet absolute ms: 2012-hardware). Niets namaken.

## Links
- PDF: https://www.cse.chalmers.se/~uffe/clustered_shading_preprint.pdf
- Andere notities die ernaar verwijzen: "three.js ClusteredLighting addon", "three-cluster-lights", "Clustered rendering WebGPU Shade cijfers"

## Onzeker
- Hardware: de metingen zijn volgens het artikel gedaan op een NVIDIA GTX 480 "unless otherwise indicated"; bij Figuur 1 en Tabel 2 staat geen andere kaart vermeld. De resolutie heb ik in de tekst niet gevonden.
- De 17 ms tegen 26 ms zijn ruwe frametijden, ook met debugwerk (lichtbollen met `glutSolidSphere()`), dus niet puur de lichtkosten.
- Het is een deferred/CUDA-opzet van 2012; de forward-variant is beschreven maar de cijfers hierboven horen bij deferred. Eén lezing met pypdf; de getallen in Tabel 2 heb ik uit de uitgepakte tekst gelezen, niet uit het beeld.
- Preprint ("submitted to High Performance Graphics"): de definitieve gepubliceerde versie kan afwijken.
