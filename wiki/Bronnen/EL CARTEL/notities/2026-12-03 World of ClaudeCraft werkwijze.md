---
bron: https://github.com/levy-street/world-of-claudecraft
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: repo (werkwijze voor agents in een grote three.js-game)
licentie: code MIT (LICENSE, copyright 2026 Levy Street); mediabestanden NIET onder de MIT-licentie, zie CREDITS.md (sommige "alleen met het project", sommige niet-commercieel of niet herverdeelbaar)
commercieel: onbekend (code ja; media nee of onbekend)
tags: [el-cartel, bron]
---

## Wat het is
Een open-source MMO in de browser (three.js r185, TypeScript, Vitest, Postgres) die één deterministische simulatiekern draait in drie omgevingen: de server, de browser en een RL-omgeving. Het is vooral interessant om hoe agents erin werken: een root-`CLAUDE.md` plus eigen `CLAUDE.md`'s per map, een `AGENTS.md` voor Codex, `.claude/hooks`, `.claude/skills` (o.a. `qa`, `pr-screenshots`, `release-malware-audit`) en een pre-push-hook. Gemaakt 10 juni 2026, 2.361 sterren, MIT, niet gearchiveerd, geen fork; laatste commit op main 16 november 2026, laatste push 30 november.

## Waarom waardevol voor EL CARTEL
Gecontroleerd in de repo zelf, dus geen napraterij:
- **Een taak, één worktree**, gebaseerd op de laatste `release/**`-tak en niet op main (`CLAUDE.md`, "Default task workflow"). Past op onze één-schrijver-per-werkboom.
- **Visuele wijziging = voor/na-screenshots** in de PR (desktop en mobiel waar relevant), met een skill die de opnamerecept bewaart.
- **Determinisme dubbel bewaakt**: nooit `Math.random`, `Date.now` of `performance.now` in de simkern. Daar staat een Stop-hook voor (`.claude/hooks/qa-stop.sh` scant de diff op die aanroepen onder `src/sim/` en op een achtergebleven `.only(`) én een architectuurtest (`tests/architecture.test.ts`). De diepste poort is de test; de hook is de snelle eerste vangst. Dit is dus precies het patroon "een nooit-regel hoort in een hook of test, niet alleen in tekst".
- **Instructies blijven klein en dicht bij de code**: de root-`CLAUDE.md` zegt zelf "houd het rond 200 regels", verankert op paden en tests in plaats van tellingen "die rotten", en laat mapspecifieke regels pas laden als je in die map werkt.
- **De graphics-instellingen mogen nooit gameplay veranderen** (alleen cosmetisch): een vergelijkbare vloer-regel voor ons als een zwakke laptop minder mag tonen maar niets waar de piloot op reageert.

## Hoe te gebruiken
MIT geldt voor de code: lezen en patronen overnemen mag. De media (iconen, kunst, geluid) niet overnemen: CREDITS.md zegt dat niet-vermelde assets niet door de MIT-licentie gedekt zijn, en dat sommige zijn gekocht en niet te herverdelen. Het is een meetlat voor werkwijze, geen bouwplan. Niet klonen: `size` in de GitHub-API is ongeveer 16 GB (opslagregel: boven 5 GB vragen); lees bestanden via `gh api` of de webinterface.

## Links
- Repo: https://github.com/levy-street/world-of-claudecraft
- Agentregels: `CLAUDE.md`, `AGENTS.md`, `.claude/settings.json`, `.claude/hooks/qa-stop.sh`
- Speelbaar: https://worldofclaudecraft.com/

## Onzeker
- Het is een MMO met een grote ploeg en een uitgebreide CI; of die zwaarte past bij één solo-bouwer met één game staat niet vast. Neem de principes, niet de omvang.
- "Test-first" staat er niet letterlijk: de regel is "sim/ en server/ krijgen altijd een test", en voor een PR een gate; de volgorde (eerst test) is niet vastgelegd.
- De README noemt een web3-onderdeel ($WOC-token, portemonnee-koppeling, markt, uitgezet); dat is voor ons geen reden om iets over te nemen, maar het project heeft dus een commercieel crypto-randje. Ik heb daar verder niets van gecontroleerd.
- 534 openstaande issues en een grote codebasis: kwaliteit van de hele repo niet beoordeeld; alleen de agentbestanden zijn gelezen.
- De teller ("2.361 sterren") komt van GitHub bij dit bezoek en kan snel veranderen.
