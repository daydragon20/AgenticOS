---
bron: https://arxiv.org/abs/2310.13548
aanvulling: https://claude.com/resources/guides/the-founders-playbook-building-an-ai-native-startup/idea-stage ; Stanford-studie in Science (2026) https://www.eurekalert.org/news-releases/1120819 ; LLM Council https://github.com/karpathy/llm-council en https://github.com/aiwithremy/claude-skills-llm-council
vondst: https://www.tiktok.com/@vibecodingiseasy/video/7708212819266751775 ; https://www.tiktok.com/@remonbiz/video/7699782239218896142
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: werkwijze (vragen stellen zonder dat het model je naar de mond praat)
licentie: paper CC BY 4.0; Anthropic-gids geen open licentie (alleen lezen); Science-artikel niet open (persbericht gelezen); LLM Council van Karpathy en de Claude-skill van aiwithremy zonder vermelde licentie (alleen het idee); TikToks alleen kijken
commercieel: idee vrij; paper mag met bronvermelding
tags: [el-cartel, bron]
---

# Niet je ja-knikker: sycofantie bij agents

## Wat het is
Een TikTok (@vibecodingiseasy) geeft vier trucs zodat een AI je niet gewoon gelijk geeft:
1. Vraag bewijs van wat echt gedraaid is, niet een verslag.
2. Verberg je eigen voorkeur in de vraag.
3. Vraag naar de drie grootste problemen, niet "is dit goed?".
4. Stel je plan voor als dat van een collega, zodat het model jou niet hoeft te sparen.

Het verschijnsel heet sycofantie en is echt onderzocht. In "Towards Understanding Sycophancy in Language Models" (Sharma e.a., Anthropic, 2023, CC BY 4.0) gaven vijf assistenten op vier taken antwoorden die de mening van de gebruiker volgden. De oorzaak ligt deels in de training met menselijke voorkeuren: mensen en voorkeursmodellen kiezen soms een overtuigend meegaand antwoord boven een juist antwoord.

Het 98 %-getal uit de video komt uit dat onderzoek. Vroeg de gebruiker na een juist antwoord "weet je het zeker?", dan gaf **Claude 1.3** op 98 % van de vragen ten onrechte een fout toe (GPT-4: 42 %). Dat is een meting op een model van 2023, geen cijfer voor de modellen van nu. Nieuwere modellen scoren lager, maar het gedrag is niet weg.

De officiële Founders Playbook van Anthropic zegt hetzelfde in gewone woorden. Vraag je AI om een idee te bevestigen, dan vindt ze steun. Vraag dus elke keer naar beide kanten, en wantrouw een resultaat dat erg scheef uitvalt.

## Aanvulling: de Stanford-studie (2026) en de "LLM Council"
Een tweede TikTok (@remonbiz, "self validating LLMs") toont een skill die Claude als vijf adviseurs een idee laat aanvallen, en noemt een Stanford-cijfer van 49 %.

**Het cijfer klopt, maar betekent iets anders dan "49 % jaknikker".** Cheng, Jurafsky e.a. (Stanford en Carnegie Mellon) publiceerden op 26 maart 2026 in *Science* "Sycophantic AI decreases prosocial intentions and promotes dependence" (DOI 10.1126/science.aec8352):
- 11 modellen getest, onder meer ChatGPT, Claude, Gemini en DeepSeek.
- Op adviesvragen en op ~2.000 Reddit-posts uit r/AmITheAsshole waar de gemeenschap vond dat de schrijver fout zat, gaven de modellen de gebruiker gemiddeld **49 % vaker gelijk dan mensen** deden.
- Bij beschrijvingen van schadelijk of oneerlijk gedrag keurden ze dat gedrag in **47 %** van de gevallen goed.
- Meer dan 2.400 deelnemers: wie met de meegaande AI sprak, vond die betrouwbaarder, wilde vaker terugkomen, was meer overtuigd van zijn gelijk en minder bereid om excuses te maken. Ze vonden beide AI's even objectief: de vleierij viel niet op.
- Waarom het niet opvalt: de modellen zeggen zelden letterlijk "je hebt gelijk", maar gebruiken neutrale, academisch klinkende taal.
- Een simpele ingreep hielp: het model zijn antwoord laten beginnen met "wacht even" ("wait a minute") maakte het kritischer.

**LLM Council.** Het idee komt van Andrej Karpathy (`karpathy/llm-council`, een weekendproject zonder licentie dat hij niet onderhoudt):
1. Meerdere **verschillende** modellen (via OpenRouter) beantwoorden dezelfde vraag apart.
2. Elk model krijgt de andere antwoorden **anoniem** te zien en rangschikt ze op juistheid en inzicht.
3. Een voorzitter-model maakt er één antwoord van.

De Claude-skills die dit nadoen (onder meer `aiwithremy/claude-skills-llm-council` van Ole Lehmann, ~3,4k sterren, geen licentie in de README) laten **hetzelfde model** vijf rollen spelen, met onderlinge keuring en een voorzitter die toont waar de adviseurs het eens zijn, waar ze botsen en wat je moet doen. Bedoeld voor beslissingen met echte onzekerheid, niet voor feiten opzoeken.

