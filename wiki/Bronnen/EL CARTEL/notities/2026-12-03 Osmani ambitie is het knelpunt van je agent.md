---
bron: https://x.com/addyosmani/article/2128026328871952420
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: werkwijze (opiniestuk, geen meting)
licentie: artikeltekst alle rechten voorbehouden; alleen ideeën gebruiken
commercieel: niet van toepassing (idee, geen materiaal)
tags: [el-cartel, bron]
---

## Wat het is
Een X-artikel van Addy Osmani van 2 december 2026, "Your Ambition is your Agent's Bottleneck". Het volgt op een virale post van Lauren Tan (@poteto, 28 november) dat prompts voor code-agents "een beetje waanzinnig" mogen klinken, met voorbeelden als "maak dit 100x sneller", "verwijder de helft van de codebase zonder iets te breken" en "maak van elke gefixte bug een property-test". Osmani's stelling: de 10 tot 100 keer ambitieuzere versie van je doel is met de huidige modellen vaak haalbaarder dan je denkt, en wie alleen kleine taken geeft, concludeert dat de agent alleen kleine dingen kan.

## Waarom waardevol voor EL CARTEL
- De ladder: bij 2x werk je sneller, bij 10x moet het plan veranderen, bij 100x het hele opzet. Elke stap legt een nieuw knelpunt bloot. Volgens hem zitten de meesten op 2x en denken ze dat ze op 10x zitten.
- Het knelpunt verschuift naar verifiëren, beslissen en schrappen. Goedkoop bouwen maakt ook fout bouwen goedkoop.
- Twee bruikbare gereedschappen: een `IMPOSSIBLE.md` met wat de agent niet kon (om bij een nieuw model opnieuw te proberen), en het percentage teruggedraaide wijzigingen als "slopmeter": pas een nul bijzetten als je keuring dat aankan.
- Schatting delen door ongeveer 30 en vragen wat er nodig is om die datum te halen: dan zie je welke obstakels echt zijn.
- Het sluit aan bij Nathans regel "vraag telkens hoe het groter kan", en geeft er de voorwaarde bij: alleen zo groot als de keuring (blinde keurder, achtergehouden scenario's, mutanten) kan dragen.

## Hoe te gebruiken
Als lat bij het schrijven van briefs: zet naast het gewone doel ook de 10x-versie voor EL CARTEL (bijvoorbeeld niet "één eiland mooier" maar "een eilandgroep die een blinde keurder niet van een AAA-referentie kan onderscheiden op gsm-breedte"), en schrijf erbij welke meting die ambitie draagt. Houd een IMPOSSIBLE-lijst bij in het project en meet hoeveel agentwerk teruggedraaid wordt. Niet gebruiken als reden om de keuring of de tests lichter te maken.

## Links
- Artikel: https://x.com/addyosmani/article/2128026328871952420
- Post bij het artikel: https://x.com/addyosmani/status/2128026328871952420
- Eerdere post van Osmani (10-100x): https://x.com/addyosmani/status/2126789804600029549
- Verslag van de discussie: https://aicoder.com/news/news-20261129-x-discussion-poteto-prompts-should-feel-a-little-delusional-addy-osmani-aim-10-100x-higher-16k-likes
- Uitwerking met verificatie-adviezen: https://www.mindstudio.ai/blog/delusional-prompting-ai-agents
- Verwant, al in de notities: Nekomancer AI-gebouwde three.js-game, World of ClaudeCraft werkwijze

## Foto's
Geen foto meegeleverd.

## Onzeker
- Het is een mening, geen experiment: geen metingen, geen getallen over hoeveel vaker 10x-doelen slagen. Reacties onder de originele posts melden zowel successen als gevallen waar het niet werkte, en wijzen op de tokenkosten.
- Ik kon het artikel zelf niet openen (X gaf 402); de inhoud komt uit een tekstweergave via fxtwitter en uit samenvattingen. Details zoals "delen door 30" en `IMPOSSIBLE.md` zijn dus tweedehands gelezen.
- Osmani werkt volgens zijn bio aan Claude Code bij Anthropic; dat is ook een belang.
