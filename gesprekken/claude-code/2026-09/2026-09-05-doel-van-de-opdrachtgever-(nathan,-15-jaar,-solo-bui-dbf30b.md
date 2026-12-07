---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 9
id: dbf30b77
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Verificatieronde repos: top3 voor Jarvis, openclaw als ruggengraat (live UI tekenen)."
---

# Jarvis-onderzoek: verificatie van repos en top 3

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Verificatieronde repos: top3 voor Jarvis, openclaw als ruggengraat (live UI tekenen).

## Kern
- Een onderzoeksagent kreeg Nathans Jarvis-doel en de uitkomst van 12 sporen, en moest als compleetheidscriticus zoeken naar wat niet onderzocht werd en waar sporen elkaar tegenspreken.
- Uitkomst repo-verificatie (gemeten via GitHub API en LICENSE-bestanden op 2026-09-05): drie topkeuzes voor Nathans Jarvis.
- Gaten uit ronde 1 die werden gevuld: gebarenbesturing, Nederlandse stem, geheugen en een spraakraamwerk.

## Over Nathan
- 15 jaar, Belgisch en Nederlandstalig; zijn assistent moet dus Nederlands (nl_BE) spreken.
- Heeft al een MEMORY.md-werkwijze, een Obsidian-vault en een AgenticOS-wiki.
- Werkt op Windows 11 met GTX 1080 Ti (Pascal: geen snelle fp16) en Docker Desktop.

## Uitgewerkt
Top 3:
- **openclaw/openclaw** als ruggengraat: MIT, Node.js zonder GPU-eis, en bevat al code waarmee de AI zelf live UI tekent (show_widget, ChatInlineWidgetView, SessionDashboardScreen). Offline stem moet Nathan zelf toevoegen.
- **google-ai-edge/mediapipe** voor gebaren: Apache-2.0, 16,76 ms op Pixel 6-CPU, dus realtime op CPU zonder VRAM; knijpen/zoomen via afstand tussen landmark 4 en 8; JavaScript-versie draait in de HUD.
- **dnhkng/GLaDOS + OHF-Voice/piper1-gpl** voor spraak: ONNX (fp32/int8) dus geen Pascal-fp16-val, mikt op <600 ms; Kokoro kent geen Nederlands, Piper wel (nl_BE). Let op: Piper is GPL-3.0, GLaDOS MIT.

Sterke opties en reserves:
- mem0 (geheugen, past op zijn MEMORY.md-aanpak), openclaw-windows-node (camera/scherm-brug), pipecat (spraaklus-raamwerk, met faster-whisper int8 en Piper), sherpa-onnx (Pascal-veilige terugval).
- Reserve: Leon, agent-zero (snapshots, prompts als bestanden), khoj (koppelt aan Obsidian, zijn documenten als voer), nanobot.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] [[controletoren-eclipse|Controletoren ECLIPSE]] [[eclipse-webgame|ECLIPSE webgame]]
