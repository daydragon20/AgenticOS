---
bron: https://code.claude.com/docs/en/advisor
aanvulling: https://claude.com/blog/the-advisor-strategy (Anthropic, 9 april 2026); vondst TikTok @george.automates; https://platform.claude.com/docs/en/about-claude/models/choosing-a-model en https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence (vondsten Instagram @claudeai en @nick_saraev, 2026-12-03)
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: officiële functie van Claude Code (experimenteel) + meetlat voor modelkeuze
licentie: Anthropic-docs en blog, geen open licentie (alleen lezen)
commercieel: n.v.t. (functie van Claude Code; adviseurtokens tellen mee voor het verbruik)
tags: [el-cartel, bron]
---

## Wat het is
De TikTok klopt in de kern: Claude Code heeft echt een advisor-tool met het commando `/advisor`. Het hoofdmodel doet het werk. Op belangrijke momenten vraagt het advies aan een tweede, meestal sterker model. Die momenten zijn: voor het een aanpak kiest, als een fout blijft terugkomen, en voor het een taak "klaar" noemt. De adviseur krijgt het hele gesprek, met alle toolaanroepen en resultaten. Hij geeft richting terug, meestal 400 tot 700 tokens volgens de blog.

Hoe je het aanzet:
- `/advisor opus` tijdens een sessie (wordt bewaard als `advisorModel`);
- de instelling `"advisorModel": "opus"`;
- de vlag `claude --advisor opus` voor één sessie.

Uitzetten met `/advisor off`. Helemaal blokkeren met `CLAUDE_CODE_DISABLE_ADVISOR_TOOL=1`.

Het hoofdmodel kiest zelf wanneer het advies vraagt. Er is geen instelling om dat af te dwingen of te begrenzen; je kunt het alleen in de prompt vragen. De adviseur moet minstens even sterk zijn als het hoofdmodel. Een Sonnet 5.5-hoofdmodel aanvaardt Fable, Opus 5 of later en Sonnet 5.5. Opus 5.5 aanvaardt alleen Fable of Opus 5 of later. Subagents erven de adviseur en doen dezelfde controle met hun eigen model.

## Waarom waardevol
Het raakt Nathans modelregel (bouwen op Opus, lezen en keuren op Sonnet) en zijn weekbudget. Maar de claim "~2x langer meegaan" staat **nergens** in de officiële bronnen. Wat er wel staat:
- **Docs:** advies vragen op beslismomenten kost "doorgaans minder" dan het sterke model de hele tijd laten draaien. Toch verschijnt bij het aanzetten de melding dat het meer tokens kan gebruiken. Vergeleken met het hoofdmodel alleen kost het dus extra.
- **Cache:** de adviseur leest bij **elke** aanroep het volledige gesprek opnieuw, zonder cache. In een lange sessie met veel tool-uitvoer wordt elke aanroep dus duur, aan het tarief van de adviseur. Het aan- of uitzetten breekt de cache van het hoofdmodel niet. Wisselen met `/model` doet dat wel.
- **Blog (eigen meting van Anthropic):** Sonnet met een Opus-adviseur scoorde op SWE-bench Multilingual 2,7 procentpunt hoger dan Sonnet alleen, met 11,9 % lagere kosten per taak (vijf runs van 300 problemen). Haiku met een Opus-adviseur haalde 41,2 % op BrowseComp, tegen 19,7 % voor Haiku alleen.
- **Abonnement:** het verbruik van de adviseur telt mee voor de limieten van het plan. Een Fable-adviseur gaat op sommige plannen naar betaalde usage credits. Dat is een geld-poort.

Belangrijk voor de keuring: de adviseur ziet het hele gesprek van de bouwer en wordt door de bouwer zelf opgeroepen. Hij is dus **geen blinde, verse keurder**. Hij vervangt Nathans regel "niemand keurt eigen werk, een verse keurder op een ander model" niet.

## Aanvulling 2026-12-03: modelkeuze per taak en de nieuwere officiële metingen
Twee Instagram-vondsten over hetzelfde onderwerp. De officiële @claudeai-post gaat over "het juiste model per taak". Nick Saraev noemt een "Claude Advisor"-opzet: Sonnet bouwt, Opus adviseert, Haiku doet subagents, en dat zou 50 % goedkoper zijn. Beide nagekeken in de docs van het platform.

**Modelkeuze volgens Anthropic** ("Choosing the right model"):
- Meeste werk begint op Opus 5.5. Fable 5.2 alleen als evals op `xhigh` of `max` tekortschieten bij zwaar redeneren of heel lange agenttaken. Sonnet 5.5 voor dagelijkse code en tools. Haiku 5.5 voor lage latentie, grote volumes en subagent-taken.
- **Effort is vaak een betere knop dan van model wisselen.** De standaard is `high` op Fable, Opus 5 en Sonnet 5.5, en `medium` op Opus 5.5 en Haiku 5.5. Bijstellen op basis van eigen evals.
- De belangrijkste stap is een eigen testset op je eigen taken. Vergelijk daarop nauwkeurigheid, kwaliteit en randgevallen, en weeg dan prijs en prestatie.

