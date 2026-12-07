---
bron: https://ianparberry.com/pubs/pcg2011.pdf
datum: 2026-12-04
thema: 10 Missies
soort: techniek (wetenschappelijk paper, PCGames '11, ACM; klassieker)
licentie: © 2011 ACM, persoonlijk gebruik; geen open licentie
commercieel: ja (alleen de indeling als idee; tekst en tabellen niet overnemen)
tags: [el-cartel, bron]
---

## Wat het is
Doran en Parberry (University of North Texas) ontleedden ruim 750 quests uit vier MMORPG's (EverQuest 266, World of Warcraft 205, Eve Online 145, Vanguard 137) en vonden een gedeelde structuur. Elke quest begint bij één van 9 motieven van de opdrachtgever (o.a. Kennis, Bescherming, Verovering, Uitrusting, Rijkdom), die elk 2 tot 7 strategieën heeft. Elke strategie is een reeks van 1 tot 6 handelingen, en elke handeling is ofwel één van 20 basishandelingen (goto, get, give, steal, escort, exchange, report ...) ofwel recursief weer een reeks. Het geheel staat als grammatica (BNF), met een prototype-generator erbij.

## Waarom waardevol voor EL CARTEL
- Een vrachtpiloot krijgt bijna alleen "breng X naar Y". Deze grammatica laat zien hoe je één leveropdracht recursief laat uitgroeien: `<get>` kan zelf "eerst ergens anders ophalen" of "stelen" worden, `<goto>` kan "eerst uitzoeken waar het is" worden. Zo worden ketens van 3 tot 6 stappen geloofwaardig zonder handgeschreven verhaal.
- De gemeten verdeling van motieven (zelf in Tabel 3 gezien): Verovering 20,2 %, Uitrusting 18,5 %, Kennis 18,3 %, Bescherming 18,2 %, Rust 13,7 %, Reputatie 6,5 %, Rijkdom 2,0 %, Comfort 1,6 %, Vaardigheid 1,1 %. Dat is een meetlat: wijkt de mix van EL CARTEL's opdrachtgevers sterk af, dan voelt het eentonig of juist geforceerd.
- Strategieën die direct passen bij smokkel en vracht: "Deliver supplies", "Trade for supplies", "Steal supplies", "Obtain rare items", "Recover lost/stolen item", "Rescue captured NPC" (met escort). Elk heeft een vaste handelingsreeks die je als sjabloon kunt gebruiken.
- De motieven per NPC geven de opdrachtgever een reden; de paper merkt op dat een spel zijn eigen sfeer krijgt door de verdeling over motieven te sturen (bv. meer Rijkdom en Verovering voor een kartelwereld).
- Past naast de bestaande notities over de open-world-missieformule (Xu e.a.), storylets (simple-qbn) en X4 Mission Director: die gaan over wanneer en hoe een missie loopt, deze over waaruit een missie bestaat.

## Hoe te gebruiken
De indeling (motief → strategie → handelingen, recursief) als ontwerpmodel en als controlelijst voor de missiegenerator. De verdeling uit Tabel 3 als meetlat: tel na een generatierun van bv. 100 opdrachten het aandeel per motief en vergelijk. Het paper is © ACM: geen tabellen of tekst letterlijk in het spel of de repo zetten; het is een meetlat en een denkmodel, niet iets om na te bouwen.

## Links
- Paper (PDF, site van de auteur): https://ianparberry.com/pubs/pcg2011.pdf
- Verwant: notities "Xu e.a. open-world missieformule", "simple-qbn storylets en kwaliteitsverhalen", "X4 Mission Director cue-levenscyclus", "ETS2 en ATS betaalformule vrachtopdrachten"

## Onzeker
- Uit 2011 en gebaseerd op MMORPG-quests (vooral fantasy, veel vechten); een smokkel- en vrachtspel heeft een andere verdeling nodig. De percentages zijn een vergelijkingspunt, geen doel.
- Geen code van de generator gevonden; het paper noemt Java en Prolog als trefwoorden. Alleen pagina's 1 tot 8 gelezen.
- In het voorbeeld (EverQuest-quest) noemt de tekst het motief eerst Bescherming en schrijft daarna `<Serenity>`; een kleine slordigheid in het paper zelf.
- Niet gemeten of spelers gegenereerde quests volgens deze grammatica als "plausibel" ervaren; het paper geeft alleen een voorbeeld, geen gebruikerstest.
