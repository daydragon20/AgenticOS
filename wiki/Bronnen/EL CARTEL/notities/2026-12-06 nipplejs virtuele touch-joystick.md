---
bron: https://github.com/yoannmoinet/nipplejs
datum: 2026-12-06
thema: 8 Vliegen en landen voelt echt
soort: bibliotheek (virtuele joystick voor touch, TypeScript, zonder afhankelijkheden voor het gebruik)
licentie: MIT (LICENSE-bestand gelezen: "Copyright (c) 2025 Yoann Moinet"; ook in packages/nipplejs/package.json)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een virtuele joystick voor schermen met aanraking: je legt een duim neer en trekt hem weg, en de bibliotheek geeft per beweging hoek, afstand, kracht (0 tot 1) en een eenheidsvector. Eén bestand te laden of via npm, geschreven in TypeScript (versie 1.0.4 van 26-05-2026; v1.0.2 t/m v1.0.4 in mei 2026). 1.956 sterren, aangemaakt 2015. De laatste commit op de standaardtak `master` raakt de code (`packages/nipplejs/src`): 26-05-2026, een testgeval voor pointer-events met meerdere beheerders; daarvoor 19-05-2026 een fix in `Factory`. Er zijn tests (`*.test.ts` naast de bronbestanden). De documentatie is verhuisd van de GitHub-pagina naar https://yoannmoi.net/nipplejs/ (301); daar laadt de site, met vijf werkende demo's.

## Waarom waardevol voor EL CARTEL
- **Als EL CARTEL op een tablet of een aanraak-Chromebook moet kunnen:** school- en instaplaptops hebben soms een aanraakscherm, en een tablet kan geen toetsenbord of muis-aim gebruiken. Dit is dan de kortste weg naar een stuurknuppel op het scherm. Voor het vliegen kan hij **twee sticks** leveren (multitouch: één voor gas en koers, één voor stuurknuppel), en de demo "Dual-Stick Arena" (`multitouch: true`) laat twee sticks tegelijk zien.
- **De uitvoer past op onze eigen curve:** de `move`-gebeurtenis geeft `force` (0 tot 1), `vector`, `angle` en `raw.distance` (voorbij de rand van de cirkel). Met de optie `dataOnly: true` maakt de bibliotheek geen DOM-element en geeft alleen gegevens. Dan kunnen wij zelf tekenen en de waarde door onze eigen stickcurve met expo en bereik halen, zoals in [[notities/2026-12-04 Betaflight stickcurves met expo en rates]], in plaats van een lineaire joystick.
- **Opties die voor een stuurknuppel van belang zijn:** `mode` (`static`, `semi`, `dynamic`), `lockX` of `lockY` (alleen één as, bv. een gashendel), `restJoystick` (naar het midden terug, of juist niet voor een gashendel dat blijft staan; de demo "Space Drift" gebruikt `restJoystick: false`), `follow` (de basis volgt de duim, `baseDelta`), `threshold` (standaard 0,1), `size` (standaard 100 px).

## Hoe te gebruiken
MIT: gebruiken mag, ook commercieel, met de copyrightregel mee. Als hulpmiddel voor een invoerlaag, niet als meetlat voor het vliegen zelf. Plaats hem achter de abstractie die we toch voor toetsenbord, gamepad en muis nodig hebben, zodat de vliegcode alleen "as-waarden van -1 tot 1" ziet. De container moet een CSS-`position` hebben (de README waarschuwt daarvoor).

## Links
- Repo: https://github.com/yoannmoinet/nipplejs
- Docs en demo's: https://yoannmoi.net/nipplejs/
- Verwant: [[notities/2026-12-04 Betaflight stickcurves met expo en rates]], [[notities/2026-12-04 MouseFlight muis-aim zoals War Thunder]]

## Onzeker
- Het is niet bekend of EL CARTEL een aanraakversie moet krijgen; dit is dus een optie, geen eis. Een stuurknuppel op glas heeft geen weerstand of voelbare middenstand; hoe goed het vliegen dan voelt, is niet getest.
- Ik heb de demo's niet zelf bediend; de beschrijving komt uit de documentatiepagina en de README.
- Het deel `packages/` is een monorepo met tools en tests; de gebruikte bibliotheek is alleen `packages/nipplejs`. De repo bevat ook `CLAUDE.md` en `AGENTS.md`: het onderhoud gebruikt dus AI-hulp, wat voor een goed getest klein pakket geen bezwaar is.
- Gevoelig voor browserveranderingen bij aanraak- en pointer-events: de fixes van mei 2026 gaan over pointer-events met meerdere beheerders en over het opruimen van oude aanrakingen.
