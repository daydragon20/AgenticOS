---
bron: https://github.com/ChromeDevTools/chrome-devtools-mcp ; https://github.com/Dicklesworthstone/destructive_command_guard
aanleiding: https://x.com/0x_kern/status/2122772316719304762 (artikel "Your Claude Code Is Missing 100 Parts") ; https://x.com/Nazik2053/status/2128475311348031685 (acht geheugenlagen, aanvulling 2026-12-04)
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: tools voor agents (MCP-server voor meten in Chrome; veiligheidshook als lat)
licentie: Chrome DevTools MCP Apache-2.0; dcg "MIT License (with OpenAI/Anthropic Rider)"; MCP memory server MIT (aanvulling)
commercieel: Chrome DevTools MCP ja; dcg onduidelijk voor wie Claude Code gebruikt (zie Onzeker)
tags: [el-cartel, bron]
---

## Wat het is
Een X-artikel zet 100 open-source repos in tien rubrieken (geheugen, limieten, nachtwerk, ogen en handen, codekaart, bewaking, stack, spec, no-code, setups), met per rubriek één om eerst te installeren. Ik heb de vijf genoemde repos en de buren die bij Nathans werk passen nagekeken. Twee voegen echt iets toe. De rest is al gedekt of valt af.

**1. Chrome DevTools MCP** (Google, Apache-2.0, ~60k sterren). Een MCP-server die een agent de DevTools van Chrome geeft, niet alleen een browser om te klikken. Het gaat om deze tools:
- **Prestaties:** een trace starten en stoppen (eventueel met herladen), en daarna één "insight" uit die trace laten uitleggen.
- **Emulatie:** CPU-vertraging, netwerkcondities en viewport, zodat je een tragere gsm of laptop nabootst.
- **Geheugen** (met `--memoryDebugging=true`): heap-snapshots maken en vergelijken, en zien wat een object vasthoudt (retainers, dominators, losgekoppelde objecten).
- **Debuggen:** consoleberichten met source-mapped stacktraces, logpoints zonder te pauzeren, screenshots, een screencast en `evaluate_script`.

**2. dcg, destructive_command_guard** (Rust, ~6,4k sterren, 3.346 commits). Een `PreToolUse`-hook die gevaarlijke shell-, git- en bestandscommando's tegenhoudt voordat de agent ze uitvoert. Uit de README:
- **Context:** hij ziet het verschil tussen data en uitvoering. `grep "rm -rf"` mag, `rm -rf /` niet.
- **Ingebedde code:** hij leest ook wat in `python -c`, `bash -c` en heredocs zit, in drie trappen (regex, uitpakken, AST).
- **Antwoorden:** per regel `deny`, `ask`, `warn` of `log`.
- **Bij twijfel:** kapotte invoer laat hij standaard door, met een auditwaarschuwing (fail-open). Dat kun je omzetten naar weigeren (fail-closed).
- **Windows:** de standaardpakketten blokkeren onder meer `Remove-Item -Recurse`, `del /s`, `rd /s`, `format` en `vssadmin delete shadows`.
- **Uitzonderingen:** eenmalig toelaten met een code (`allow-once`), en een allowlist waarin elke regel een reden heeft.
- **Eerlijke grens:** de README noemt het zelf "een vangrail, geen volledige afdwinggrens". Een agent die een script naar schijf schrijft en dat uitvoert, kan eromheen.

## Waarom waardevol
- **Chrome DevTools MCP voegt meten toe** aan wat er al is. Playwright-tests en screenshots staan al in de notities (threejs-game-skills, Willison, World of ClaudeCraft), het kijken in de scène ook (threejs-devtools-mcp), en GPU-tijd ook (stats-gl). Wat ontbrak, is dat een agent zelf kan bewijzen waarom een frame traag is (een trace met long tasks en scripttijd) en of er geheugen lekt. Voor three.js is dat het klassieke probleem: geometrie, texturen en materialen die na het wisselen van een level niet vrijgegeven zijn. Dat past bij "klaar is bewijs, een meting".
- **dcg is een goede lat** voor Nathans regel "een nooit-regel hoort in een hook of deny-lijst". Een paar van Nathans eigen nooit-regels zijn precies commando's die zo'n hook kan vangen:
  - `Stop-Process -Name` of `taskkill /IM` (Nathan stopt processen altijd per PID);
  - `Stop-Process -Force` op de Unreal-editor;
  - `git push --force` en pushen naar main.

