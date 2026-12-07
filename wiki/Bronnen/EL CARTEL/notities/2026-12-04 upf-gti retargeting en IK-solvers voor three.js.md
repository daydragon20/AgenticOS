---
bron: https://github.com/upf-gti/retargeting-threejs
aanvulling: https://github.com/upf-gti/ik-threejs
datum: 2026-12-04
thema: 4 Realistische mensen en menigtes op het web (animatie: retargeting en inverse kinematica)
soort: twee bibliotheken met demo (onderzoeksgroep GTI, Universitat Pompeu Fabra)
licentie: retargeting-threejs Apache-2.0 (LICENSE-bestand); ik-threejs MIT (LICENSE-bestand)
commercieel: ja (code); de voorbeeldmodellen in ik-threejs niet (zie Onzeker)
tags: [el-cartel, bron]
---

## Wat het is
Twee kleine three.js-bibliotheken van dezelfde onderzoeksgroep, hier samen genoteerd. `retargeting-threejs` zet een animatie of pose van het ene humanoïde skelet over op een ander, ook bij andere botnamen en verhoudingen: het werkt in wereldruimte via een hulppose (T-pose) die er voor beide skeletten gelijk uitziet, met automatische of handmatige botkoppeling en aparte sporen voor rotatie, positie en schaal. `ik-threejs` bevat IK-oplossers (CCD, FABRIK en een mengvorm) met gewrichtsgrenzen: scharnier, kogelgewricht met polaire en azimuthoek, en een twist-grens.

Gecontroleerd op 4 december 2026: retargeting 48 sterren, laatste code-commit 13 april 2026 (positie- en schaalsporen); ik-threejs 23 sterren, laatste code-commit 22 december 2025 (build 2.0.0), badge "status: development". Beide demo's laden (HTTP 200).

## Waarom waardevol voor EL CARTEL
- De map heeft animatiebronnen op verschillende skeletten: Quaternius UAL, CMU-mocap, 100STYLE, Rocketbox en MPFB-mensen. Die notities zeggen telkens "vraagt retargeting, niet getest". Dit is de ontbrekende schakel om die clips in de browser op onze eigen rig te zetten, of offline om te zetten en als GLB te bakken.
- Het algoritme-document (`docs/Algorithm.md`) legt uit waarom retargeting misgaat (verkeerde bind-pose, ouder-transformaties) met goede en foute voorbeeldbeelden. Dat is een bruikbare controlelijst bij het keuren van geretargete clips.
- FABRIK met echte gewrichtsgrenzen is een stap verder dan de `CCDIKSolver` uit de three.js-addons: knieën en ellebogen die niet achterstevoren buigen, handen op een stuur of reling, een hoofd dat naar een doel kijkt.

## Hoe te gebruiken
- Lat, geen mal: meet of een geretargete clip op onze rig er even goed uitziet als op het origineel (voeten glijden niet, handen kruisen niet door het lichaam). Leg beelden naast elkaar.
- Retargeting kan offline in een bouwstap (clip omzetten en bakken), zodat de speler geen extra rekenwerk heeft.
- Apache-2.0 vraagt dat je de licentie en een NOTICE meelevert als je de code meeneemt; MIT vraagt de copyrightregel.
- Werkt met een importmap voor `three` (r166 in het voorbeeld); controleer met onze three.js-versie.

## Links
- Retargeting: https://github.com/upf-gti/retargeting-threejs
- Retargeting-demo: https://upf-gti.github.io/retargeting-threejs/demo
- Algoritme: https://github.com/upf-gti/retargeting-threejs/blob/main/docs/Algorithm.md
- IK: https://github.com/upf-gti/ik-threejs
- IK-demo: https://upf-gti.github.io/IK-threejs/
- Verwant: [[2026-12-02 Quaternius Universal Animation Library]], [[2026-12-03 CMU Motion Capture Database]], [[2026-12-03 100STYLE looppatronen mocap]], [[2026-12-02 Microsoft Rocketbox avatars]], [[2026-12-04 three-player-controller voet-IK met voorspelde voetplaatsing]]

## Onzeker
- Geen metingen van rekentijd of kwaliteit; alleen demo's. Niet zelf gedraaid.
- ik-threejs noemt zichzelf "in ontwikkeling"; de API kan wijzigen.
- De voorbeeldmodellen in ik-threejs (`Michelle.glb`, `Eva_Y2.glb`) hebben geen eigen licentie in de repo; Michelle lijkt een Mixamo-figuur. Niet meenemen.
- Retargeting vraagt dat beide skeletten dezelfde bind-pose hebben of dat je die aanpast; bij sterk afwijkende rigs (Rocketbox-biped) is het resultaat niet getoetst.
