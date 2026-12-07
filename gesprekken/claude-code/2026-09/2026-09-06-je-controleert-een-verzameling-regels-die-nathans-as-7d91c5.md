---
bron: claude-code
datum: 2026-09-06
titel: "Je controleert een verzameling REGELS die Nathans assistent voortaan a"
beurten: 2
id: 7d91c54e
project: _live
tags: [gesprek, claude-code]
samenvatting: "Lijst actieve Nathan-regels (research eerst, autonoom bouwen, oorzaak oplossen, Opus-lus, Engels script) op tegenspraak gecontroleerd."
---

# Regelcontrole: tegenspraak tussen Nathans actieve regels

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - AGENTICOS]] — Lijst actieve Nathan-regels (research eerst, autonoom bouwen, oorzaak oplossen, Opus-lus, Engels script) op tegenspraak gecontroleerd.

## Kern
- Een agent kreeg de lijst actieve regels van Nathans assistent (r-0001 t/m r-0085) en moest streng alleen echte tegenspraak vinden.
- Uitkomst: precies een conflict. r-0021 (bij een geweigerde actie een korte zin, zonder uitleg) tegenover r-0040 (bij een geblokkeerde actie uitleggen hoe Nathan het zelf kan).
- Voorstel van de agent: r-0021 laten vallen, omdat Nathan solo werkt en zelf verder wil kunnen (r-0020, r-0085); het schadelijke geval blijft afgedekt door r-0022 (nooit uitleggen hoe de geteste beperking op te heffen is).

## Over Nathan
- Werkt solo in het Nederlands en laat het werk grotendeels autonoom door agents doen terwijl hij afwezig is; wil hooguit een kwartier per week ingrijpen.
- Wil bij een blokkade altijd een route om zelf verder te komen, geen kale "kan niet".

## Uitgewerkt
- Regelthema's: research eerst, autonoom bouwen, oorzaak oplossen, minimalistische en actiegerichte UI, ElevenLabs-credits en licenties, Opus voor de lus, script van de game in het Engels, poorten niet verzwakken, alleen melden wat af is, game-stuurvolgorde (verhaal, missies, voice, wereld).
- Criteria "geen conflict": aanvullende regels, regel met uitzondering, toevallige gelijkenis, spanning die door context oplosbaar is.
- Uitvoerformaat: JSON-array met a, b, waarom, voorstel.

## Verwant
[[discipline-systemen|Discipline Systemen]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
