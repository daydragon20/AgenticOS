---
bron: https://itooh.itch.io/starseed-harmonies/devlog/1082301/how-orchestre-js-powers-the-adaptive-music-of-starseed-harmonies
datum: 2026-12-05
thema: 12 Geluid (adaptieve muziek in de browser)
soort: voorbeeld (devlog van een browsergame, ongeveer 2025) + techniek (Winifred Phillips, GDC 2021)
licentie: devlogtekst © de maker (itooh), geen open licentie; de bibliotheek orchestre-js heeft GEEN LICENSE-bestand en is eerder afgewezen als codebron
commercieel: ja (alleen de techniek als idee; geen code of tekst overnemen)
tags: [el-cartel, bron]
---

## Wat het is
Een devlog van de maker van Starseed Harmonies, een browsergame waarin de muziek meegroeit met wat de speler doet. Hij legt uit hoe zijn eigen bibliotheek Orchestre-JS lagen (losse audiobestanden per instrument) synchroon laat lopen op een metronoom en hoe het spel die lagen aan en uit zet, altijd op de tel of op de maat. Daaronder een tweede bron over de andere grote techniek, het herschikken van muziekstukken in de tijd.

## Waarom waardevol voor EL CARTEL
- **Concrete getallen voor gelaagde muziek in Web Audio:** 120 BPM in 4/4; elke laag heeft een lengte in tellen (4 = één maat); lagen met een veelvoud van 4 lopen op de maat mee met de start van het nummer, zodat een laag die halverwege start meteen op de juiste plek in zijn lus begint. Aanzetten met een fade van 0,05, uitzetten met 0,2 (eenheid niet vermeld, vermoedelijk seconden).
- **Overgangen wachten op de maat:** het spel wisselt van veld pas na de volgende twee maten (8 tellen); eindes zijn opbouwen van twee maten die één keer spelen, met een fade-in berekend op de tijd tot die twee maten. De drie velden hebben akkoordschema's van 2, 4 en 8 maten.
- **Absoluut tegenover relatief:** absolute lagen volgen de tijdlijn van het nummer (voor de grondmuziek), relatieve lagen starten op hun eerste tel wanneer ze gespeeld worden (voor korte "stingers", bv. een geslaagde landing of een sirene).
- **Spellogica op de tel:** groeitijden tellen af in tellen via een luisteraar die elke tel vuurt, en animaties duren precies tot de volgende tel. Dat is het verschil tussen muziek die "ergens onder ligt" en muziek die bij het spel hoort.
- **Voor EL CARTEL:** een vlucht kan lagen opbouwen (rustig cruisen → kustwacht in zicht → achtervolging) zonder harde wissels, en een radiobericht of landing kan als relatieve stinger op de volgende tel vallen. Het is browserwerk, dus het past bij onze stack.

### Tweede techniek: horizontaal herschikken (Winifred Phillips, GDC 2021)
Componist Winifred Phillips beschrijft in een artikel bij haar GDC 2021-talk hoe Sumo Digital in Spyder en Sackboy: A Big Adventure muziek uit stukken bouwt die het spel in een andere volgorde zet terwijl de muziek gewoon doorloopt. Spyder had per level meer dan dertig muziekstukken, in willekeurige volgorde zodat het niet voorspelbaar wordt, met hoorbare overgangen. Een eindbaas in Sackboy gebruikt drie steeds dramatischer stukken met onzichtbare overgangen. Overgangspunten liggen op tellen, op het begin van een maat of op vooraf gekozen plekken. Voor EL CARTEL is dit de tweede knop naast lagen: bij een lange vlucht stukken herschikken tegen herhaling, bij een climax (achtervolging, noodlanding) een vaste reeks die oploopt.

## Hoe te gebruiken
Als meetlat en ontwerp voor een eigen kleine muziekmotor op Web Audio (`AudioContext.currentTime`, geplande `start()` op de volgende maat, `GainNode`-fades). Orchestre-JS zelf NIET gebruiken of kopiëren: er is geen LICENSE-bestand. Phillips' tekst en voorbeelden zijn © Game Developer; alleen het idee gebruiken. Muziek moet echt gecomponeerd of rechtenvrij zijn, in stems die op dezelfde BPM en maatsoort passen; zonder zulke stems is dit systeem leeg.

## Links
- Devlog: https://itooh.itch.io/starseed-harmonies/devlog/1082301/how-orchestre-js-powers-the-adaptive-music-of-starseed-harmonies
- Spel: https://itooh.itch.io/starseed-harmonies
- Phillips, deel 2 van zes: https://www.gamedeveloper.com/audio/horizontal-resequencing-and-dynamic-transitions-for-game-music-composers-from-spyder-to-sackboy-gdc-2021-
- Verwant: [[2026-12-03 ACE-Step 1.5 muziek uit tekst]], [[2026-12-04 modular-av radiostem in een AudioWorklet]]

## Onzeker
- De devlog toont alleen "1 jaar geleden", geen exacte datum.
- De fadewaarden staan zonder eenheid; seconden is een aanname.
- Niet zelf gespeeld of gemeten: hoe strak de synchronisatie blijft op een trage laptop of na een tabwissel (`AudioContext` gepauzeerd) staat er niet.
- Phillips' artikel geeft weinig getallen (aantal stukken) en geen implementatie; het is uitleg van een componist, geen techniek met code. Er zijn nog vijf andere delen die ik niet gelezen heb.
