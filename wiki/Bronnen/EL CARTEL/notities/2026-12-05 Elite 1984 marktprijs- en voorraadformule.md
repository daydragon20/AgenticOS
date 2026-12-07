---
bron: https://elite.bbcelite.com/deep_dives/market_item_prices_and_availability.html
datum: 2026-12-05
thema: 10 Open-wereld-verhaal en missies (vrachteconomie)
soort: techniek (ontleding van de originele 6502-broncode van Elite, 1984)
licentie: commentaar © Mark Moxon 2020, "All Rights Reserved"; Elite © Bell en Braben / Acornsoft
commercieel: ja (alleen de formulevorm als idee; geen tekst, tabellen of code overnemen)
tags: [el-cartel, bron]
---

## Wat het is
Een "deep dive" op Mark Moxons site die de originele broncode van Elite (1984) regel voor regel uitlegt. Deze pagina legt uit hoe elke handelswaar op een planeet een prijs en een voorraad krijgt. Twee korte formules, gelezen uit de echte code (routines TT151 en GVL):
- prijs = (basisprijs + (toeval AND masker) + economie × economische factor) × 4, waarbij de uitkomst 10 × de getoonde prijs is (zo toont het spel één decimaal);
- voorraad = (basisvoorraad + (toeval AND masker) − economie × economische factor) mod 64, onder nul wordt nul.

## Waarom waardevol voor EL CARTEL
- Het is de klassieke, bewezen oplossing voor "elk eiland heeft andere prijzen" met bijna niets: één economiegetal per plek (0-7, van rijk industrieel tot arm agrarisch), per goed vier bytes (basisprijs, factor met teken, basisvoorraad, masker) en één toevalsgetal dat bij elke aankomst in een nieuw systeem opnieuw wordt getrokken.
- Het masker bepaalt hoe wild een goed schommelt. Voedsel heeft basis 19, masker &01, factor −2: stabiel en goedkoop op landbouwplekken. Narcotica heeft basis 235, masker &78, factor +8: duur en sterk schommelend. Dat is precies de spanning die een smokkelvlieger in EL CARTEL nodig heeft: legale vracht met kleine marge, riskante vracht met grote spreiding.
- Prijs en voorraad gebruiken dezelfde factor met omgekeerd teken: waar iets goedkoop is, is er ook veel van. Eén getal stuurt dus twee gevoelens (koopje, volle opslag).
- Samen met de ETS2-notitie (betaling per opdracht) geeft dit beide helften van een vrachteconomie: wat een vracht oplevert als opdracht, en wat een lading kost en opbrengt als handel tussen eilanden.

## Hoe te gebruiken
Als meetlat en vorm, niet als kopie: geef elk eiland een economiegetal (bv. visserseiland, plantage, haven, toeristeneiland) en elk goed een basis, factor en spreiding, en trek de schommeling opnieuw bij elke landing. Toets in een kleine simulatie of er altijd minstens één winstgevende route is en of het risicogoed de grootste spreiding heeft. Moxons commentaar is auteursrechtelijk beschermd: geen tekst of tabellen overnemen; de rekenvorm zelf is een idee en vrij te gebruiken. De Elite-waarden (19, 235, &78) zeggen niets over onze schaal.

## Links
- De pagina: https://elite.bbcelite.com/deep_dives/market_item_prices_and_availability.html
- Overzicht van de site: https://elite.bbcelite.com/
- Verwant: [[2026-12-04 ETS2 en ATS betaalformule vrachtopdrachten]], [[2026-12-03 Lakehopper watervliegtuig-vrachtspel]]

## Onzeker
- De pagina zegt niet of een terugkeer naar hetzelfde systeem een nieuwe trekking geeft; ze zegt alleen "bij elke aankomst in een nieuw systeem".
- Alleen voedsel, textiel en narcotica worden met waarden in de tekst genoemd; de volledige tabel staat in de broncode (QQ23), die ik niet heb geopend.
- Elite heeft geen vraag die reageert op wat de speler koopt of verkoopt: prijzen herstellen zich bij elke sprong. Wie wil dat massaal dumpen de prijs drukt, moet dat zelf toevoegen.
