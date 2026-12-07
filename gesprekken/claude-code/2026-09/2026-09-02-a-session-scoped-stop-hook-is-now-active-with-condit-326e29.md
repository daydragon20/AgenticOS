---
bron: claude-code
datum: 2026-09-02
titel: "A session-scoped Stop hook is now active with condition: 'Bouw de voll"
beurten: 627
id: 326e29bc
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Sessie met stop-hook en doel om ECLIPSE volledig af te bouwen; modelkeuze Fable 5.1 (627 beurten)."
---

# Doel: ECLIPSE volledig bouwen in WebGL/HTML (Vite + Three.js)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - ECLIPSE]] — Sessie met stop-hook en doel om ECLIPSE volledig af te bouwen; modelkeuze Fable 5.1 (627 beurten).

## Kern
- Nathan koos het model Fable 5.1 met effort ultracode en zette met `/goal` een doel met stop-hook: de volledige game in WebGL/HTML bouwen, dagen indien nodig, maximale kwaliteit boven snelheid, complexe assets procedureel, shaders/VFX/physics, daarna deployen naar Vercel.
- Kwaliteitsdoel is een screenshot (donkere rotsplateau, kap-figuur voor een gouden eclipse met corona, zwevende rotsen, blauwe ringen, volumetrisch licht), op de elite-beelden uit de bijbel.
- Alleen de bible en agentstructuur gebruiken; alles over Unreal is niet relevant. Nieuw project in `C:\Dev\ECLIPSE_WEB`.
- De notitie is afgekapt; de sessie liep door na een contextoverdracht.

## Over Nathan
- Volgens de samenvatting in het gesprek: 15 jaar, Belgisch, bouwt solo, communiceert in het Nederlands; alles wat de speler ziet of hoort is Engels.
- Wil dat een lange taak dagenlang autonoom doorloopt en dat kwaliteit de maat is.

## Uitgewerkt
- **Stack:** Vite 8, Three.js r185 (WebGL2), ES-modules, Rapier (nog ongebruikt), WebAudio voor stem, SFX en synth-muziek.
- **Post-pipeline:** RenderPass, normal/depth-prepass, composite-shader (inktlijn uit diepte en normalen, hoogte-mist, zonnestralen), bloom, grade (grain, vignet, split-tone), SMAA, OutputPass (ACES).
- **Look:** MeshToonMaterial met 32-texel gradientmap, schaduwvloer 0,34x albedo, rim; gedeelde GLSL-luchtfunctie met eclipse-tak.
- **Coördinaten:** spec (UE cm) naar wereld in meters via x = Y/100, z = -X/100.
- **Inhoud:** terrein uit SPEC-P3-02, viaduct uit SPEC-P3-06, procedurele mens (19 botten, IK), NPC-AI met zicht en dekking, ballistiek, dialoogspeler, screenshot-harnas `tools/shot.mjs` (headless Edge).
- **Regels:** niet schrijven in `C:\Dev\ECLIPSE_GDD`, geen canon verzinnen, geen downloads zonder Nathans goedkeuring, geen artefacten voor Nathan; contextvol betekent `docs/OVERDRACHT.md` schrijven.
- **Bekend probleem:** `manualChunks` in `vite.config.js` moet bij Vite 8 een functie zijn; de dev-server werkt, de build niet.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
