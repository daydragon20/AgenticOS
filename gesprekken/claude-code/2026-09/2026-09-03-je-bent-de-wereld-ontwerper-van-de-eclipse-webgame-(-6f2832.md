---
bron: claude-code
datum: 2026-09-03
titel: "Je bent de wereld-ontwerper van de ECLIPSE-webgame (C:\Dev\ECLIPSE_WEB"
beurten: 19
id: 6f28324d
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Wereld-ontwerper kunstpas op de skyline van Kessara voor de ECLIPSE-webgame (19 beurten)."
---

# Kunstpas op de skyline van Kessara

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Wereld-ontwerper kunstpas op de skyline van Kessara voor de ECLIPSE-webgame (19 beurten).

## Kern
- Opdracht aan een wereld-agent: de skyline van Kessara dichter en hoger maken, zodat ze als een stad leest (hulks in diepte-lagen, torens met verlichte ramen, stellingen, kabels, grotere kranen), naar het doelbeeld van Nathan.
- Neonborden op gevels (paars "ECLIPSE", kleinere amberen), de Spire blijft wit-goud en de hoogste, rook en warme nevel blijven.
- Budget: frametijd hooguit 15 % omhoog; geometrie gemerged en ramen via instancing.
- Resultaat: nieuw `src/world/city.js` (hele stad in ~48 objecten, 17,7k driehoeken, 4.479 ramen in InstancedMesh) en aangepaste `skyline.js`; acht bewijsframes. Nulmeting cam8 26,4 ms. De coordinator vroeg het eindrapport voor een derde meetronde klaar was.

## Over Nathan
- Werkt met een vast doelbeeld (`doelbeeld_nathan.png`) en vraagt minstens drie meetrondes met echte frames.
- Regels: niet committen, geen externe assets, alleen canon-namen uit 00_INDEX.md; spelertekst Engels, rapport Nederlands.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]]
