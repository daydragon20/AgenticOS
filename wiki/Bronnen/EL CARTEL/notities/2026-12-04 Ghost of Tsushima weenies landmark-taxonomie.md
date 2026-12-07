---
bron: https://www.gamedeveloper.com/design/a-taxonomy-of-weenies-the-landmarks-that-define-i-ghost-of-tsushima-i-
datum: 2026-12-04
thema: Kaart en minimap
soort: techniek
licentie: artikel, auteursrecht Informa (Game Developer); alleen lezen en eigen woorden
commercieel: nee
tags: [el-cartel, bron]
---

## Wat het is
Een verslag (Game Developer, Bryant Francis, 22 juli 2021) van de GDC 2021-talk van Parker Hamilton, lead systems designer bij Sucker Punch, over hoe Ghost of Tsushima de speler zonder minimap door het eiland leidt. Kern is een indeling van oriëntatiepunten ("weenies", een term uit Disney Imagineering) in drie soorten: hoge Flags die boven de horizon uitsteken, Short Flags die alleen dichtbij te zien zijn, en Breadcrumbs op grondhoogte langs een route.

## Waarom waardevol voor EL CARTEL
- Een toetsbare dichtheidsregel: de speler ziet onderweg om de hoeveel tijd iets dat hem roept; het team stelde de dichtheid van landmarks bij op die maat (toevoegen waar het gat te lang was, schrappen waar het te kort was). Uitdrukkelijk geen gevecht of opdracht elke halve minuut, wel een zichtbare trek.
- Voor een vliegspel boven een archipel zijn Flags de hoofdzaak: rook, vogels, een hoge boom, een vuurtoren. Het zichtbereik per Flag hangt af van zijn belang. Dat is direct over te zetten naar LOD en tekenafstand: belangrijke landmarks krijgen een groter zichtbereik dan gewone eilandobjecten.
- Deeltjes (rook, bladeren, vogels, vuurvliegjes) maken een landmark dag en nacht van ver zichtbaar en veranderen als je dichterbij komt. Past bij het nachtthema.
- Zichtlijnen worden actief vrijgemaakt: bomen die rook of een gebouw verbergen, gaan weg. Een concrete controle voor onze eilandopbouw.
- Eigen kleurpalet en vorm per regio, zodat een speler weet waar hij is zonder kaart.

## Hoe te gebruiken
Lezen als meetlat, niet namaken; geen tekst of beelden overnemen. Bruikbaar als keurvraag bij een vlucht door een spelbuild: tel per vliegroute hoe vaak er een Flag in beeld komt en hoe lang de gaten zijn. Let op: de maat is gemaakt voor een speler te paard; een vliegtuig gaat veel sneller, dus de afstand tussen landmarks moet mee schalen (zelf te bepalen en te meten).

## Links
- Artikel: https://www.gamedeveloper.com/design/a-taxonomy-of-weenies-the-landmarks-that-define-i-ghost-of-tsushima-i-
- De talk heet "Exploration in Ghost of Tsushima: Letting the Island Guide You" (GDC 2021); de video staat vermoedelijk in de GDC Vault.
- Verwant: [[2026-12-03 80.lv Shaver navigatie en landmarks]], [[2026-12-02 Exploration by Design icon soup]], [[2026-12-03 Far Cry 5 kaart icon foreshadowing]]

## Onzeker
- Het artikel is een samenvatting door een journalist; de talk zelf heb ik niet bekeken.
- De dichtheidsregel is een ontwerpdoel, geen gemeten effect op spelers.
- De omzetting naar vliegsnelheid is mijn eigen afleiding, niet uit de bron.
