---
bron: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: plugin (officieel, Anthropic; alleen lezend advies)
licentie: Apache-2.0 (LICENSE in de pluginmap)
commercieel: ja (Apache-2.0)
tags: [el-cartel, bron]
---

## Wat het is
Een officiële Anthropic-plugin met één skill, `claude-automation-recommender`. Die leest een codebase (structuur, afhankelijkheden, patronen) en stelt per categorie de 1 à 2 beste Claude Code-automatiseringen voor: MCP-servers, skills, hooks, subagents en slash-commando's. Vraag je naar één soort, dan krijg je 3 tot 5 opties. Volgens de README is de skill alleen lezend: hij wijzigt niets. Installatie: `claude-code-setup@claude-plugins-official`.

## Waarom waardevol
Nathans regel "laat verse agents elke tool en elke stap nakijken op iets beters" en "een nooit-regel hoort in een hook" vraagt telkens een inventaris van wat er ontbreekt. Deze plugin is daar een goedkope eerste ronde voor op de EL CARTEL-repo: welke hooks (bv. bestanden met geheimen blokkeren, lint na elke edit), welke MCP-server (bv. Playwright voor screenshots), welke reviewer-subagent.

## Hoe te gebruiken
Een lijst met voorstellen, geen besluit. Laat hem één keer lopen op de EL CARTEL-repo, leg de voorstellen naast wat er al is (hooks, de bestaande MCP's, `bouwlijn`) en neem alleen over wat een gemeten probleem oplost. Elk voorstel blijft een voorstel tot het een proef haalt.

## Links
- Plugin: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup
- Marketplace-pagina: https://claude.com/plugins/claude-code-setup
- Gemelde video: https://www.tiktok.com/@sadie.ontech/video/7697561993997225249

## Foto's
Geen.

## Onzeker
- "Alleen lezend" komt uit de README; niet zelf geprobeerd.
- De voorstellen zijn generiek (vaak context7, Playwright, auto-format); of hij iets vindt wat Nathans opzet nog niet heeft, is onbekend tot een proef.
- Niet getest op een three.js-project.
