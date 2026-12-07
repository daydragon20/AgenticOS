---
bron: https://github.com/till213/SkyDolly
datum: 2026-12-06
thema: 8 Vliegen en landen voelt echt
soort: repo (vluchtopnemer en -speler voor Microsoft Flight Simulator, C++/Qt)
licentie: MIT (LICENSE-bestand gelezen: "Copyright (c) 2020 - 2024 Oliver Knoll"; broncodekoppen zeggen 2020-2025)
commercieel: ja (met de copyrightregel); maar het is een bureaubladprogramma, dus alleen de schema's en ideeën zijn bruikbaar
tags: [el-cartel, bron]
---

## Wat het is
Sky Dolly van Oliver Knoll verbindt met een draaiende MSFS 2020 via SimConnect en neemt de vlucht op voor afspelen: positie, snelheid, rotatiesnelheid en de stuurvlakken. Daarna kun je de vlucht afspelen, vertraagd of versneld (tot factor 99.999), herhalen, in formatie met meerdere vliegtuigen laten vliegen, met een tijdverschuiving, en exporteren naar CSV, GPX, IGC of KML. De opslag is een SQLite-"logboek". 123 sterren, aangemaakt 28-12-2020. Laatste commit op de standaardtak `main`: 21-09-2026 (alleen onderhoud van de workflows); de laatste commit die code in `src/` wijzigt is 22-10-2025 (linker- en compileerfix), dus nog steeds onderhouden.

## Waarom waardevol voor EL CARTEL
EL CARTEL is voor één speler; een "spookvlucht" (je beste levering opnieuw zien vliegen) en een opname voor een nabespreking of trailer zijn de natuurlijke toepassing. Sky Dolly laat zien hoe een uitgewerkte opnemer dat oplost, met getallen:
- **Wat er wordt opgeslagen:** in `src/Persistence/src/Dao/SQLite/migr/LogbookMigration.sql` is de tabel `position` een rij per tijdstip, met sleutel (vliegtuig, `timestamp`) en kolommen voor breedte, lengte, hoogte, stampen (pitch), rollen (bank), koers, de drie snelheden en de drie rotatiesnelheden. Stuurvlakken, motor, flappen, handels en lichten staan elk in een eigen tabel met dezelfde sleutel. De ruwe invoer en de weergave staan dus los van elkaar, en je kunt opnieuw bemonsteren bij het exporteren.
- **De bemonsteringsfrequentie:** de enum `SampleRate` kent Auto en 1, 2, 5, 10, 15, 20, 24, 25, 30, 45, 50 en 60 Hz. Het CHANGELOG meldt dat de instelling later is verwijderd (de versie waarin staat er niet bij mijn leesstuk): de positie (breedte, lengte, hoogte) wordt op een vaste 1 Hz bemonsterd, de houding "zo snel mogelijk, per gesimuleerd beeld", en alle overige gegevens alleen als ze beschikbaar zijn; de verwachting is dat haperingen bij het opnemen vanzelf gladgestreken worden door de interpolatie. Dat is een concrete ontwerpkeuze: weinig positiepunten, veel houdingspunten.
- **Afspelen met een zoeker op tijd:** `src/Model/include/Model/SkySearch.h` zoekt het interval [i, i+1] waarin de afspeeltijd valt. Springt de zoektijd meer dan 3000 ms vooruit, dan wordt binair gezocht, anders lineair vanaf de vorige plek. Standaard worden alleen gegevens binnen een venster van ±2000 ms voor de interpolatie gebruikt. Daarna wordt het genormaliseerde tijdstip (t - t1) / (t2 - t1) gebruikt; zijn t1 en t2 gelijk, dan is dat 0.
- **Afspeelgedrag dat een speler merkt:** de verstreken tijd blijft behouden als je de snelheid verandert, zodat het afspelen soepel doorloopt (CHANGELOG), en importeren van een vliegplan met weinig waypoints werkt met een "oneindig interpolatievenster".

## Hoe te gebruiken
Als meetlat en schema, niet als code: het is C++ met Qt en SimConnect, en draait niet in een browser. Wat je kunt overnemen als idee: de tabelindeling (tijdstempel plus vlieghoudingen, aparte tabellen per systeem), het scheiden van opnamesnelheid en afspeelsnelheid, een zoekfunctie met binair zoeken voor sprongen en lineair voor de gewone stap, en een afspeelvenster. MIT staat het gebruik toe, maar er valt geen code te hergebruiken zonder de Qt-laag.

## Links
- Repo: https://github.com/till213/SkyDolly
- Kernbestanden: `src/Persistence/src/Dao/SQLite/migr/LogbookMigration.sql`, `src/Model/include/Model/SkySearch.h`, `src/Kernel/include/Kernel/SampleRate.h`, `CHANGELOG.md`
- Verwant: [[notities/2026-12-02 Speedmaxxing crash en replay]]

## Onzeker
- De getallen over 1 Hz en per-beeld-bemonstering komen uit het CHANGELOG van de auteur; ik heb ze niet in de SimConnect-code teruggezien.
- Het CHANGELOG is een lange lijst; of "positie 1 Hz" nog klopt in de nieuwste versie (0.20.0) is niet nagegaan.
- Het is een opnemer voor een echte vluchtsimulator, niet voor een spel met een eigen vliegmodel: wij hoeven niets te "vangen" via een API, maar kunnen elke stap van ons eigen model loggen. De echte waarde zit dus in de afspeelkant (interpolatievenster, zoeker, snelheid), niet in de opname.
- Geen metingen van de kosten van het afspelen gegeven; bij weinig geheugen speelt dat voor ons vooral bij lange opnames.
