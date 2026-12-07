---
bron: chatgpt
datum: 2026-04-03
titel: "Claude Code Video Editing"
beurten: 6
id: 69cff554-4c6c-832c-8a4f-7c20e3402942
tags: [gesprek, chatgpt]
samenvatting: "Nathan zet Claude Code op om video's te laten editen en vraagt hoe de werkmap werkt."
---

# Video editen met Claude Code

> Onderwerp: [[Onderwerp - Programmeren-en-tools]] — Nathan zet Claude Code op om video's te laten editen en vraagt hoe de werkmap werkt.

## Kern
- Nathan wilde video's door Claude Code laten editen. Browser-Claude kan dat niet; Claude Code (CLI) wel, met skills.
- Drie tools: Remotion (video's maken via React-code), de Remotion-skills, en VideoDB-skills (bestaande video's knippen, ondertitelen, zoeken, server-side).
- Werkwijze: de ruwe video in de projectmap zetten, Claude Code in die map starten en een concrete prompt geven.

## Uitgewerkt
- Projectmap met de ruwe video erin, bestandsnaam zonder spaties (bijv. `input.mp4`).
- `claude` openen in die map, zodat Claude de bestanden ziet.
- Concrete prompt in plaats van "edit mooi": knip 5 tot 20 seconden, verticaal 9:16, grote TikTok-stijl ondertitels, belangrijke woorden geel, lichte zoom, exporteer als `output.mp4`.
- Referentievideo: laat Claude `reference.mp4` analyseren (snelheid van cuts, type ondertitels, positie) en vertaal dat naar expliciete regels. Claude ziet een video niet zoals een mens.
