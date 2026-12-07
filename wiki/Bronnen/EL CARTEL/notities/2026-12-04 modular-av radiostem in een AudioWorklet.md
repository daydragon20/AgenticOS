---
bron: https://github.com/Affid/modular-av/tree/main/packages/audio-radio
datum: 2026-12-04
thema: 12 Geluid
soort: techniek (AudioWorklet-kernel)
licentie: MIT (LICENSE in de repo, en "license": "MIT" in het pakket)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een effectmodule uit modular-av, een spraak- en videopakket voor Foundry VTT, die een stem laat klinken als een walkietalkie. De kern is één klein bestand (`public/worklets/radio.js`) dat in een AudioWorklet draait: hoogdoorlaat- en laagdoorlaatfilter, een zachte clipper, ruis die de stem volgt en een squelch-plof als een uitzending stopt. Laatste codewijziging aan het pakket in november 2026, de repo is actief.

## Waarom waardevol voor EL CARTEL
- Radioverkeer is kern van een vrachtpiloot: verkeersleiding, opdrachtgevers en kartelcontacten over de radio. Dit geeft concrete, gecontroleerde waarden in plaats van gokken.
- Filters: 300 Hz tot 3 kHz, elk als vierde-orde Butterworth uit twee biquads met Q 0,5412 en 1,3066.
- Clipper: tanh met versterking tot 10 bij volle drive, genormaliseerd zodat een piek van 0,3 even luid blijft bij elke drive; drive-wijzigingen glijden over ongeveer 20 ms.
- Ruis volgt het stemniveau (attack 5 ms, release 30 ms), dus ruis klinkt alleen tijdens het praten. De squelch komt pas na minstens 0,1 s spraak gevolgd door 5 ms stilte, duurt 0,2 s, en heeft een staart van 0,3 s.
- Standaardwaarden: drive 0,5, ruis 0,3, squelch 0,5. Er zijn unit-tests en een browsertest, en de bouw houdt het instapbestand onder 5 KB.

## Hoe te gebruiken
MIT: lezen en de DSP-aanpak overnemen mag met behoud van de licentietekst. Hier eerst als meetlat: maak onze radiostem (op voorgesproken of gegenereerde regels) en leg hem in een blinde luistertest naast deze keten. De module zelf draait niet los: ze hangt aan Foundry en aan de effecthost van modular-av (`modularAV.registerAudioKernel`); alleen de kernel is pure rekenlogica die in elke AudioWorklet past. Niet namaken: een vliegtuigradio (AM, VHF) klinkt anders dan een walkietalkie, en onze motorherrie eronder vraagt eigen afstelling.

## Links
- Pakket: https://github.com/Affid/modular-av/tree/main/packages/audio-radio
- Kernel: https://github.com/Affid/modular-av/blob/main/packages/audio-radio/public/worklets/radio.js
- Instellingen: https://github.com/Affid/modular-av/blob/main/packages/audio-radio/src/settings.ts
- Verwant: [[2026-12-03 MSFS 2020 geluid wind cockpit en mixvolgorde]], [[2026-12-03 Tone.js GrainPlayer]]

## Onzeker
- Nul sterren en één maker; geen externe gebruikers of reviews.
- Afgesteld voor spraak in een rollenspel, niet voor vliegtuigradio; of 300 Hz tot 3 kHz en deze ruis voor ATC overtuigt, moet een luistertest uitwijzen.
- Ik heb het niet gedraaid of beluisterd; de waarden komen uit de code.
