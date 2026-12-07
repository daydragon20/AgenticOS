---
date: 2026-09-19
tags: [examencommissie, video, tts, illustraties, meten]
---

# Examencommissie Videopijplijn

De 279 lesvideo's van [[Examencommissie Strategie]] worden volledig door de app zelf
gemaakt: geen montage, geen stockbeeld, geen handwerk. Deze pagina houdt vast hoe de
keten werkt, wat ze kost, en waar ze tegen een grens loopt.

## Hoe een video ontstaat

Per hoofdstuk bouwt `storyboard()` een reeks scènes uit de theorie in de database:
titel, inleidingszinnen, kernbegrippen, formules, een voorbeeldvraag met uitgewerkte
stappen, veelgemaakte fouten, en een samenvatting. Elke scène wordt één stilstaand
beeld.

```
theorie (sqlite) → storyboard() → sceneHTML() → Edge headless --screenshot → PNG
                                             ↘ stem.spreekUit() → mp3
                          PNG + PNG' + mp3 → ffmpeg xfade → scene.mp4 → concat → les.mp4
```

**Twee standen per scène.** Een scène met iets dat kan oplichten wordt twee keer
gerenderd: `voor` (zonder het element) en `na` (met). ffmpeg vloeit ertussen over. Omdat
de rest van het beeld pixelgelijk is, ziet de kijker alleen dát ene ding verschijnen.
Kosten: één extra Edge-start van ~3 s, tegen tientallen voor een echte frame-animatie.

**Het moment van de overvloeiing** komt van het diagram zelf: een keten weet waar haar
scharnierwoord staat, een berekening waar haar laatste isgelijkteken staat. Die geven
een fractie van de gesproken tekst mee (504 van de 570 diagrammen, 88%); de rest valt
terug op de grens tussen de eerste en tweede zin.

## Wat er in beeld komt

| soort tekening | scènes | wat je ziet |
|---|---|---|
| berekening | 348 | de som groot op het bord; het antwoord landt in oranje |
| keten | 160 | oorzaak → gevolg, twee blokken en een pijl; het gevolg verschijnt |
| contrast | 56 | twee verwarde begrippen zij aan zij met ≠ |
| bol / gradennet | 6 | de evenaar, een meridiaan, een punt op het raster |

Daarnaast krijgen 6.224 scènes (55,3%) **aangeduide woorden**: getallen, eenheden en
kernbegrippen lichten oranje op precies wanneer de stem erlangs komt.

**De letter volgt de stijlgids**: handgeschreven (Caveat) voor tekst en korte sommen,
de zakelijke schreefloze zodra er machten of veel haakjes in staan — *"handschrift maakt
een integraal onleesbaar"*. Een som met drie of meer gelijkheden staat onder elkaar met
de isgelijktekens in één kolom, zoals op een bord:

```
E = (6,626 × 10⁻³⁴ × 3,00 × 10⁸) / (4,00 × 10⁻⁷)
  = (1,988 × 10⁻²⁵) / (4,00 × 10⁻⁷)
  = 4,97 × 10⁻¹⁹ J        ← in oranje, verschijnt wanneer de stem er is
```

## De grens

**5,1% van de scènes heeft een tekening.** Mediaan per hoofdstuk: 1 op 40. Beste
hoofdstuk 13 van 48 (economie, veel sommen). 85 van de 279 hoofdstukken hebben er nul —
dat zijn vooral de talen en geschiedenis.

Dat is geen bouwgrens maar een ontwerpgrens. De regel in `diagram.js` is dat er niets
getekend wordt wat niet in de tekst staat, en dat is goed: het houdt de video's eerlijk.
Maar de vakteksten zijn geschreven om vóórgelezen te worden, niet om getekend te worden.
Ruwe patronen lijken veel op te leveren (18,5% opsomming, 10,6% oorzaak-gevolg); knip je
streng genoeg om geen onzin te tonen, dan blijft daar 1,3% en 1,8% van over.

De enige weg naar 50%+ is de brontekst zelf beeldklaar maken — per scène één regel
structuur meegeven, eenmalig gegenereerd. Dat is een beslissing met een prijs.

## De stem

[[Fish Audio TTS]] met een vaste `reference_id`. Zonder die vaste stem kiest
`s2.1-pro-free` per aanroep zelf een spreker, en omdat er per zin apart wordt
ingesproken kreeg één definitie drie stemmen — Indisch, Duits, een woord in het Engels.
Getallen gaan eerst door `voorHetOor()`: "40°N" wordt "40 graden noorderbreedte", niet
"40 gradenN".

## Wat deze keten heeft geleerd over meten

Zes fouten in de tekeningen waren met tests niet te vinden en werden pas zichtbaar door
naar de gerenderde PNG te kíjken: de som knipte op het eerste in plaats van het laatste
isgelijkteken, het antwoord plakte tegen het `=`, een losse oranje **v** stond midden in
een zwarte zin (het getalpatroon at de eerste letter van "van" op als de eenheid volt),
en een keten knipte middenin "wordt ... afgebogen".

Daarna bleek de generator getoetst aan zijn eigen stijlgids nóg drie dingen te missen die
geen test ziet: de handgeschreven letter stond omgekeerd (de som handgeschreven, de
tekst zakelijk, terwijl de gids het omgekeerde voorschrijft), 22 sommen liepen buiten
beeld — `E = (` viel links weg en het antwoord werd afgekapt tot `4,97 × 10⁻` — en het
begrip `Standplaatsgebondenheid` liep over het buurbegrip heen. Over alle 570 tekeningen:
27 buiten beeld, nu 0.

**Vijf keer was de meter zelf de fout**, en dat kostte meer tijd dan de echte gebreken:

1. de dekkingsmeter vroeg het aan de generator in plaats van aan het eindproduct, en
   telde 15 tekeningen mee die hun HTML-tak nergens plaatst;
2. de "vuile som"-meter rekende `h = 90° − φ + δ` fout aan omdat `h` ook "uur" betekent
   (zes van acht meldingen vals);
3. een toets zocht het gesproken aanloopje ("Let op.", "Onthoud.") mee, dat nooit op het
   scherm staat;
4. dezelfde toets zocht 40 aaneengesloten tekens en zakte juist op de scènes die de
   tekst netjes opknippen — de formulescène kwam op 26% uit en haalt in werkelijkheid
   100%;
5. de overloopmeter rekende een geroteerd aslabel als horizontaal.

De regel die daaruit volgt: **vergelijk op woorden, niet op een aaneengesloten stuk
tekst**, en sla één geval met de hand na voordat je een laag getal een bevinding noemt.

Zie [[Meten wat er echt gebeurt]] voor het bredere patroon.

## Waar het staat

- code: `C:\Dev\EXAMENCOMMISSIE_OS\app\server\engine\` — `videomaker.js`, `diagram.js`, `stem.js`
- video's: `generated\videos\<theorie-id>.mp4`
- het plan en de afweging: `ILLUSTRATIE_PLAN.md`
- de opdrachtenlijst: `phase0\OPDRACHTEN.md`, opdracht O-36
