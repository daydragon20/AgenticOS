---
bron: https://www.gamedeveloper.com/design/q-a-building-and-balancing-i-battletech-i-s-procedural-missions
datum: 2026-12-05
thema: 10 Open-wereld-verhaal en missies (procedurele contracten)
soort: voorbeeld (interview met de lead designer, 11 mei 2018)
licentie: © Informa / Game Developer, geen open licentie
commercieel: ja (alleen de structuur en getallen als idee; tekst niet kopiëren)
tags: [el-cartel, bron]
---

## Wat het is
Een vraaggesprek met Kiva Maginn (Harebrained Schemes) over hoe BattleTech (2018) zijn procedurele missies bouwt en in balans houdt. Missies bestaan uit drie lagen: met de hand gebouwde kaarten, acht generieke "encounters" (gevecht, konvooi-hinderlaag, gerichte aanslag, ...) en "contracts" met tekst en details die bovenop een encounter liggen, als JSON opgeslagen zodat ze in git te vergelijken zijn.

## Waarom waardevol voor EL CARTEL
- **Een kiesvolgorde die werkt:** eerst een kaart die bij het sterrenstelsel past, dan een encounter op die kaart, dan een contract dat past bij de encounter en bij de eisen van de speler (moeilijkheid, reputatie), en pas dan een opdrachtgever en doelwit uit dat stelsel. Voor EL CARTEL vertaalt dat naar: eiland → soort klus (levering, ophalen, onderschepping ontwijken) → contracttekst en opdrachtgever.
- **Concrete moeilijkheidsgetallen:** een globale schaal van 1 tot 10 (hoe zwaar de vijandelijke 'Mechs zijn), meer dan 100 lance-definities elk met een eigen moeilijkheid, een bijstelling per stelsel en een variatie van −1 tot +1 per contract. De moeilijkheid stijgt op vaste verhaalmomenten.
- **Balans op wat de speler heeft, niet op wat de vijand kan:** het team mikt op "ongeveer juist", omdat de speler kan terugtrekken of een makkelijker contract kan kiezen. Wie zich terugtrekt na een redelijke poging krijgt toch betaald. Zwaardere missies geven betere buit, zodat speler en moeilijkheid samen groeien.
- **Economie als rem:** scheepsupgrades zijn zo duur dat het onderhoud ruwweg evenveel kost als de missies die ze mogelijk maken opbrengen. Een tuningregel die ze gebruikten: een verhaalmissie is pas goed als de designer ze wint zonder één 'Mech te verliezen.
- Contracten als JSON met eigen opmaaktaal past bij hoe een agent in EL CARTEL missies zou schrijven en keuren.

## Hoe te gebruiken
Als meetlat voor de missiegenerator: dezelfde drie lagen (plek, soort klus, contract), een moeilijkheidsgetal per eiland plus ±1 per contract, en een betaling bij een redelijke poging. De getallen van BattleTech (1-10, 100+ lances) zijn van een tactisch spel met huurlingen; neem de vorm over, niet de waarden. Geen tekst overnemen.

## Links
- Artikel: https://www.gamedeveloper.com/design/q-a-building-and-balancing-i-battletech-i-s-procedural-missions
- Verwant: [[2026-12-02 Xu e.a. open-world missieformule]], [[2026-12-04 ETS2 en ATS betaalformule vrachtopdrachten]], [[2026-12-04 KCD reputatie per dorp en groep]]

## Onzeker
- Interview uit 2018; latere patches en DLC kunnen de getallen veranderd hebben.
- Het artikel noemt reputatie als filter maar geeft geen reputatiewaarden of drempels, en geen budget voor het samenstellen van een vijandelijke lance.
- Alles is ontwerpkeuze en ervaring van het team, geen meting met spelersdata.
