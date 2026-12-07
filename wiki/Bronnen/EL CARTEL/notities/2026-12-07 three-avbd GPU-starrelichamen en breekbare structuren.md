---
bron: https://github.com/sbobyn/three-avbd
datum: 2026-12-07
thema: 3 voertuigen (wrakken, breekbare lading en natuurkundige meetmethode)
soort: bibliotheek (voorlopige versie) met meetverslagen
licentie: MIT (LICENSE gelezen, "Copyright (c) 2026 Steven Bobyn"); THIRD_PARTY_NOTICES bevat de MIT-tekst van Chris Giles voor de oorspronkelijke AVBD-demo's
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
`three-avbd` is een starrelichamen-natuurkundemotor voor three.js die helemaal op de GPU draait (TypeScript, WebGPU, "Augmented Vertex Block Descent", een SIGGRAPH-2025-methode). Hij kent dozen, bollen, convexe hullen, wrijving, scharnieren en **breekbare structuren**: een verbinding breekt boven een ingestelde kracht (`breakForce`) of buigt blijvend (`yieldForce`). Gemeten op GitHub, 07-12-2026: 163 sterren, 18 forks, MIT, niet gearchiveerd, repo aangemaakt 24-09-2026, laatste code-commit (in `src/`) 06-12-2026, geen fork of kopie (de oorspronkelijke methode is van Chris Giles; deze repo is een eigen TypeScript-port met één bijdrager). Er is een live demo: https://three-avbd.vercel.app (HTTP 200).

## Waarom waardevol voor EL CARTEL
Niet als motor voor het hele spel, wel om twee dingen te leren:
- **Wat kost vernietiging?** Zo ver ik kon nagaan is dit een van de weinige open bronnen die kosten voor veel botsende lichamen per stap in milliseconden vermeldt. `docs/FINDINGS.md` bevat tabellen, bijvoorbeeld "Brick Ring (110k)" met een mediaan van 9,48 tot 9,53 ms per stap (serieel) en een slechtste stap van 410,1 tot 411,9 ms, die met de standaard `'parallel'` naar 38,7 tot 41,3 ms gaat bij dezelfde mediaan (9,37 tot 9,43 ms). Dat zijn metingen op één machine (Apple M4 Max, headless Dawn), geen getal voor ons toestel.
- **Hoe je natuurkunde eerlijk meet.** De auteur zet voorspellingen vooraf in de scripts, meldt "A/A-spreiding" (twee identieke runs moeten binnen 1% liggen voor een verhouding telt), noteert machinebelasting per run en schrijft op wat niet gemeten is (geen M1, geen GTX 1080, niets in een browser). Dat is een goede meetlat voor onze eigen botsings- en wrakkentests.
- Mogelijk gebruik later: neergestorte lading, kratten en steigers die breken, een dok dat instort. `docs/COMPARISON.md` vergelijkt eerlijk met Rapier en zegt zelf dat Rapier de standaardkeuze is voor gameplaynatuurkunde in de browser.

## Hoe te gebruiken
- Meetlat en leesmateriaal; **geen afhankelijkheid** van het spel. De stabiele npm-versie (`latest`, 0.3.0) mist de nieuwe onderdelen; 0.4.0-rc.1 staat onder de tag `next` (README van 06-12-2026).
- MIT: code mag hergebruikt worden met behoud van de licentietekst. Niets geïnstalleerd en niets gedraaid.
- Vereist een WebGPU-adapter met hardware (WebGL-terugval draait de solver niet). Hullen hebben extra apparaatlimieten nodig.
- Eerst de bestaande, eenvoudiger bronnen gebruiken voor voertuigen en koppelingen: [[2026-12-03 Voertuigfysica in three.js cannon-es Jolt en Rapier]], [[2026-12-04 Rapier joints voor aanhanger en koppeling]], [[2026-12-03 JoltPhysics.js voertuig en drijfvermogen]]. Voor doek en touwen op de GPU staat al [[2026-12-03 FORCE GPU-natuurkunde voor doek en touwen]], en voor een eigen engine als lat [[2026-12-04 Fysica-engine van nul als meetlat]].

## Links
- Repo: https://github.com/sbobyn/three-avbd
- Demo: https://three-avbd.vercel.app
- Metingen: https://github.com/sbobyn/three-avbd/blob/main/docs/FINDINGS.md
- Vergelijking met Rapier: https://github.com/sbobyn/three-avbd/blob/main/docs/COMPARISON.md
- Zachte lichamen (ontwerpnotitie): https://github.com/sbobyn/three-avbd/blob/main/docs/SOFT_BODY_DESIGN.md
- Methode: https://graphics.cs.utah.edu/research/projects/avbd/

## Onzeker
- `SOFT_BODY_DESIGN.md` gelezen: het is een **ontwerpnotitie van 2026-12-04, geen werkende functie**; ze zegt zelf "Nothing was run and no timing is claimed" en noemt "Status: draft". Zachte lichamen (jelly, tetraëders) bestaan dus nog niet in de bibliotheek. Wie dit voor wrakken wil, moet bij starre brokstukken en breekbare verbindingen blijven.
- Alle metingen zijn op een Apple M4 Max; de README noemt zelf dat "Large-scene quality/performance, M1/GTX 1080 targets and release qualification remain open". Op de iGPU-toestellen waar EL CARTEL op moet draaien is niets bekend.
- Eén bijdrager, 525 commits in ruim twee maanden, `AGENTS.md` en ticketnummers (STE-xxxx) in de commitberichten wijzen op agent-ondersteund werk. De metingen zijn gedetailleerd, maar onafhankelijk nagemeten is er niets.
- Geen CCD, geen ingebouwd slapen en geen determinisme tussen verschillende apparaten beloofd; SDF-botsingen zijn "experimental". Een vluchtspel met hoge snelheden heeft CCD nodig.
- Ik heb de demo niet geopend en geen beeld bekeken; de README noemt wel een eigen schermafdruk (`docs/media/basic-20261107.png`).