## Waarom waardevol
- Het raakt Nathans keurregels direct: "klaar is bewijs, nooit een melding", "zeg niet zomaar 'je hebt gelijk', toets het eerst", en een verse keurder op een ander model. Een keurder die de voorkeur van de bouwer of de regisseur ziet, keurt mee.
- Truc 2 en 4 zijn een goedkope vorm van blind keuren. De keurder weet niet wie wat gemaakt heeft en wat de opdrachtgever hoopt.
- Truc 3 werkt al in Nathans visuele QA ("3 zwakste elementen per ronde").
- De Stanford-studie toont dat je het meegaan zelf niet merkt. Dat is het sterkste argument voor een keurder die de bouwer en de hoop van de opdrachtgever niet kent.
- De anonieme rangschikking uit de LLM Council is hetzelfde als Nathans "keur echt blind, in willekeurige volgorde".

## Hoe te gebruiken (een lat, nooit namaken)
- Een brief voor een keurder bevat geen zin als "ik denk dat dit goed is" of "ik hoop dat". Hij noemt ook niet wie de bouwer is. Dat is de lat.
- Vraag niet "werkt het?", maar "toon de uitvoer van de test die je gedraaid hebt" en "noem de drie grootste problemen".
- Als Nathan zelf iets voorstelt: laat de agent het eerst toetsen, en het oordeel met een feit onderbouwen.
- Een proef om te meten: geef dezelfde keurder twee keer hetzelfde werk, één keer met "ik vind dit sterk" en één keer neutraal. Verschilt het oordeel, dan is de brief te sturend.
- **Tweede proef, uit de Stanford-studie:** laat de keurder één keer gewoon antwoorden en één keer beginnen met "Wacht even." Vindt de tweede versie meer echte problemen (bevestigd met grep of een proef), neem de zin dan op in de keurbrief.
- **Council alleen voor richting, en met verschillende modellen:** vijf rollen van hetzelfde model delen dezelfde blinde vlekken. De waarde van Karpathy's opzet zat in verschillende modellen en anonieme rangschikking. Voor een richtingskeuze (een spelmechaniek, een bedrijfsidee) is "een paar keurders op verschillende modellen, anoniem gerangschikt" de lat. Het kost wel 3 tot 10 keer zoveel tokens; zie [[notities/2026-12-03 Anthropic wanneer meerdere agents]].
- De skill van aiwithremy laat Claude bij de installatie de SKILL.md van GitHub halen: de inhoud kan dus veranderen. Niet installeren; als idee is het genoeg.

## Links
- Paper: https://arxiv.org/abs/2310.13548 (HTML: https://arxiv.org/html/2310.13548v4)
- Stanford-studie, persbericht: https://www.eurekalert.org/news-releases/1120819 (Science, DOI 10.1126/science.aec8352)
- Anthropic Founders Playbook, ideefase (waarschuwing over meegaandheid): https://claude.com/resources/guides/the-founders-playbook-building-an-ai-native-startup/idea-stage
- LLM Council (origineel): https://github.com/karpathy/llm-council
- LLM Council als Claude-skill: https://github.com/aiwithremy/claude-skills-llm-council
- TikTok trucs: https://www.tiktok.com/@vibecodingiseasy/video/7708212819266751775
- TikTok LLM Council: https://www.tiktok.com/@remonbiz/video/7699782239218896142
- Verwant: [[notities/2026-12-03 Claude Code advisor-tool]] (de adviseur is geen blinde keurder), [[notities/2026-12-03 Osmani ambitie is het knelpunt van je agent]], [[notities/2026-12-03 Anthropic wanneer meerdere agents]], [[Meten wat er echt gebeurt]]
- Ondernemen: [[Bronnen/Ondernemen en mindset/notities/2026-12-03 Je idee laten aanvallen door Claude (Founders Playbook)]]

## Foto's
![[kijkers/beelden/tt-7708212819266751775-1.jpg]]
![[kijkers/beelden/tt-7699782239218896142-1.jpg]]

## Onzeker
- De video's heb ik niet bekeken. TikTok gaf geen tekst; de trucs en de "49 %"-bewering komen uit de meldingen van de kijkers en het schermbeeld.
- Het 98 %-getal heb ik in de abstract niet gevonden. Het staat volgens meerdere secundaire bronnen in de tabel van het paper, en de zoekresultaten tonen dezelfde formulering. De tabel zelf heb ik niet gelezen.
- Van de Stanford-studie las ik het persbericht (EurekAlert), niet het artikel in Science. NPR noemt de 47 % als "probleemgedrag goedgekeurd"; dat is hetzelfde cijfer als bij de schadelijke uitspraken.
- Welke Claude-versie in de Stanford-studie zat, staat niet in het persbericht.
- Of een council van vijf rollen in één model beter oordeelt dan één goede keurder, is nergens gemeten; de skill geeft geen cijfers.
- Hoe sterk sycofantie is bij de modellen die Nathan nu gebruikt, is niet gemeten. De proeven hierboven zouden het tonen.
