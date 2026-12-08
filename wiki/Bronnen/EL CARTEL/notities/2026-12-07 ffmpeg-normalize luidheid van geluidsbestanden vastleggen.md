---
bron: https://github.com/slhck/ffmpeg-normalize
datum: 2026-12-07
thema: 12 Geluid in games
soort: gereedschap (Python-opdrachtregel boven op ffmpeg, bouwtijd)
licentie: MIT-tekst in LICENSE.md (kop zegt alleen "License", copyright Werner Robitza; daarom toont GitHub "other"). Inhoud is de standaard MIT-voorwaarde, gelezen bij de bron.
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
ffmpeg-normalize normaliseert audiobestanden in bulk naar een luidheidsdoel met ffmpeg. Gecontroleerd op 7 december 2026: 1.549 sterren, niet gearchiveerd, laatste codecommit 7 december 2026 (versie 1.46.2, v1.46.0 van 3 december was een bugronde met ongeveer twintig fixes). Vereist Python 3.10 of nieuwer en een recente ffmpeg. Standaard is EBU R128 in twee doorgangen (eerst meten, dan toepassen); daarnaast kan het op RMS of op piek normaliseren.

De docs leggen uit dat de lineaire modus (vaste versterking) de voorkeur heeft omdat dynamiek behouden blijft, en dat `loudnorm` toch terugvalt op de dynamische modus als het bereik van de bron groter is dan het doel, of als de versterking de true-peak-grens zou overschrijden. Daar zijn opties voor (`--keep-loudness-range-target`, `--auto-lower-loudness-target`, `--lower-only`). `--print-stats` met `-n` meet alleen en geeft JSON. `--batch` laat de verhouding tussen bestanden intact, handig voor een serie.

## Waarom waardevol voor EL CARTEL
- Een herhaalbare, scriptbare stap in de asset-pijplijn: alle opnames uit de geluidbank (Sonniss en Kenney) naar één referentie brengen vóór ze in de mix komen, en daarna per categorie de luidheid in de mix regelen. Met `--print-stats` krijgen we een getal per bestand voor een poort.
- Het sluit aan op de bestaande luidheidsdoelen (MSFS, in short-term LU) en op de worklet-meter: dit gereedschap past het materiaal aan, de worklet controleert het eindresultaat in het spel.
- De batchmodus is bruikbaar voor een set van dezelfde bron (bijvoorbeeld alle motoropnames van één motor op meerdere toerentallen), omdat het onderlinge luidheidsverschil dan blijft.

## Hoe te gebruiken
MIT: als bouwhulpmiddel, niet in het spel zelf. Het hoeft niet mee te leveren en we leveren dus geen ffmpeg uit. Let op: EBU R128 is bedoeld voor programma's; voor korte losse klanken (schot, klik, plons) is integrated loudness onbetrouwbaar. Gebruik daar piek- of RMS-normalisatie, en lange lagen (oerwoud, branding, radio) met EBU. De bron zelf waarschuwt dat piek de ervaren luidheid negeert en dat RMS kan clippen.

## Links
- Repo: https://github.com/slhck/ffmpeg-normalize
- Docs, opties voor normalisatie: https://github.com/slhck/ffmpeg-normalize/blob/master/docs/usage/normalization-options.md
- Verwant: [[2026-12-06 loudness-worklet LUFS-meter]], [[2026-12-03 MSFS luidheidsdoelen per vliegtuigklasse]], [[2026-12-02 Sonniss GDC-bundel licentie]]

## Onzeker
- Niet zelf gedraaid, dus geen meting van wat hij met onze bestanden doet of hoe lang een tweede doorgang duurt.
- Het doel (hier genoemd: typisch -23 LUFS voor EBU) past bij uitzendingen, niet bij een spel met eigen mix; welke referentie we kiezen moeten we zelf bepalen.
- Actief onderhouden (README telt 26 bijdragers), maar of de uitvoer tussen ffmpeg-versies bit-exact gelijk blijft, is niet nagegaan.
- Dat de afwijkende GitHub-licentie ("other") alleen door de ontbrekende kop komt, is onze lezing; de inhoud van LICENSE.md is gelezen en is de gewone MIT-tekst. Juridisch niet getoetst.
- ffmpeg zelf heeft een eigen licentie (afhankelijk van de build); omdat we het alleen als bouwgereedschap draaien, speelt dat niet in de uitgebrachte game, maar dat is geen juridisch advies.
