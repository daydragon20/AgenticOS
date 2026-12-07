---
bron: https://arxiv.org/abs/2611.24073
datum: 2026-12-04
bron-datum: arXiv v1, 18 november 2026
thema: 6 AI-agents die games bouwen
soort: benchmark-paper (108 taken, 3D-browsergames vanaf nul)
licentie: paper CC BY 4.0 (arXiv); geen code, taken of data vrijgegeven
commercieel: ja (paper, met naamsvermelding); code niet beschikbaar
tags: [el-cartel, bron]
---

## Wat het is
Een benchmark van Bai, Jian, Yan, Chen en Wen (Fudan, Shanghai Innovation Institute, Jiaotong) waarin codeeragents een 3D-browsergame helemaal vanaf een lege map bouwen: 108 taken over 14 genres (57 middel, 51 zwaar), elk een "verticale snede" van een bestaande commerciële titel met een specificatie van 2.500 tot 5.100 woorden plus referentiebeelden. Er zijn geen startcode, geen assets en geen testhaken. De figuur van de pijplijn noemt three.js als startstap. Vier combinaties werden gemeten: Codex CLI met GPT-6.1 Sol en GPT-6 Astra, Zcode met GLM-5.3 en Kimi CLI met Kimi K3.

## Waarom waardevol voor EL CARTEL
- Het is de opzet die het dichtst bij EL CARTEL ligt: een realistische 3D-browsergame, lang en autonoom gebouwd door agents. De runs zijn van dezelfde orde: mediaan 2,7 tot 7,1 uur bouwtijd, ongeveer 700 tot 1.070 toolaanroepen, gemiddeld rond 1.000 modelaanroepen; de langste ging tot 14.407 aanroepen en 2,13 miljard tokens.
- De kernles, met getallen: Kimi K3 en GPT-6 Astra scoren bijna gelijk op functionele tests (59,8 tegen 59,4), maar in de blinde voorkeur van spelers haalt Astra een Bradley-Terry-score van 69,2 tegen 25,9 (winst 66,2 % tegen 27,4 %). Groene tests voorspellen dus niet of iemand het wil spelen; 3D-presentatie (57,8 tegen 42,3, en 23,5 voor GLM) verklaart het verschil beter.
- Faalpatronen die we kunnen afvangen: enorme monolithische codebases (mediaan 13.824 regels tegenover minder dan 3.000 bij de winnaars), debuggen zonder ooit een frame te renderen (63,5 % van het debugwerk van één combinatie was typechecks en unittests), slappe besturingsfeedback, AI-gegenereerde 3D-modellen die nooit in het spel belanden, en afwijken van het plan in het laatste kwart van lange runs (91,4 % trouw).
- De keuring heeft drie lagen die op Nathans regels lijken: acceptatiecriteria vastgelegd vóór iemand code ziet, een speeltest-agent die vooraf gekozen spelmomenten opneemt in de browser, en een blinde menselijke arena met paarsgewijze stemmen.

## Hoe te gebruiken
Als meetlat en als ontwerp voor onze eigen poort, niet als mal: de vaste volgorde (criteria eerst, dan headless tests, dan opgenomen spelmomenten, dan blind paarsgewijs oordeel) is over te nemen in eigen woorden. Concreet: een bouwer moet elke ronde een echt frame renderen en bekijken, en een groene testsuite telt nooit alleen als "klaar". Getallen alleen citeren met naamsvermelding.

## Links
- Paper: https://arxiv.org/abs/2611.24073
- Volledige tekst: https://arxiv.org/html/2611.24073
- Verwant: [[2026-12-03 GameDevBench beeldfeedback verbetert agents]], [[2026-12-03 Arena skill toernooi met blinde rechter]]

## Onzeker
- Geen code, taken of data vrijgegeven; de taakspecificaties kunnen we dus niet hergebruiken als achtergehouden set.
- De link naar de publieke arena (baibizhe.github.io/gamearena) stuurt door naar een kaal IP-adres; niet gevolgd. Het aantal menselijke stemmen staat niet in het paper.
- Het jurymodel voor presentatie en speelbaarheid wordt niet genoemd, en er is geen cijfer voor de overeenstemming tussen jury en mensen; het paper meldt zelfs dat de speeltest-agent een combinatie hoger rangschikt dan de spelers doen.
- Geen kosten in dollar. De laatste 60.000 tekens van de HTML-tekst (bijlagen) zijn niet gelezen.
