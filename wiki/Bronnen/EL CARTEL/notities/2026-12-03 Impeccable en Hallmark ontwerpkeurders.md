---
bron: https://github.com/pbakaus/impeccable ; https://github.com/Nutlope/hallmark
aanvulling: https://github.com/vercel-labs/agent-browser ; https://github.com/AgriciDaniel/claude-seo ; https://github.com/scrolltide/ai-studio-skill (03-12) ; https://github.com/vercel-labs/web-interface-guidelines ; https://github.com/heydamir/unslop (03-12, tweede aanvulling)
vondst: https://www.tiktok.com/@ai.gustas/video/7711435173358849302 ; https://www.tiktok.com/@system_ia/video/7712402662603509031 ; https://x.com/himanshubuildss/status/2128464434842747221 ; https://x.com/harishchouhan/status/2128521248196174301
datum: 2026-12-03
thema: AI-agents die schermen ontwerpen en zelf keuren (website, HUD, menu's)
soort: skills (ontwerpregels met een automatische controle)
licentie: Impeccable Apache-2.0 (Copyright 2025 Paul Bakaus); Hallmark MIT (foto's via Wikimedia met eigen licentie per foto); agent-browser Apache-2.0; Claude SEO MIT volgens de README-badge; Scrolltide-skill MIT, maar de meegeleverde builds "© Scrolltide" (niet herverdelen); Vercel Web Interface Guidelines MIT (de skill-verpakking in vercel-labs/agent-skills heeft geen licentie); unslop van heydamir CC BY 4.0
commercieel: ja (Scrolltide-builds alleen voor eigen sites en klantensites, niet als template doorverkopen; unslop met naamsvermelding)
tags: [el-cartel, bron]
---

# Impeccable en Hallmark: ontwerpskills die zichzelf keuren

## Wat het is
Twee TikToks (Gustas AI en SystemIA) noemen dezelfde skills om websites te maken "die niet naar AI ogen". Twee ervan zijn nieuw ten opzichte van de bestaande notities.

**Impeccable** (Paul Bakaus, Apache-2.0, ~121k sterren). Vertrok van Anthropics frontend-design-skill en werd een volledige set van 24 commando's:
- *Sturen:* `bolder`, `quieter`, `distill`, `colorize`, `typeset`, `layout`, `animate`, `delight`, `overdrive`.
- *Keuren:* `critique` (UX-oordeel met score) en `audit` (technisch rapport, bevindingen gerangschikt van P0 tot P3).
- *Afwerken:* `polish`, `harden`, `clarify`, `adapt`, `optimize`, `onboard`.
- **Het sterkste deel:** een vaste detector met 62 regels die typische AI-ontwerpkenmerken en fouten vindt (te krappe marges, overgeslagen kopniveaus, te klein lettertype, te weinig contrast), **zonder taalmodel en zonder API-sleutel**. Op broncode lopen alleen patroonregels; contrast en lettergrootte worden gemeten op een gerenderde pagina. Een hook scant elk UI-bestand dat de agent wijzigt.

**Hallmark** (Nutlope, gemaakt bij Together AI, MIT, ~66k sterren). Bouwt een pagina in vaste stappen:
1. Leest het project (lettertypes, kleuren, framework) en vraagt één keer om echt materiaal: foto's, schermbeelden, echte cijfers.
2. Biedt drie thema's aan uit een catalogus van vijftig, en bepaalt de lay-out vanuit de hoofdtaak van de pagina.
3. Bouwt eerst alleen de hero, rendert en keurt die, en dan de rest.
4. Controleert op acht schermbreedtes (`sloplint --render`), daarna keurt een subagent met verse context.

De poorten hebben drie niveaus:
- **Vloer** (blokkeert altijd): contrast, focus, reduced motion, **verzonnen feiten** en een kapotte gsm-weergave.
- **Reflex** (standaardgewoontes van een model, zoals een klein label boven elke titel, gespatieerde hoofdletters, één gekleurd woord in een kop, een e-mailveld onderaan elke pagina): mag, maar alleen met een opgeschreven reden.
- **Afwerking:** vakwerk dat nooit blokkeert.

**Uit dezelfde lijsten:**
- **Agent Browser** (Vercel Labs, Apache-2.0): een Rust-CLI waarmee een agent een pagina leest als toegankelijkheidsboom met verwijzingen (`@e1`) en erop klikt. Met binaire bestanden voor Windows. Een alternatief voor Playwright als een agent de echte app moet doorlopen.
- **Claude SEO** (AgriciDaniel, MIT volgens de README): SEO-audits in Claude Code, voor de website-business. Zie ook [[notities/2026-12-03 OpenSEO en Chatwoot voor de website-business]].
- Frontend Design en Chrome DevTools MCP staan al in eigen notities. De Figma-MCP sla ik over: Nathan werkt niet in Figma.

## Aanvulling 03-12: Scrolltide AI Studio-skill (scroll-sites)
Een X-post van @himanshubuildss ("de skill waarmee Claude zo bouwt, steel hem") wijst naar `scrolltide/ai-studio-skill` (464 sterren, 4 commits, organisatie Scrolltide). Gecontroleerd op GitHub:
- Een Claude-skill voor sites die bewegen als je scrolt: een film die met het scrollen meeloopt, lagen met parallax, lijnen die zichzelf tekenen. Er zit een `house-style.md` in (volgens de maker "gemeten op 317 builds"), patronen in gewoon JavaScript, prompts om werk over te dragen, en een script `scrollshot.mjs` dat met Playwright schermbeelden maakt.
- **De bruikbare lat is de keurstap:** schermbeelden op 0, 25, 50, 75 en 100 % van de scroll, op desktop én op gsm, dan fouten herstellen en pas dan opleveren. Bij een scroll-site is één schermbeeld bovenaan waardeloos; dit is de scroll-versie van Hallmarks acht schermbreedtes.
- **Let op, het is ook een verkoopkanaal.** De negen "gratis builds" zijn kopieën van betaalde templates onder "© Scrolltide" (eigen en klantensites mag, niet als template doorverkopen). Een betaalde Scrolltide-MCP (jaar- of levenslang plan) wordt automatisch gebruikt als hij gekoppeld is, en links dragen trackingcodes. Installeren via `/plugin marketplace add` en een Chromium-download draait code van de maker.
- Nut: voor de website-business en een eventuele trailerpagina van EL CARTEL, als werkwijze. Niet installeren; de keurstap zelf schrijven.

## Aanvulling 03-12 (2): Vercel Web Interface Guidelines en unslop
Een X-post van Harish Chouhan zet elf gratis repos tegen "generieke AI-websites" op een rij. Impeccable, Hallmark, Taste Skill, Emil Kowalski's skills en Frontend Design staan al in de vault. Nieuw en nagekeken:

**Vercel Web Interface Guidelines** (`vercel-labs/web-interface-guidelines`, MIT, ± 1.300 sterren, laatste push 5 oktober 2026). Een lange, concrete lijst regels voor webinterfaces, de meeste los van een framework, een deel voor React/Next.js. De regels zijn controleerbaar, bijvoorbeeld:
- focusringen met `:focus-visible`, niet `:focus`;
- klikvlakken minstens 24 px, op gsm 44 px;
- invoervelden op gsm minstens 16 px, anders zoomt iOS Safari in;
- zoomen nooit uitzetten, plakken nooit blokkeren;
- geen `transition: all`; alleen `transform` en `opacity` animeren; altijd een versie voor "verminderde beweging";
- een echt `…`-teken en een vaste spatie tussen getal en eenheid (`10 MB`).

De bijbehorende skill (`web-design-guidelines` in `vercel-labs/agent-skills`) keurt UI-code en geeft de fouten als `bestand:regel`. **Het goede idee zit in hoe de skill zijn regels laadt:** hij leest een meegeleverde kopie die vastligt op één commit, met een SHA-256, en haalt **niets** van het net tijdens het keuren. Bijwerken gebeurt met de hand. Dat is dezelfde les als [[notities/2026-12-03 Laat de doeltool keuren, versie vast in de prompt]]. Let op: de repo `vercel-labs/agent-skills` heeft volgens de GitHub-API **geen licentie**; de regels zelf zijn wel MIT.

**unslop** (`heydamir/unslop`, CC BY 4.0, ± 25.700 sterren, aangemaakt 29 oktober 2026). Niet te verwarren met Charles Liu's unslop ([[charles-skills]]). Werkt per scherm: eerst een lijst van wat er naar AI oogt (paarse verlopen, gloed, emoji als label, schreeuwerige tekst, ongelijke marges), dan een richting voorstellen vóór er iets verandert, dan vaste rondes in een vaste volgorde: marges, kleur, iconen, tekst, letters, lay-out, details, beeld, beweging. Is het scherm al goed, dan zegt hij dat. Er is **geen script dat keurt**; het zijn alleen instructies. Beeld maken via betaalde diensten (fal, Replicate, OpenAI, Higgsfield) is optioneel en hij vraagt vóór elke betaalde generatie. CC BY 4.0 betekent: naam van de maker en een link vermelden als je iets overneemt.

**Niet verder nagekeken** (alleen licentie en sterren via de API): Meng To's Skills (MIT, ± 9.000), UI UX Pro Max (MIT, ± 158.000), Unslop Anything (MIT, ± 2.600, ook voor mobiele apps), Uizze (MIT, 168). Ze beloven hetzelfde als wat hierboven staat.

## Waarom waardevol
- **Een script keurt, geen agent.** Impeccables detector is precies Nathans regel "wat een script kan, doet een script": 62 vaste regels die elke keer hetzelfde antwoord geven, zonder tokens.
- **Hallmarks vloer** zegt hetzelfde als Nathans regel 8 ("geen getal zonder bron", "ook op gsm-breedte") en maakt er blokkerende poorten van. "Verzonnen feiten blokkeren" is zeldzaam en waardevol voor klantensites.
- **Reflex met een reden** is een goede middenweg: een standaardpatroon mag, maar alleen bewust. Dat sluit aan op "noem de standaardpatronen die je vermijdt".
- **Vercels lijst** is de meest controleerbare van allemaal: bijna elke regel is met een script of een lint-regel na te gaan. Veel ervan gelden ook voor de menu's en instellingen van EL CARTEL als die in HTML staan (klikvlakken, focus, verminderde beweging).
- **unslops vaste volgorde** (eerst lijst, dan richting, dan rondes) is een bruikbaar keurprotocol, ook al is er geen script.
- Voor EL CARTEL gaat het om HUD, menu's, kaart en een eventuele trailerpagina; voor de website-business is het direct bruikbaar.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor elk scherm:** een vaste, script-gebaseerde controle (contrast, lettergrootte, marges, kopniveaus) op de gerenderde pagina, op meerdere breedtes, vóór een agent of mens keurt. Daarna één verse keurder.
- **Lat voor de vloer:** verzonnen feiten, onleesbaar contrast, geen focus, geen reduced motion en een kapotte gsm-weergave zijn altijd rood.
- **Lat voor scroll-pagina's:** schermbeelden op vijf scrollposities, desktop en gsm (Scrolltide).
- **Lat voor regels in een keurder:** de regelset ligt vast op een versie met een hash en wordt niet tijdens het keuren van het net gehaald (Vercel). Uitkomst als `bestand:regel`, zodat elke bevinding na te gaan is.
- Vercels lijst lezen en de regels die een script kan nagaan in de eigen UI-controle zetten (MIT, dus met bronvermelding mag dat). De skill-verpakking niet overnemen (geen licentie).
- Hallmark biedt drie thema's uit een catalogus; Nathan vraagt drie **echt verschillende** richtingen met een eigen plan. Een catalogusthema is zelf een standaard, dus niet als vervanging gebruiken. Hetzelfde geldt voor de Scrolltide-builds en hun "house style".
- **Let op bij Impeccable:** het haalt bij een nieuw ontwerp richtingen op van impeccable.style, stuurt anoniem telemetrie over welke richting gekozen werd, controleert dagelijks op updates en downloadt één keer een binair bestand naar `~/.impeccable/bin/`. Uitzetten kan met `DO_NOT_TRACK=1` of `"telemetry": false`. De README waarschuwt zelf: in Claude Code draaien geïnstalleerde hooks ook als commando's van het model geweigerd zijn. Eerst lezen, nooit ongezien in een autonome run.
- Niets geïnstalleerd.

## Links
- Impeccable: https://github.com/pbakaus/impeccable
- Hallmark: https://github.com/Nutlope/hallmark
- Agent Browser: https://github.com/vercel-labs/agent-browser
- Claude SEO: https://github.com/AgriciDaniel/claude-seo
- Scrolltide AI Studio-skill: https://github.com/scrolltide/ai-studio-skill
- Vercel Web Interface Guidelines: https://github.com/vercel-labs/web-interface-guidelines
- Vercel-skill web-design-guidelines: https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines
- unslop (heydamir): https://github.com/heydamir/unslop
- Meng To's Skills: https://github.com/MengTo/Skills ; UI UX Pro Max: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill ; Unslop Anything: https://github.com/erkamyaman/unslop-anything ; Uizze: https://github.com/uizze/uizze
- TikTok Gustas AI: https://www.tiktok.com/@ai.gustas/video/7711435173358849302
- TikTok SystemIA: https://www.tiktok.com/@system_ia/video/7712402662603509031
- X-post Scrolltide-skill: https://x.com/himanshubuildss/status/2128464434842747221
- X-post elf repos (Harish Chouhan): https://x.com/harishchouhan/status/2128521248196174301
- Verwant: [[notities/2026-12-03 Frontend Design en Code Review plugins]], [[notities/2026-12-03 Chrome DevTools MCP en dcg uit 100-repolijst]], [[charles-skills]], [[notities/2026-12-03 skill-creator en grilling uit vijf Claude-skills]], [[notities/2026-12-03 Webdesign met Claude taste-skill en 3D-site]]

## Foto's
![[kijkers/beelden/tt-7711435173358849302-1.jpg]]
![[kijkers/beelden/tt-7712402662603509031-1.jpg]]

## Onzeker
- Geen van beide gedraaid. Of de detector van Impeccable en `sloplint` van Hallmark ook iets zinnigs zeggen over een game-HUD op een canvas (en niet alleen over HTML), is niet getoond.
- Of Hallmark tijdens het draaien een dienst van Together AI aanroept, staat niet in de README; ik vond er geen aanwijzing voor, maar de code heb ik niet gelezen.
- Sterren zijn momentopnames en zeggen niets over kwaliteit. Bij unslop (bijna 26.000 sterren in een maand) en UI UX Pro Max (158.000) is dat extra waar.
- De licentie van Claude SEO komt van de README-badge en secundaire lijsten; het LICENSE-bestand heb ik niet geopend.
- De TikToks heb ik niet bekeken. De volgorde "bouwen, controleren, repareren" komt uit de melding van de kijker.
- Scrolltide: de licentietekst komt uit de README, het LICENSE-bestand zelf heb ik niet gezien. "317 builds" en "byte-identiek" zijn beweringen van de maker. De video in de X-post heb ik niet bekeken, dus of die site echt met deze skill gemaakt is, weet ik niet.
- Vercel: de volledige regellijst en het uitvoerformaat in `command.md` heb ik niet helemaal gelezen; de voorbeeldregels komen van de GitHub-pagina. Dat `agent-skills` geen licentie heeft, zegt de GitHub-API; een licentie in een submap heb ik niet gezocht.
- unslop: alleen de README gelezen, niet de skill zelf. Of hij tijdens het werk iets van het net haalt buiten wat de README noemt, weet ik niet.
