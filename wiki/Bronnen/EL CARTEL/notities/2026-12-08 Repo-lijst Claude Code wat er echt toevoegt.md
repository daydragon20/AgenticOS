---
bron: https://x.com/kobaHUB/status/2129932692267438559
datum: 2026-12-08
thema: hulpmiddelen rond Claude Code voor een solo builder met agents (lijst "25 GitHub-repos")
soort: lijst van repos; per repo gecontroleerd op de GitHub-pagina
licentie: per repo, zie tabel (MIT, GPL-3.0, AGPL-3.0)
commercieel: de MIT-repos ja; Serena (GPL) en Claude Squad (AGPL) alleen als gereedschap, nooit in eigen product opnemen
tags: [el-cartel, bron]
---

# Repo-lijst: wat voegt echt iets toe voor Nathan

## Wat het is
Een post met 25 repos. Superpowers, Context7, Claude-Mem en Playwright MCP zijn al gedekt. De post zelf kon ik niet openen (toegang geweigerd); ik heb de acht nieuwe repos op hun eigen GitHub-pagina bekeken. Sterren zijn de stand op de pagina op 8 december en zeggen niets over kwaliteit.

| Repo | Licentie | Sterren | Oordeel |
|---|---|---|---|
| github/spec-kit | MIT | ± 154k | lat, niet installeren |
| ryoppippi/ccusage | MIT | ± 19,8k | bruikbaar |
| sirmalloc/ccstatusline | MIT | ± 13,8k | klein nut |
| nizos/tdd-guard (opvolger Probity) | MIT (Probity niet gezien) | 2,4k | bekijken |
| oraios/serena | GPL-3.0 (SolidLSP MIT) | ± 32k | nu niet |
| smtg-ai/claude-squad | AGPL-3.0 | 8,9k | afgewezen |
| musistudio/claude-code-router | MIT | 38,5k | afgewezen |
| ruvnet/ruflo | MIT | 83,1k | afgewezen (hype) |

## Waarom waardevol (de besten)
- **ccusage** leest het lokale gebruik van agents en toont dag-, week-, maand- en sessie-overzichten met kosten in dollar, zonder installatie (`npx ccusage@latest`). Het past op Nathans regel dat kosten en weekbudget getoond worden. De kosten zijn een schatting uit tokens en prijsgegevens, geen rekening. Er gaat hooguit één ping per dag naar buiten (versie, besturingssysteem, cpu, eerste commando, een willekeurig installatie-id; geen agentlogs); uit met `DO_NOT_TRACK=1` of `--offline`. Of het Nathans configuratiemap `C:\Dev\ECLIPSE_SECRETS\fable-config` vindt, is niet nagekeken: de README noemt `CLAUDE_CONFIG_DIR` niet, wel "custom paths".
- **ccstatusline** zet model, git-tak, tokens, context, kosten en weekgebruik in de statusregel. Handig om de grens van ± 300k context te zien. Windows heeft een eigen handleiding (`docs/WINDOWS.md`). Het schrijft zijn instellingen naar `~/.config/ccstatusline/settings.json`; of dat met Nathans aparte configuratiemap samengaat, is niet nagekeken.
- **TDD Guard** blokkeert (met een hook) dat de agent code schrijft zonder falende test of te veel implementeert. Dat is een "nooit"-regel in een hook, zoals zijn werkregels het willen. Maar: de repo heeft zelf een document over het versterken tegen omzeilen, dus het is een hek en geen bewijs. De auteur zegt dat het is doorontwikkeld tot **Probity** (voor Claude Code, Codex en Copilot CLI; 262 sterren; licentie niet gezien) en raadt dat aan voor nieuwe projecten. Vereist Node 22+ en een testframework (Vitest, Jest, pytest, enzovoort).
- **Spec Kit** is een proces: grondwet, specificatie, plan, taken, uitvoeren, en een "converge"-lus tot het resultaat "Converged" is. Het botst op één punt met Nathans regel dat een brief nooit het hoe voorschrijft (plan en taken zijn het hoe). Wel nuttig als lat: de "grondwet" is een projectbestand met principes, en de convergentielus lijkt op "stop pas na twee rondes zonder winst". Python 3.11+ en uv nodig; de catalogus van community-onderdelen is niet gecontroleerd, lees eerst de bron.

## Waarom niet de rest
- **Serena** (symbolen zoeken en bewerken via taalservers, als MCP): de README zegt zelf dat Claude Code de basistools standaard niet gebruikt omdat het harnas al zoeken en bestandstools heeft. Hernoemen kan met de taalserver, verplaatsen en opruimen alleen met een betaalde JetBrains-plugin. Eerst meten of een grote codebase (ECLIPSE) echt tokens verspilt; nu geen toevoeging.
- **Claude Squad** vraagt tmux en gh (geen vermelding van Windows), is AGPL-3.0, en doet wat Nathan al heeft: werkbomen per agent. Claude Code heeft inmiddels ook een eigen weergave voor meerdere agents en dynamic workflows (zie [[notities/2026-12-08 Claude Code dynamic workflows fan-out en tegenspraak]]).
- **Claude Code Router** stuurt verzoeken naar andere aanbieders met sleutelpools, kan browser-automatisering gebruiken en inloggegevens uit Chrome importeren. Dat past niet bij zijn regels over eigen accounts en niets van hem naar externe diensten. Zijn model-indeling (opus, sonnet, haiku) heeft het ook niet nodig.
- **Ruflo** is een reeks beweringen zonder bewijs: "98 agents" en "100+", sub-milliseconde-geheugen, 89 procent routing en een "1,3 tot 1953 keer"-vergelijking met een extern bestand dat ik niet kon openen, plus reclame voor betaalde producten. Alleen hype.

## Hoe te gebruiken (een lat, nooit namaken)
- Eerst ccusage bekijken (na Nathans OK, `npx` is een installatie) om het weekbudget te meten. Daarna eventueel ccstatusline.
- Voor keuren: de werking van TDD Guard of Probity lezen als lat voor een eigen hook; niet overnemen zonder dat een test het omzeilen vangt.
- Spec Kit alleen lezen.

## Links
- https://github.com/github/spec-kit
- https://github.com/ryoppippi/ccusage
- https://github.com/sirmalloc/ccstatusline
- https://github.com/nizos/tdd-guard en https://github.com/nizos (Probity)
- https://github.com/oraios/serena
- https://github.com/smtg-ai/claude-squad
- https://github.com/musistudio/claude-code-router
- https://github.com/ruvnet/ruflo
- Lijst: https://x.com/kobaHUB/status/2129932692267438559

## Foto's
Geen.

## Onzeker
- De lijstpost niet gelezen; beweringen uit de post zelf zijn dus niet bekeken, alleen de repos.
- Windows-ondersteuning van ccusage, Serena en Claude Squad staat niet op de pagina's; niet getest.
- Van alle repos is niets geïnstalleerd of gedraaid. Releases en versies waren op de pagina's meestal niet te zien.
