---
bron: https://polyhaven.com/
datum: 2026-12-02
thema: Open asset-bibliotheken (CC0/CC-BY/MIT)
soort: bibliotheek
licentie: CC0 (gecontroleerd op polyhaven.com/license; alleen de assets, niet de logo's, voorbeeldrenders en teksten)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een gratis bibliotheek van HDRI's, PBR-texturen en 3D-modellen, allemaal CC0 en met commercieel gebruik toegestaan, zonder naamsvermelding. Volgens de openbare lijst-API (op 2 december 2026 opgevraagd): 1000 HDRI's, 874 texturen en 522 modellen. HDRI's gaan tot 30000 x 15000 pixels, 59 ervan zijn gemarkeerd als "pure skies" (alleen lucht).

## Waarom waardevol voor EL CARTEL
- Lucht en licht zijn de belangrijkste bron van realisme in een vliegspel boven zee. De "pure skies"-HDRI's op meer dan 16K zijn als hoge lat bruikbaar voor zonsopgang, zonsondergang en bewolking.
- Een collectie "smugglers_cove" met strand-HDRI's (o.a. `secluded_beach`, `spiaggia_di_mondello`, `blouberg_sunrise_1`, `umhlanga_sunrise`).
- Texturen die direct bij een archipel horen: `aerial_beach_01` tot `03`, `aerial_sand`, `coast_sand_01` tot `05`, `damp_beach_sand`, `coral_ground_02`, `coral_stone_wall`. Bruikbaar als terrein- en strandlagen vanuit de lucht.
- Modellen zonder palm in de naam, maar met `island_tree_01` tot `03`, `bananas`, `fern_02`, `ship_pinnace`, `dutch_ship_large_01`: scheepjes en eilandbomen als meetlat of basis.
- Er zit al een Poly Haven-functie in de Blender-MCP die Nathan heeft, dus het pad naar Blender bestaat al.

## Hoe te gebruiken
CC0: vrij, ook commercieel, zonder krediet (krediet wordt gewaardeerd, niet geëist). Grenzen volgens de bron: de licentie dekt alleen de bestanden; de gebruiksvoorwaarden verbieden scrapen of dataminen zonder toestemming; de API vraagt een unieke User-Agent en, als je de live API in een product gebruikt, een zichtbare bronvermelding. Eerst de vraag "bestaat het al?": ja, voor lucht, strand en grond. Niet als stijlmal; het is materiaal en meetlat. Let op de opslagregels (één exemplaar, meld klussen boven 1 GB): 16K+ HDRI's zijn groot en niet voor een browser; haal een kleinere resolutie op of zet ze om.

## Links
- Site: https://polyhaven.com/
- Licentie: https://polyhaven.com/license
- API en voorwaarden: https://polyhaven.com/our-api
- Documentatie: https://docs.polyhaven.com
- Collecties: https://polyhaven.com/collections

## Onzeker
- De aantallen komen uit drie lijstverzoeken aan de openbare API met een eigen User-Agent; geen bulkdownload. Als de API afkapt op 1000 (het getal is rond), kunnen er meer HDRI's zijn.
- Ik zag geen palmmodel (kokos, dadel) in de modelnamen en -tags; palmen moet je elders zoeken of zelf in Unreal/Blender bouwen.
- Of de strand-HDRI's echt tropisch ogen (vegetatie, zonlicht, kleur) is niet naast elkaar gelegd met de eilanden van EL CARTEL; de collectie "smugglers_cove" lijkt Zuid-Afrikaans en mediterraan.
- Voor een browser zijn HDRI's van 16K+ onhandig groot: er moet een eigen conversie naar kleinere vormen bij (bijvoorbeeld 2K of 4K, KTX2), niet getest.
- De tekst op de licentiepagina over scrapen is door mij samengevat; de volledige gebruiksvoorwaarden heb ik niet gelezen.
