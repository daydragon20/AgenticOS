---
bron: https://github.com/anthropics/skills/tree/main/skills/frontend-design ; https://github.com/anthropics/claude-plugins-official/tree/main/plugins/code-review ; https://github.com/emilkowalski/skills (aanvulling)
aanleiding: https://x.com/yurshevv/status/2115880049379364982 ("10 Claude Code plugins I'd install on day one") ; https://x.com/samuelbushii/status/2128508141612519484 (vijf skills tegen de AI-look, aanvulling)
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: plugins (officieel, Anthropic): ontwerpregels en een reviewlus; aanvulling: animatieregels voor interfaces (Emil Kowalski)
licentie: frontend-design Apache-2.0 (LICENSE.txt in de map); code-review Apache-2.0 (LICENSE in de pluginmap); emilkowalski/skills MIT (repopagina)
commercieel: ja (Apache-2.0, MIT)
tags: [el-cartel, bron]
---

## Wat het is
Een X-post noemt tien plugins uit Anthropics plugin-directory. Superpowers, Skill Creator en Playwright staan al in de notities. Obsidian Skills staat apart in [[notities/2026-12-03 obsidian-skills en kepano vault-regels]]. Twee van de overige zijn nieuw en nuttig.

**Frontend Design** (`anthropics/skills`). Een skill die de agent eerst laat ontwerpen en pas daarna laat coderen:
- **Eerst bepalen:** het onderwerp, het publiek en de hoofdtaak van het scherm.
- **Een kort plan:** 4 à 6 basiskleuren, de rollen van de letters, een lay-out als ASCII-schets en een paar principes. Dat plan wordt eerst tegen de brief gelegd, en wat generiek is, wordt herschreven.
- **Durf op één plek:** één opvallend element, de rest rustig.
- **Weinig beweging:** één georkestreerd moment, liever dan overal effecten.
- **Een vloer:** werkt op gsm, toetsenbordfocus zichtbaar, reduced motion gerespecteerd, genoeg contrast.
- **Bijhouden wat al geprobeerd is,** zodat een volgende ronde niet hetzelfde maakt.

