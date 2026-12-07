---
bron: https://github.com/hh-hang/three-player-controller
datum: 2026-12-04
thema: 4 Realistische mensen en menigtes op het web (voet-IK en karaktercontroller)
soort: bibliotheek met plugin en demo's (npm `three-player-controller`)
licentie: MIT (LICENSE-bestand)
commercieel: ja (code); voorbeeldmodellen onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een first- en third-person karaktercontroller voor three.js met capsule-botsingen via `three-mesh-bvh`, camera-ontwijking, bewegende platformen, voertuigen en een Foot IK-plugin. De plugin (`src/plugins/foot-ik/`, ongeveer 2.400 regels in `FootIK.ts` plus hulpbestanden) zet de voeten op ongelijke grond met een twee-botten-IK, volgt de looppase van de animatie en kan het volgende steunpunt **voorspellen** in plaats van pas te reageren als de voet al in de grond zakt. Er zijn opties voor zooldikte, snelheid van het vastzetten en het optillen, en of de knie naar voren wijst.

Gecontroleerd op 4 december 2026: 327 sterren, laatste code-commit 30 oktober 2026, npm-versie 0.6.3 (26 oktober 2026). De voet-IK-map kreeg in september 2026 werk aan dynamische platformen en demping. De demo voor voet-IK laadt (HTTP 200).

## Waarom waardevol voor EL CARTEL
- Op een tropisch eiland lopen mensen op trappen, kades, rotsen, steigers en scheepsdekken. Zonder voet-IK zweven voeten of zakken ze weg: dat verraadt meteen een goedkope game. Dit is een actief onderhouden, leesbare implementatie die precies dat probleem aanpakt, ook op bewegende platformen (een boot, een lift).
- Voorspellende voetplaatsing (een fase-database van de loopanimatie plus een geplande baan voor de zwaaivoet) is de aanpak van grote engines; hier staat ze in TypeScript naast three.js.
- De controller zelf (BVH-botsingen in een worker, 3D Tiles- en Gaussian-splatscènes in de voorbeelden) is een meetlat voor onze eigen lopende speler.

## Hoe te gebruiken
- Meetlat: leg onze speler naast de demo op dezelfde trap en helling en kijk naar zwevende of wegzakkende voeten, knieën die knikken en voetglijden.
- MIT: code lezen en eventueel gebruiken mag, met de copyrightregel. Vereist `three` ≥ 0.159 en `three-mesh-bvh` als peer.
- Voet-IK kost raycasts per voet per frame: alleen voor de speler en dichtbije NPC's, niet voor een hele menigte.
- Standaardbotnamen zijn die van Mixamo; voor onze rig de botkoppeling zelf meegeven.

## Links
- Repo: https://github.com/hh-hang/three-player-controller
- Voet-IK-demo: https://hh-hang.github.io/three-player-controller/footIK.html
- Plugin-code: https://github.com/hh-hang/three-player-controller/tree/master/src/plugins/foot-ik
- npm: https://www.npmjs.com/package/three-player-controller
- Verwant: [[2026-12-04 upf-gti retargeting en IK-solvers voor three.js]], [[2026-12-03 ecctrl voertuigen en drones]]

## Onzeker
- Geen metingen van rekentijd per frame; niet zelf gedraaid of geprofileerd.
- README en commentaar zijn in het Chinees; de werking heb ik uit de code-opbouw en optienamen afgeleid.
- De voorbeeld-GLB's (`josh.glb`, `swat.glb`, `maw.glb`, auto's) hebben geen licentiebestand in de repo: niet meenemen.
- De grondtest gebruikt raycasts op meshes; hoe dat samengaat met Rapier-colliders in onze game is niet getoetst.
