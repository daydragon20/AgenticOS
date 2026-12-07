---
bron: https://doi.org/10.1145/3618337
datum: 2026-12-04
thema: 2 Duizenden lichten en nacht
soort: paper
licentie: wetenschappelijk artikel, ACM Transactions on Graphics 42(6), 2023; auteursrecht bij uitgever en auteurs; gelezen via de kopie op de site van het lab
commercieel: onbekend (geen code; de methode komt deels van een bedrijf, Prometech, octrooien niet nagekeken)
tags: [el-cartel, bron]
---

## Wat het is
"Efficient Visualization of Light Pollution for the Night Sky" van Yoshinori Dobashi, Naoto Ishikawa en Kei Iwasaki (SIGGRAPH Asia 2023). Het rekent hoe het licht van steden in de lucht verstrooit en als gloed aan de nachthemel hangt. De verdeling van die gloed wordt vooraf berekend voor veel plekken en weersoorten, en samengeperst met PCA en FFT, zodat de gloed van duizenden lichtcellen snel op te tellen is.

## Waarom waardevol voor EL CARTEL
- Een piloot boven een archipel ziet 's nachts de gloed van een stad boven de horizon voor hij de stad zelf ziet: dat is navigatie en sfeer tegelijk. Dit artikel is de wetenschappelijke lat voor hoe die gloed eruitziet.
- Getallen zelf gelezen (p. 6-7): de gloed is een panorama van 256 x 64 pixels (1,4 graad per pixel) dat als omgevingskaart dient; terrein 10 x 10 x 1 km; waarnemershoogte in 16 stappen van 62,5 m. Met 128 basisfuncties is de looptijd bijna onafhankelijk van het aantal lichtcellen; bij 2.048 cellen 910 keer sneller dan gewoon optellen, onder 3 ms met 256 basisfuncties (Quadro RTX 6000), fout onder 5 procent.
- Les voor de lat: ook met witte lampen wordt de gloed blauwig door verstrooiing in de atmosfeer.

## Hoe te gebruiken
Als meetlat, niet als techniek om in te bouwen: de voorberekening duurt 4 tot 6 uur per troebelheidswaarde en de samengeperste gegevens zijn 108 MB (32 basisfuncties), te zwaar voor een browserspel. Wat wel bruikbaar is: de resolutie (256 x 64 is genoeg voor gloed), het idee om de gloed als omgevingskaart te tekenen, en de kleur. Voor onze vaste eilanden is een eigen, veel kleinere gebakken gloed per stad waarschijnlijk genoeg; vergelijk die met de beelden in het artikel.

## Links
- Artikel (DOI): https://doi.org/10.1145/3618337
- PDF van het lab: https://visualcomputing-lab.github.io/pdf/tog2023_light_pollution.pdf
- Projectpagina (niet geopend): https://visualcomputing-lab.github.io/projects_/siga2023
- Verwant: [[2026-12-04 takram three-atmosphere hemel en luchtperspectief]], [[2026-12-03 Procedural Tokyo lamplichtkaart]], [[2026-12-04 Ghost of Tsushima Purkinje-nachtkleur (Patry 2021)]]

## Onzeker
- Waarnemershoogte gaat maar tot 1 km; een vliegtuig hoger dan dat valt buiten wat ze vooraf berekenden.
- Geen code gevonden; de supplementaire bijlagen (metingen, troebelheid) niet gelezen.
- De looptijden komen van een werkstation-GPU, niet van een browser.
