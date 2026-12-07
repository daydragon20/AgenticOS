---
bron: claude-code
datum: 2026-09-08
titel: "# BLENDER + UNREAL MCP — MASTER 3D PRODUCTION PROTOCOL Je bent een sen"
beurten: 5
id: 934d6104
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Nathans masterprotocol voor 3D-productie met Blender- en Unreal-MCP: rollen, werkwijze en pijplijn"
---

# Masterprotocol voor 3D-productie met Blender- en Unreal-MCP

> Onderwerp: [[Onderwerp - Programmeren-en-tools]] · Project: [[Project - ECLIPSE]] — Nathans masterprotocol voor 3D-productie met Blender- en Unreal-MCP: rollen, werkwijze en pijplijn

## Kern
- Nathan schreef een vast protocol dat Blender MCP en Unreal Engine MCP als één AAA-productiepijplijn laat gebruiken.
- Blender is voor assets (modelleren, UV, materialen, LOD, export); Unreal is voor de wereld (levels, gameplay, licht, VFX, PCG, testen).
- Hij vroeg ook: als hij zelf nog iets moet doen (bijvoorbeeld een knop in Blender of Unreal om de MCP te koppelen), moet de agent dat zeggen en het protocol opslaan zodat deze pijplijn altijd gebruikt wordt.
- Uitkomst: geen antwoord; het gesprek stopte direct door de weeklimiet (reset 10 sep).

## Over Nathan
- Werkt aan een game (ECLIPSE) en wil een agent die zich gedraagt als senior technical artist, environment artist en art director.
- Eist geen vals gevoel van voltooiing: "technically created" is niet "production quality".

## Uitgewerkt
- Eerst tool discovery: inspecteer alle Blender- en Unreal-MCP-tools, gebruik alleen wat vaststaat, en zoek eerst een omweg via Python/API voordat je een beperking meldt.
- Beslismodel: classificeer elke opdracht (assetcreatie, verwerking, omgeving, gameplay, VFX, materiaal, licht, test, gemengd). Voorbeeld: een detailboom in Blender, een bos met duizenden bomen via Unreal PCG, een boom met 500 varianten in Blender en dan Unreal.
- Assetkwaliteit: niet primitief en schalen, maar concept, referentie, blockout, primaire/secundaire/tertiaire vormen, topologie, UV, materialen, texturen, optimalisatie, LODs, export, Unreal-import, inspectie, iteratie.
- Reference-first: analyseer eerst referenties; zonder referentie eerst een design specification.
- Tien fasen: plan, blockout, review, detail, materialen, optimalisatie, export, Unreal-integratie, test, eindreview; na elke fase inspecteren, vergelijken en verbeteren.
- Zelfkritiek op silhouet, proporties, schaal, topologie, shading, normals, UV, materialen, performance en naamgeving: fix, inspecteer, fix opnieuw.
- Hergebruik bestaande voorbeelden en projectconventies (reuse, adapt, extend); PCG voor schaalbare content; kwaliteit is niet maximaal aantal polygonen (Nanite, instancing, LODs).
- Liever één goed ontworpen script/API-operatie dan 100 losse MCP-aanroepen, met behoud van inspectiemomenten.
- Veiligheid: eerst huidige staat inspecteren, checkpoint, incrementeel wijzigen, niets belangrijks verwijderen zonder reden.
- Eindrapport: wat is gebouwd, waarom Blender of Unreal, welke tools, wat is geverifieerd, wat is nog onvolmaakt, wat moet nog beter.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
