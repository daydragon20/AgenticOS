---
bron: https://docs.flightsimulator.com/msfs2024/retail/sound/aircraft-audio/engine-audio-setup/index.md
datum: 2026-12-03
thema: 12 Geluid
soort: techniek (officiële SDK-documentatie, MSFS 2024)
licentie: © Microsoft, geen open licentie
commercieel: ja (alleen de ideeën en formules; tekst niet kopiëren)
tags: [el-cartel, bron]
---

## Wat het is
De pagina "Engine Audio Setup" uit de MSFS 2024-SDK beschrijft hoe het motorgeluid van een vliegtuig uit opnames wordt gebouwd in Wwise. Opnames op een reeks toerentallen worden op volgorde gelegd en tegen het motortoerental in elkaar over gefaded (sinus-crossfade), elke opname als eindeloze loop. Daarbovenop komt een pitchcurve zodat elke opname bij zijn eigen toerental klopt.

## Waarom waardevol voor EL CARTEL
- Concrete formules voor de grootste fout bij motorloops, de toonhoogte. Relatieve pitch in cents: 1200 maal log2(f2 / f1). Het toerental volgt uit de gevolgde harmonische: de pagina geeft welke harmonische je volgt per aantal cilinders (4 cilinders: H2, 6: H3, 8: H4, enzovoort).
- Een rekenvoorbeeld met negen opnames tussen 1185 en 3825 rpm, de bijbehorende harmonische frequenties (60 tot 158 Hz) en de centverschillen ten opzichte van een neutraal punt bij 1815 rpm. Zo zie je hoeveel bijsturing per opname nodig is.
- Propeller en uitlaat staan op eigen stuurwaarden: propellerloops volgen het propellertoerental, uitlaatloops het motortoerental. Het binnengeluid mag de buitenopnames hergebruiken met laagdoorlaat- en hoogdoorlaatfilters. Dat is de verdeling die een vliegsim hanteert.
- Het geluid met open cockpit-deuren loopt via een aparte container per deur, links en rechts hard gepand: een maat voor hoe ver de lat ligt.
- Sluit aan op de notitie over Designing Sound (meerdere opnamelagen, gestuurd door fysica): dit is de vliegtuigvariant uit een officiële gids.

## Hoe te gebruiken
Als meetlat en rekenhulp voor een eigen versie in de browser: meerdere AudioBufferSourceNodes met gain-crossfade over het toerental, elk met eigen `playbackRate` (of `detune` in cents) uit de pitchformule. Echte opnames voorgaan op synthese, zoals Nathans regel. Geen Wwise, geen tekst of figuren overnemen. De formules zelf zijn natuurkunde en algemeen.

## Links
- Pagina: https://docs.flightsimulator.com/msfs2024/retail/sound/aircraft-audio/engine-audio-setup/index.md (HTML-variant: https://docs.flightsimulator.com/msfs2024/retail/sound/aircraft-audio/engine-audio-setup/index.html)
- Verwant in de notities: Designing Sound motorgeluid racegames, MSFS Flight Model Physics primer, Freesound Pilatus PC-6 opname

## Onzeker
- De pagina toont geen datum of SDK-versie; ze staat wel onder het MSFS 2024-retailgedeelte, dus actueel.
- De samenvatting komt uit een gelezen tekstversie; de ene HTML-pagina was te lang om volledig te openen, de .md-variant is wat ik gebruikt heb.
- In het rekenvoorbeeld geeft frequentie gedeeld door toerental geen vaste verhouding; de tabel gebruikt gemeten harmonischen uit de opnames. Neem de formule dus als werkwijze, niet als vaste constante.
- Over turboprops of watervliegtuigen staat niets specifieks; "geen eigen propellerpagina" in het menu, dus de vertaling is mijn afleiding.
- Geen opnames of voorbeeldbestanden vrij te gebruiken; dat dient elders te komen (zie de Pilatus-notitie en GELUIDBANK).

## Aanvulling 2026-12-05: Doppler en ruimtelijke mix (MSFS 2024 SDK, "Advanced Audio Effects")
Bron: https://docs.flightsimulator.com/msfs2024/flighting/sound/aircraft-audio/advanced-audio-effects/index.md (© Microsoft, geen open licentie; zelf gelezen op 5 december 2026).
- **Doppler als één pitchcurve:** MSFS rekent het Dopplereffect zelf uit en geeft het als stuurwaarde `ENV_DOPPLERCENTS` (op de pagina met een losse spatie geschreven). De gids zet die alleen op de motorgroep ("Engine" actor mixer), als lineaire curve op de toonhoogte van -4800 tot 4800, en zegt dat dit de enige groep is die het in het algemeen nodig heeft. De eenheid staat er niet bij; de naam wijst op cents, dus ±4 octaven als bereik van de curve.
- **Uit in de achtervolgingscamera:** met de chase camera schakelt MSFS Doppler uit. Voor EL CARTEL is dat een duidelijke regel: de camera hangt vast achter het vliegtuig, dus er is geen relatieve snelheid, en een toonhoogteverschuiving zou daar alleen storen. Doppler hoort bij vaste camera's, voorbijvliegende andere toestellen en replays.
- **Hoeveel ruimtelijkheid per laag:** de "Speaker Panning / 3D Spatialization Mix" staat op 100 voor buitengeluiden en propellers (ook binnen), op 25 voor verbrandingsgeluid binnen en op 50 voor het startgeluid binnen. Binnengeluid van de motor zit dus grotendeels "in je hoofd" en niet op een punt in de ruimte. In Web Audio vertaalt dat naar een mix tussen een `PannerNode`-pad en een droog pad per laag.
- **Galm en reflecties:** binnengeluid loopt via een convolutiegalm met een eigen impulsrespons (in Web Audio een `ConvolverNode`), buitengeluiden via een aparte bus voor vroege reflecties.
- three.js `PositionalAudio` doet geen Doppler (geen `velocity` of `doppler` in `src/audio/PositionalAudio.js`, nagekeken op 5 december 2026); je rekent de relatieve snelheid zelf uit en zet `detune` op de motorlagen. Onzeker: de pagina geeft geen formule voor de verschuiving zelf, alleen hoe de door het spel berekende waarde op de toonhoogte komt.
