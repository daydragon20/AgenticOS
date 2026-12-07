---
bron: claude-code
datum: 2026-09-06
titel: "DE POORT DIE JE MOET BREKEN staat in C:\Dev\ECLIPSE_GDD\Eclipse\Tools\"
beurten: 10
id: bf4760d6
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "ECLIPSE: ijkpoort in kaartplaatsing.py moet belichtingsfout (449x donkerder render) vangen; adversarieel onderzocht, PIE-lek gevonden."
---

# Ijkpoort van kaartplaatsing.py adversarieel getoetst

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — ECLIPSE: ijkpoort in kaartplaatsing.py moet belichtingsfout (449x donkerder render) vangen; adversarieel onderzocht, PIE-lek gevonden.

## Kern
- Aanleiding: op 06-09-2026 renderde de Unreal-editor dezelfde kaart 449x donkerder dan na een verse laadbeurt, zonder dat een bewaker rood werd. Vijf onderzoeksrondes waren op dat foute beeld gebouwd.
- De ijkpoort herlaadt de kaart, schiet twee frames met een herlaadbeurt ertussen en weigert als ze meer dan 0,10 stop verschillen (op twee maten).
- De agent kreeg de opdracht een bewering van een andere reviewer te weerleggen: `_herlaad` kan een niet-gebeurde laadbeurt niet onderscheiden van een gebeurde.
- Uitkomst: de bewering bleek te kloppen. `SceneTools.load_level` gooit het bool-resultaat weg; tijdens PIE/Simulate, een lighting build of een OnMapLoad-veto geeft de engine `false` terug zonder te laden, de poort ziet dat als succes en wordt vals groen.

## Uitgewerkt
- Reeds gemeten: P1 roodproef +1,570 stop (rood), P2 tegenproef groen (ruis -0,023 tot +0,001), P3 vuile kaart geweigerd, historisch defect reproduceert op 8,839 stop.
- Vals-groen scenario in de engine: `LevelEditorSubsystem.cpp:538`, `EditorScriptingHelpers.cpp:155`, `FileHelpers.cpp:3230-3290` (vijf paden die `false` geven).
- Frames uit de kapotte periode lagen 0,024-0,089 stop uit elkaar, dus binnen de 0,10-grens.
- Regels voor de agent: alleen lezen, de MCP-editor niet aanraken, geen import van kaartplaatsing.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
