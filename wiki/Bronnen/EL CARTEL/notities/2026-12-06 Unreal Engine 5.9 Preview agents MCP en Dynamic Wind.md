---
bron: https://www.youtube.com/watch?v=vaBXevoYD4Y
aanvulling: https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-preview-release-notes, https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor, https://dev.epicgames.com/documentation/unreal-engine/dynamic-wind-for-nanite-foliage-in-unreal-engine, https://80.lv/articles/unreal-engine-5-9-preview-is-out-it-was-built-with-ai/
datum: 2026-12-06
thema: Unreal 5.9 en AI-agents in de editor
soort: officiële release notes en docs (Epic Games), samenvatting-video van Smart Poly (25-11-2026) als wegwijzer
licentie: Epic-docs en video alleen lezen/kijken; Unreal Engine valt onder Epic's EULA (niet nagelezen)
commercieel: n.v.t. (informatie; elke feature heeft een eigen status, zie Onzeker)
tags: [el-cartel, bron]
---

## Wat het is
Smart Poly zet in een video op een rij wat er nieuw is in Unreal Engine 5.9. Ik heb de video zelf niet kunnen openen (YouTube gaf geen tekst). Daarom heb ik elk punt gecontroleerd bij Epic zelf. Dit is de stand van 06-12-2026.

**5.9 is nog een Preview.** Eerste Preview op 09-11-2026, daarna Preview 2. De Preview-notes zeggen dat de volledige release later komt. Epic zegt zelf dat Preview-builds instabiel kunnen zijn.

Wat Epic bevestigt:
- **Unreal MCP start automatisch.** De docs (geschreven voor 5.9): "Auto-start is on by default, so the MCP server starts every time the editor launches", op `127.0.0.1:8000/mcp`. Handmatig kan nog met `ModelContextProtocol.StartServer`. In 5.8 was dat nog verplicht handmatig, zoals in Nathans eigen `PIPELINE.md`. Toolsets komen uit de plugin All Toolsets (actors, Blueprints, Widget Blueprints, materialen, MetaSounds, PCG, Niagara, Sequencer, profiling, automatiseringstests). Preview 2 zet All Toolsets standaard aan. Een Toolset Registry bepaalt welke toolsets agents mogen gebruiken.
- **Unreal Assistant** kan werk doorgeven aan een externe agent via een eigen commando. Een nieuwe toegangsinstelling (Ask, Read, Edit, Auto, Full) begrenst wat de Assistant zelf mag. Welke agents precies (Claude Code, Codex, Cursor) staat niet in de Epic-notes; die lijst komt uit nieuwsberichten en de video.
- **Fab-toolset:** zoeken op verkoper en meer filters (letterlijk in de notes). Een aparte "Fab-agent-API" vond ik niet bij Epic.
- **GraphDsl:** "a text-based language for authoring and editing graph assets". De notes noemen geen status. Dat Blueprint-graphs er als tekst mee gemaakt worden, is een logische lezing, geen letterlijke zin.
- **AnimGen:** de plugins UAF AnimGen en AnimGenOffline (AI-animatie, offline naar Sequencer) en een aparte Kimodo-plugin. De video zegt "Komodo"; bij Epic heet het **Kimodo**, het NVIDIA-model dat al in [[2026-12-05 Kimodo tekst-naar-beweging voor NPC-animaties (NVIDIA)]] staat.
- **Dynamic Wind voor Nanite-gebladerte:** botten van skeletplanten worden op de GPU gesimuleerd (geen vertexverschuiving in het materiaal). Twee bewegingen: langzaam zwaaien en snel trillen. Planten die alleen de globale wind voelen delen één simulatie; raakt een krachtcomponent of push-capsule ze, dan krijgen ze een eigen simulatie en keren daarna terug. Er is ook een lichtere, gestileerde modus.