## Hoe te gebruiken
- **Chrome DevTools MCP:** de lat voor een prestatieclaim in EL CARTEL is een trace, op een afgesproken CPU-vertraging, met het getal erbij. Voor geheugen: laad een level N keer, maak telkens een heap-snapshot en vergelijk ze. Groeit het geheugen, dan is er een lek. Zet bij gebruik de usage-statistieken uit met `--no-usage-statistics` (die staan standaard aan) en ook `--no-performance-crux`, want anders stuurt de server trace-URL's naar Google. Daarna beslist Nathans regel "CLI boven MCP" en het tokenbudget of het een vaste MCP wordt of alleen per klus aangezet wordt.
- **dcg:** niet installeren (licentie, zie hieronder). Gebruik het ontwerp als lat voor een eigen kleine `PreToolUse`-hook of de deny-lijst van Claude Code:
  - herken context (data of uitvoering);
  - kijk ook in ingebedde scripts;
  - laat elke regel een eigen antwoord hebben (deny, ask, warn of log);
  - kies bewust tussen fail-open en fail-closed;
  - geef elke uitzondering een reden;
  - test met mutanten: de verboden varianten moeten allemaal geblokkeerd worden, de onschuldige moeten doorkomen.

  Het officiële, Apache-2.0-alternatief op OS-niveau is Anthropics `sandbox-runtime`, maar op Windows is dat nog alpha.

**Afgewezen uit dezelfde lijst**
- **Claude-Mem** (Apache-2.0, ~121k sterren):
  - de anonieme analytics staan standaard aan;
  - de "observer" stuurt de toolactiviteit naar een gekozen externe provider, of naar een eigen dienst die om een betaalmiddel vraagt;
  - de README promoot een cryptotoken met een contractadres.

  Het botst met "geheugen in bestanden" en met Nathans privacyregels.
- **RTK** (Apache-2.0 plus BUSL-1.1 voor de engine): twee onafhankelijke metingen vinden geen besparing, in één geval zelfs hogere kosten. Uitgewerkt als aanvulling in [[notities/2026-12-03 skill-creator en grilling uit vijf Claude-skills]].
- **Spec Kit:** plannen vooraf staat al in [[notities/2026-12-03 Superpowers werkwijze-plugin]], grilling en [[notities/2026-12-03 Horthy onderzoek-plan-bouw en context]]. Nathans briefs geven bovendien bewust het hoe niet, en de meting in [[notities/2026-12-03 Claude Code Game Studios rigor-meting]] vond dat meer documenten vooraf geen beter spel gaven.
- **Playwright MCP:** al gedekt. **Context7:** zie [[notities/2026-12-03 Frontend Design en Code Review plugins]].

## Aanvulling 2026-12-04: claude-mem opnieuw nagekeken, en een lijst van acht geheugenlagen
Een X-post van @Nazik2053 noemt acht "geheugenlagen voor Claude" en raadt aan te beginnen met claude-mem en basic-memory. Vijf ervan zijn al beoordeeld: claude-mem (hierboven), en mem0, graphiti en basic-memory in [[notities/2026-12-04 Second brain repos naast AgenticOS]]. De andere vier en claude-mem zelf heb ik bij de bron nagekeken:

| Repo | Wat het doet | Licentie | Waar de data heen gaat |
|---|---|---|---|
| **claude-mem** (thedotmack, ~121,7k sterren, versie 17.2.2) | Geheugen over sessies heen via hooks in Claude Code | Apache-2.0 | Lokaal in `~/.claude-mem`. **Anonieme analytics nog steeds standaard aan** (uit met `npx claude-mem telemetry disable`). De observer draait op hun eigen dienst (inloggen, proefperiode met betaalmiddel), op een eigen OpenRouter- of Gemini-sleutel, of op het Anthropic-abonnement. Cloud-sync is optioneel. De sectie over het cryptotoken "CMEM" met contractadres staat er nog. |
| **MCP memory server** (`modelcontextprotocol/servers`, map `src/memory`) | Een kennisgraaf (entiteiten, relaties, observaties) in **één JSONL-bestand**, met tools om toe te voegen, te verwijderen en te zoeken | MIT | **Volledig lokaal.** Atomaire schrijfacties met een lock-bestand; optionele limieten op aantal en grootte. Let op: zonder `MEMORY_FILE_PATH` staat het bestand in `node_modules` en kan een update het wissen. |
| **memvid** (~17,4k sterren) | Data, embeddings en zoekindex samen in één `.mv2`-bestand | Apache-2.0 | Lokaal en offline te gebruiken; embeddings via OpenAI alleen als je die optie aanzet |
| **memU** (NevaMind, ~14,7k sterren) | Gedeelde wiki over sessies en apparaten, en herbruikbare skills uit de geschiedenis van de agent | Apache-2.0 | Lokaal kan, maar vraagt standaard een embedding-API-sleutel (OpenAI of een andere). Of de cloud (memu.so, "gratis, onbeperkt") |
| **supermemory** (~32,1k sterren) | Feiten uit gesprekken, gebruikersprofielen, synchronisatie met Drive, Gmail, Notion en GitHub | MIT | Cloud (supermemory.ai), of lokaal met een eigen LLM-provider; met Ollama volledig offline |

