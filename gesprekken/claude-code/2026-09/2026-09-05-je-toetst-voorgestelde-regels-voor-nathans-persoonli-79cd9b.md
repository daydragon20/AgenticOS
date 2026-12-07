---
bron: claude-code
datum: 2026-09-05
titel: "Je toetst voorgestelde REGELS voor Nathans persoonlijke assistent op h"
beurten: 2
id: 79cd9b73
project: _live
tags: [gesprek, claude-code]
samenvatting: "Geheugenstand: AgenticOS viel stil omdat Nathan zelf moest schrijven; brein moet zichzelf voeden uit transcripts, exports en ECLIPSE-docs."
---

# Regelvoorstellen toetsen tegen de huidige geheugenstand

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - AGENTICOS]] — Geheugenstand: AgenticOS viel stil omdat Nathan zelf moest schrijven; brein moet zichzelf voeden uit transcripts, exports en ECLIPSE-docs.

## Kern
- Opdracht: voorgestelde regels voor Nathans assistent beoordelen als "ok", "achterhaald" of "dubbel" tegen de huidige geheugenstand.
- De getoonde geheugenstand legt vast hoe het brein (C:\Dev\BREIN) werkt en waarom het vorige systeem AgenticOS stilviel.
- Belangrijkste ontwerpregel: bouw nooit een kennissysteem waar Nathan zelf in moet schrijven.

## Over Nathan
- Zei op 05-09-2026 dat AgenticOS al heel lang stilligt en te onvolledig is om te gebruiken.
- Hardware gemeten: geen camera, alleen een Jabra Evolve 75 headset; tijdens normaal gebruik is 5983 van 11264 MiB VRAM en 9570 van 32579 MB RAM vrij.
- Heeft vier keer moeten melden dat Claude Code-sessies telkens om opnieuw inloggen vroegen.
- Wil zijn assistent zonder API-kosten, via de Claude Code CLI op zijn abonnement.

## Uitgewerkt
- **AgenticOS versus auto-memory** (gemeten 05-09): AgenticOS 4 maanden, 18 wikipagina's, door Nathan geschreven, 50 van 68 sessies "Touched: none"; Claude Code auto-memory 45 dagen, 51 bestanden, door de assistent geschreven. Oplossing: de assistent doet voorstellen, Nathan vinkt aan; nachtelijke destillatielus; herhaal-detector.
- **Brein-project**: vijf lagen: gezicht (HUD), stem (lokaal, Nederlands), ogen (camera van bovenaf), brein (alle gesprekken en ECLIPSE-docs) en handen (MCP, n8n, bestanden).
- **Twee lagen zonder API-kosten**: voorgrond denker.py (Sonnet, effort low, streamend, geen tools) en achtergrond werker.py (Opus, effort high, met tools, rapport in brein/taken). Gemeten: xhigh 21,6 s tot eerste zin, low 3,4 s; Haiku via CLI trager (42 s) dan Sonnet (10 s). Snelheidsgevoel komt van streamen per zin.
- **Inloggen**: gebruik de OAuth-token uit het register (`CLAUDE_CODE_OAUTH_TOKEN`, ~1 jaar geldig); de config in `CLAUDE_CONFIG_DIR` (fable-config) meldt niet ingelogd. Claude Code draait sinds 28-08-2026 native, niet via npm.
- **Menselijke turn-gap** van ~200 ms is onhaalbaar; de vloer ligt rond 360 ms, ook met oneindige rekenkracht.
- **Assetfabriek** (sinds 03-09-2026): een aanroep kiest zelf de route en eindigt in een poort (unwrap, bake, LOD, FBX, toets); aanleiding was dat 0 van 17 Blender-generatoren een unwrap of bake deed, wat de "alles is een kleur"-blokken verklaarde.
- **B-54** (drie zichtbare regiotoestanden) staat op ONTBREKEN: de wereld toont niets en de test is niet toewijsbaar.
- **Bolwerk**: webgame op bolwerk.vercel.app; doorbouwen op de modulaire js/*.js; trillende gebouwen kwamen van de schaduwkaart, opgelost door zonrichting in stapjes en op hele texels; testharness via headless Edge en CDP, stressrun wint ~50% ook op main.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] [[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
