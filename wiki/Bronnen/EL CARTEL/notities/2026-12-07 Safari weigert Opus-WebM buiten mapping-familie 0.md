---
bron: https://bugs.webkit.org/show_bug.cgi?id=327697
datum: 2026-12-07
thema: 12 Geluid in games
soort: bugrapport (browserverschil, werkwijze om op te letten)
licentie: n.v.t. (bugrapport; alleen kennis, geen code overgenomen)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
WebKit-bug 327697 (gemeld 15 oktober 2026, status NEW op 7 december 2026, laatste wijziging 18 november 2026, component Web Audio, bevestigd) beschrijft dat Safari `decodeAudioData` weigert voor Opus in WebM bij elke mapping-familie behalve 0. Getest met 17 geldige Opus-streams: alleen de stereo-controle in familie 0 decodeert. De fout-callback krijgt `null`, zonder bericht. Dat geldt ook voor mono en stereo in familie 1 of 255, dus de regel is de mapping-familie, niet het aantal kanalen. WebCodecs (`AudioDecoder.isConfigSupported()`) weigert alles boven 2 kanalen, en `MediaCapabilities.decodingInfo()` zegt voor alle 16 weigerstreams "supported". Chrome 154.0.8037.58 decodeert alle 17.

Een medewerker van Apple (ap) heeft het zelf nagespeeld op Safari 26.6.2 en Safari Technology Preview 254 (macOS 26, M3 Max) en kreeg dezelfde cijfers. In een latere reactie (18 november 2026) meldt de melder dat een `<audio>`-element met een 16-kanaals WebM op Safari 27.2 niets laat horen en geen fout geeft, terwijl `canPlayType` "probably" teruggeeft. In MP4 geeft hetzelfde clip wel `MEDIA_ERR_SRC_NOT_SUPPORTED`. iOS 18.7.7 weigerde het 16-kanaals bestand ook; iOS 26 is niet getest.

## Waarom waardevol voor EL CARTEL
- Een concrete valkuil bij ons audiopad: wie Opus (klein, goed voor lange lagen) als WebM levert en meerkanaals gebruikt (bijvoorbeeld 4-kanaals ambisonics voor Omnitone) krijgt in Safari een stille fout zonder uitleg, terwijl de capaciteitsvraag "ja" zegt. Dat betekent dat "wordt ondersteund?" vragen aan de browser hier niet te vertrouwen is; alleen een echte decodeertest op het doelapparaat telt.
- Praktische regel voor de asset-poort: Opus als mono of stereo (familie 0), meerkanaals via losse mono/stereo-bestanden of via een ander formaat; een testronde in echte Safari (macOS en iPhone) voor elk geluidsformaat dat we leveren.
- Het patroon "WebAssembly-libopus decodeert dezelfde pakketten wel in dezelfde Safari" laat een terugvalroute zien (de melder gebruikte `opus-decoder` 0.7.12), tegen een prijs aan bundelgrootte en CPU.

## Hoe te gebruiken
Alleen als kennis en als testgeval in onze geluidspoort: een kleine testset (mono, stereo, 4 kanalen) in elk formaat dat we willen leveren, decoderen in Safari, en falen als `decodeAudioData` de fout-callback met `null` aanroept. Geen code van de melder overnemen. Het is geen meetlat voor geluidskwaliteit, alleen voor compatibiliteit.

## Links
- Bugrapport: https://bugs.webkit.org/show_bug.cgi?id=327697 (verwijst naar 229325 en 307632)
- Testpagina van de melder (niet zelf geopend): https://mormegil6.github.io/safari-multichannel-opus-repro/matrix/
- Verwant: [[2026-12-03 Omnitone ambisonics in de browser]], [[2026-12-04 Audiogeheugen decodeAudioData op iOS en lange MP3]]

## Onzeker
- Eén melder, en de tekst is volgens zijn eigen woorden met een taalmodel herschreven (een Apple-medewerker vond hem daardoor verwarrend). De kerncijfers zijn wel door die medewerker onafhankelijk bevestigd; de latere playbackcijfers (Safari 27.2) niet.
- De bug is nog open: of en wanneer dit gerepareerd wordt, is niet bekend. Eerdere, verwante bug 229325 (WebM met meer dan twee kanalen) is in maart 2026 als gerepareerd gemeld (commit 308749@main), maar het rapport toont dat dat niet voor alle families geldt.
- Welke mapping-familie ffmpeg bij `-c:a libopus` kiest voor 4 kanalen, is uit eigen kennis (vermoedelijk familie 1) en niet in deze bron gecontroleerd. Meet zelf met `ffprobe` of een parser van de OpusHead.
- iOS 26 is in het rapport niet getest; de regels gelden dus zeker voor macOS Safari 26 en 27 en iOS 18.
