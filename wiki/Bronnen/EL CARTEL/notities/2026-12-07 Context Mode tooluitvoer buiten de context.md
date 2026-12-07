---
bron: https://github.com/mksglu/context-mode
melding: https://x.com/AKhomssi/status/2129693111899050209 (de post zelf was niet te openen, HTTP 402; de repo is los nagekeken)
datum: 2026-12-07
thema: agent-werkwijze, contextbeheer (Claude Code)
soort: tool (plugin met MCP-server en hooks)
licentie: Elastic License 2.0 (LICENSE in de repo). Source-available, geen OSI-open-source: eigen gebruik, kopiëren en aanpassen mag; als gehoste dienst aanbieden, de licentiesleutelfuncties omzeilen of de copyright-vermeldingen weghalen mag niet
commercieel: ja voor eigen gebruik in het werk aan EL CARTEL; niet als dienst doorverkopen
tags: [el-cartel, bron]
---

# Context Mode: zware tooluitvoer buiten het contextvenster houden

## Wat het is
Een plugin voor coding-agents (onder meer Claude Code) die de uitvoer van tools niet meer volledig in het gesprek stopt. Commando's draaien in een afgeschermde omgeving, de volledige uitvoer gaat in een lokale zoekindex (SQLite met FTS5, in `~/.context-mode`, één database per project) en de agent krijgt alleen het stuk terug waar hij naar vraagt, met tools als `ctx_execute`, `ctx_search` en `ctx_stats`.

Wat er bij een installatie meekomt (uit de README):
- een MCP-server en drie skills (`ctx-doctor`, `ctx-stats`, `ctx-upgrade`);
- **hooks**: bij het starten van een sessie opent hij de projectdatabase; vóór een tool blokkeert hij onder meer WebFetch, curl en wget, grote volledige Read-aanroepen (boven 16.384 bytes) en shell-dumps zoals `cat` of `tail`, en wijst de agent naar zijn eigen tools; ná een tool vervangt hij uitvoer boven 4.096 bytes door een verwijzing naar de index; ook logt hij prompts, bewerkingen, commando's en fouten, zodat de stand na een samenvatting van het gesprek (`/compact`) terug te halen is.
- Vereist Node 24.15.0 of nieuwer, en op Windows Git for Windows (de shelltools draaien in Git Bash).
- Werkt met elf agents, onder andere Claude Code, Codex, Gemini CLI en Copilot CLI.
- Een stevig project: ± 34,9k sterren, ruim een miljoen npm-downloads. Maar er staat geen stabiele release; de recentste versie in de tekst is een `next`-versie (2.0.0-next.36, begin november 2026).

## Waarom waardevol
De werkregels van Nathan zeggen al: "zware uitvoer naar een log, en lees alleen het einde". Dit is dezelfde gedachte als gereedschap, die het voor de agent afdwingt. Voor EL CARTEL doet dat ertoe, omdat Unreal- en Blender-bouwers veel uitvoer genereren (buildlogs, cook-logs, lange scènelijsten uit de MCP-servers) en elke bouwer dan sneller aan zijn contextgrens komt.

## Hoe te gebruiken (een lat, nooit namaken)
- **Eerst meten, dan pas beslissen.** Neem één vaste klus (bijvoorbeeld een Unreal-build plus een scènecontrole) en meet de tokens met en zonder de plugin op een wegwerp-werkboom, nooit midden in een lopend project. Vergelijk ook de uitkomst: haalt de keurder hetzelfde resultaat?
- **Let op wat de hooks blokkeren.** Ze weigeren `cat`, `tail`, WebFetch en grote Reads. Dat botst mogelijk met Nathans eigen regel "lees alleen het einde van een log" en met bouwers die een groot bestand moeten lezen. Controleer ook dat de Unreal- en Blender-MCP-tools gewoon blijven werken.
- **Hooks zijn code die op de pc draait.** Zie [[notities/2026-12-04 ECC agent-harness voor Claude Code]]: daar was dat de reden om niet te installeren. Lees eerst de hook-bestanden, pin de versie, en doe het alleen op een eigen proefmachine of in een worktree. Pas na een geslaagde proef breder.
- De index bevat alles wat de agent heeft gelezen, dus ook eventuele sleutels in logs. Hij blijft lokaal, maar zet `~/.context-mode` niet in een back-up of repo en gebruik `ctx_purge` na een klus met geheimen.
- Zie ook [[notities/2026-12-03 Horthy onderzoek-plan-bouw en context]] voor de vraag bij welk contextpercentage bouwers echt slechter worden: meet dat eerst, want dan weet je of dit het probleem oplost.
- Niets geïnstalleerd of uitgevoerd bij het schrijven van deze notitie.

## Links
- Repo: https://github.com/mksglu/context-mode
- Licentie: https://github.com/mksglu/context-mode/blob/main/LICENSE
- Post (niet te openen): https://x.com/AKhomssi/status/2129693111899050209

## Foto's
Geen.

## Onzeker
- **"99,4 % kleiner" is een bewering van de maker.** Het is de mediaan over 36 benchmarkrijen met 10 KB of meer ruwe uitvoer, gemeten door de auteur zelf (macOS, versie 2.0.0-next.23). Het gaat over bytes aan toolresultaten, niet over de tokens of kosten van een hele sessie. Het sterkste voorbeeld (1.039.898 bytes naar 393) is een taak met een kort antwoord. Zoekresultaten besparen minder: mediaan 77,2 %.
- De "98 %" uit de kop van een Hacker News-discussie is geen meting van het project. De kostenbesparing van 37,6 % hoort bij de aparte, betaalde Context Mode Gateway en niet bij de gratis plugin.
- De README zegt dat de plugin het gesprek zelf niet verkort (dat doet alleen de Gateway). Dat het `/compact` minder vaak nodig maakt, staat er niet; dat is een gevolgtrekking.
- "Zero telemetry" met vier genoemde netwerkaanroepen (URL ophalen voor de index, npm-versie lezen, upgrade of een issue maken, en de installatiecommando's van de agent). Ik heb dat niet nagemeten.
- Het is een pre-release (`next`). Of de hooks op Nathans Windows-opstelling met zijn MCP-servers samenwerken, is niet getest.
- De post van de kijker was niet te openen; alleen de repo en de README zijn gelezen.