## Waarom waardevol
- Het raakt direct Nathans keten (Unreal + MCP + agents). Wat er verandert: het handmatige startstuk en de configuratie van de MCP-server vallen weg, en Epic bouwt zelf een toegangsregeling voor agents. Dat sluit aan bij [[2026-12-03 Epic Unreal-plugin en Unreal MCP in de praktijk]].
- De Epic-docs zeggen letterlijk dat er geen authenticatielaag is: gebruik de server alleen op je eigen machine; elke extra toegestane origin vergroot het risico op DNS-rebinding; een ingepakt spel is niet alleen-lezen.
- Dynamic Wind is bruikbaar voor palmen en struiken op een tropisch eiland, mits de eisen kloppen (zie hieronder).

## Hoe te gebruiken (een lat, nooit namaken)
- Lat voor wat er mogelijk wordt, niet een reden om de bestaande 5.8-keten nu te vervangen. Een Preview raakt een werkende pipeline niet aan zonder een groene proef.
- Wil Nathan 5.9 Preview proberen, dan alleen in een wegwerpkopie (`git worktree`) van het project, met de schijfregels in het achterhoofd (een extra engine-installatie is groot; eerst vrije schijf meten). Dit is een voorstel, niets gedaan.
- Leg `C:\Dev\3D_PIPELINE\PIPELINE.md` naast deze notities en schrap de stappen die auto-start overbodig maakt, pas na een eigen proef.
- Dynamic Wind alleen proberen als lat voor wind in gebladerte: de eisen zijn Shader Model 6, Nanite Foliage (ook experimenteel) aan, winddata op de skeletmesh (uit Procedural Vegetation Editor, USD of JSON) en een Transform Provider op elke Instanced Skinned Mesh. Dat is veel opzet voor een eerste proef. Voor de three.js-versie van EL CARTEL blijft [[2026-12-04 Crysis plantenwind in de vertex-shader (GPU Gems 3)]] de lat.

## Links
- Video: https://www.youtube.com/watch?v=vaBXevoYD4Y (kanaal Smart Poly, https://www.youtube.com/@SmartPoly)
- Preview-notes: https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-preview-release-notes
- Unreal MCP (docs): https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor
- Dynamic Wind (docs): https://dev.epicgames.com/documentation/unreal-engine/dynamic-wind-for-nanite-foliage-in-unreal-engine
- Epic over 5.9 en agents (80.lv): https://80.lv/articles/unreal-engine-5-9-preview-is-out-it-was-built-with-ai/
- Verwant: [[2026-12-04 Catan-bord in UE5 met gratis assets]], [[2026-12-04 Claude bestuurt Unreal via Python, vijf valkuilen (Mr omi)]]

## Foto's
Geen beeld gemeld voor deze vondst.

## Onzeker
- **Statussen.** Epic zegt dat Unreal MCP (docs), Dynamic Wind (docs) en Nanite Foliage experimenteel zijn. In de Preview-notes staat geen status bij Assistant, GraphDsl, AnimGen en de Fab-toolset; nieuwsberichten noemen Assistant, Canvas en het webplatform experimenteel. Behandel alles als experimenteel.
- **"5.9 is met agents gebouwd"** is geen verzinsel van de maker: Epic zegt het zelf (80.lv: een handvol mensen met "fleets of agents" voor de AI-tooling uit de UE6-branch en het webplatform; de Preview in ongeveer een week; nog "cleaning up some of the agent-written code"). Het is wel Epics eigen verhaal, niet onafhankelijk gemeten.
- **Tegenstrijdig:** of de toolset-plugins in een nieuw project aan staan. De Preview-notes zeggen dat All Toolsets in Preview 2 standaard aan staat; één nieuwsbron zegt dat ze bij nieuwe projecten uit staan. Controleer in de gebruikte build.
- **Forumpost, niet officieel:** Dynamic Wind zou in 5.9 "feature complete" zijn. De docs zeggen nog experimenteel.
- Epic's notes noemen de ondersteunde agents niet; de lijst Claude Code, Codex, Cursor en OpenCode komt uit nieuwsberichten.
- De eerste fetch van de release-notes-URL gaf per ongeluk de 5.8-tekst terug; ik heb daarom de aparte Preview-pagina gebruikt. De 5.9-tekst is niet in zijn geheel gelezen.
- Niet gedraaid, niets geïnstalleerd, niet nagemeten (prestaties, kwaliteit van AnimGen, of Dynamic Wind op een Intel Iris Xe-laptop werkt).
