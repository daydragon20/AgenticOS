---
bron: https://x.com/0xWast3/status/2120473635009740808
datum: 2026-12-03
thema: generate-and-grade met de doeltool als keurder
soort: werkwijze
licentie: X-artikel, auteursrecht bij de schrijver; alleen het idee gebruiken
commercieel: idee vrij, tekst niet overnemen
tags: [el-cartel, bron]
---

# Laat de doeltool keuren, en zet de versie vast in de prompt

## Wat het is
Een X-artikel van wast3 (@0xWast3, 11-11-2026) over het aansturen van 3ds Max, Unreal, Blender, Illustrator en Figma met scripts die een model schrijft. De kern: geloof de output van het model niet, laat de tool zelf zeggen of het gelukt is. Denk aan Blender die een add-on wel of niet registreert, `tsc` die compileert, een Unreal-cook die slaagt, of een scriptfout. Twee soorten gaten in de kennis van het model:
- Veranderingen na de kennisgrens: het model kent ze niet. De oplossing is de release notes in de context plakken.
- Oude eigenaardigheden: het model kent ze wel, maar valt toch terug op verouderde patronen. De oplossing is bovenaan elke prompt de exacte versie van de tool te zetten.

## Waarom waardevol
Het past bij de 3D-pipeline (Blender voor voorwerpen, Unreal voor systemen) en bij Nathans regel "klaar is bewijs". De doeltool is een keurder die niet meegaat met de bouwer, en die gratis en snel is.

## Hoe te gebruiken (een lat, nooit namaken)
- Een lat voor elke bouwer die Blender- of Unreal-scripts schrijft: is er een automatische controle door de tool zelf (laden, registreren, compileren, cooken) voor iemand "klaar" zegt?
- Zet de toolversie (bijvoorbeeld "Blender 5.2 LTS", "Unreal 5.7") vast in de brief, en voeg de release notes toe bij versies na de kennisgrens van het model.
- Een groene tool-check is de vloer, niet de lat: een script dat laadt, kan nog altijd een lelijk asset maken. Het beeld naast de referentie blijft het eindoordeel.

## Nagegaan
- Blender 5.2 (LTS, 14-07-2026): de Python-API-notes melden dat de Geometry Nodes-modifier nu echte RNA-properties heeft in plaats van custom properties voor inputs en output-attributen, en dat socket-identifiers van Compare en Random Value zijn veranderd. Klopt. De officiële pagina gaf 403, dit komt via de zoeksamenvatting en meerdere nieuwssites.
- Unreal Python "Experimental": klopt, maar niet alleen voor 5.7. Epic noemt de Python-docs al sinds 5.0 "(Experimental)", ook in 5.8.
- Illustrator zonder publieke UXP: komt overeen. Adobe's UXP-ondersteuningstabel (juli/november 2026) noemt Photoshop, Premiere, InDesign, Media Encoder en After Effects, geen Illustrator. Een externe bron meldt dat Illustrator-UXP onder NDA in pre-release zit. Automatisering loopt dus nog via ExtendScript.
- Figma: `@figma/plugin-typings` heeft een MIT-licentie, en werkt met `tsc` via `typeRoots` (`./node_modules/@figma`). Klopt.

## Links
- Blender 5.2 Python API: https://developer.blender.org/docs/release_notes/5.2/python_api/
- Unreal Python API: https://dev.epicgames.com/documentation/unreal-engine/PythonAPI
- Adobe UXP-matrix: https://blog.developer.adobe.com/en/publish/2026/07/uxp-changelog-and-support-matrix
- Figma typings: https://github.com/figma/plugin-typings

## Foto's
![[kijkers/beelden/x-2120473635009740808.jpg]]
(Op de schermafbeelding staat links onderaan Nathans eigen X-account. Niet buiten de wiki delen.)

## Onzeker
- De modelgegevens in het artikel (prijzen, venster, kennisgrens, "forced tool use geeft 400", effort-instelling) zijn niet nagegaan. Vertrouw de officiële docs, niet dit artikel.
- 3ds Max 2027-claims zijn niet nagegaan.
- Het artikel zelf is maar half gelezen: alleen een samenvatting via een mirror, X gaf 402.
