---
bron: https://github.com/xikhar/papercraft
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: werkwijze (Claude-skill met meetscripts, tests en harde stijlgetallen)
licentie: MIT (LICENSE-bestand in de repo, ook in de SKILL.md-frontmatter)
commercieel: ja (MIT)
tags: [el-cartel, bron]
---

## Wat het is
Een agent-skill van Shikhar (@xikhar, creative engineer bij fal) om scènes, games en clips te bouwen in een pop-up-papierstijl, in three.js (r187) of Canvas 2D. De aanleiding was zijn post van 2 december 2026 met een papercraft-versie van 221B Baker Street. De repo heeft ongeveer 2,7k sterren, versie 0.7.0 in de SKILL.md. De stijl zelf past niet bij EL CARTEL; de manier waarop de skill een look meetbaar maakt wel.

## Waarom waardevol voor EL CARTEL
- De look staat in getallen, niet in bijvoeglijke naamwoorden: sleutellicht 45-65 graden van de camera-as en 45-55 graden hoog, vullicht op een kwart tot een derde, schaduwen in de kleur van de wereld (nooit grijs of zwart), minder dan 1 % geklipte pixels, verzadiging 0,55-0,75, 100-250 stukken in beeld, de held 6-10 % van de beeldhoogte.
- Er is een meetlus: deterministisch renderen (vaste seed, vaste klok), `measure.py` meet een frame tegen een doelbeeld, `ab_sheet.py` maakt een blind vergelijkingsblad, dan de drie grootste fouten oplossen, maximaal drie rondes. De skill noemt de meting zelf "een poort, geen bewijs".
- Eerst één testkaart onder het echte licht en de echte lens bewijzen voor er iets groters gebouwd wordt.
- Tests met bekende antwoorden (`cutouts.py`) en een echte browsertest (`browser.py`, ongeveer drie minuten). Dat sluit aan bij onze regels: eerst een beeld, meten tegen een referentie, eerlijk melden wat niet geverifieerd is.

## Hoe te gebruiken
Als lat voor hoe een stijl-skill voor EL CARTEL eruit zou moeten zien: per element (water, eilandkust, vegetatie, nachtlicht) harde getallen, een vaste camera en een deterministisch beeld, een meetscript dat frame en referentie vergelijkt, en een blinde A/B. De papierstijl, de code en de getallen zelf niet overnemen: wij hebben eigen getallen nodig, gemeten op onze eigen referenties. Niet installeren.

## Links
- Repo: https://github.com/xikhar/papercraft (skill in `skills/papercraft`)
- SKILL.md: https://github.com/xikhar/papercraft/blob/main/skills/papercraft/SKILL.md
- Post 221B Baker Street: https://x.com/xikhar/status/2128263478398095670
- Overzichtspagina: https://aiuxplayground.com/skills/papercraft
- Verwant, al in de notities: World of ClaudeCraft werkwijze, WorldBench three.js-werelden keuren

## Foto's
Geen foto meegeleverd.

## Onzeker
- De post zegt "gemaakt met Gemini 4 Neon + three.js + papercraft"; dat model heb ik niet gecontroleerd, en het is niet duidelijk welk deel uit de skill komt en welk uit het model.
- Versie: overzichtssites zeggen 0.6.0, de SKILL.md op main zegt 0.7.0. De skill verandert dus nog.
- Ik heb de scripts niet gelezen of gedraaid; de beschrijving van `measure.py` komt uit de SKILL.md en de README. Of de drempels werken voor iets anders dan papier, is niet getoond.
- Het Baker Street-voorbeeld staat niet in de repo.
