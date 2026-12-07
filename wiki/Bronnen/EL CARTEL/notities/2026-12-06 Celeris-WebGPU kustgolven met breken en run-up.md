---
bron: https://github.com/plynett/plynett.github.io
datum: 2026-12-06
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist
soort: repo + paper (golfsimulatie in WebGPU, onderzoekscode)
licentie: MIT (LICENSE-bestand gelezen: "Copyright (c) 2023 plynett"). De PDF's in docs/ zijn ASCE/Elsevier-papers met eigen auteursrecht: lezen, niet herverspreiden.
commercieel: ja (code, met de copyrightregel); de papers niet
tags: [el-cartel, bron]
---

## Wat het is
Celeris-WebGPU van Patrick Lynett (University of Southern California): een kustgolfmodel dat volledig op de GPU draait, in de browser, met WebGPU-rekenshaders (WGSL) en gewone JavaScript, zonder buildstap. Het lost de Boussinesq-vergelijkingen op (of de eenvoudiger "ondiepwater"-versie) en laat golven schuin op een strand lopen, ondieper worden, breken en over het droge strand oplopen (run-up). Het gekozen geval `cwedk/celeris` is een fork zonder eigen werk (0 sterren, aangemaakt 31-08-2026); het origineel is `plynett/plynett.github.io` (14 sterren, aangemaakt 2023). Laatste codecommit op de standaardtak `main`: 20-07-2026 (`js/main.js`, `js/Time_Series.js`, `js/constants_load_calc.js`); de shaders zijn voor het laatst gewijzigd op 02-07-2026 (geneste roosters). De livedemo https://plynett.github.io/ geeft HTTP 200.

## Waarom waardevol voor EL CARTEL
- **De strengste meetlat voor een brekende golf op een tropisch strand.** De repo bevat voorbeelden op echte kusten, waaronder `Ipan_Guam` (een Guam-riffkust), `Hania_Greece` en `Hermosa_Beach_CA`. Het schuim is hier een echt meegevoerd veld (een "passief scalair" in het model), geen textuur die op de kust wordt gelegd. Zet ons eigen kustwater (Gerstner of FFT plus schuimband) naast een brekersequentie van dit model, dan zie je wat een goedkoop model mist: breken waar de diepte het afdwingt, het terugtrekken van water, schuim dat achterblijft.
- **Concrete grenzen uit het paper** (Lynett e.a., 2026, J. Waterway, Port, Coastal, Ocean Eng., artikel 04026007, 13 pagina's, in de repo onder `docs/`): op een RTX 4090 draait het getoonde geval 3,4 keer sneller dan echte tijd in de hoogste-orde-stand en 4,2 keer in de standaardstand. Een rooster van 1 miljoen cellen kost 2,5 GB GPU-geheugen; de maximale textuurafmeting is 8.192 cellen; een middenklasse-GPU met 8 GB haalt volgens de auteurs ruwweg 3 miljoen cellen. Het is bedoeld voor "een paar miljoen cellen of minder". Dat zijn harde getallen om te laten zien dat dit **niet** in de spelloop kan op een schoollaptop.
- **Mogelijk gebruik als bakker, niet als speltechniek (idee, niet getest):** per eiland eenmalig offline een brandingsveld laten rekenen op onze eigen bodemhoogtekaart en dat als textuur (golfhoogte, schuimkans, brekerzone) opslaan. Het spel zou dan alleen een kaart lezen. Dat is een eigen brief, geen kopie.
- **Leerzaam voor de waterrand:** de natte-droog-logica en de verwijdering van "eencellige eilandjes en kanaaleinden" in `BoundaryPass.wgsl` zijn een leerzaam voorbeeld van wat er misgaat zodra water een strand bereikt.

## Hoe te gebruiken
Als meetlat en als mogelijke offline-bakker. MIT staat het gebruik van de code toe, ook commercieel, met de copyrightregel erbij. Niet in de spelloop zetten en niet "namaken": het model rekent een 2D-diepte-gemiddeld golfveld en geeft geen overslaande kammen of tunnels. Lees `ARCHITECTURE.md` (de volgorde van de rekenstappen, de betekenis van de textuurkanalen) en `docs/architecture/` voor je er iets mee doet. De PDF's in `docs/` zijn niet vrij herbruikbaar.

## Links
- Origineel: https://github.com/plynett/plynett.github.io
- Fork (niet gekeurd, 0 sterren): https://github.com/cwedk/celeris
- Livedemo: https://plynett.github.io/ (Chrome 113+ of een andere WebGPU-browser)
- Kernbestanden: `shaders/Pass_Breaking.wgsl`, `shaders/BoundaryPass.wgsl`, `ARCHITECTURE.md`, `docs/lynett-et-al-2026-an-interactive-nearshore-wave-simulator-for-rapid-design-prototyping-and-natural-hazard-education.pdf`
- Verwant: [[notities/2026-12-04 scottstts kustbranding met swash en nat zand]], [[notities/2026-12-03 WaterThreeJS tropische ondiepte en kustschuim]], [[notities/2026-12-02 web-ocean WebGPU oceaan met schuim]]

## Onzeker
- Zelf niet gedraaid: de getallen komen uit het paper en de README, niet uit een eigen meting. Op een Intel-iGPU is niets gemeten.
- Het laatste deel van de code (agent-bestanden `AGENTS.md`, `CLAUDE.md`, een "CelerisAgent" vanaf 19-06-2026) lijkt mede met AI-agenten gemaakt; de kwaliteit van die recente commits is niet beoordeeld. De oudere numerieke kern is gevalideerd in het paper (benchmarks tegen laboratorium- en veldmetingen).
- 14 sterren: een onderzoeksgroep met steun van onder meer het Amerikaanse Army Corps of Engineers en de NSF, geen spelbibliotheek. Er is geen versielabel of API-belofte.
- De snelheid hangt af van de roostergrootte; het paper geeft het getal voor één geval, niet voor een beachrooster van ons formaat.
