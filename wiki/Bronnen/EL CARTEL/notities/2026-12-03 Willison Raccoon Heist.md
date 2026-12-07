---
bron: https://simonwillison.net/2026/aug/5/raccoon-heist
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: werkwijze (blogpost met open repo en transcript)
licentie: posttekst niet vermeld (alle rechten voorbehouden aannemen); repo simonw/raccoon-heist heeft geen LICENSE-bestand (gh: geen licentie), dus alleen lezen
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een blogpost van Simon Willison van 5 augustus 2026 over een three.js-stealthspel (een wasbeer die buit verzamelt in een nachtelijke wijk) dat Claude autonoom bouwde in Claude Code voor het web, uit één prompt die hij op zijn telefoon schreef. Het model testte zijn eigen werk met Playwright en de vooraf geïnstalleerde Chromium, op desktop- en telefoonformaat. Op 7 augustus voegt hij een update toe: dezelfde prompt in Codex gaf volgens hem een duidelijk beter spel. Alles is open: speelbare demo, repo, `notes.md` (het bouwlogboek) en het transcript.

## Waarom waardevol voor EL CARTEL
- Drie echte fouten die screenshots vingen en een unit-test niet zou zien, de post beschrijft ze, en het canvas-geval heb ik ook in `notes.md` teruggelezen: de speler onzichtbaar op telefoonformaat, een canvas dat op echte telefoons dubbel zo groot werd doordat `canvas.style.cssText` de inline-afmetingen van three.js wiste (bij een pixelratio van 1 zichtbaar niets mis), en een eindscherm dat tikken op de knop opslokte. Dat ondersteunt onze regel "test de echte weg, ook op gsm-breedte en met een hoge pixelratio".
- Hij oordeelt zelf eerlijk: een indrukwekkend begin, maar "geen goed spel" (te makkelijk, vaste nachtlengte, de teamregel was versiering). Een nuttige aanwijzing dat een groene run en mooie screenshots niet bewijzen dat iets leuk is.
- Het logboek laat zien hoe een agent zijn eigen werk in stappen vastlegt (plan, kernbouw, daarna per fout een kort stuk); hij paste de belichting aan nadat de eerste screenshots te donker waren.

## Hoe te gebruiken
Alleen als werkwijze en bevestiging, niet als bouwplan; de tekst en de repo niet kopiëren (geen licentie). Het spel is klein, laagpoly en grotendeels procedureel: als meetlat voor een open wereld met vliegen is het te licht. De drie bugklassen (pixelratio, tikdoelen, kleine viewport) kunnen wel als checklijst in onze keuring.

## Links
- Post: https://simonwillison.net/2026/aug/5/raccoon-heist
- Demo: https://simonw.github.io/raccoon-heist/
- Repo en bouwlogboek: https://github.com/simonw/raccoon-heist (`notes.md`)
- Verwant, al in de notities: Simon Willison vibe game development (28 oktober 2026, andere post)

## Onzeker
- De getallen zoals tijdsduur (ongeveer 35 minuten volgens de transcript-tijdstempels) komen uit de postlezing; er staan geen tokens of kosten bij.
- In het logboek staat dat de test op SwiftShader (software-rendering) liep: dat zegt niets over de echte fps op een GPU.
- Eén auteur, één spel, geen onafhankelijke keuring; het oordeel "beter" van de Codex-versie is zijn mening.
- Ik heb het transcript en de demo niet in een browser doorgenomen, alleen de post en `notes.md`.
- De modelnaam in de post ("Claude Fable 5") en de versie van three (r170 in het logboek) zijn niet onafhankelijk gecontroleerd.
