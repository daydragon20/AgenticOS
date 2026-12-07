---
bron: https://github.com/pascalorg/editor
melding: https://x.com/RealMarvelX/status/2128200464663564575 (lijst met 17 repos voor architectuur en CAD, Pascal Editor is nummer 5)
datum: 2026-12-03
thema: bouwen in 3D in de browser, met een agent die de scène kan lezen en wijzigen
soort: open bouwprogramma (React Three Fiber, WebGPU), MCP-server en plugins
licentie: MIT voor editor, pakketten, CLI en MCP-server; de demo "Next" is geen onderdeel van de open release (beeldmateriaal CC BY 4.0); de hosted diensten hebben eigen voorwaarden en kosten credits; licentie van meegeleverde meubel- of modelbibliotheken staat niet in de README
commercieel: de code ja (MIT); de modellen niet nagekeken
tags: [el-cartel, bron]
---

# Pascal Editor: een 3D-bouweditor waar een agent in mee kan werken

## Wat het is
Een open programma om gebouwen in 3D te maken in de browser. GitHub: 26.000 sterren, 3.200 forks, aangemaakt oktober 2025, laatste push op 3 december 2026 (gemeten via de GitHub-API). Het is architectuursoftware (bouw, BIM), geen spel. Het bouwt met React Three Fiber en WebGPU.
- **Structuur:** locatie, gebouw, verdieping, muren, vloerplaten, daken, openingen, kamers en meubels als soorten knopen. IFC-bestanden (bouwdata) komen binnen als eigen knopen waar dat lukt; de rest blijft een kijkbaar net.
- **Voor agents:** een MCP-server om scènes te bekijken, te bewerken, te controleren en op te slaan (lokaal zonder account, of gehost met account) en skills zoals `pascal-3d` en `furniture-fit`.
- **Plugins:** een manifest dat nieuwe soorten knopen toevoegt (schema, 2D- en 3D-weergave, plaatsingsgereedschap, eigenschappenvenster) en panelen; de ingebouwde functies gebruiken hetzelfde manifest.
- **Opslag:** projecten staan in een SQLite-bestand op de eigen pc (`~/.pascal/data/pascal.db`).
- **Grenzen volgens de README:** per lokale service één agent tegelijk; sommige gehoste handelingen kosten credits.

## Waarom waardevol
- EL CARTEL heeft een bouwmodus. Hier zie je hoe een bouwer-in-de-browser zijn model opdeelt: een lijst van knoopsoorten met elk een eigen schema, weergave en plaatsingsregel, in plaats van één groot blok code. Dat is een lat voor de datavorm van gebouwen, hutten en steigers op een eiland.
- **De agent-kant is netjes:** inspecteren, wijzigen, **controleren**, opslaan. Dat "controleren" is het deel dat Nathan van een agent-tool vraagt.

## Hoe te gebruiken (een lat, nooit namaken)
- Lees `docs/architecture.md` in de repo en vergelijk de knoopsoorten met wat EL CARTEL moet kunnen bouwen. Vraag: kan één nieuw bouwonderdeel erbij zonder de rest aan te raken?
- **Niet gebruiken als bouwmotor of kopiëren.** Het is groot (2.300 commits), voor gebouwen met IFC en BIM, en WebGPU-gericht. EL CARTEL heeft een eigen spel nodig, niet een bouwprogramma.
- Niets installeren, de gehoste MCP niet koppelen (account en credits).

## Links
- Repo: https://github.com/pascalorg/editor
- README: https://raw.githubusercontent.com/pascalorg/editor/main/README.md
- API-gegevens: https://api.github.com/repos/pascalorg/editor
- Lijst van RealMarvelX: https://x.com/RealMarvelX/status/2128200464663564575
- Verwant: [[notities/2026-12-03 Blender Skills 94 skills voor Blender]]

## Foto's
Geen.

## Onzeker
- Ik las alleen de README (via een samenvatter), niet de code en niet `docs/architecture.md`. Niets gedraaid. Of het op een gewone laptop soepel loopt, weet ik niet.
- Of WebGPU verplicht is of er een terugval is, staat niet in de README.
- **De andere 16 repos uit de lijst heb ik niet gecontroleerd** (o.a. BlenderGIS, SpatialLM, FreeCAD MCP, AutoCAD MCP). Hun licenties zijn onbekend; sommige zijn waarschijnlijk niet MIT. Ze tellen niet als goedgekeurd. De post zegt zelf dat de lijst niet nagekeken is en dat een vakman het werk moet nakijken.
- De "gratis"-claim van de post geldt alleen voor de code, niet voor de gehoste diensten.