Het sterkste deel is een lijst van standaardpatronen die je moet vermijden, met concrete waarden:
- crèmekleurige achtergrond (rond #F4F1EA) met een serif-titel en een terracotta-accent (rond #D97757);
- bijna-zwart met één zuurgroen accent;
- getinte bijna-zwarten (#0B0B0B, #111) waar gewoon zwart volstaat;
- identieke afgeronde kaarten met dezelfde zachte schaduw;
- labels in kapitalen met spatiëring;
- "→" op elke knop;
- nummering 01/02/03 zonder dat er een echte volgorde is;
- fade-and-slide-up op elke sectie.

**Code Review** (`claude-plugins-official`, auteur Boris Cherny). `/code-review` keurt een pull request in stappen:
1. Is de PR het keuren waard? (niet gesloten, geen draft, nog niet gekeurd)
2. De relevante CLAUDE.md-bestanden verzamelen.
3. Een samenvatting van de wijziging.
4. Vier keurders tegelijk: twee op naleving van CLAUDE.md, twee op bugs.
5. Elke gevonden fout wordt daarna door een aparte subagent gecontroleerd. Wat die niet bevestigt, valt weg.

Bewust uitgesloten: fouten die al bestonden, muggenzifterij, wat een linter vangt, en algemene kwaliteitskritiek (tenzij CLAUDE.md erover gaat). Een CLAUDE.md-overtreding telt alleen als de regel het probleem letterlijk noemt. Zonder vlag gaat de uitvoer naar de terminal. Met `--comment` komt ze via `gh` als commentaar op de PR.

## Waarom waardevol
- **Frontend Design** is bijna woord voor woord Nathans regel 8: "noem de standaardpatronen die je vermijdt; 'geen AI-look' alleen ruilt de ene standaard in voor de andere" en "elke richting begint met een plan (kleuren in hex, lettertype, lay-out)". Voor EL CARTEL gaat het om de HUD, de menu's, het pauzescherm, de kaart en een eventuele website of trailerpagina. De lijst geeft een keurder iets concreets om op af te vinken.
- **Code Review** is een uitgewerkt voorbeeld van "elke bevinding wordt apart bevestigd voordat ze telt". Dat is dezelfde reflex als Nathans "controleer elke bewering met grep of een proef". En het regelt hoe je vals alarm wegfiltert, iets wat Nathans keurders nu niet expliciet doen.

## Hoe te gebruiken
- **Frontend Design als lat:** een UI-richting voor EL CARTEL is pas klaar als ze een plan met hex-kleuren heeft, één bewust opvallend element, en een check tegen de lijst met standaardpatronen hierboven. Daarbij komt Nathans eigen eis van drie echt verschillende richtingen; de skill zelf vraagt maar één richting.
- **Code Review als lat voor een eigen keurstap:** één samenvatting, keurders per soort fout, elke bevinding apart bevestigd, en dezelfde uitsluitlijst. Pas het model aan Nathans regel aan: de plugin keurt bugs en bevestigt bevindingen op Opus, maar bij Nathan gebeurt keuren op Sonnet, en op een ander model dan de bouwer. Ze heeft ook een GitHub-remote en een ingelogde `gh` nodig. Dat is geen blinde keuring, want ze leest bewust git blame en de geschiedenis. Een blinde keurder moet dat net níet zien.
- Niets installeren vanuit deze notitie.

**Afgewezen uit dezelfde lijst**
- **Context7** (MCP-code MIT, backend privé): bij elke vraag gaat de zoekvraag naar een gesloten dienst, en over bewaring staat niets in de README. Voor three.js staan de bron en de types van de juiste versie al lokaal in `node_modules`, en de modelfouten per versie staan in [[notities/2026-12-03 CloudAI-X threejs-skills]].
- **Code Simplifier:** opruimen zonder gedrag te veranderen. Dat is gewoon refactoren met tests, en het voegt niets toe aan Nathans poorten.
- **GitHub MCP:** `gh` op de commandolijn doet hetzelfde, en Nathans regel zegt CLI boven MCP.
- **Claude-Mem:** zie [[notities/2026-12-03 Chrome DevTools MCP en dcg uit 100-repolijst]].

## Aanvulling 03-12: vijf skills tegen de AI-look, en wat daar goed uit blijft (Emil Kowalski)
Een X-post van @samuelbushii noemt vijf skills tegen "AI-slop" in vibe-gecodeerde interfaces: Uizze, UI UX Pro Max, Impeccable, Emil Kowalski's skills en Remotion Skills. De post zegt zelf bijna niets over wat ze doen (alleen bij Uizze), dus het oordeel hieronder komt uit de bronnen zelf.

**Goedgekeurd: Emil Kowalski's skills** (`emilkowalski/skills`, MIT, 62,4k sterren, 73 commits bij het bezoek). Twintig skills over animatie en interfacegevoel, gemaakt door een ontwerper-ontwikkelaar die zegt dat hij ze met Anthropics skill-creator maakte. Ik las alleen de hoofdskill `emil-design-eng` helemaal; de andere heb ik op naam en omschrijving gezien: `animate`, `review-animations`, `improve-animations`, `find-animation-opportunities`, `remove-animations`, `choreograph`, `animation-performance`, `animation-vocabulary`, `apple-design`, `gestures`, `prototype` (meerdere versies van een UI-onderdeel), `break-ui` (testen met slechtste-geval-gegevens), `fix-layout-shift` en `learn-taste` (corrigeert ontwerp om tot regels in een `DESIGN.md`).

De regels in `emil-design-eng`, concreet:
- **Easing:** kies eigen bochten, want de ingebouwde zijn te zwak (sterk ease-out `cubic-bezier(0.23, 1, 0.32, 1)`). In- en uitgaande elementen ease-out; ease-in nooit voor interface-animatie. Een agent kiest volgens de README vaak ease-in voor een binnenkomst, wat verkeerd voelt.
- **Duur:** drukknop 100 tot 160 ms, tooltip 125 tot 200 ms, dropdown 150 tot 250 ms, modaal of lade 200 tot 500 ms; verder alles onder 300 ms. Uitgaan sneller dan binnenkomen (bijvoorbeeld 250 ms erin, 200 ms eruit). Vertraging tussen lijstitems 30 tot 80 ms.
- **Druk op een knop:** `scale(0.97)` (bereik 0,95 tot 0,98), niet vanaf `scale(0)` beginnen maar vanaf ongeveer 0,95 met doorzichtigheid 0.
- **Hoe vaak:** wat de speler honderd keer per dag doet, krijgt geen animatie; wat tientallen keren, weinig of niets; af en toe (modalen) gewone animatie; zeldzaam of eerste keer (onboarding, feest) mag vreugde. Acties vanaf het toetsenbord nooit animeren.
- **Reduced motion:** opaciteit en kleur mogen blijven, beweging en positie niet.
- **Prestatie:** alleen `transform` en `opacity` animeren, CSS-overgangen boven keyframes bij onderbreekbare interface, blur onder 20 px, niet een CSS-variabele op een ouder bijwerken tijdens veel updates.

**Waarom bruikbaar voor EL CARTEL.** De HUD, het menu, de kaart en het pauzescherm liggen als gewone webpagina-onderdelen over het three.js-canvas, en daar gelden deze regels. De regel "hoe vaak" is de meest bruikbare: een ding dat de speler elke minuut opent (inventaris, kaart, voertuigwissel) mag niet traag zijn. De duurtabel is een meetbare keurlat in plaats van "voelt vloeiend". Dat sluit aan bij les 2 en 3 uit de playbook in [[notities/2026-12-03 Remotion Skills en animatierepo-lijsten]] (getallen in plaats van bijvoeglijke naamwoorden). Let op: dit gaat over CSS- en webinterface, niet over camera- of in-canvasbeweging.

**Hoe te gebruiken (een lat, nooit namaken).** Neem de tabel hierboven en meet de bestaande menu-animaties van EL CARTEL (duur, easing, hoe vaak de speler ze ziet). Wat afwijkt, wordt herzien of bewust bewaard met een reden. Niets installeren; de `SKILL.md` lezen volstaat. Wil Nathan de skills ooit gebruiken: alleen `emil-design-eng` in één proefscherm, met zijn OK, en blind vergeleken met een versie zonder.

**Afgewezen uit dezelfde post**
- **Uizze** (uizze.com): een betaalde dienst met een "levenslang"-aankoop en een eigen "UI Design MCP", zonder prijs of licentie op de pagina. Geen open repo; alleen de bewering van de maker. Geen bron voor Nathans doel.
- **UI UX Pro Max** (nextlevelbuilder, MIT volgens de bestaande notitie): is al beoordeeld en afgewezen in [[notities/2026-12-03 skill-creator en grilling uit vijf Claude-skills]]; een databank met kant-en-klare stijlen duwt naar de standaard. De repo-URL gaf bij deze controle 404; wat daar nu staat, is niet gecontroleerd.
- **Impeccable** (al beoordeeld): [[notities/2026-12-03 Impeccable en Hallmark ontwerpkeurders]]. **Remotion Skills:** zie [[notities/2026-12-03 Remotion Skills en animatierepo-lijsten]].

## Links
- Frontend Design SKILL.md: https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md
- Code Review: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/code-review
- Commandobestand: https://github.com/anthropics/claude-plugins-official/blob/main/plugins/code-review/commands/code-review.md
- Context7: https://github.com/upstash/context7
- Aanleiding: https://x.com/yurshevv/status/2115880049379364982
- Emil Kowalski's skills: https://github.com/emilkowalski/skills
- `emil-design-eng` SKILL.md: https://github.com/emilkowalski/skills/blob/main/skills/emil-design-eng/SKILL.md
- Aanleiding aanvulling: https://x.com/samuelbushii/status/2128508141612519484
- Uizze: https://uizze.com
- Verwant: [[notities/2026-12-03 Superpowers werkwijze-plugin]], [[notities/2026-12-03 skill-creator en grilling uit vijf Claude-skills]], [[notities/2026-12-03 claude-code-setup automatisering-advies]]

## Foto's
Geen.

## Onzeker
- **Twee versies van Code Review:** de README beschrijft een betrouwbaarheidsscore van 0 tot 100 met een drempel van 80. Het huidige commandobestand gebruikt in plaats daarvan een bevestiging door een subagent, zonder getal. Ik ga uit van het commandobestand.
- **Installcijfers:** de cijfers in de post (Frontend Design ~1,13 miljoen, Code Review ~439k) heb ik niet nagekeken. Ze zeggen ook niets over kwaliteit.
- **Niet getest:** geen van beide gedraaid. Of Frontend Design ook iets doet voor een game-HUD (en niet alleen voor webpagina's), is niet getoond. De skill is op websites geschreven.
- **Emil Kowalski:** de getallen (sterren, 20 skills) komen van één bezoek op 3 december 2026; de datum van de laatste commit stond niet op de pagina. De regels zijn de voorkeur van één maker, geen gemeten waarheid; "onder 300 ms" is zijn gevoel, niet een proef met spelers. De overige 19 skills las ik niet. Er is verwarring over de installnaam: zijn eigen site en sommige registers noemen `emilkowalski/skill` (enkelvoud), de GitHub-repo heet `emilkowalski/skills`. Niets gedraaid.
- De post van @samuelbushii beschrijft de skills zelf nauwelijks; de video erbij (14 seconden) heb ik niet gezien.
- **Uizze:** wat het kost en of het open is, staat niet op de pagina; mijn oordeel rust op wat zichtbaar was (een aankoopknop en een gratis promptbouwer).
