---
bron: https://arxiv.org/abs/2608.21884
vondst: https://x.com/iiiichigo_chan/status/2118397992239571196 (met X-artikel "Harness, Loops, Graphs: What 217 Real Agent Loops Are Missing")
aanvulling: https://code.claude.com/docs/en/goal (officiële docs van /goal, als tegenhanger)
datum: 2026-12-04
thema: werken met AI-agents (autonome lussen)
soort: onderzoek (paper, mining-studie op GitHub) plus officiële documentatie
licentie: paper CC BY 4.0; docs van Anthropic alleen lezen
commercieel: ja voor het paper (met naamsvermelding); het gaat om ideeën, niet om code
tags: [el-cartel, bron]
---

# Loop Engineering: 217 echte agent-loops, en wat ze missen

## Wat het is
Een paper van Lulla, Nersesyan, Mohsenimofidi, Baltes (Universiteit Heidelberg) en Treude (Singapore Management University), "Loop Engineering: Building Blocks, Adoption, and Impact", versie 3 van 22 oktober 2026, voor een workshop bij ASE 2026. Een X-post en een lang X-artikel van @iiiichigo_chan vatten het samen als "je agent-loop is waarschijnlijk een cronjob met je creditcard".

Wat de auteurs deden:
1. Ze lazen ongeveer 11 grijze bronnen (blogs, een playbook, een podcast) en haalden er zes bouwstenen van een loop uit.
2. Ze doorzochten 36.487 actieve GitHub-repos (36.710 min onbereikbare en dubbele) op agent-aanroepen die op een schema of bij een event starten, met acht tools.
3. Na handmatige controle en de logboeken van GitHub Actions bleven er **217 bevestigde autonome agent-loops** over (0,59 %). De detectie had een precisie van 0,87.

Wat ze vonden:
- **Trigger:** 215 van de 217 (99 %). Bijna allemaal via GitHub Actions; 83 % reageert op een event (meestal een automatische PR-review), 10 % draait op een klok.
- **Verificatie door een tweede agent:** 76 van de 256 onderzochte repos (29,7 %).
- **Een stopvoorwaarde of doel:** 55 van de 256 (21,5 %).
- **Een budget- of beurtlimiet:** 101 van de 256 (39,5 %), maar een echt kostenlogboek bij maar 10 (3,9 %).
- **State-bestanden:** 35 van de 256 volgens de annotatie, maar de automatische zoektocht vond er **nul** op de hoofdbranches.
- **Menselijke escalatie of goedkeuringspoort:** 10 van de 217 (4,6 %).
- Claude Code zat in 189 van de 217 loops (87 %).

Let op: de cijfers voor verificatie, doel, budget en state komen uit een annotatie met hulp van een LLM op 256 repos, niet uit alle 36.487. De auteurs denken dat het echte gebruik hoger ligt. Het experiment dat moet meten of die bouwstenen ook betere resultaten geven (RQ3), is ontworpen maar nog niet uitgevoerd.

**De officiële tegenhanger in Claude Code is `/goal`** (docs gelezen op 4 december 2026). Na elke beurt keurt een apart, klein snel model of de voorwaarde gehaald is. Het heeft drie oordelen: nog niet, gehaald of onmogelijk. "Onmogelijk" stopt de lus vanzelf. Wat de docs eerlijk zeggen:
- de keurder voert zelf geen commando's uit en leest geen bestanden; hij oordeelt alleen op wat er in het gesprek staat;
- een grens in tijd of beurten zet je in de voorwaarde zelf ("of stop na 20 beurten"), en die grens wordt ook door het model beoordeeld, niet door een teller;
- maakt Claude meerdere beurten geen toolaanroep, dan stopt de lus met een waarschuwing;
- de keurtokens worden apart aangerekend.

