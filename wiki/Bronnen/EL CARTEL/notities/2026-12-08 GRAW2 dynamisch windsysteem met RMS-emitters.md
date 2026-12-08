---
bron: https://designingsound.org/2010/10/audio-implementation-greats-9-ghost-recon-advanced-warfighter-2-multiplayer-dynamic-wind-system
datum: 2026-12-08
thema: 12 Geluid
soort: interview / ontwerpartikel (klassieker, 21 oktober 2010)
licentie: auteursrechtelijk beschermd artikel; geen code, alleen het principe en de cijfers als meetlat
commercieel: onbekend (het principe is vrij na te bouwen, de tekst en de beelden niet over te nemen)
tags: [el-cartel, bron]
---

## Wat het is
Een interview met twee geluidsleiders van Red Storm (Ghost Recon Advanced Warfighter 2, multiplayer) over hun windsysteem. Kern in hun eigen woorden: de amplitude van de windbestanden die op dat moment spelen wordt omgezet in een kracht die deeltjessystemen of een Havok-simulatie aanstuurt, met een half-willekeurige richting erbij.

## Waarom waardevol voor EL CARTEL
- Het is een concreet ontwerp voor wind die je hoort én ziet met één bron van waarheid: het geluid stuurt de beweging (palmen, vlaggen, stof, zeeschuim) in plaats van twee losse systemen die uit de pas lopen. In three.js kan dezelfde omzetting met een AnalyserNode (RMS) naar een windkracht-uniform voor vegetatie-shaders.
- De getallen geven een bruikbare schaal: drie basislagen wind (Breezy, Windy, Gusty) als zones die in elkaar overlopen en reageren op hoogte; bij -6 RMS speelt een emitter elke 2 tot 6 seconden, bij -40 RMS elke 20 tot 30 seconden; een gebouw krijgt 2 tot 3 emitters met meestal 4 tot 8 bestanden per emitter, in drie intensiteitsniveaus (hoog, middel, laag). Zo klinkt hard wind met rammelend metaal en zachte wind met laag gekraak.
- Past bij een vliegspel boven eilanden: hoogte bepaalt de windzone (hoger vliegen = harder), en kustgebouwen, hangars en palmen kunnen eigen emitters krijgen.

## Hoe te gebruiken
Meetlat voor het ontwerp van de windlaag, niet om na te bouwen zoals het staat. De getallen zijn voor een geluidsontwerper en een shooter uit 2010, niet voor een vliegsim; EL CARTEL moet eigen waarden meten met eigen opnames (GELUIDBANK, Sonniss). De MSFS-notitie over twee windsoorten (weerwind en luchtstroom door eigen snelheid) vult dit aan: GRAW2 dekt alleen de weerwind. Echte opnames voor de lagen, geen oscillator-wind.

## Links
- Artikel: https://designingsound.org/2010/10/audio-implementation-greats-9-ghost-recon-advanced-warfighter-2-multiplayer-dynamic-wind-system
- Gerelateerd: notitie "2026-12-03 MSFS 2020 geluid wind cockpit en mixvolgorde"

## Onzeker
- Geen code of pseudocode in de tekst; zes afbeeldingen en twee Vimeo-video's (niet bekeken) bevatten mogelijk meer detail. De omzetting van RMS naar kracht (schaal, afvlakking, update-frequentie) staat er niet in.
- Het getal "1600 m2" in het artikel gaat over de vuurkaart (neergestorte C5A), niet over wind; niet gebruiken.
- De rol van hoogte wordt kwalitatief beschreven ("klim een berg en je gaat naar een hogere windintensiteit"), zonder meters.
- Een shooter uit 2010 met Havok; de kosten in Web Audio (aantal tegelijkse emitters) zijn niet gemeten.
