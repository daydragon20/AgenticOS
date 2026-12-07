---
bron: https://github.com/Kaivenofficial/manifest
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: skill (Claude Code + Blender, werkwijze voor procedurele 3D uit code)
licentie: MIT (LICENSE in de repo); kaartdata uit OpenStreetMap valt onder ODbL
commercieel: ja voor de code (MIT); OSM-data alleen met bronvermelding en ODbL-voorwaarden
tags: [el-cartel, bron]
---

## Wat het is
MANIFEST is een gratis Claude Code-skill van Kaiven (X: @Kaiven_official) die uit één invoer (een kaartpunt, een potloodschets, een onderdelenlijst) een 3D-object in Blender bouwt vanuit code, zonder gedownloade modellen, en er een film van 24 seconden van rendert. De drie voorbeelden in de repo: HOMETOWN (Manhattan uit OSM, 33.974 gebouwen), DELVE (kerker van 1.908 stenen) en RIG (pc van 1.033 onderdelen). Vereist Blender 5.x en een paar Python-pakketten. Nieuw en klein: 6 sterren, 3 commits bij dit bezoek. Het bijbehorende artikel "How I Turn Any Input Into a 3D World You Can Fly Through" (28 november 2026) staat op X.

De gemelde post (2 december 2026) toont Venetië: palen in de lagune, daarna huizen, schoorstenen, bruggen en een vloed van 115 cm. Die Venetië-build zit **niet** in de repo.

## Waarom waardevol
Niet de films zelf, maar drie regels uit `docs/METHOD.md` die passen op hoe Nathan agents laat bouwen:
- **Eén lijst als enige waarheid.** Elk onderdeel staat vóór het modelleren in het manifest, met groep en moment. Teller, geluid, bijschriften en controles lezen allemaal uit die ene lijst, zodat ze niet uit elkaar lopen.
- **Eén klok.** Geen keyframes per object: elke beweging is een functie van de tijd. Daardoor hangt geen frame af van het vorige en kan elk frame los en in elke volgorde gerenderd worden. Voor EL CARTEL is dit hetzelfde idee als deterministische simulatie: een cinematic of bouwanimatie die je op elke seconde kunt openzetten en screenshotten om te keuren.
- **Controle vóór de render.** `tools/manifest_check.py` keurt het plan voor er een frame bestaat en weigert een eindgetal dat niet uit de feiten van het model komt; `tools/film_check.py` toetst na de render of het plan gebeurd is. Dat is "geen getal zonder bron" als poort, niet als tekst.
- Bouwen in lagen van onder naar boven (fundering, dan gebouwen, dan details) met een zichtbare teller is een bruikbare lat voor een eiland-dorp dat procedureel uit kaartdata ontstaat.

## Hoe te gebruiken
Een lat voor werkwijze, nooit namaken. Lees `docs/METHOD.md` en `SKILL.md`; neem het patroon (manifest, één klok, controle vóór render) over in eigen briefs. Niet installeren zonder eigen proef: de skill rendert in Blender en is op één versie (5.2.2) getest. Wie OSM-data gebruikt, vermeldt "© OpenStreetMap-bijdragers" en volgt ODbL.

## Links
- Repo: https://github.com/Kaivenofficial/manifest
- Methode: https://github.com/Kaivenofficial/manifest/blob/main/docs/METHOD.md
- Post (Venetië): https://x.com/Kaiven_official/status/2128125833768525986
- Artikel: https://x.com/i/article/2126671933014151168

## Foto's
![[kijkers/beelden/x-2128125833768525986.jpg]]

## Onzeker
- De Venetië-cijfers uit de post (11.726.470 palen, 8.040 huizen, 28.149 schoorstenen, 448 bruggen, 597.868 ramen) zijn niet te controleren: er staat geen Venetië-build in de repo. 448 bruggen ligt boven de gangbare 391 à 435 voor Venetië, wat kan komen door hoe OSM bruggen telt. Behandel ze als claim.
- De repo zegt zelf dat HOMETOWN één eigen controle niet haalt (5,45 s zonder nieuwe gebeurtenis) en zo werd uitgebracht.
- `requirements.txt` en de volledige lijst van checks in `manifest_check.py` niet gelezen.
- De skill maakt films in Blender, geen game-assets voor three.js; de waarde voor EL CARTEL is het proces, niet de uitvoer.
