---
bron: https://docs.flightsimulator.com/html/Samples_And_Tutorials/Primers/Flight_Model_Physics.htm
datum: 2026-12-03
thema: 8 Vliegen en landen voelt echt
soort: techniek (officiële SDK-documentatie)
licentie: © 2023 Microsoft, geen open licentie
commercieel: ja (alleen de ideeën en natuurkunde; tekst en figuren niet overnemen)
tags: [el-cartel, bron]
---

## Wat het is
De uitleg uit de SDK van Microsoft Flight Simulator 2020 over hoe hun vliegmodel rekent: een star lichaam met zes vrijheidsgraden, de vleugel opgedeeld in vele oppervlakjes (tot 640 in totaal), elk met eigen lift, weerstand en moment, en per oppervlak een stall-niveau met een "vallende plaat"-model daarna. Ook grondgedrag (veerpoten, wrijving, sturen) staat erin, met echte tabellen en getallen.

## Waarom waardevol voor EL CARTEL
- Dit is de lat: zo rekent de bekendste moderne burgersim. Voor EL CARTEL is het te zwaar om na te bouwen, maar het toont welke effecten het gevoel maken: een vleugel die aan één kant eerder overtrekt, stroming die een staartvlak afschermt, een vliegtuig dat na de stall als vlakke plaat valt.
- Een vereenvoudigd model kan per effect kiezen: "deze stall-asymmetrie wil ik, die 640 oppervlakken niet". Zo wordt bewust gekozen in plaats van gegokt.
- Concrete getallen voor grond: wrijving op droog asfalt (statisch ongeveer 1,0 bij lage snelheid, 0,9 bij hoge) en de snelheden waarbij de stuurcorrectie in- en uitfadet. Bruikbaar voor landen op de aanlegsteiger of op een strookje op een eiland.

## Hoe te gebruiken
De tekst en figuren zijn auteursrechtelijk van Microsoft: niets kopiëren. De natuurkunde (vergelijkingen voor lift, weerstand, zes vrijheidsgraden) is algemeen en mag je zelf toepassen. Gebruik het als meetlat en checklist voor het vliegmodel, niet als bouwplan.

## Links
- Primer: https://docs.flightsimulator.com/html/Samples_And_Tutorials/Primers/Flight_Model_Physics.htm
- Verwant in de notities: Ace Combat 3 eigen vliegmodel (arcade-kant), Phil Crowther three.js-vliegsim (browserkant)

## Onzeker
- Niets over water: drijvers, landen op water of opstijgen van water komen niet voor. Voor een watervliegtuig moet dat deel elders vandaan komen.
- Versie 2020 (© 2023); of de MSFS 2024-documentatie dit model heeft aangepast, heb ik niet nagekeken.
- De vergelijkingen staan deels als afbeelding; de samenvatting hier komt uit een gelezen versie van de pagina, niet uit een eigen proef.

## Aanvulling 2026-12-05
Open tegenhanger van het "stall per oppervlak"-idee: YASim, het tweede vliegmodel van FlightGear (GPL-2.0, dus alleen als patroon; niets kopiëren in een gesloten spel). Actief: de echte repo staat op GitLab (laatste YASim-commit 27-05-2026); de GitHub-spiegel is sinds februari 2025 stil, maar de stallcode is gelijk (zelf vergeleken).
- `src/FDM/YASim/Wing.cpp` (r. 442-449): elk vleugelstukje krijgt een stallhoek (opgegeven hoek min een kwart van de stallbreedte), een breedte en een piek; bij gewelfd profiel is de negatieve stall 0,8 keer de hoek en half zo breed.
- `src/FDM/YASim/Surface.cpp` `stallFunc` (vanaf r. 284): onder de stallhoek een vaste liftvermenigvuldiger, in de stallbreedte een zachte S-overgang (smoothstep) naar 1 (alleen de "vlakke plaat"-kracht), daarboven 1. Neusvleugels (slats) schuiven de stallhoek op. Elk oppervlak schrijft zijn actuele stallhoek naar een eigenschap (`stall-alpha`).
Waarom het telt voor EL CARTEL: dit is de goedkoopste geloofwaardige stall en past op een zwakke laptop. Omdat elk vleugelstukje zijn eigen invalshoek en stallhoek kent, kun je het stuursignaal (stuurtrillen, overtreksirene, hapering van het rolroer) laten beginnen zodra het eerste stukje de stallbreedte in gaat, en een asymmetrische stall krijgen als één vleugel eerder gaat. Onzeker: geen tests of getallen per vliegtuig bekeken; het stuursignaal zelf zit niet in YASim, dat is onze eigen toepassing.
- Links: https://gitlab.com/flightgear/flightgear/-/blob/next/src/FDM/YASim/Surface.cpp , https://gitlab.com/flightgear/flightgear/-/blob/next/src/FDM/YASim/Wing.cpp
