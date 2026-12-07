---
bron: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
vondst: https://x.com/imryven/status/2128624370528465063
datum: 2026-12-04
thema: werken met AI-agents (geheugen en kennisbank)
soort: lijst van 15 open repos voor een zelfonderhoudende kennisbank met Claude en Obsidian
licentie: claude-obsidian MIT; obsidian-second-brain MIT; karpathy-llm-wiki MIT; basic-memory AGPL-3.0; mem0 Apache-2.0; letta Apache-2.0; graphiti Apache-2.0; overige niet nagekeken
commercieel: de MIT- en Apache-repos ja; basic-memory AGPL (broncode delen als je het als dienst aanbiedt); de cloud van basic-memory is betaald
tags: [el-cartel, bron]
---

# Second-brain-repos naast AgenticOS

## Wat het is
Een X-post van @imryven noemt 15 open repos om notities te laten bijhouden door een AI. Er zijn drie groepen: een vault die zichzelf onderhoudt, geheugen voor agents, en zoeken met een graaf. Ik las de posttekst via de openbare spiegel fxtwitter. Het bijhorende X-artikel ("How to Build a Second Brain With Claude and Obsidian...") heb ik niet kunnen lezen; volgens de voorvertoning beschrijft het de mappen `raw/`, `wiki/` en `output/` met een `CLAUDE.md`.

**De bron achter bijna alles** is het "LLM Wiki"-idee van Karpathy (een gist): ruwe bronnen blijven onveranderd, de LLM schrijft en onderhoudt een wiki van gelinkte markdown-pagina's, en een schemabestand (`CLAUDE.md`) legt de regels vast. Er zijn drie bewerkingen: ingest, query en lint. Daarbij horen een `index.md` als inhoudstafel en een `log.md` waaraan je alleen toevoegt. **Dat is precies hoe Nathans eigen AgenticOS al werkt** (`raw\`, `wiki\`, `index.md`, `log.md`, `/wiki-brain ingest|query|lint`).

Bij de bron nagekeken:

| Repo | Wat het doet | Licentie | Opmerking |
|---|---|---|---|
| **claude-obsidian** (AgriciDaniel, 16,9k sterren) | Plugin voor Claude Code: `wiki`, `wiki-ingest`, `wiki-query`, `save`, `wiki-lint`, plus 15 skills en 3 agents. Bronnen gaan in `inbox/`. | MIT | **Op Windows alleen lezen:** voor alles wat in de vault schrijft, vraagt de README WSL. |
| **obsidian-second-brain** (eugeniughelbur, 5,6k sterren) | Skill met `/obsidian-save`, `/obsidian-ingest`, `/obsidian-find`, en vier geplande agents (ochtendbriefing, nachtelijke consolidatie, weekreview, vaultcontrole) | MIT | Er is een optionele achtergrondagent die draait met `--dangerously-skip-permissions` (standaard uit). Er is een aparte `WINDOWS.md`, en de setup wil `jq`. |
| **karpathy-llm-wiki** (Astro-Han, ~2,9k sterren) | Ingest, query en lint als één Agent Skill. Bij een ingest wordt de bron beoordeeld, en als er niets nieuws in zit, wordt ze alleen gelogd. | MIT | Een onofficiële uitwerking van de gist. 28 commits. |
| **basic-memory** (~4,8k sterren) | MCP-server: markdown-bestanden met een SQLite-index en semantisch zoeken, te openen in Obsidian | AGPL-3.0 | Lokaal en gratis. De cloud is optioneel en kost vanaf 19 dollar per maand. |
| **mem0** | Geheugenlaag voor agents | Apache-2.0 | Alleen de licentie nagekeken. |
| **letta** (voorheen MemGPT, 25,6k sterren) | Agents met een eigen geheugen die bijleren | Apache-2.0 | - |
| **graphiti** (Zep, 33,3k sterren) | Temporele kennisgraaf: een feit heeft een geldigheidsperiode. Verandert er iets, dan wordt het oude feit **ongeldig verklaard, niet gewist**, en elk feit wijst terug naar zijn bron. | Apache-2.0 | Vraagt een graafdatabase (Neo4j, FalkorDB, Neptune of het ingebouwde Relate) en standaard een OpenAI-sleutel. Kleine lokale modellen breken het schema soms. |

