---
bron: https://github.com/affaan-m/everything-claude-code
vondst: https://www.tiktok.com/@dev.daily.drops/video/7714041809525148961
datum: 2026-12-04
thema: werken met AI-agents (rollen, keuren, veiligheid)
soort: open toolkit van agents, skills, commands en hooks voor Claude Code en andere coding-agents
licentie: MIT
commercieel: ja (MIT)
tags: [el-cartel, bron]
---

# ECC: een grote toolkit van agents en skills voor Claude Code

## Wat het is
ECC (voluit "everything-claude-code", ook bereikbaar als `affaan-m/ECC`) is een open toolkit voor Claude Code, Codex, OpenCode, Cursor en andere coding-agents. Het bundelt agentrollen, skills, slash-commands, hooks, regels, geheugen en een beveiligingsscan. De bedoeling is dat een agent eerst plant, dan tests schrijft, zijn werk laat nakijken en herbruikbare werkwijzen opbouwt.

Bij de bron nagekeken (de README op GitHub, gelezen op 4 december 2026):
- **De cijfers uit de TikTok kloppen met de README:** 72 agents, 328 skills, 99 commands. De README noemt elders ook 95 "legacy command shims", dus het aantal commands schommelt. Oudere versies en spiegels noemen 68 agents, 286 skills en 94 commands; het groeit dus.
- **"Meer sterren dan Claude Code" klopt:** ECC heeft ongeveer 315,9k sterren, de repo `anthropics/claude-code` ongeveer 158k. Sterren zeggen niets over kwaliteit.
- **Rollen:** er zijn onder meer `planner.md`, `architect.md`, `code-reviewer.md`, `security-reviewer.md`, een `tdd-guide` en reviewers per taal (Go, Python, TypeScript, Rust en andere).
- **Stand:** 5.174 commits, release 2.2.3 van 1 oktober 2026.

## Waarom waardevol
- De rolbestanden (planner, reviewer, security-reviewer, tdd-guide) zijn uitgeschreven voorbeelden van wat Nathans werkregels ook vragen: plannen vóór bouwen, een aparte keurder, en tests die van rood naar groen gaan. Je kunt ze naast de eigen skill `bouwlijn` leggen om te zien wat daar ontbreekt.
- De README is eerlijk over de risico's. Dat is op zich een goed voorbeeld voor eigen tools.

## Hoe te gebruiken (een lat, nooit namaken)
- **Niet installeren.** 72 agents en 328 skills botsen met Nathans regel "kleine taak, verse agent, klein pakket": zoveel skills maken de context van elke agent groter, en de hooks voeren shellcommando's uit bij elke toolactie.
- **Wel lezen, als meetlat:** open alleen `planner.md`, `code-reviewer.md` en `security-reviewer.md` op GitHub. Leg ze naast de eigen briefs en keurregels en noteer wat er bij ons ontbreekt (bijvoorbeeld een vaste beveiligingscontrole op geheimen en invoer vóór een merge). Neem de gedachte over, nooit de tekst zelf zonder de MIT-vermelding.
- **Veiligheid, uit de README zelf:**
  - Spiegels en "re-uploads" door derden kunnen malware bevatten. Alleen de officiële repo of de npm-pakketten `ecc-universal` en `ecc-agentshield` zijn echt.
  - `npx ecc-universal@2.2.3 setup` draait pakketcode. De README zegt zelf dat een vaste versie geen beveiligingscontrole is.
  - Hooks zet je expliciet aan of uit (`--enable-hooks` of `--no-hooks`). Wie ze naast de plugin in `settings.json` installeert, laat ze mogelijk dubbel draaien.
  - Op native Windows zijn er open problemen; sommige delen vragen Bash of Python.
  - `/astra-review` stuurt je diff naar OpenAI. Dat zou code van Nathan naar een externe dienst sturen.
- Een installatie zou Nathans eigen Claude-configuratie wijzigen. Dat is zijn keuze, niet die van een agent.

## Links
- Repo: https://github.com/affaan-m/everything-claude-code (ook https://github.com/affaan-m/ECC)
- Uitleg door een derde: https://www.datacamp.com/tutorial/everything-claude-code
- Ter vergelijking, sterren van Claude Code: https://github.com/anthropics/claude-code
- TikTok-melding: https://www.tiktok.com/@dev.daily.drops/video/7714041809525148961
- Verwant: [[notities/2026-12-03 Eerst open-source zoeken, sterren en onderhoud checken]], [[notities/2026-12-03 Impeccable en Hallmark ontwerpkeurders]]

## Foto's
![[kijkers/beelden/tt-7714041809525148961.jpg]]
(Schermopname van de TikTok: een tekstanimatie "It's called" met het logo, en het bijschrift "This Claude Code setup has more stars than...". Er is geen resultaat of meting te zien.)

## Onzeker
- De README is na 100.000 tekens afgebroken gelezen; het laatste deel (ongeveer 42.000 tekens) heb ik niet gezien.
- Of de agents en skills goed zijn, is niet gemeten. Er is geen onafhankelijke vergelijking gevonden, alleen sterren en een tutorial.
- De TikTok zelf kon niet geladen worden. De tekst van de maker (alleen "link in bio") is niet gecontroleerd. Of de link in de bio naar de officiële repo of naar een spiegel wijst, is niet nagegaan. Dat is precies het risico waar de README voor waarschuwt.
- De datum van de laatste commit stond niet op de pagina.
