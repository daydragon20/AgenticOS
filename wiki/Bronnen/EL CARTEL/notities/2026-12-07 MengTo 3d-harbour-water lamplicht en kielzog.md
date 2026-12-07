---
bron: https://github.com/MengTo/Skills/tree/main/agent-skills/3d/3d-harbour-water
datum: 2026-12-07
thema: 2 lichten (en water met boten)
soort: skill met werkende demo en broncode (three.js, WebGL 2)
licentie: MIT (repo MengTo/Skills, LICENSE gelezen via GitHub-API; three.js-bestanden in de demo hebben een eigen MIT-tekst `LICENSE-three.txt`)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een skill-map uit de MengTo/Skills-bibliotheek (9.427 sterren, MIT, laatste push 06-12-2026, niet gearchiveerd, 22 open issues). De map heeft een `SKILL.md`, een offline demo met voorbeeldbeeld (`demo/preview.jpg`) en twee echte codebestanden: `harbour-water.js` (ongeveer 11 kB) en `quay.js`. Het gaat over rustig havenwater 's nachts: spiegelingen van palen en borden die zich naar de diepte van het gespiegelde object buigen, regenringen, een boot die op de deining ligt en een kielzog dat de bocht volgt. Dit is een andere skill dan die in [[2026-12-06 MengTo Skills game-development transacties en een klok]] (daar ging het om game-logica), dus geen dubbel.

## Waarom waardevol voor EL CARTEL
De code staat er echt, en een paar dingen zijn precies wat een tropische haven 's nachts nodig heeft:
- **Lampglans met een echte bron.** Elke glinstering op het water hoort bij een lamp met positie, kleur, kracht en straal; de code ondersteunt maximaal 8 lampen tegelijk (`maxLights = 8`). De breedte van de lichtvlek hangt af van de hoekgrootte van de lamp: een breed uithangbord geeft een bredere streep dan een kleine navigatielamp. Dat is de meetlat voor "haven bij nacht" tegenover een vaste glow-textuur.
- **Spiegeling die klopt bij palen.** Eén reflectiepass naar 768 x 432 (zonder multisampling) met een dieptetextuur. Uit die diepte volgt hoe ver het gespiegelde punt van het water zit: een paal die het water raakt verschuift bijna niet, een bord ver weg breekt in brokken. De skill noemt als testgeval dat een bord dat over het hele water glijdt wijst op een verkeerde spiegelmatrix.
- **Boot op de golven.** Vier hoogtemetingen (voor, achter, bakboord, stuurboord) met dezelfde golfformule als de GPU, zodat romp en water niet uit elkaar lopen. De formules voor hellingshoek en rolhoek staan er met de volgorde YXZ.
- **Kielzog door bochten.** De code houdt 28 punten bij (`historySize = 28`), neemt er ongeveer elke 0,22 s een (`dt < .22`) en laat het spoor na circa zes seconden vervagen. `clearWake()` bij respawn.
- Een duidelijke keurlijst: pauzeren naast een paal, kalm/regen/storm bij dezelfde tijd vergelijken, een bocht sturen, stoppen en respawnen, en de reflectiepass profileren op het doeltoestel.

## Hoe te gebruiken
- Alleen als **meetlat en als leesmateriaal**: vergelijk ons havenwater 's nachts naast de preview en de demo (zelfde standpunt, zelfde lampen). Niet het bestand kopiëren en niet het uiterlijk namaken.
- MIT staat toe de code te hergebruiken met behoud van de licentietekst. Wie er toch iets uit overneemt, zet het copyright (Meng To, 2026) erbij en laat een verse sonnet-agent de map lezen voor je iets in `.claude` of de bouw zet (zie [[2026-12-03 NVIDIA SkillSpector skill-scanner]]).
- Grenzen volgens de skill zelf: WebGL 2, conventionele diepte, een perspectiefcamera boven water en een vlak XZ-oppervlak. Geen open oceaan met horizon en schuimkoppen (daarvoor verwijst hij naar zijn andere skill `3d-ultra-realistic-water`, niet gelezen).
- Past naast de bestaande water- en lichtnotities: [[2026-12-06 Podee zon- en maanreflectie op bewegend water]], [[2026-12-03 linegel water-optics en sky-haze skills]], [[2026-12-03 Arc Blanc oceaan met drijvende voorwerpen en kielzog]], [[2026-12-03 Kerner waterinteractie boten deel 2]], [[2026-12-03 Procedural Tokyo lamplichtkaart]].

## Links
- Skill: https://github.com/MengTo/Skills/tree/main/agent-skills/3d/3d-harbour-water
- Water: https://github.com/MengTo/Skills/blob/main/agent-skills/3d/3d-harbour-water/demo/assets/harbour-water.js
- Voorbeeldbeeld: https://github.com/MengTo/Skills/blob/main/agent-skills/3d/3d-harbour-water/demo/preview.jpg
- Repo: https://github.com/MengTo/Skills

## Onzeker
- De skill noemt geen meting: geen milliseconden voor de reflectiepass, geen toestel. Of dit op een zwak toestel binnen budget blijft, weet ik niet.
- Ik heb de demo niet gedraaid en het voorbeeldbeeld niet beoordeeld; alleen `SKILL.md` en `harbour-water.js` (deels) gelezen.
- De reflectiepass tekent de scène een tweede keer; in een open wereld met veel eilanden kan dat te duur zijn. Het is gebouwd voor een kleine havenscène, geen archipel.
- Het is WebGL-code (`Reflector`); onder WebGPU/TSL moet het herschreven worden, de wiskunde blijft bruikbaar.
- Eén auteur, een grote skill-bibliotheek (22 open issues) en geen onafhankelijke testresultaten; "realistisch" is zijn bewering.
