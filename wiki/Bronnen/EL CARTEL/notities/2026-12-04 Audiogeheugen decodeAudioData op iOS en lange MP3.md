---
bron: https://bugs.webkit.org/show_bug.cgi?id=227636
datum: 2026-12-04
thema: 12
soort: werkwijze (samengevoegd: WebKit-bug 227636 + Babylon.js-forumdraad 52410)
licentie: n.v.t. (bugrapport en forumdraad; alleen kennis)
commercieel: ja (alleen kennis, geen code)
tags: [el-cartel, bron]
---

## Wat het is
Twee bronnen over hetzelfde valkuil, samengevoegd: `decodeAudioData` pakt een gecomprimeerd bestand volledig uit naar 32-bit float PCM in het geheugen.
- **WebKit-bug 227636** (gemeld 02-07-2021, status nog NEW): veel bestanden tegelijk decoderen laat een tab op iOS Safari crashen. Een WebKit-ontwikkelaar reproduceerde een jetsam-kill (iOS doodt het proces) bij meer dan 1,5 GB geheugen, en schreef dat JavaScript niet kan weten hoeveel geheugen er nog vrij is. De melder vond proefondervindelijk dat 100 ms pauze tussen de oproepen werkt; meteen na de vorige promise opnieuw beginnen werkte niet. Het maximum verschilt tussen iPhone en iPad.
- **Babylon.js-forum** (juli-augustus 2024): een MP3 van ongeveer 10 MB en langer dan een uur liet het geheugen met ongeveer 750 MB stijgen. Een teamlid van Babylon legde uit dat de browser het hele bestand uitpakt naar float-PCM, terwijl gewoon afspelen in een tab streamt (ongeveer 35 MB). Advies: inkorten tot een minuut of twee, of streamen.

## Waarom waardevol voor EL CARTEL
- Wij willen echte opnames: lange omgevingslagen (oerwoud, branding, haven), radiomuziek en dispatch-stemmen. Als we die allemaal als AudioBuffer laden, ontploft het geheugen op een iPhone, en dat zonder foutmelding vooraf.
- Eigen rekensom ter controle: één minuut stereo 48 kHz als float32 = 60 × 48 000 × 2 × 4 B ≈ 23 MB. Een uur mono 44,1 kHz ≈ 635 MB, dat past bij de 750 MB uit de draad. Gecomprimeerde grootte zegt dus niets over geheugengebruik.
- Regels die eruit volgen: korte lussen (enkele tientallen seconden) als AudioBuffer; lange stukken (radio, muziek) streamen via een media-element in plaats van decoderen; decoderen één voor één met een pauze in plaats van alles parallel bij het laden; een geheugenbudget voor audio in MB-PCM, niet in MB-bestand.

## Hoe te gebruiken
Als poort in onze laadcode en asset-pijplijn: tel per scène de PCM-grootte van alle gedecodeerde buffers (duur × samplerate × kanalen × 4) en houd die onder een budget voor mobiel; decodeer met een wachtrij van één. Test op een echte iPhone, want desktop-Safari crasht niet. Geen code uit de bronnen nodig.

## Links
- WebKit-bug: https://bugs.webkit.org/show_bug.cgi?id=227636 (Apple-radar rdar://problem/80391006)
- Babylon-forum: https://forum.babylonjs.com/t/importing-audioscenecomponent-causes-massive-increase-in-memory-usage/52410
- Verwant: [[2026-12-04 GPU-geheugen budgetteren en context- of apparaatverlies]], [[2026-12-03 Tone.js GrainPlayer]], [[2026-12-03 Forest Floor Foley bosgeluiden Benjamin Kirk]]

## Onzeker
- Het bugrapport is sinds juli 2021 niet gewijzigd; of iOS 26 nog even streng is, of de grens nu hoger ligt, is niet nagegaan.
- De 100 ms pauze is een zelfgemelde proef van de melder, geen officiële regel. Het aantal parallelle decodes en de bestandsgroottes staan niet in het rapport.
- De 750 MB uit de Babylon-draad is zelfgemeld door de gebruiker op macOS; de verklaring komt wel van een teamlid.
- De draad noemt streamen via Babylon's eigen `streaming`-optie, niet expliciet `MediaElementAudioSourceNode`; dat laatste is onze vertaling naar plain Web Audio en waarschijnlijk, maar niet in deze bronnen bewezen.
