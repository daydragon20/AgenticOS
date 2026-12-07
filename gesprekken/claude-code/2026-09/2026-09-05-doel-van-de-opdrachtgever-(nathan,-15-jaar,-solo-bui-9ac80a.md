---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 16
id: 9ac80a5f
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoeksspoor 9: agent-orkestratie, MCP (stateless sinds juli 2026) en automatisering."
---

# Jarvis-onderzoek spoor 9: agent-orkestratie, MCP en automatisering (verificatie)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoeksspoor 9: agent-orkestratie, MCP (stateless sinds juli 2026) en automatisering.

## Kern
- Een verificatie-agent kreeg ronde 1 over de "motor" (orkestratie, tools, MCP) om te toetsen.
- Ronde 1: MCP is op 28 juli 2026 stateless herschreven (geen initialize-handshake, geen `Mcp-Session-Id`); veel oudere tutorials zijn achterhaald. MCP Apps (SEP-1865) laat een server interactieve HTML terugsturen die de host in een sandboxed iframe rendert, wat past op Nathans wens "AI genereert live UI".
- Nathan heeft de Claude Agent SDK al, en die is zijn agent-loop; een tweede loop (LangGraph, CrewAI) erbovenop is dubbel werk. Alles is CPU-werk, de GPU blijft vrij voor spraak en gebaren.
- Het gesprek is afgekapt; de verificatie-uitkomst staat er niet in.

## Over Nathan
- 15 jaar, solo builder, Belgie; bouwt een eigen dashboard dat zelf de "host" voor panelen moet worden, met een lokale controletoren (127.0.0.1:8377), MASTER_BIBLE.md, een memory-map en n8n.

## Uitgewerkt
Kandidaten uit ronde 1:
- MCP-specificatie 2026-07-28: elk verzoek is een zelfstandige HTTP-POST met verplichte `Mcp-Method`/`Mcp-Name`-headers; Roots, Sampling en Logging gedeprecieerd.
- MCP Apps: tools verwijzen naar een `ui://`-resource; host moet zelf sandbox (iframe `sandbox="allow-scripts"` zonder `allow-same-origin`, aparte origin), consent en postMessage-router bouwen.
- FastMCP 4 (Apache-2.0, ~27,5k sterren): `@mcp.tool(app=True)` en Generative UI waarbij het model Prefab-Python schrijft die in een Pyodide-sandbox progressief rendert; sandbox heeft geen numpy/pandas/requests.
- Claude Agent SDK (Python, v0.2.152, MIT; gebruik onder Anthropic's Commercial Terms): hooks kunnen elke tool-call naar de HUD sturen; claude.ai-login mag niet voor derden worden aangeboden.
- AG-UI (MIT) en A2UI (Google) voor agent naar UI; AutoGen in onderhoud, AG2 klein.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] · [[controletoren-eclipse|Controletoren ECLIPSE]]
