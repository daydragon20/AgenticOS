---
bron: https://github.com/obsidianmd/obsidian-skills ; https://github.com/Ar9av/obsidian-wiki (aangevuld 2026-12-03)
aanleiding: https://x.com/yurshevv/status/2128226433356927211 (Obsidian-CEO kepano en zijn repos) ; https://www.tiktok.com/@nicksaraev.daily/video/7709495264939183382 (vijf Obsidian-repos)
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: skills (officieel, Obsidian) en vault-werkwijze voor agents die de wiki schrijven; obsidian-wiki als community-raamwerk voor een door agents onderhouden wiki
licentie: obsidian-skills MIT; kepano-obsidian (vault-sjabloon) MIT; obsidian-wiki MIT; artikel stephango.com/vault geen open licentie (alleen lezen)
commercieel: ja (MIT)
tags: [el-cartel, bron]
---

## Wat het is
Een X-post zegt dat Obsidian-CEO Steph Ango (kepano) acht repos heeft gedeeld (samen ~82k sterren). Het cijfer klopt ongeveer, maar alleen omdat de som zes algemene Obsidian-repos meetelt: Importer, Web Clipper, JSON Canvas, Help, Sample Plugin en het thema Minimal. Voor Nathan tellen er twee: de skills en het vault-sjabloon.

**obsidian-skills** (`obsidianmd/obsidian-skills`, MIT, ~56k sterren, 111 commits). De link `kepano/obsidian-skills` uit de oudere lijst wijst naar dezelfde repo, die nu onder de officiële organisatie staat. Er zitten zeven skills in die de Agent Skills-standaard volgen:
- **obsidian-markdown:** wikilinks, embeds, callouts en properties juist schrijven.
- **obsidian-bases:** `.base`-bestanden. Dat zijn YAML-weergaven die notities filteren op tag of map en hun frontmatter als tabelkolommen tonen, met formules en samenvattingen.
- **json-canvas:** `.canvas`-bestanden.
- **obsidian-cli:** werkt via de officiële `obsidian`-CLI. Die vraagt een open Obsidian-app.
- **obsidian-headless:** synchroniseren en publiceren zonder de desktop-app.
- **defuddle:** maakt van een webpagina schone Markdown, om tokens te sparen.
- **knap:** sjablonen vullen vanuit JSON of CSV.

De CLI-skill heeft goede regels:
- hernoemen en verplaatsen via Obsidian, zodat de links mee veranderen;
- `delete` gaat naar de prullenbak;
- note-tekst is data, geen shell;
- de CLI geeft exit-code 0, ook als het mislukt. Lees dus de uitvoer voor je "gelukt" meldt.

**kepano-obsidian** (MIT, ~6,8k sterren) is zijn persoonlijke vault als sjabloon. De regels staan in zijn artikel "How I use Obsidian":
- weinig mappen en nooit genest;
- categorieën als property, niet als map;
- de eerste vermelding van iets altijd linken;
- datums overal als JJJJ-MM-DD;
- korte property-namen;
- een `list`-property als er later meer waarden kunnen komen;
- één sjabloon per categorie;
- een overzicht per categorie via Bases.

### Aanvulling 2026-12-03: obsidian-wiki (Ar9av), het "LLM Wiki"-patroon als raamwerk
Een TikTok (nicksaraev.daily) noemt vijf repos: kepano-obsidian, obsidian-skills, obsidian-wiki, Obsidian-Templates en obsidian-releases. De eerste twee staan hierboven. Het beeld van de video toont `Ar9av/obsidian-wiki`. Dat is de enige van de drie nieuwe die iets te maken heeft met agents die een wiki schrijven.

**obsidian-wiki** (`Ar9av/obsidian-wiki`, MIT, ~3,8k sterren, 379 forks, 453 commits). Het is een raamwerk waarmee een agent een Obsidian-vault opbouwt en onderhoudt uit je bronnen. Het gaat terug op Andrej Karpathy's gist "LLM Wiki". Die beschrijft drie lagen: ruwe bronnen die de agent leest en nooit wijzigt, een wiki die de agent schrijft, en een schema-bestand (CLAUDE.md of AGENTS.md) dat de werkwijze vastlegt. De operaties zijn ingest, query en lint. Karpathy legt ook `index.md` (inhoudelijke catalogus) en `log.md` (chronologisch, alleen aanvullen) vast.

