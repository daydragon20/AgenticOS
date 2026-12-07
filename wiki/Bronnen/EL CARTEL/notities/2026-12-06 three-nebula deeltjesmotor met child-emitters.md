---
bron: https://github.com/creativelifeform/three-nebula
datum: 2026-12-06
thema: three.js deeltjes/VFX (nestende effecten, vuurwerk-achtige ketens)
soort: bibliotheek
licentie: MIT (LICENSE.md gelezen, a-jie en rohan-deshpande 2018)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een lang lopende deeltjesmotor voor three.js (systemen uit JSON, sprite- of meshdeeltjes, veel gedrag en initializers, deterministisch met een zaadgetal, vaste tijdstap 1/60 s met maximaal 6 substappen per tick). Stand 2026-12-06: 1257 sterren, 95 forks, niet gearchiveerd, geen fork; laatste codewijzigingen op de standaardtak (`master`) in september 2026 (13.3.0 van 19-09-2026). Getest tegen three 0.185.1. Er is een optionele WebGPU-renderer (`three-nebula/webgpu`, sinds 12.1.0 van 09-08-2026) die alle deeltjes met één instanced draw tekent.

## Waarom waardevol voor EL CARTEL
- Het README noemt child-emitters niet, maar de CHANGELOG (versie 13.1.0, 11-09-2026) beschrijft ze wel: een kind-emitter wordt per ouderdeeltje aangemaakt (gepoold), kan positie, rotatie en schaal van de ouder volgen, vastleggen of negeren, en kan bij het sterven van het ouderdeeltje blijven leven of meesterven; een sterf-trigger laat een effect ontstaan op de plek waar een deeltje eindigt. Dat past bij ketens zoals brandende wrakstukken die rook trekken, of een signaalvuurwerk. Bij de bron is dit alleen in de changelog en in de code (`src/emitter`, `src/webgpu`) bevestigd, niet in een demo.
- Voor het meten van een tweede aanpak naast three.quarks: ouder, kleiner in WebGPU, maar met nestende effecten en vaste tijdstap als ontwerpkeuze (herhaalbare simulatie is goed voor onze replay- en testlus).
- Zeer actieve release-cadans (13.0.0 22-08, 13.1.0 11-09, 13.2.0 13-09, 13.3.0 19-09).

## Hoe te gebruiken
MIT: als bibliotheek bruikbaar met behoud van de licentietekst. Alleen als bron voor ideeën en als vergelijking: eerst op onze eigen scène meten, en niets uit hun voorbeelden overnemen. De WebGPU-route is jong; de eerste keus voor ons blijft wat op onze meting het best uitkomt.

## Links
- Repo: https://github.com/creativelifeform/three-nebula
- Site en voorbeelden: https://three-nebula.org/ en https://three-nebula.org/examples
- API-docs: https://three-nebula-docs.netlify.app/
- Changelog: https://github.com/creativelifeform/three-nebula/blob/master/CHANGELOG.md

## Onzeker
- Geen enkele prestatiemeting in het README of de CHANGELOG (geen deeltjesaantal, geen frametijd); wat de WebGPU-renderer haalt, is onbekend.
- De child-emitterbeschrijving komt uit één lezing van de changelog; de diepte- en poollimieten heb ik niet nog een keer nagelopen, dus geen getallen overgenomen.
- Het README zegt dat de visuele regressietests de WebGPU-renderer niet kunnen controleren (software-GPU tekent blokkerig); die route is dus alleen met echte browsers en unit-tests bewaakt.
- De ondersteunde three-versies zijn niet vastgelegd (getest: 0.185.1; WebGPU ruwweg vanaf r167).
- Het grootste deel van de 1257 sterren komt van jaren eerder; het huidige onderhoud lijkt vooral van één groep (creativelifeform) te komen.
