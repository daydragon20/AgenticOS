---
bron: https://github.com/Jakeschincariol/arena-skill
melding: https://www.tiktok.com/@jackroberts____/video/7701440128912297248
datum: 2026-12-03
thema: 6 AI-agents (keuren en kiezen tussen varianten)
soort: skill voor Claude Code (toernooi van subagents met een rechter)
licentie: MIT (GitHub-API en README)
commercieel: ja
tags: [el-cartel, bron]
---

# Arena: honderd varianten in een toernooi, één rechter

## Wat het is
`/arena` is een Claude Code-skill (MIT, ongeveer 1.700 sterren, één commit van 27 september 2026, daarna niets meer). Je geeft een taak, en de skill laat veel subagents dezelfde taak op een andere manier oplossen:
- standaard 100 deelnemers (of 16 met `--quick`), allemaal hetzelfde model, elk met een willekeurige "strategiekaart" (manier van redeneren, werkwijze, strategie);
- telkens twee tegen elkaar: elk valt de oplossing van de ander aan, verdedigt en verbetert dan de eigen;
- een aparte rechter-agent scoort elke match op een vaste weging: juistheid 30, volledigheid 25, robuustheid 20, specificiteit 15, helderheid 10. **De rechter ziet de strategiekaarten niet**;
- 100 naar 50, 25, 13, 7, 4, 2, 1: zeven rondes. Wie wint, komt terug met de aanvallen die hij overleefde. Begon je van een afgekeurd antwoord, dan volgt nog een blinde vergelijking van dat antwoord met de winnaar;
- de code is één Python-bestand (`bracket.py`, alleen standaardbibliotheek) plus prompts. Subagents schrijven alleen in `.arena/`.

**Kosten (volgens de README):** een run met 100 is ongeveer 595 subagent-aanroepen in 70 golven van 10; met 16 ongeveer 91. "De tokens zijn van jou."

## Waarom waardevol
- **Blind keuren zit in de opzet:** de rechter weet niet welke strategie achter een antwoord zit. Dat sluit aan op Nathans regel "keur echt blind".
- **Aanvallen en verdedigen** voor de rechter oordeelt, zorgt dat zwakke plekken boven komen in plaats van alleen een score.
- Een vaste weging (30/25/20/15/10) is een concrete meetlat die je kunt overnemen in een eigen keurprompt.

## Hoe te gebruiken (een lat, nooit namaken)
- **Niet zoals hij is.** 595 aanroepen op één taak botst met de weeklimiet (alles op opus kostte al eens een halve weeklimiet in 24 uur). En het botst met drie werkregels: alle deelnemers en de rechter draaien op hetzelfde model (Nathan wil een keurder op een ander model), er is geen nulpaar en geen ijking van de rechter, en "100 varianten" ruilt focus in voor breedte.
- **Wel als lat voor een kleine versie:** bij een ontwerpkeuze (drie of vier echt verschillende richtingen) een bracket met aanval en verdediging, een rechter op sonnet die de bouwer en de strategie niet kent, een nulpaar (twee keer hetzelfde antwoord moet gelijk scoren) en een bewust slechter antwoord dat moet verliezen.
- De README raadt "accept edits"-modus aan zodat subagents zonder vragen bestanden schrijven. Dat is een toestemmingsinstelling: niet aanzetten zonder Nathan.
- Installatie via "plak de URL in Claude" laat een agent ongelezen code installeren. Niet doen. Eerst `SKILL.md` en `bracket.py` lezen.
- Niets geïnstalleerd.

## Links
- Repo: https://github.com/Jakeschincariol/arena-skill
- TikTok (aanleiding): https://www.tiktok.com/@jackroberts____/video/7701440128912297248
- Verwant: [[notities/2026-12-03 Kosten en tijd per model blind gerangschikt]], [[notities/2026-12-03 Anthropic wanneer meerdere agents]], [[notities/2026-12-03 Niet je ja-knikker, sycofantie bij agents]], [[notities/2026-12-03 Claude Code advisor-tool]]

## Foto's
![[kijkers/beelden/tt-7701440128912297248.jpg]]

## Onzeker
- Dat een toernooi betere antwoorden geeft dan één goede poging met een sterke keurder, wordt in de README niet met een meting aangetoond. Het is de bewering van de maker.
- Eén commit en geen updates sinds september: weinig onderhoud. 1.700 sterren op één commit zegt weinig.
- Ik heb de README gelezen, niet `bracket.py` of de prompts zelf. Niets gedraaid.
- De TikTok-tekst kon niet geladen worden; het schermbeeld toont alleen "Arena (GitHub)" en een bracket-animatie.
