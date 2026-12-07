---
bron: https://github.com/DietrichGebert/ponytail ; https://github.com/stablyai/orca
vondst: https://x.com/csaba_kissi/status/2128753250358964515
datum: 2026-12-04
thema: werken met AI-agents (parallel werk, minder code, meten)
soort: tools (één ruleset met benchmark, één desktop-app voor parallelle agents)
licentie: Ponytail MIT; Orca MIT (beide volgens de GitHub-API, 4 december)
commercieel: ja (MIT)
tags: [el-cartel, bron]
---

# Orca en Ponytail uit een lijst van vijf agenttools

## Wat het is
Een X-post van Csaba Kissi noemt vijf tools voor codeeragents. Per stuk nagekeken:

- **Ponytail** (`DietrichGebert/ponytail`, MIT, ± 204.500 sterren, aangemaakt juni 2026, laatste push 22 november). Een set regels (`SKILL.md`, korte versie in `AGENTS.md`) die een agent leert "de kleinste code die werkt" te schrijven, plus review- en auditcommando's en, alleen in Claude Code, een balk met kosten en tokens per taak. Er zitten ook mappen `hooks/` en `scripts/` in; bij Codex moet je "twee lifecycle-hooks vertrouwen", dus er draait code.
  - **De meting van de maker:** Claude Code met en zonder de skill, 39 taken (ticketwerk in een echte FastAPI + React-repo, taken met verborgen controles, open "bouw me"-opdrachten), 5 runs per taak, mediaan per taak en daarover een geometrisch gemiddelde. Uitkomst volgens de maker: 53 % minder code, 41 % sneller, 26 % goedkoper, 45 % minder uitvoertokens, en de verborgen controles slaagden even vaak (96-97 %). Riskante logica die mét een test opgeleverd werd: van 68 naar 98 %.
- **Orca** (`stablyai/orca`, MIT, ± 155.500 sterren, aangemaakt maart 2026, actief). Een desktop-app (Windows, macOS, Linux, plus een gsm-app) die meerdere agents tegelijk laat lopen, **elk in een eigen git-worktree**, met terminals, browser en git-tools. Je vergelijkt de uitkomsten en voegt de beste samen. Werkt met Claude Code, Codex en andere CLI-agents op je eigen abonnement. Kan ook opdrachten uit Slack, Linear of GitHub halen.
- **Matt Pocock's skills** (`mattpocock/skills`, MIT): 27 skills, waaronder `grill-me`, `tdd`, `handoff`, `diagnosing-bugs`. Grill-me staat al in [[notities/2026-12-03 skill-creator en grilling uit vijf Claude-skills]].
- **agent-browser** (Vercel Labs): staat al in [[notities/2026-12-03 Impeccable en Hallmark ontwerpkeurders]].
- **footer.design**: een galerij met voorbeelden van website-footers, zonder vermelde licentie. Alleen om naar te kijken voor de website-business; afgewezen als tool.

## Waarom waardevol
- **Ponytails meetopzet is een goede lat** voor Nathans regel "meet eerlijk": een basismeting zonder de ingreep, meerdere runs per taak, **verborgen controles** die de bouwer niet ziet, en kosten, tijd en juistheid naast elkaar. Precies zo hoort elke nieuwe skill of regel in de bouwlijn getoetst te worden voor hij de oude vervangt.
- **"De kleinste code die werkt"** sluit aan bij "eenvoud eerst" en bij het tokenbudget. Minder code is ook minder om te keuren.
- **Orca** doet in een app wat Nathan al met de hand en met regels doet: één schrijver per werkboom, parallel werk in een eigen worktree, de regisseur kiest. Nuttig om te vergelijken, niet nodig om over te stappen.

## Hoe te gebruiken (een lat, nooit namaken)
- **Ponytail niet installeren.** Lees de skilltekst en het methodebestand (`benchmarks/results/2026-10-07-agentic.md`) als inspiratie. Wil Nathan het effect weten, dan een eigen proef: 5 tot 10 EL CARTEL-taken met en zonder één regel "schrijf de kleinste code die werkt", verborgen tests als keurder, een nulpaar, en tokens en tijd gemeten. Alleen overnemen als de juistheid gelijk blijft.
- **Orca** pas bekijken als het handmatige beheer van worktrees echt tijd kost. Het is een app die agents start en code draait: eerst Nathans OK. Geen tweede werkwijze naast de bouwlijn.
- Matt Pocock: `handoff` en `diagnosing-bugs` lezen als vergelijking met Nathans overdracht van ≤ 10 regels en zijn regel "eerst logging aanzetten".

## Links
- Ponytail: https://github.com/DietrichGebert/ponytail en https://ponytail.dev
- Orca: https://github.com/stablyai/orca en https://orca.dev
- Matt Pocock skills: https://github.com/mattpocock/skills
- agent-browser: https://agent-browser.dev
- footer.design: https://footer.design
- X-post: https://x.com/csaba_kissi/status/2128753250358964515
- Verwant: [[notities/2026-12-03 Superpowers werkwijze-plugin]], [[notities/2026-12-03 Anthropic wanneer meerdere agents]], [[notities/2026-12-03 Arena skill toernooi met blinde rechter]]

## Foto's
Geen.

## Onzeker
- De X-post heb ik niet kunnen openen (betaalmuur bij het ophalen); de lijst komt uit de melding.
- Alle Ponytail-cijfers zijn van de maker zelf, op één model; het methodebestand en de grenzen heb ik niet gelezen. Wat de hooks en scripts precies doen en of ze iets over het net sturen, heb ik niet nagekeken.
- De sterrentellingen (204.500 en 155.500) zijn ongewoon hoog voor zo jonge repos; ze zeggen niets over kwaliteit. Een andere bron noemde voor Orca 15.500.
- "ponytail.dev" noemde de post een token-besparende skill; de site zelf spreekt vooral over minder code, met minder tokens als gevolg.
- Niets geïnstalleerd of gedraaid.