Wat de repo daaraan toevoegt, volgens de README en de SECURITY-pagina:
- **39 skills als markdown-bestanden**, onder meer `/wiki-ingest`, `/wiki-query`, `/wiki-lint`, `/wiki-dedup` (dubbele pagina's samenvoegen), `/cross-linker` en `/wiki-status`. Ondersteunt Claude Code, Cursor, Codex, Windsurf en Gemini CLI, plus een MCP-server en een Claude Code-plugin.
- **Een manifest van verwerkte bronnen**, zodat een volgende run alleen het verschil verwerkt.
- **Elke bewering krijgt een label:** `extracted`, `^[inferred]` of `^[ambiguous]`. Tegenstrijdigheden worden gemarkeerd bij het samenvoegen.
- **Eén schrijver voor index en log**, met een slot en atomaire schrijfacties.
- **Een beveiligingsregel die precies bij Nathans regel past:** "ingestion is the one place where untrusted input meets your machine". Prompt-injectie via bronmateriaal, schrijven buiten de vault en geheimen in `log.md` tellen als kwetsbaarheid.
- De webviewer luistert alleen op 127.0.0.1.
- Recent onderhouden: laatste commit 2 december 2026, laatste release v2026.11.9 (27 november), eerste zichtbare release 27 oktober. Het project is dus jong.

## Waarom waardevol
- De AgenticOS-wiki is een Obsidian-vault, en agents (zoals deze bronnenjager) schrijven erin met wikilinks, embeds en frontmatter. Een skill die de Obsidian-syntaxis juist kent, vermindert kapotte links en embeds.
- **Bases raakt een echte zwakte.** De lijst in `EL CARTEL bronnen.md` telt meer dan 100 regels en wordt met de hand bijgehouden. Elke notitie heeft al frontmatter (thema, soort, licentie, commercieel, tags). Een `.base` kan daar automatisch een tabel van maken, ook gefilterd: bijvoorbeeld alle vondsten met `commercieel: ja`, of alles per thema. Een overzicht dat uit de notities zelf komt, kan niet uit de pas lopen.
- **"CLI geeft 0 ook bij een fout"** is precies Nathans regel "nooit een stille fout": nuttig om te weten voordat een agent de Obsidian-CLI gebruikt.
- **obsidian-wiki laat zien dat de wiki van Nathan al het Karpathy-patroon volgt** (`raw/` onveranderlijk, `wiki/` van de agent, CLAUDE.md als schema, `index.md`, `log.md`, een lint-opdracht). Het raamwerk is dus geen nieuwe weg, maar een vergelijkingsmaat. Wat erin zit en Nathans aanpak nog mist:
  - **Labels per bewering** (`extracted`, `inferred`, `ambiguous`) komen overeen met zijn regel "bestaat in code is niet werkt, schrijf ONBEVESTIGD". Nu staat dat los in de tekst van "Onzeker"; een vast label in de zin maakt het doorzoekbaar.
  - **Een manifest van verwerkte bronnen** zou voorkomen dat dezelfde vondst twee keer wordt beoordeeld, wat bij deze jacht al gebeurde ("al eerder beoordeeld").
  - **De Karpathy-gist zegt dat een `index.md` goed werkt tot ongeveer honderd bronnen.** `EL CARTEL bronnen.md` staat nu ruim boven de honderd regels. Dat is een aanwijzing, geen meting dat het al stuk is.

## Hoe te gebruiken
- De lat voor elke agent die in de wiki schrijft: geldige Obsidian-syntaxis, links die bestaan, en frontmatter met vaste, korte namen (een `list` waar meer waarden kunnen komen).
- Een proef die dat meet: open de vault en tel de onopgeloste links en de kapotte embeds vóór en na.
- Een `.base` naast `EL CARTEL bronnen.md` is een idee voor de regisseur. Het oude overzicht vervangt hij pas na een proef, en de handgeschreven lijst schrap je niet zonder Nathan te vragen.
- Neem kepano's regels als materiaal, niet als mal. Nathans wiki heeft al een eigen structuur.
- **Uit obsidian-wiki, als idee voor de regisseur:** een proef met een lintregel die kapotte links, pagina's zonder inkomende links en dubbele notities telt (de `/wiki-lint` en `/wiki-dedup` van het raamwerk zijn de maat, niet de code), en een vaste regel dat elke bewering in een notitie `bewezen`, `afgeleid` of `onzeker` heet. Niet het hele raamwerk overnemen: 39 skills die schrijfrechten in de vault krijgen, passen niet bij "één schrijver per werkboom" zonder eerst te lezen wat elke skill doet.
- Niets installeren vanuit deze notitie. `pip install obsidian-wiki` en de plugin zijn niet geprobeerd.

## Links
- obsidian-skills: https://github.com/obsidianmd/obsidian-skills
- Bases-skill: https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-bases
- CLI-skill: https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-cli
- Obsidian CLI-help: https://help.obsidian.md/cli
- Vault-sjabloon: https://github.com/kepano/kepano-obsidian
- Artikel: https://stephango.com/vault
- Aanleiding: https://x.com/yurshevv/status/2128226433356927211
- obsidian-wiki: https://github.com/Ar9av/obsidian-wiki
- obsidian-wiki, beveiliging: https://github.com/Ar9av/obsidian-wiki/blob/main/SECURITY.md
- obsidian-wiki, releases: https://github.com/Ar9av/obsidian-wiki/releases
- Karpathy, LLM Wiki (gist): https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- TikTok (vijf repos): https://www.tiktok.com/@nicksaraev.daily/video/7709495264939183382
- Verwant: [[notities/2026-12-03 Frontend Design en Code Review plugins]], [[notities/2026-12-03 skill-creator en grilling uit vijf Claude-skills]], [[notities/2026-12-03 Hindsight agentgeheugen en gedeeld geheugen]]

## Foto's
![[kijkers/beelden/tt-7709495264939183382-1.jpg]]
(Beeld uit de TikTok: het label `Ar9av/obsidian-wiki` boven een tekening van een blogpost die door een AI-agent wordt verwerkt. Het zegt alleen welke repo bedoeld is.)

## Onzeker
- **Versies en sterren:** de minimale Obsidian-versie voor de CLI en Bases staat niet in de skills. Welke versie Nathan heeft, is niet nagekeken. De sterren komen van de repo-pagina van vandaag, de getallen in de post zijn iets ouder.
- **Defuddle en knap:** van deze twee heb ik de eigen licentie en afhankelijkheden niet apart nagekeken.
- **Niet getest:** geen skill gedraaid. Of Bases goed werkt met de huidige frontmatter, is niet getest. De tags staan nu als `[el-cartel, bron]`, en kepano raadt meervoud aan. Dat is een stijlkeuze, geen fout.
- **De andere repos** van de post (Minimal, Importer, Web Clipper, JSON Canvas, Help, Sample Plugin) heb ik niet beoordeeld. Ze gaan over Obsidian zelf, niet over agentwerk.
- **obsidian-wiki:** niets gedraaid en geen skill gelezen, alleen de README, de SECURITY-pagina, de releaselijst en de commitlijst (alleen de eerste pagina's). De aantallen komen van de repo-pagina van vandaag. Of de labels en het manifest in de praktijk werken, is niet getest. Het project is minder dan twee maanden oud in de releases, dus de stabiliteit is onbekend. Waarom de beschrijving "zonder runtime en API-sleutels" klopt naast de `Ask`-functie die wel een model aanroept, heb ik niet uitgezocht.
- **Obsidian-Templates en obsidian-releases** uit de TikTok heb ik niet nagekeken; ze zijn niet voor agentwerk bedoeld voor zover ik kon zien (niet bevestigd).
- **De video zelf:** ik kon het transcript niet lezen. Alles over obsidian-wiki komt uit de repo, niet uit wat de maker in de video beweert.
