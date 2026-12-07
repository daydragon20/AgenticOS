---
bron: https://arxiv.org/abs/2606.02875
datum: 2026-12-06
bron-datum: paper juni 2026 (arXiv 2606.02875), geaccepteerd voor EMNLP 2026; repo laatste commit 6 november 2026 (alleen citatie-aanpassing, de code stamt van 30 augustus)
thema: 6 AI-agents die games bouwen (werkwijze en keuring)
soort: paper met reproduceerbare meting (code en trajectoriedataset)
licentie: paper CC BY 4.0; code in https://github.com/anjilab/agent-handoff-debt MIT (LICENSE-bestand aanwezig, 4 sterren, geen fork); de trajectoriedataset op Hugging Face (kc-academy/handoff-debt) heeft volgens de README gemengde licentievoorwaarden, dus apart nakijken
commercieel: ja voor paper en code
tags: [el-cartel, bron]
---

## Wat het is
Een meting van wat het kost als een tweede coderingsagent een onderbroken taak van een eerste overneemt. De auteurs onderbreken een agent op vaste momenten (na de eerste bewerking, na het eerste testresultaat, na de eerste bewerking na een mislukking), bevriezen de repo en laten een opvolger verdergaan met vier soorten overdracht: alleen de repo, het ruwe logboek, een samenvatting, of gestructureerde notities. Het gaat om 75 SWE-bench Verified-taken (Python-bugs in bestaande repo's), 181 overdrachtsmomenten en 724 opvolgersruns per model, drie opvolgers (Qwen, Gemma, Devstral), allemaal met een Qwen als voorganger.

## Waarom waardevol voor EL CARTEL
Het is een gemeten onderbouwing, of juist tegenspraak, van onze eigen overdrachtsregel (overdracht van hooguit 10 regels, geheugen in bestanden). Ik heb de cijfers zelf uit tabel 2 van het paper gehaald:
- Alleen de repo geven kost het meest: Qwen 99 agentgebeurtenissen en 1,63 miljoen prompttokens, Gemma 49 en 738.000, Devstral 175 en 3,94 miljoen (medianen).
- Elke vorm van meegegeven context verlaagt dat: gebeurtenissen met 20 tot 59 % en prompttokens met 42 tot 63 %. Dat zijn de getallen uit het abstract en ze kloppen met de tabel (laagste: gestructureerde notities bij Gemma, -20 % en -57 %; hoogste: ruw logboek bij Qwen, -59 % en -50 %).
- Het ruwe logboek wint steeds op gebeurtenissen (-57 tot -59 %) boven samenvatting en notities (-20 tot -46 %), ook al is het eerste prompt dan 87.000 tekens tegen ongeveer 7.200 (alleen repo), 9.800 (samenvatting) en 10.000 (gestructureerd). Dat staat dus haaks op "houd de overdracht kort": korte notities helpen, maar minder dan het logboek.
- Het aandeel opgeloste taken stijgt minder en wisselt per model: met logboek +6,1 tot +14,9 procentpunt, met notities bij Qwen en Gemma niet significant, bij Devstral +9,4 tot +10,5. De stabielste winst is dus minder moeite, niet meer oplossingen.
- Bij de 110 overdrachtsmomenten waar de voorganger nog niet klaar was, loste de opvolger zonder context slechts 13,6 tot 23,6 % op; het beste beeld gaf 23,6 tot 28,2 %.

## Hoe te gebruiken
- Meetlat voor onze eigen overdrachtsbestanden (overdracht, rapport, "wat mislukte"): meet hoeveel stappen een verse bouwer nodig heeft om een stuk werk op te pakken met en zonder het ruwe logboek erbij. Ons eigen experiment kan de harnas-code hergebruiken (MIT), maar de taken zijn Python-issues, niet een three.js-spel.
- Niet blind overnemen: de regel "keur blind, geen log van de bouwer" gaat over de keurder, niet over de opvolger-bouwer. Dit paper zegt dat een opvolger-bouwer baat heeft bij het logboek; een keurder niet. Houd die twee gescheiden.
- Als meetvoorstel: rapporteer bij elk overgedragen stuk niet alleen "af of niet", maar ook hoeveel gebeurtenissen en tokens de opvolger nodig had.

## Links
- Paper: https://arxiv.org/abs/2606.02875
- Code: https://github.com/anjilab/agent-handoff-debt
- Trajectoriedataset (6.665 runs): https://huggingface.co/datasets/kc-academy/handoff-debt
- Verwant in de vault: [[notities/2026-12-04 Orca en Ponytail uit vijf agenttools]], [[notities/2026-12-03 Horthy onderzoek-plan-bouw en context]]

## Onzeker
- Alleen kleine open modellen (Qwen3.6-27B, Gemma-4-31B, Devstral-Small-2-24B) als opvolger en een Qwen als voorganger. Hoe het uitpakt voor Opus of Sonnet als bouwer, of met een Claude-voorganger, is niet gemeten.
- Alleen Python-bugs in SWE-bench in een OpenHands-achtige omgeving. Spelbouw met scènes, assets en beeldbewijs is een ander soort werk; de rediscovery-kosten kunnen daar groter of kleiner zijn.
- "Gebeurtenissen" zijn acties van het model en geen kloktijd; het paper zegt dat zelf. Elk overdrachtsmoment is in de hoofdstudie één keer gedraaid; een controle met drie pogingen op 40 momenten gaf 43 tot 59 % minder gebeurtenissen.
- Twee auteurs, een onafhankelijke onderzoeker en een van de Universiteit van Tennessee; de repo meldt dat het paper bij EMNLP 2026 is aangenomen (dat heb ik niet bij EMNLP zelf nagekeken).
- Ik heb de code niet gedraaid. De dataset-licentie is gemengd, dus niets daaruit overnemen zonder die te lezen.
