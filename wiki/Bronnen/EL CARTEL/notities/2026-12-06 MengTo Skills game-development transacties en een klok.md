---
bron: https://github.com/MengTo/Skills
aanvulling: https://x.com/MengTo/status/2129456210156126579 (post van Meng To, 06-12-2026, gelezen via api.fxtwitter.com), https://github.com/MengTo/Skills/tree/main/agent-skills/game-development
datum: 2026-12-06
thema: agent-skills voor game-bouw
soort: repo met agent-skills (SKILL.md-bestanden), 270 skills, waarvan 40 voor game-development
licentie: MIT (LICENSE gelezen, 2026, houder Meng To); de README zegt niets over aparte licenties voor assets, demo's en externe bronnen (Aura Assets, Unsplash)
commercieel: ja voor de tekst van de skills; assets en demo's: niet nagegaan, niet gebruiken
tags: [el-cartel, bron]
---

## Wat het is
Meng To (ontwerper, bekend van Design+Code en Aura) deelt in `MengTo/Skills` een bibliotheek van skills voor Claude Code, Codex en Cursor. Elke skill is een map met een `SKILL.md`. In de post laat hij een gezellige dorpsbouwer zien (landbouw, vissen, koken) en zegt "Sharing my game dev skills"; de drie skills in de post staan echt in de repo (`build-game-fishing`, `build-game-cooking`, `build-game-farming`). De video heb ik niet bekeken.

Gecontroleerd (GitHub API, 06-12-2026): 9.343 sterren, aangemaakt 03-02-2026, laatste push 05-12-2026, 21 open issues, niet gearchiveerd, MIT.

## Waarom waardevol
Ik heb vier skills gelezen. De meeste zijn **algemene werkwijzen zonder getallen** (`optimize-threejs-games`, `test-playable-web-games` en `build-game-inventory` zijn checklists: meet eerst, bepaal CPU of GPU, test een vaste speelroute). Daar zit weinig in dat niet al staat bij [[2026-12-02 threejs-game-skills]] of [[2026-12-03 CloudAI-X threejs-skills]].

Eén skill is concreet genoeg om te onthouden: `build-game-farming`. De technische ideeën daarin gelden ook voor EL CARTEL:
- **Eén klok en één bron van waarheid.** Mesh, aftelling, knop en planning lezen allemaal dezelfde opgeslagen voortgang; niets rekent zelf. Dat is hetzelfde principe als [[2026-12-03 MANIFEST skill één klok en manifest]].
- **Atomaire handelingen.** Een oogst reserveert eerst de cel, controleert bij aankomst opnieuw en markeert, crediteert en leegt in één wijziging. Een late werker zoekt een andere cel, nooit dubbel oogsten. Handmatig doen en door een NPC laten doen gebruiken hetzelfde commando.
- **Voorraad als transactie** (inventory-skill): valideer, bereken de volledige nieuwe staat, commit of weiger; verwijder niets voor de bestemming zeker is. Testlijst: volle inventaris, dubbele pickup, swap halverwege, opslaan en laden, migratie, reset.
- **Half-open tijdvensters** en herhaalbare cycli, deterministisch per cel zodat alles na herladen gelijk is.

## Hoe te gebruiken (een lat, nooit namaken)
- Geen installatie nodig: de README noemt zelf nog geen vaste installatiemanier. Lees alleen de twee ideeën hierboven als lat voor het vrachtsysteem van EL CARTEL: een vrachtopdracht aannemen of een lading laden is een atomaire handeling met reservering. Test dat met "twee spelers/NPC's pakken dezelfde lading" en "opslaan midden in de handeling".
- Keur het eigen vrachtsysteem tegen die testlijst, niet tegen het landbouwvoorbeeld. De getallen in de skill (42 s, 55 s, 25 % water) zijn voorbeelden.
- Een skill nooit zomaar in `.claude` zetten: laat eerst een scanner of een verse sonnet-agent de map lezen (zie [[2026-12-03 NVIDIA SkillSpector skill-scanner]]). Deze repo bevat `scripts/`-mappen die ik niet gelezen heb.

## Links
- Repo: https://github.com/MengTo/Skills
- Game-skills: https://github.com/MengTo/Skills/tree/main/agent-skills/game-development
- Farming: https://github.com/MengTo/Skills/blob/main/agent-skills/game-development/build-game-farming/SKILL.md
- Post: https://x.com/MengTo/status/2129456210156126579
- Verwant: [[2026-12-03 Blender Skills 94 skills voor Blender]], [[2026-12-03 Anthropic wanneer meerdere agents]]

## Foto's
Geen beeld gemeld voor deze vondst.

## Onzeker
- Er is geen testbewijs dat de skills een betere game opleveren; de post toont alleen een demo.
- Niet gelezen: de andere 36 game-skills (vissen, koken, `create-game-vfx`, `image-to-rigged-character`, `tune-enemy-ai` en de rest) en alle `scripts/`.
- "Astra 6.2" (het spel in de video) is zijn eigen product; ik heb niet gecontroleerd of het bestaat of speelbaar is. De grootte van de demo is zijn bewering.
- `farming.mjs` en `farming.test.mjs`, waar de skill naar verwijst, zaten niet in wat ik kon lezen.
- Skills van deze omvang (270) zijn een groot oppervlak om blind te vertrouwen; één auteur, 21 open issues.