## Waarom waardevol
- **Het is een meting, geen mening.** Het bevestigt met cijfers wat Nathans regels al zeggen: een lus heeft een check (een verse keurder), state (geheugen in bestanden), een exit (stop als het af is of na twee eerlijke rondes zonder winst) en harde limieten (beurten, geld, tijd). Het paper laat zien dat bijna niemand dat doet: 99 % heeft een trigger, maar maar 21 % een stopvoorwaarde en bijna niemand een state-bestand in de repo.
- **Het kostenlogboek ontbreekt bijna overal (3,9 %).** Dat is Nathans regel "elke run heeft harde limieten, en de klok staat in de prompt", maar dan met een meetbaar spoor. Een limiet zonder logboek kun je achteraf niet controleren.
- **De zwakke plek van `/goal` is precies wat Nathan "niemand keurt eigen werk" noemt:** de keurder ziet alleen wat de bouwer in het gesprek zet. Een bouwer die "alle tests groen" schrijft zonder ze te draaien, kan de keurder misleiden. Daarom zegt de doc zelf: laat de voorwaarde iets zijn wat Claudes eigen uitvoer aantoont (bijvoorbeeld de uitvoer van `npm test`). Wie dat deterministisch wil, gebruikt een Stop-hook met een script.

## Hoe te gebruiken (een lat, nooit namaken)
- **Keurlijst voor elke autonome lus** (de ECLIPSE-lus, een nachtelijke bronnenjager, een Wachter-klus), vijf vragen met ja of nee:
  1. Wat start de lus?
  2. Wie keurt na elke ronde, en is dat een ander model dan de bouwer?
  3. Waar staat de state, als bestand in de repo of de wiki?
  4. Wanneer stopt de lus: doel gehaald, onmogelijk, of geen winst na twee rondes?
  5. Welke limiet geldt (beurten, geld, tijd), en waar staat het logboek met wat het kostte?
  Een lus met een "nee" bij 3, 4 of 5 is een cronjob met een creditcard.
- **`/goal` alleen met een voorwaarde die bewijs in het gesprek vraagt** ("`npm test` geeft exit 0 en de uitvoer staat erbij", "stop na 20 beurten"). Voor een harde grens of een echte test: een Stop-hook met een script, niet het oordeel van een model.
- **Meetlat voor eigen werk:** zet bij de volgende lus een kostenlogboek per ronde (tokens, tijd, uitkomst). Dan is "hoeveel kostte deze klus" een opzoeking, geen schatting.

## Links
- Paper: https://arxiv.org/abs/2608.21884 (HTML: https://arxiv.org/html/2608.21884)
- Claude Code `/goal`: https://code.claude.com/docs/en/goal
- Stop-hooks met een prompt of script: https://code.claude.com/docs/en/hooks-guide
- X-post: https://x.com/iiiichigo_chan/status/2118397992239571196
- X-artikel: https://x.com/i/article/2118386757519773696
- Verwant: [[notities/2026-12-03 Osmani ambitie is het knelpunt van je agent]], [[notities/2026-12-03 Horthy onderzoek-plan-bouw en context]], [[notities/2026-12-03 Anthropic wanneer meerdere agents]], [[notities/2026-12-03 Niet je ja-knikker, sycofantie bij agents]], [[notities/2026-12-04 Second brain repos naast AgenticOS]]

## Foto's
Geen.

## Onzeker
- **Het getal uit de post:** "36.487 repos" klopt met het paper, maar dat is wat overblijft van 36.710 na het wegfilteren van onbereikbare en dubbele repos.
- **De meeste percentages** komen uit een LLM-annotatie van 256 repos, niet uit een volledige telling. Ze zeggen hoe vaak iets zichtbaar is in de repo, niet of het werkt. Of loops met een check, state en exit ook betere resultaten geven, is nog niet gemeten (het experiment staat alleen op papier).
- **De studie gaat over open GitHub-repos.** Loops die lokaal draaien (zoals bij Nathan) of in privérepos staan, zitten er niet in.
- **Het X-artikel** heb ik alleen via een samenvatting gelezen. De "zes verbeteringen met voorbeeldcode" daarin heb ik niet nagekeken.
- **Het laatste stuk van de HTML-versie** (ongeveer 13.000 tekens, vermoedelijk referenties en bijlagen) heb ik niet gelezen.
- **`/goal`** is niet geprobeerd. Welke versie van Claude Code Nathan draait, en of de keurder bij hem standaard op Haiku staat, heb ik niet nagekeken.
