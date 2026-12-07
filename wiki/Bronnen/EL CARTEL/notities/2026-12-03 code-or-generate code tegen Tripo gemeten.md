---
bron: https://github.com/elvarofficial/code-or-generate
aanvulling: https://code-or-generate.vercel.app ; resultaten https://raw.githubusercontent.com/elvarofficial/code-or-generate/main/results.csv
vondst: https://x.com/elvar_official/status/2127357063068094681
datum: 2026-12-03
thema: 3D-pipeline met agents (code of generator)
soort: meting (25 game-assets langs twee routes)
licentie: geen licentie in de repo (alleen lezen, niets overnemen)
commercieel: nee (geen licentie); de methode en de cijfers als idee
tags: [el-cartel, bron]
---

# code-or-generate: 25 assets als code én met Tripo gemeten

## Wat het is
Een eerlijke vergelijking van twee manieren om een game-asset te maken, met dezelfde 25 concepten (5 niveaus van 5, van een kist tot beelden en een draak):
- **Route A, code:** Claude Opus 5.5 schrijft three.js-code. Per asset een verse, headless Claude Code-sessie met dezelfde prompt, één bouwronde en hoogstens drie herstelrondes.
- **Route B, generator:** de Tripo-API (multiview naar model, versie `P2-20260801`, face_limit 20.000, PBR aan, seed 42), hoogstens twee herkansingen. Alle 25 lukten in één keer.

Beide routes starten van dezelfde conceptbladen (voor, links, achter; gemaakt met Nano Banana Pro) en worden gerenderd met dezelfde camera en hetzelfde licht. Per asset worden vier dingen gemeten: tijd, kosten, driehoeken en silhouet (IoU tegen de drie referentiezichten). Niets werd weggelaten na een slechte uitkomst.

**De uitkomst (zelf uitgerekend uit `results.csv`):**

| | Code (Opus 5.5) | Tripo-API |
|---|---|---|
| Tijd totaal / mediaan per asset | 147,8 min / 5,5 min | 33,3 min / 1,3 min |
| Kosten | $33,94 aan modeltokens | 2.750 credits (≈ $27,50 tegen $0,01 per credit) |
| Driehoeken, mediaan | 14.336 | 21.035 (20 van 25 over de grens van 20.000) |
| Silhouet (IoU), gemiddelde van drie zichten | 0,814 | 0,836 |
| Assets met het beste silhouet | 10 | 14 (1 gelijk) |

De code-route won wel 4 van de 5 beelden op het zwaarste niveau. Een dunne vorm zoals een boom scoorde op beide routes 0,46: IoU is streng op dunne vormen.

## Waarom waardevol
- Het is een echte meting met dezelfde opzet als Nathans regels: dezelfde invoer, vaste instellingen, een vast aantal herstelrondes, niets weggooien, en een getal per asset. Er is geen winnaar op alle punten, en dat is net het eerlijke antwoord.
- Het geeft een beslisregel voor EL CARTEL: Tripo is ongeveer vier keer sneller en iets beter op silhouet, maar zwaarder. Code is lichter, aanpasbaar en kost ongeveer evenveel.
- Het silhouet is maar één maat. Over materiaal, look of hoe het in de scène past, zegt IoU niets. Dat blijft het beeld naast de referentie.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor elke vergelijking van asset-routes:** dezelfde conceptbladen, dezelfde camera en hetzelfde licht, een vast aantal rondes, alles bewaard in één CSV, en per asset tijd, kosten, driehoeken en een beeldmaat.
- **Beslisregel om te toetsen:** hard-surface props en vormen die je met een lat kunt meten via code (licht en aanpasbaar); organische en gebeeldhouwde vormen via een generator, daarna door de Blender-scripts naar een driehoeksbudget (zie de asset-notitie).
- Neem naast IoU een tweede maat op voor de look (bijvoorbeeld een kleurmeting per gebied zoals img2threejs, of een blinde keurder), anders win je op silhouet en verlies je op uitzicht.
- Tripo-credits kosten geld: altijd eerst `--dry-run` en de prijs tonen.

## Links
- Repo: https://github.com/elvarofficial/code-or-generate
- Vergelijkingspagina: https://code-or-generate.vercel.app
- X-post: https://x.com/elvar_official/status/2127357063068094681 (het artikel bevat een uitnodigingslink naar Tripo)
- Verwant: [[notities/2026-12-03 Vijf open repos voor 3D uit een foto]], [[notities/2026-12-03 Agent maakt 3D-asset tot het in de engine draait]], [[notities/2026-12-03 Scenario 3D-collection gegenereerde modellen naast elkaar]], [[notities/2026-12-03 Kosten en tijd per model blind gerangschikt]], [[Meten wat er echt gebeurt]]

## Foto's
Geen.

## Onzeker
- De repo heeft geen licentie. Code, prompts en modellen dus niet overnemen.
- De omrekening van credits naar dollar ($0,01) komt uit de README; de echte prijs hangt af van het Tripo-abonnement.
- De totalen zijn mijn eigen telling uit de CSV (via een samenvatting van het bestand), niet door de maker gepubliceerd. "Beste silhouet" is het gemiddelde van de drie zichten per asset.
- De maker koos zelf de conceptbladen; volgens de README waren sommige (schild, strijdhamer) dubbelzinnig, wat beide routes lager deed scoren.
- Niets gedraaid. Het gaat om één maker, één generatorversie en één model.
