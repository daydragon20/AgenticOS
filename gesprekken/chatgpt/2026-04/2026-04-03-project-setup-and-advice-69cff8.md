---
bron: chatgpt
datum: 2026-04-03
titel: "Project Setup and Advice"
beurten: 4
id: 69cff836-b960-8328-9803-31e6a968331a
tags: [gesprek, chatgpt]
samenvatting: "Samenvatting en vervolg van Nathans twee videoprojecten met Remotion- en VideoDB-skills in Claude Code."
---

# Setup twee AI-projecten: video en website

> Onderwerp: [[Onderwerp - Programmeren-en-tools]] — Samenvatting en vervolg van Nathans twee videoprojecten met Remotion- en VideoDB-skills in Claude Code.

## Kern
- Video-project: Remotion-project `C:\Users\natha\my-video` (Hello World-template) met de remotion-best-practices- en videodb-skills. De VideoDB-sleutel staat in `.env` (gitignored, niet overgenomen).
- Website-stack: UI/UX Pro Max geinstalleerd, 21st.dev Magic gekoppeld als MCP-server. Framer Motion faalde (login nodig). Een derde skill (tenfoldmarc) gaf een security-waarschuwing en is niet gebruikt.
- Een nieuwe Claude Code-sessie openen kan, zolang je de juiste projectmap kiest.

## Uitgewerkt
- Video starten: `cd my-video`, dan `npx remotion studio`.
- Projecten gescheiden houden: video in `my-video`, een website in een eigen map.
- Skills staan via symlink in `.claude/skills`; de 21st.dev-server laadt pas na een herstart van Claude Code.