**Oordeel.** claude-mem blijft afgewezen om dezelfde redenen. Er is niets veranderd aan de analytics of het token. Van de nieuwe vier is alleen de **MCP memory server** in de geest van Nathans regel "het geheugen staat in bestanden": één leesbaar bestand, lokaal, MIT, zonder sleutel of dienst. Maar ook die is geen reden om te installeren: Nathans geheugen staat al in markdown-bestanden die een mens kan lezen en in git kan zetten, en een tweede geheugen naast AgenticOS maakt twee plekken waar de waarheid kan staan. Het nuttige idee is de **schrijfdiscipline** (atomair schrijven met een lock, en een plafond op de grootte). Die past ook op markdown. memU en supermemory vragen een externe API of dienst en vallen af op privacy. memvid stopt alles in een binair bestand, dat een mens niet kan lezen.

## Links
- Chrome DevTools MCP: https://github.com/ChromeDevTools/chrome-devtools-mcp
- Toollijst: https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/tool-reference.md
- dcg: https://github.com/Dicklesworthstone/destructive_command_guard
- dcg-licentie: https://github.com/Dicklesworthstone/destructive_command_guard/blob/main/LICENSE
- Anthropic sandbox-runtime: https://github.com/anthropics/sandbox-runtime
- Claude-Mem: https://github.com/thedotmack/claude-mem
- MCP memory server: https://github.com/modelcontextprotocol/servers/tree/main/src/memory
- memvid: https://github.com/memvid/memvid
- memU: https://github.com/NevaMind-AI/memU
- supermemory: https://github.com/supermemoryai/supermemory
- Aanleiding: https://x.com/0x_kern/status/2122772316719304762
- Aanleiding aanvulling: https://x.com/Nazik2053/status/2128475311348031685
- Verwant: [[notities/2026-12-03 threejs-devtools-mcp]], [[notities/2026-12-03 stats-gl GPU-tijd meten]], [[notities/2026-12-03 claude-code-setup automatisering-advies]], [[notities/2026-12-03 slopsquatting verzonnen pakketnamen]], [[notities/2026-12-04 Second brain repos naast AgenticOS]], [[notities/2026-12-03 Hindsight agentgeheugen en gedeeld geheugen]]

## Foto's
Geen.

## Onzeker
- **Licentie dcg:** het MIT-rider zegt dat OpenAI en Anthropic geen rechten krijgen, dat gebruikers hen geen toegang mogen geven, en dat ook "testen, analyseren of indexeren" dat in ML-pijplijnen terechtkomt als gebruik telt. Een hook in Claude Code stuurt zijn uitvoer naar Anthropic. Of dat onder het verbod valt, weet ik niet: dat is een juridische vraag voor Nathan. Daarom alleen lezen.
- **Chrome DevTools MCP** is niet gedraaid. De toollijst komt uit de docs. Hoeveel tokens een trace-analyse kost, en hoe goed de "insights" werken voor een WebGL/WebGPU-game in plaats van een website, is niet getoond. Officieel worden alleen Chrome en Chrome for Testing ondersteund.
- **De sterrentellingen** komen van de repo-pagina's van vandaag, niet uit het artikel. De lijst van 100 is één auteur zijn keuze. Er stond geen methode bij.
- **dcg:** releasedatum en vals-positieven zijn niet nagekeken. De README is maar voor de helft gelezen (de pagina is te lang).
- **Aanvulling 2026-12-04:** de sterren in de post van @Nazik2053 (bijvoorbeeld 92,5k voor de MCP memory server) gelden voor de hele `servers`-repo, niet voor de geheugenserver alleen. Bij memvid staat niets over telemetrie op de hoofdpagina; dat wil niet zeggen dat er geen is. Bij memU en supermemory heb ik de prijzen van de clouddiensten niet nagekeken. Niets geïnstalleerd of gedraaid. De `npx`-commando's uit de README's (claude-mem, `npx supermemory local`) heb ik niet uitgevoerd; de pakketnamen zijn van de repo-eigenaars zelf volgens hun README, maar niet apart op npm nagekeken.
