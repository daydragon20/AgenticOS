---
bron: claude-ai
datum: 2026-06-06
titel: "Persoonlijk leerplan voor Claude OS en AI-automatisering"
beurten: 14
id: 08dd6eb3-c5a7-459c-9bb3-652154c6e0b8
tags: [gesprek, claude-ai]
samenvatting: "Persoonlijk leerplan voor Claude OS en AI-automatisering"
---

# Persoonlijk leerplan voor Claude OS en AI-automatisering

> Onderwerp: [[Onderwerp - Ai-en-agents]] — Persoonlijk leerplan voor Claude OS en AI-automatisering

## Kern
- Nathan wilde een leerplan/systeem dat (1) alles van het Claude-OS uitlegt wat hij nog niet kent (de Anthropic-cursussen zijn voor hem deels overbodig) en (2) nieuwe GitHub-repo's en tools bijhoudt die Claude meer laten doen (afbeeldingen, video, agents, pijplijnen).
- Eerste sprint gekozen: Rocadelo, met agents, MCP en orkestratie.
- Hij wilde een Tech Radar: reels van Instagram en TikTok over nieuwe tools doorsturen, automatisch ontleden en als context in AgenticOS (de GitHub-repo) laten belanden, liefst zonder API-kosten.
- Mogelijke aanpak besproken: bestaande ondertitels ophalen of lokaal transcriberen (Whisper op de Hetzner-server met yt-dlp). Nathan had zelf al een app in Replit gemaakt die een gekopieerde link plakt en de info uit het filmpje haalt.
- Daarna: het meeste in n8n bouwen en zijn lokale n8n via een MCP-server bereikbaar maken. Claude kon zijn localhost niet bereiken vanuit de webapp; de n8n-mcp-communityserver is daarvoor het juiste gereedschap.

## Over Nathan
- 15-jarige Belgische ondernemer: één leerlijn per dag, kleine stukken, echte bestanden en code in plaats van uitleg, de rest geparkeerd.
- Agressief met tijd, zuinig met kapitaal.

## Uitgewerkt
- Vier sprintsporen: Rocadelo (gekozen), contentpijplijn beeld naar video voor ETF, gaten in Claude OS (subagents, routines), het leersysteem zelf.
- Rocadelo-stack: Claude API, Unipile, NodeMaven, n8n, Hetzner, SQL; zeven agents (Director, Signal Detector, Lead Scorer, enz.).
- Reel-pijplijn: link delen, transcript en frames ontleden, opslaan in Google Sheet "Radar" (nu) of AgenticOS/Supabase.

## Verwant
[[Project - AGENTICOS]] [[Project - ROCADELO]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]] [[Nathan - wie ik ben]]
