---
bron: https://github.com/Signalsmith-Audio/signalsmith-stretch
datum: 2026-12-07
thema: 12 Geluid in games
soort: bibliotheek (C++ met officiële Web Audio-uitgave in WASM en AudioWorklet)
licentie: MIT (LICENSE.txt in de repo, copyright Geraint Luff / Signalsmith Audio Ltd.; gh licenseInfo = mit; npm zegt ook MIT)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Signalsmith Stretch is een bibliotheek voor pitch- en tijdrekking van Signalsmith Audio. Gecontroleerd op 7 december 2026: 612 sterren, niet gearchiveerd, MIT. De GitHub-repo is een spiegel van de hoofdrepo (signalsmith-audio.co.uk). De C++-kern kan volgens de README meerdere octaven pitch-shiften; tijdrekking klinkt het best tussen 0,75x en 1,5x. Er zit formantcorrectie in.

Voor de browser is er een officiële uitgave in `web/` (WASM, AudioWorklet, UMD en ESM) en op npm als `signalsmith-stretch` (1.3.2 van 27 juni 2025). De Web-README beschrijft `SignalsmithStretch(audioContext)` die een `AudioNode` oplevert; je laadt buffers (`addBuffers`) en stuurt via `schedule({ rate, semitones, tonalityHz, formantSemitones, formantCompensation, loopStart, loopEnd })`. Het blok is instelbaar (`blockMs`, voorbeeld 120 ms) met een optie `splitComputation` die de rekenlast egaliseert.

## Waarom waardevol voor EL CARTEL
- Echte motoropnames op toerental brengen: de MSFS-aanpak werkt met meerdere loops die in elkaar overlopen met per loop een eigen `playbackRate`. Daar hangt toonhoogte aan snelheid vast. Met Stretch kan de toonhoogte onafhankelijk van de afspeelsnelheid, met `tonalityHz` en formantopties om de klankkleur van de uitlaat niet te laten meeschuiven. Dat is een bruikbare meetlat voor "mijn vervormde loops klinken goedkoop".
- Het ondersteunt al lussen in de node (`loopStart`/`loopEnd`), dus een eindeloze motorlaag past erin zonder eigen loopcode.
- Dezelfde bibliotheek werkt voor stemmen en radio (pitch van een afstandsstem, zonder tempo te veranderen), en vult de granulaire Tone.js-aanpak aan.

## Hoe te gebruiken
MIT: als afhankelijkheid mee, met de licentietekst en auteursnaam. Eerst een proefje met één motorlaag naast de gewone `playbackRate`-versie, en vergelijk op gehoor en op CPU met de luidheidsmeter-notitie als hulp. Gebruik voor de meeste lagen het goedkope `playbackRate`, en Stretch alleen waar de klankkleur het vraagt. Het is een bouwsteen en een meetlat voor kwaliteit, niet iets om na te maken.

## Links
- Repo: https://github.com/Signalsmith-Audio/signalsmith-stretch
- Web-uitgave en README: https://github.com/Signalsmith-Audio/signalsmith-stretch/tree/main/web/release
- Project en demo: https://signalsmith-audio.co.uk/code/stretch/
- npm: https://www.npmjs.com/package/signalsmith-stretch
- Verwant: [[2026-12-03 MSFS motorgeluid uit samples met RPM-blend]], [[2026-12-03 Tone.js GrainPlayer]], [[2026-12-06 loudness-worklet LUFS-meter]]

## Onzeker
- Niet zelf gedraaid: geen CPU-meting, geen meting van de latentie, en niet op een iPhone geprobeerd. Een tijdrekker op basis van spectrale blokken kan bij snelle toerentalwisselingen (gas geven) traag reageren; dat staat niet in de bron en moet gemeten worden.
- De web-uitgave is voor het laatst veranderd op 27 juni 2025 (bugfix); de latere commits in september en oktober 2026 zijn volgens de berichten versie-updates van de onderliggende bibliotheek Linear en parameters voor de C++-opdrachtregel. Of de npm-versie daarmee achterloopt, is niet nagegaan.
- Of Stretch voor motoren (veel harmonischen, ruis) beter klinkt dan een eenvoudige rate-regeling, is een aanname; de bron noemt vooral muziek en stem.
- De README zegt dat de C++-kern vooral met AppleClang en MSVC is getest; het gaat hier om de WASM-uitgave, dus dat doet er minder toe.
