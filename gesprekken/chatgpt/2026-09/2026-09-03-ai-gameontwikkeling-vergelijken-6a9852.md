---
bron: chatgpt
datum: 2026-09-03
titel: "AI Gameontwikkeling Vergelijken"
beurten: 15
id: 6a985209-631c-83eb-be13-d30d7727555a
tags: [gesprek, chatgpt]
samenvatting: "Vergelijkt Fable 5.1 en Opus 5 voor HTML-games en ander werk"
---

# Fable 5.1 en Opus 5 voor HTML-games tegenover Unreal Engine

> Onderwerp: [[Onderwerp - Ai-en-agents]] — Vergelijkt Fable 5.1 en Opus 5 voor HTML-games en ander werk

## Kern
- Nathan vroeg hoe Fable 5.1 en Opus 5 presteren op HTML-games, en wat een MCP-koppeling aan Unreal doet met de creativiteit van het model.
- De assistent: het verschil zit minder in hoe slim het model is, en meer in de afstand tussen een idee en het aantal controleerbare acties dat nodig is. In een browser schrijft het model direct bestanden en test het; in Unreal zijn veel meer stappen nodig.
- Op hoofdlijnen: een HTML/WebGL-game kan vrijwel alle gameplaysystemen krijgen, maar de visuele kwaliteit van characters en assets blijft zonder een gespecialiseerde asset-pipeline onder AAA-niveau.
- Het probleem bij characters is artistieke samenhang (anatomie, silhouet, materiaal, animatie), niet het aantal polygonen.
- Advies: één regel voor de agent. Gebruik gespecialiseerde tools (Blender, Unreal) als die de kwaliteit verbeteren, en reken zelf als er geen geschikte tool is. Niet per onderdeel een nieuwe tool laten zoeken.

## Over Nathan
- Hij bouwt ECLIPSE. In zijn setup heeft de cloud-agent toegang tot Blender.

## Uitgewerkt
- Plafond van de eigen bmesh/bpy-pipeline: vooral hardsurface (dozen, bevels, booleans). Geen sculpting, geen AI-meshgeneratie en geen texture-import; kleur kwam uit vertex-color.
- Gratis aanvullingen die de assistent voorstelde: Material Maker voor procedurele PBR-texturen (base color, roughness, metallic, normal), en ComfyUI voor lokale AI-gegenereerde texture-art via workflows of API.
- Unreal-keten zoals in het gesprek: Claude, Unreal MCP, Blender/asset-tools, materials, Niagara.

## Verwant
- [[eclipse-webgame|ECLIPSE webgame]]
- [[controletoren-eclipse|Controletoren ECLIPSE]]
