---
bron: https://github.com/mourner/suncalc
datum: 2026-12-05
thema: 2 Nachtlicht
soort: bibliotheek
licentie: BSD-2-Clause (LICENSE nagekeken, Copyright 2026 Volodymyr Agafonkin)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
SunCalc is een kleine JavaScript-bibliotheek van Vladimir Agafonkin (de maker van Leaflet) die voor elke plek en elk tijdstip de stand van zon en maan berekent, plus zonsopgang, schemering, maanopkomst en de maanfase. Een klassieker (3.520 sterren) die opnieuw leeft: versie 2.0 was een herschrijving op precisie, en de laatste code-commits zijn van 5, 8 en 10 november 2026 (versie 2.1.4, fixes voor randgevallen in `getTimes`).

## Waarom waardevol voor EL CARTEL
- De spelklok krijgt echte tijden: `getTimes` geeft zonsopgang, -ondergang en de schemerfasen (burgerlijk, nautisch, astronomisch), en `addTime(hoek, ...)` voegt eigen momenten toe, bv. "het gouden uur" of "nachtvluchten beginnen". Met een gekozen breedtegraad (een tropische archipel rond 15-20° N) is de schemering kort, zoals in het echt.
- Voor nachtlicht: `getMoonIllumination(datum)` geeft `fraction` (hoe groot het verlichte deel is, 0 tot 1), `phase` (0 tot 1) en `angle` (stand van de verlichte rand). `fraction` is een directe knop voor hoe licht een maannacht is: zee en eilanden zichtbaar bij volle maan, bijna zwart bij nieuwe maan. Met `angle - parallacticAngle` (uit `getMoonPosition`) teken je de sikkel goed gedraaid.
- Eigen nauwkeurigheid in de README (getoetst tegen JPL Horizons en de US Naval Observatory): positie zon ~0,08°, maan ~0,09°, opkomst en ondergang ~15 s. Meer dan genoeg voor een spel.
- Los van de renderer: werkt naast three.js en ook als het spel geen fysische hemel gebruikt.

## Hoe te gebruiken
BSD-2: mag in het spel, met de copyrightregel. Gebruik het voor spellogica en de lichtregeling (wanneer worden lampen aangezet, hoe sterk is het maanlicht), niet als vervanging van de hemelrenderer. Let op: **versie 2 geeft graden, versie 1 gaf radialen**, en de azimut telt nu met de klok mee vanaf het noorden. Oude voorbeelden op het web gaan nog uit van v1.
Overlap: `@takram/three-atmosphere` rekent zelf de richting van zon en maan uit een datum (via `astronomy-engine`) en tekent de maan fysisch belicht. Gebruikt het spel takram voor de hemel, dan is SunCalc alleen nog nodig voor de tijden en de `fraction`-knop; laat beide dan wel dezelfde datum, plek en tijdzone gebruiken.

## Links
- Repo: https://github.com/mourner/suncalc
- npm: https://www.npmjs.com/package/suncalc
- Releases (v2.0-breuk in eenheden): https://github.com/mourner/suncalc/releases
- Verwant: [[notities/2026-12-04 takram three-atmosphere hemel en luchtperspectief]], [[notities/2026-12-04 Ghost of Tsushima Purkinje-nachtkleur (Patry 2021)]], [[notities/2026-12-03 world-explorer nachtlicht en kwaliteitsregelaar]]

## Onzeker
- Niet zelf gedraaid; de nauwkeurigheidscijfers zijn die van de maker.
- De archipel is verzonnen: welke breedte- en lengtegraad het spel aanneemt, is nog een keuze. Zonder die keuze zijn de tijden willekeurig.
- Hoe `fraction` naar een lichtsterkte in de scène vertaalt (lineair of niet), staat niet in deze bron; dat is eigen afstelling.
