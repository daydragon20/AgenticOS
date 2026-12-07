---
bron: claude-code
datum: 2026-08-28
titel: "kan je al met de mcp werken of moet ik dan eerst of kan jij de editor "
beurten: 13
id: ab9e1b82
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Nathan vraagt of Claude via de UE-MCP de editor kan aansturen om assets en kritiek snel te verwerken."
---

# Kan Claude de Unreal-editor via de MCP aansturen?

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - ECLIPSE]] — Nathan vraagt of Claude via de UE-MCP de editor kan aansturen om assets en kritiek snel te verwerken.

## Kern
- Nathan vroeg of Claude al met de MCP kan werken of dat hij eerst de editor moet openen, zodat zijn opmerkingen en die van de criticus sneller verwerkt worden.
- Antwoord, gemeten: ja, Nathan hoeft niets te openen. `ue mcp` start de server (~90 s), `mcp.py toolsets` gaf 182 regels (~50 toolsets).
- Hij is nuttig voor materialen, UMG-widgets en Sequencer-camerawerk, zonder volledige bouw per ronde. Geometrie maakt hij niet: daarvoor blijft Blender nodig.
- Nathans opdracht "altijd gebruiken" is vastgelegd waar de lus hem leest, met één bijstelling.

## Over Nathan
- Wil dat Claude zelf de tools bedient en niet dat hij ze moet openen of starten; denkt in snelheid van de ronde.

## Uitgewerkt
- **Bijstelling:** niet aan het begin van de sessie starten, want de MCP houdt het project vast en de eerste `ue bouw` sluit hem meteen (90 s voor niets). Starten zodra een ronde een materiaal, scherm of camerawerk raakt.
- **Bewijs:** `ue bouw` als proef sloot de server zelf via `Eclipse/Saved/mcp.pid`; build goed, pid-merk weg.
- Een backtick ging verloren in de shell bij het wegschrijven; hersteld.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
