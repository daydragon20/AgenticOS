---
bron: https://gamedeveloper.com/programming/postmortem-AI-action-planning-on-Assassins-Creed-Odyssey-and-Immortals-Fenyx-Rising-
datum: 2026-12-03
thema: 10 Open-wereld-verhaal en missies
soort: postmortem (artikel, 18 november 2021)
licentie: artikel, alle rechten voorbehouden; ideeën vrij, tekst niet kopiëren
commercieel: ja (alleen de ideeën)
tags: [el-cartel, bron]
---

## Wat het is
Simon Girard, AI-programmeur bij Ubisoft Quebec, legt uit hoe zijn team in Assassin's Creed Odyssey en Immortals Fenyx Rising de vijandelijke AI van grote toestandsmachines naar GOAP (Goal-Oriented Action Planning) verplaatste: elke actie heeft voorwaarden, effecten en kosten, en een planner zoekt de goedkoopste reeks naar een doel, zoals een padzoeker maar dan voor logica. Een lang artikel (zo'n 25 minuten) met zeven figuren, zonder code.

## Waarom waardevol voor EL CARTEL
- Het is een postmortem: het zegt ook wat mislukte. Bruikbaar voor een open wereld met bemande dingen (vijandige boten, patrouilles, smokkelaars).
- Slimme objecten die zelf aanbieden welke acties ze toelaten, met snoeien vooraf (bereikbaarheid, afstand): in Odyssey werd te hard gesnoeid (alleen het dichtstbijzijnde object), waardoor NPC's terugliepen; in Fenyx mochten het er tot drie per actietype zijn.
- Variatie en tempo werden te laat bedacht: een altijd-optimale NPC oogt als een bug. Een willekeurige kostencomponent werkte in Odyssey (kosten één keer berekend), maar brak in Fenyx (kosten per stap herberekend); de oplossing was kosten laten afhangen van wanneer een actie voor het laatst liep.
- Scheepsbesturing was het zwakste punt: schepen draaien traag en staan nooit stil, en de planner was voor mensen gebouwd. De auteur zegt dat een apart scheepssysteem sneller had kunnen itereren. Direct bruikbaar als waarschuwing voor boten in een archipel.
- Tools gaven de doorslag: een planner-monitor die elke stap, afgewezen tak en open voorwaarde logt, en statistiek over welke acties en voorwaarden vaak gebruikt worden. Past bij Nathans regel dat elke stap meldt wat er gebeurde.

## Hoe te gebruiken
Als meetlat en lijst valkuilen voor NPC-gedrag, niet als eis om GOAP te bouwen: een klein spel kan met een eenvoudiger doelenlijst of de bibliotheek in de notitie over Yuka toe. Geen tekst of figuren overnemen.

## Links
- Artikel: https://gamedeveloper.com/programming/postmortem-AI-action-planning-on-Assassins-Creed-Odyssey-and-Immortals-Fenyx-Rising-
- Verwant in de notities: Yuka game-AI voor three.js

## Onzeker
- Geen meetgetallen: geen aantal NPC's, geen milliseconden per frame of planner-budget. Het enige budgettrucje is het in bakjes verdelen van acties per AI-toestand (Onderzoek, Zoek, Gevecht).
- Gaat over grote AAA-engines met navmesh en meta-AI; voor een browserspel moet alles veel kleiner.
- Van 2021, dus vijf jaar oud; GOAP zelf is een bekende techniek.
- De zeven figuren heb ik niet gezien, alleen de bijschriften.