Niet nagekeken: obsidian-claude-pkm, second-brain-os, second-brain (NicholasSpisak), open-second-brain, hindsight, khoj, cognee en LightRAG. Die tellen niet als goedgekeurd.

## Waarom waardevol
- **Bevestiging, geen nieuws:** het patroon dat Nathan al gebruikt, is het patroon waar deze repos op gebouwd zijn. Er is geen reden om over te stappen.
- **Drie dingen die AgenticOS nog niet zo uitgesproken doet:**
  1. **Een ingest mag "niets nieuws" zeggen** (karpathy-llm-wiki): dan komt er alleen een logregel en geen nieuwe pagina. Dat voorkomt dubbels zoals de notities over dezelfde repolijsten.
  2. **Feiten met een geldigheidsperiode** (graphiti): een oude bewering wordt gemarkeerd als vervangen, met datum en bron, in plaats van overschreven. Dat past bij Nathans geheugenbestanden, waar regels zoals "gemeten op 04-09-2026" nu al met de hand gedateerd worden.
  3. **Een lint die tegenstrijdigheden zoekt** (de gist): niet alleen dode links en wezen, maar ook twee pagina's die elkaar tegenspreken. Een voorbeeld is de Hunyuan3D-licentie, die in de ene notitie als standaard staat en in de aanvulling als probleem.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor `/wiki-brain lint`:** zoekt hij ook naar tegenspraak tussen pagina's en naar verouderde beweringen, of alleen naar links? Vergelijk één keer met de lint-stap van karpathy-llm-wiki (MIT, lezen op GitHub).
- **Lat voor `/wiki-brain ingest`:** de uitkomst "niets nieuws, alleen gelogd" als geldige uitkomst toevoegen. Dat is dezelfde regel als "onbeslist is een geldig oordeel".
- **Lat voor geheugen:** het idee van graphiti (ongeldig verklaren met datum en bron, nooit stil overschrijven) kan als schrijfregel in markdown. Daar is geen graafdatabase voor nodig.
- **Niet installeren:** claude-obsidian schrijft op Windows niet zonder WSL. obsidian-second-brain kan agents laten draaien zonder toestemming per actie, wat botst met Nathans regels. graphiti vraagt een database en een betaalde API-sleutel. basic-memory is AGPL en zou naast AgenticOS een tweede geheugen vormen; één plek is beter.

## Links
- Karpathy, LLM Wiki (gist): https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- claude-obsidian: https://github.com/AgriciDaniel/claude-obsidian
- obsidian-second-brain: https://github.com/eugeniughelbur/obsidian-second-brain
- karpathy-llm-wiki: https://github.com/Astro-Han/karpathy-llm-wiki
- basic-memory: https://github.com/basicmachines-co/basic-memory
- mem0: https://github.com/mem0ai/mem0
- letta: https://github.com/letta-ai/letta
- graphiti: https://github.com/getzep/graphiti
- X-post: https://x.com/imryven/status/2128624370528465063
- Verwant: [[notities/2026-12-04 ECC agent-harness voor Claude Code]], [[notities/2026-12-03 Eerst open-source zoeken, sterren en onderhoud checken]]

## Foto's
![[kijkers/beelden/x-2128624370528465063.jpg]]
(Schermopname van de post van @imryven: het idee in drie stappen en het begin van de lijst met claude-obsidian. Geen resultaat of meting.)

## Onzeker
- De sterrenaantallen in de post zijn van de maker; waar ik ze zelf zag, staan ze hierboven. Sterren zeggen niets over kwaliteit.
- De licentie van mem0 komt uit de lijst van de organisatie op GitHub en uit zoekresultaten, niet uit het LICENSE-bestand zelf.
- Het X-artikel van @imryven heb ik niet gelezen, alleen de voorvertoning.
- Of de hooks van claude-obsidian automatisch draaien, staat niet op de hoofdpagina; de map `hooks` bestaat wel.
- Niets geïnstalleerd of gedraaid. De drie lessen hierboven zijn mijn eigen vergelijking met AgenticOS, niet gemeten.
