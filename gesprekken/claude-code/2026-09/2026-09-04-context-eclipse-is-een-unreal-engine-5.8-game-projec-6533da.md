---
bron: claude-code
datum: 2026-09-04
titel: "CONTEXT: ECLIPSE is een Unreal Engine 5.8 game-project in C:\Dev\ECLIP"
beurten: 21
id: 6533da9d
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Herstructurering van 259 ECLIPSE-kennisdocumenten naar niveaus (identity, master bible, taak); audit (21 beurten)."
---

# ECLIPSE: audit van archief en verloren kennis

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - ECLIPSE]] — Herstructurering van 259 ECLIPSE-kennisdocumenten naar niveaus (identity, master bible, taak); audit (21 beurten).

## Kern
- Context: de kennisbibliotheek van ECLIPSE (259 markdown-documenten) wordt herstructureerd naar zes niveaus (identity, master bible, projectcontext, taakcontext, specialist, archief), met het principe "bewaar veel kennis, laat de builder nooit meer lezen dan nodig".
- Opdracht aan de agent: een alleen-lezen audit van de archieven en van documenten waar niets naar verwijst, plus tegenstrijdigheden. Alles gemeten met commando's.
- De koers van 04-09 (Unreal-native / MCP-first, Blender als fallback) maakt oudere Blender-eerst-documenten verouderd.

## Uitgewerkt
Bevindingen van de audit:
- Archief is groter dan gemeld: 14 md plus 2 html in `archief\`, 11 in `phase0\archief\`.
- 12 echte wezen onder de phase0-documenten. `MASTER_BIBLE.md` (1594 regels) wordt door geen enkel markdown-document genoemd en blijkt geen gamebijbel maar een generieke AI-agent-meta-prompt.
- Val: de enige uitleg van het OWNER_ANSWERS-parsecontract staat in het archief. Bij dubbele rijen wint de laatste; O-74 tot O-77 staan nog dubbel.
- Tegenspraak: de voordeur-norm is 60 KB in het document maar 90 KB in de gate.
- Het pad `archief/` is functioneel in vier gates; twee archieven bevatten een bestand met dezelfde naam; twee testgidsen bestaan naast elkaar.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
