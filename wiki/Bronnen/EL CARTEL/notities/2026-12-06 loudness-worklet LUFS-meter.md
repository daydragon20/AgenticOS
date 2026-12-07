---
bron: https://github.com/lcweden/loudness-worklet
datum: 2026-12-06
thema: 12 Geluid in games
soort: bibliotheek (AudioWorklet, TypeScript)
licentie: MIT (LICENSE-bestand aanwezig, GitHub licenseInfo = mit)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een AudioWorklet die in de browser luidheid meet volgens ITU-R BS.1770-5: momentary (400 ms), short-term (3 s), integrated, loudness range en true peak. In de broncode staan twee K-weging-filters (hoogtefilter en hoogdoorlaat, omgerekend naar andere bemonsteringsfrequenties dan 48 kHz) en gating met een absolute drempel van -70 en een relatieve van -10 (voor LRA -70 en -20). Het gaat dus om een echte BS.1770-implementatie, niet om een RMS-meter met een mooie naam.

## Waarom waardevol voor EL CARTEL
- We hebben al de luidheidsdoelen per vliegtuigklasse van MSFS in short-term LU. Dit is de meter waarmee je in een testrun van het spel kunt controleren of cockpit, buitengeluid en radio daaraan voldoen, en of een mix na een wijziging niet ongemerkt 3 LU luider wordt. Short-term LUFS (3 s) komt direct overeen met die doelen.
- Past in de meetcultuur van het project: "geluid klaar" wordt een getal per scène in plaats van een gevoel. Een geluidspoort in de testset kan op de masterbus een waarde vastleggen.
- Draait zonder bundler: de README noemt jsDelivr/unpkg en een los worklet-bestand uit de GitHub Release; het gebruik is `new LoudnessNode(audioContext)` plus een bericht-handler (`port.onmessage`). Geen afhankelijkheid van three.js, werkt op elke `AudioContext`, dus ook die van three.js' `AudioListener`.

## Hoe te gebruiken
MIT: als ontwikkel- en testgereedschap (een debug-paneel of een testrun in Playwright) mag het gewoon mee; in de uitgebrachte game is de meter niet nodig. Meet in de test altijd op dezelfde route en met dezelfde vliegsituatie, anders meet je het scenario in plaats van de mix. Het is een meetlat voor onze mix, niet iets om na te maken.

## Links
- Repo: https://github.com/lcweden/loudness-worklet
- Demo: https://lcweden.github.io/loudness-worklet/
- npm: `loudness-worklet` (versie 2.1.0 op npm per 01-10-2026; GitHub heeft v2.2.0 van 17-10-2026)
- Verwant: [[2026-12-03 MSFS luidheidsdoelen per vliegtuigklasse]], [[2026-12-03 MSFS motorgeluid uit samples met RPM-blend]]

## Onzeker
- Weinig gebruikers: 14 sterren. De juistheid hangt dus aan de eigen tests. De README toont een tabel met EBU TECH 3341-reeksen (seq-3341-1 tot 7) die allemaal als geslaagd staan; ik heb de testsignalen zelf niet gedraaid, en in `packages/library/tests/` staan alleen eenheidstests van de bouwblokken (filters, buffers, histogram, K-weging), geen EBU-bestanden. Controleer één keer zelf met een bekend referentiesignaal (bijvoorbeeld -23 LUFS) voordat we op de getallen bouwen.
- Laatste codewijziging 17-10-2026 (release v2.2.0, ontwikkelomgeving gemigreerd); één hoofdontwikkelaar.
- Echte MSFS-vergelijking vraagt ook dat onze mix in dezelfde eenheid (short-term LU, per toestand) wordt gemeten; de meter doet dat niet vanzelf.
