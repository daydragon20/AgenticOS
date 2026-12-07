---
bron: claude-code
datum: 2026-09-03
titel: "A session-scoped Stop hook is now active with condition: 'Op basis van"
beurten: 292
id: f6fee60a
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Goal: AI Asset Factory naast de bmesh-pijplijn, gratis stack met Material Maker (292 beurten)."
---

# AI Asset Factory naast de Blender-pijplijn van ECLIPSE

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - ECLIPSE]] — Goal: AI Asset Factory naast de bmesh-pijplijn, gratis stack met Material Maker (292 beurten).

## Kern
- Nathan koos Opus 5 (1M context) met ultracode en zette als `/goal` een eerder advies: de bmesh/bpy-pipeline heeft het hardsurface-plafond bereikt, dus een tweede laag erbij, een AI Asset Factory. Het moest echt geïntegreerd worden en door de volgende builder direct vindbaar en bruikbaar zijn.
- Claude bouwde de fabriek en bewees de volledige keten op een echt ECLIPSE-model (vat): UV-unwrap, bakken van kaarten, LODs, export.
- De gratis stack: Material Maker (PBR), ComfyUI (AI-textuurart), Hunyuan3D 2.1 (AI-mesh en textuur, zwaar voor lokale hardware).
- De notitie is afgekapt bij de MCP-integratie; het eindresultaat staat niet in deze notitie.

## Uitgewerkt
- **Hardware:** GTX 1080 Ti met 11 GB VRAM; Hunyuan3D vraagt ongeveer 10 GB voor de vorm en 21 GB voor textuurgeneratie, dus lokaal beperkt.
- **Gat gemeten:** geen van de 17 gen-scripts doet UV-unwrap of bake.
- **Architectuur:** Claude gebruikt één capability `create_production_asset`; die kiest de route (Blender procedureel plus Material Maker voor een metalen gebouw, Hunyuan3D plus Blender-cleanup voor organisch, ComfyUI plus Material Maker voor unieke oppervlakken, alleen textuur voor een bestaand mesh). Daarna Blender UV/bake/LOD, Unreal-import, screenshot, beoordeling, verbeteren.
- **Proefresultaten:** bake in 5,8 s op de GPU, UV-dekking 64 %, LODs 118 naar 58 naar 28 driehoeken; alle vijf bake-routes (diffuse, roughness, normal, AO, emit) werken in Blender 5.2 met Cycles.
- **Stille fouten gevangen:** de FBX droeg de gebakken kaarten niet mee (wit vat) en roestkleur ontbrak omdat verzadiging op grijs schalen grijs blijft; beide gerepareerd.
- **Integratie:** geen `mcp`-pakket op het systeem; de server is daarom zonder afhankelijkheden geschreven.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
