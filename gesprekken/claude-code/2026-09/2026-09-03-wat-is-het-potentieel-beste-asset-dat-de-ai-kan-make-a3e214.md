---
bron: claude-code
datum: 2026-09-03
titel: "wat is het potentieel beste asset dat de ai kan maken in de ue met geb"
beurten: 12
id: a3e214fe
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Nathan vraagt wat het potentieel beste asset is dat AI met Blender in UE kan maken."
---

# Beste asset via Blender naar UE, en een "AI Asset Factory"

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - ECLIPSE]] — Nathan vraagt wat het potentieel beste asset is dat AI met Blender in UE kan maken.

## Kern
- Nathan vroeg wat het beste asset is dat de AI nu met Blender in Unreal kan maken.
- Antwoord: de pijplijn is puur procedureel hardsurface (bmesh/bpy, preview-lus, meting na import). Het plafond is een groot samengesteld landmark, zoals de neergestorte hauler uit `gen_wreck.py`; sculpting, AI-meshes en texture-import ontbreken.
- Daarna stelde Nathan een `/goal`: de bpy-pipeline niet verder oprekken, maar een tweede laag bouwen, een "AI Asset Factory".

## Uitgewerkt
- Voorgestelde gratis stack: Material Maker (procedurele PBR), ComfyUI (AI-texturen, via API aanroepbaar), Hunyuan3D 2.1 (AI-mesh en PBR-textuur; ongeveer 10 GB VRAM voor vorm en 21 GB voor textuur, dus lokaal lastig).
- Architectuur: Claude, dan één Asset Factory MCP met capability `create_production_asset`, dan Blender (procedureel), Hunyuan3D, ComfyUI en Material Maker, dan Blender (UV, bake, LOD), Unreal-import, screenshot en beoordeling, verbeteren.
- Keuze per assettype: metalen gebouw gebruikt Blender plus Material Maker; organisch object Hunyuan3D plus Blender-cleanup; unieke surface ComfyUI plus Material Maker; bestaand mesh alleen texturegeneratie.
- Extra: Blender moet automatisch UV-unwrappen en PBR-maps bakken.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