**Officiële metingen van de twee combinaties** ("Optimizing for cost and intelligence", eigen interne metingen, richtinggevend):
- **Adviseur:** Opus 5.5 op `high` met een Fable 5.1-adviseur haalde 90,1 % op interne agent-code, +1,7 punt (aan de rand van de ruis). Dat kostte ongeveer **2,1 keer** zoveel als het hoofdmodel alleen. Op GPQA was er geen verschil, maar het kostte 12 % (Haiku) tot 25 % (Sonnet) meer. Op Chartography scoorde het 7 punten **lager**. De adviseur werd per poging ongeveer 1,4 keer geraadpleegd bij code, en nooit bij GPQA. De tooldefinitie kost ook ongeveer 1.000 prompttokens per verzoek, zelfs als hij nooit gebruikt wordt.
- **Orchestrator met goedkopere workers:** Opus 5.5 met Sonnet 5.5-subagents was even goed als Opus 5.5 alleen op `medium`, voor ongeveer een derde minder. Dat gold bij werk dat groter was dan één contextvenster. Met Haiku 5.5-subagents bij code: 32 % goedkoper per poging, maar ongeveer 4 punten minder geslaagd. Bij werk dat één afhankelijke keten is of in één context past, won het hoofdmodel alleen op een lagere effort **in elk gemeten geval**.
- **"50 % goedkoper"** staat nergens voor deze combinaties. Het enige officiële 50 % is de Batch API (resultaat binnen 24 uur). Andere officiële besparingen: `medium` in plaats van `high` scheelt 30 tot 52 % bij lange codetaken, en alleen mislukte taken opnieuw draaien op `high` scheelt ongeveer 40 % tegenover alles op `high`.

**Wat dat betekent voor Nathan:**
- Zijn regel "lezen en keuren op Sonnet, bulk op Haiku, bouwen op Opus" klopt met de officiële matrix.
- Een adviseur is volgens de nieuwste metingen geen gratis winst: op code kost hij ongeveer het dubbele voor een winst binnen de ruis. Dat is strenger dan de blog van april.
- Splitsen in subagents loont vooral als het werk niet in één context past, en dat staat al in de notitie "Anthropic wanneer meerdere agents".
- Nathans regel "effort xhigh, zuinig met het model" botst niet met de docs. Wel zeggen de docs: stel effort af op een eigen meting, niet op gevoel. Dat beslist Nathan.

## Hoe te gebruiken
Als meetlat en experiment, niet als nieuwe standaard. Over de modelregels beslist Nathan.
1. Kies een gewone, middelgrote EL CARTEL-klus met een vaste test en een beeld als bewijs.
2. Draai die drie keer op een verse sessie: Sonnet alleen, Sonnet met `/advisor opus`, en Opus alleen.
3. Vergelijk per variant het resultaat (test groen, beeld goed) en het verbruik met `/usage`. Advisorverbruik telt daar mee.
4. Pas als Sonnet met adviseur even goed bouwt als Opus en minder verbruikt, is het een kandidaat om aan Nathan voor te stellen voor routinewerk.
5. Tel ook hoe vaak de adviseur werd geraadpleegd. Zakt dat naar bijna nul, dan betaal je alleen de ~1.000 extra tokens per verzoek.

Let op twee dingen. Een omgeving die telemetrie uitzet (bijvoorbeeld `DISABLE_TELEMETRY`) mist de feature flag, en dan werkt de adviseur niet (behalve op AWS- of Google-platforms van Anthropic). En bij lange sessies vreet het herlezen zonder cache aan de winst. Zie het verbruik in [[2026-12-03 skill-creator en grilling uit vijf Claude-skills]].

## Links
- Docs: https://code.claude.com/docs/en/advisor
- Blog met metingen: https://claude.com/blog/the-advisor-strategy
- Onderliggende servertool in de API (met `max_uses`): https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool
- Modelkeuze en opusplan: https://code.claude.com/docs/en/model-config
- Het juiste model kiezen: https://platform.claude.com/docs/en/about-claude/models/choosing-a-model
- Kosten en intelligentie combineren (nieuwste metingen): https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
- TikTok (gemeld): https://www.tiktok.com/@george.automates/video/7703618937254104321
- Instagram (gemeld): https://www.instagram.com/claudeai/p/DfpbTPWuc9r/ en https://www.instagram.com/nick_saraev/reel/DgNSdTHvKuQ/
- Niet officieel, apart van het ingebouwde commando: https://github.com/az9713/claude-advisor
- Verwant: [[notities/2026-12-03 Anthropic wanneer meerdere agents]], [[notities/2026-12-03 Kosten en tijd per model blind gerangschikt]]

## Foto's
![[kijkers/beelden/tt-7703618937254104321-1.jpg]]

## Onzeker
- De TikTok zelf gaf geen tekst. Het beeld toont alleen een Opus-stapel tegenover een kleinere Sonnet-stapel en de kop "Claude Code limits disappearing way too fast?". Waar de "2x" vandaan komt, is onbekend. Het is geen meting die ik terugvind.
- De blogcijfers zijn eigen benchmarks van Anthropic, niet onafhankelijk nagemeten. Bij BrowseComp en Terminal-Bench staan de exacte getallen in afbeeldingen die ik niet gelezen heb. De vergelijking "11,9 % goedkoper" is tegen Sonnet alleen, niet tegen Opus alleen.
- De blog (april) en de nieuwere docs-pagina meten andere modellen en taken. Ze spreken elkaar niet tegen, maar de docs zijn recenter en voorzichtiger. Van die pagina heb ik de eerste helft gelezen; de rest (ongeveer 96k tekens) niet.
- De Instagram-posts gaven geen tekst. Wat Nick Saraev precies bedoelt met "Claude Advisor" (het ingebouwde commando of een eigen opzet) en waar zijn 50 % vandaan komt, is onbekend.
- Hoe een abonnement adviseurtokens weegt tegenover de weeklimiet, staat niet in de docs.
- De functie is experimenteel. Gedrag, prijs en beschikbaarheid kunnen veranderen, en de vereiste versie van Claude Code verschilt per platform (v2.1.260 of later voor het commando buiten de terminal).
- Niet zelf getest.
