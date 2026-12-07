---
bron: https://github.com/every-app/open-seo
aanvulling: https://github.com/chatwoot/chatwoot; https://github.com/OpenWhispr/openwhispr; https://github.com/debpalash/VoiceStudio (vondst Instagram @nick_saraev, 2026-12-03)
vondst: https://www.tiktok.com/@theromanknox/video/7708048476264860961; https://www.instagram.com/nick_saraev/reel/DfeW3F8PIsk/
datum: 2026-12-03
thema: website-business en agentwerk (geen EL CARTEL-gameplay)
soort: open-source tools (twee goedgekeurd plus één optie, uit een lijst van negen)
licentie: OpenSEO MIT; Chatwoot MIT behalve de map enterprise/ (eigen licentie); OpenWhispr MIT; VoiceStudio AGPL-3.0
commercieel: ja (code); OpenSEO-data via DataForSEO kost geld per verzoek
tags: [el-cartel, bron]
---

## Wat het is
Een TikTok van Roman Knox ("Found on GitHub", 35k likes) geeft negen open-source vervangers voor betaalde tools: Open Higgsfield, VoiceStudio, OpenSEO, AppFlowy, OpenWhispr, OpenProject, Cal.diy, Chatwoot en Cap. Ik heb ze per repo nagekeken. Voor Nathans werk (game, video, website-business) zijn er twee echt bruikbaar, plus één optie.

**Goedgekeurd**
- **OpenSEO** (every-app/open-seo, MIT, ~29,5k sterren). Een open vervanger voor Semrush en Ahrefs: zoekwoordonderzoek, posities volgen, concurrenten, backlinks, site-audits en "AI visibility". Het heeft een **MCP-server voor Claude Code** en eigen Agent Skills. De data komt van **DataForSEO, en dat kost geld per verzoek**. Zelf hosten kan met Docker of in een eigen Cloudflare-account. De gehoste versie kost $10 per maand plus 28 % opslag op de DataForSEO-kosten.
- **Chatwoot** (chatwoot/chatwoot, MIT Expat, behalve `enterprise/`, dat een eigen licentie heeft). Een klantenservice-inbox met een chatwidget voor websites, zelf te hosten zonder prijs per medewerker. Minimum: 2 cores, 4 GB RAM, 20 GB SSD. Voor productie: PostgreSQL, Redis en een reverse proxy.

**Optie, voor Nathans eigen werk**
- **OpenWhispr** (MIT, ~12,6k sterren). Dicteren met een sneltoets, en de tekst komt op de plek van de cursor. Het werkt lokaal (Whisper, Parakeet en andere) op Windows. Er is ook een cloudlaag met een gratis limiet en betaalde plannen.

**Afgewezen**
- **Open Higgsfield**: er zijn meerdere repo's met die naam. De bekendste (Anil-matcha) is MIT, maar is alleen een schil rond de betaalde API van Muapi.ai. Een andere heeft geen licentie. Geen gratis beeldgeneratie dus, en Nathan heeft al betaalde beeldroutes.
- **Cal.diy**: MIT-fork van Cal.com (april 2026) zonder teams en workflows. De eigen README raadt hem aan voor **persoonlijk gebruik, niet voor productie**, dus niet voor klanten.
- **Cap**: grotendeels AGPLv3. Een Loom-vervanger voor schermopnames. Nathan maakt video met Remotion, dus het voegt weinig toe.
- **AppFlowy en OpenProject**: Nathan heeft Obsidian en zijn wiki al. VoiceStudio: zie de aanvulling hieronder.

## Aanvulling 2026-12-03: tweede lijst (Nick Saraev, Instagram)
Een reel van Nick Saraev noemt "5 gratis GitHub-repos", waaronder OpenCode, VoiceStudio, OpenSEO en OpenBot. OpenSEO staat hierboven al. De andere drie:
- **VoiceStudio** (`debpalash/VoiceStudio`, heet nu OmniVoice Studio, **AGPL-3.0**, ~9,9k sterren). Lokaal stemmen klonen, stemontwerp, nasynchronisatie, transcriptie en luisterboeken, met een lokale API en MCP. Let op: de AGPL geldt voor de software. De voorwaarden van de modellen, stemmen en uitvoer staan daar los van en moeten apart nagekeken worden voor commercieel gebruik. Eén praktijktest vond dat de standaard-kloon vervormd en slecht verstaanbaar klonk. Mogelijk interessant voor JARVIS of voor stemmen in video's, naast de Fish Audio-test. Een stem klonen van een echt persoon mag alleen met diens toestemming.
- **OpenCode**: een open coding-agent zoals Claude Code. Nathan werkt met Claude Code, dus het voegt niets toe. Afgewezen.
- **OpenBot**: als "platform om agents op je eigen infrastructuur te draaien" beschreven, maar ik vond geen eenduidige repo. Er bestaat ook een ouder project met die naam voor robots op een smartphone. Afgewezen tot de juiste repo bekend is.

## Waarom waardevol
- **OpenSEO** past bij de website-business: een SEO-check voor een klantsite die een agent via MCP zelf kan doen, als rapport of als lead-argument in een n8n-flow. Het is goedkoper dan een Semrush-abonnement van $139 per maand, maar niet gratis.
- **Chatwoot** is een dienst die Nathan klanten kan aanbieden: een chatwidget op hun site, met de inbox op een eigen server. De kern is MIT, dus commercieel gebruik mag.
- **OpenWhispr** sluit aan bij "Nathan dicteert kort": lokaal dicteren in Claude Code zonder abonnement.

## Hoe te gebruiken
Als lat bij een keuze, niet om na te bouwen:
- OpenSEO: eerst de prijs van DataForSEO per audit uitrekenen en aan Nathan tonen (geld is een poort). Daarna één proefaudit op Nathans eigen site, en die vergelijken met een gratis check (Lighthouse, Search Console).
- Chatwoot: pas inzetten als er een klant om live chat vraagt. Bepaal eerst waar de server draait en wat die kost, en blijf uit de map `enterprise/`.
- OpenWhispr: alleen lokaal gebruiken (de lokale modellen), niet de cloudlaag. Toets eerst Nederlands en de schijfruimte van het model (opslagregels: boven 2 GB eerst kijken).
- VoiceStudio: alleen als proef tegen de bestaande stemmen van JARVIS, met een Nederlandse zin. Eerst de modelvoorwaarden lezen en de schijfruimte meten.
- Niets installeren vanuit deze notitie.

## Links
- OpenSEO: https://github.com/every-app/open-seo
- Chatwoot: https://github.com/chatwoot/chatwoot (licentie: `LICENSE` in de repo), zelf hosten: https://developers.chatwoot.com/self-hosted
- OpenWhispr: https://github.com/OpenWhispr/openwhispr
- VoiceStudio: https://github.com/debpalash/VoiceStudio
- Cal.diy: https://github.com/calcom/cal.diy en https://cal.com/blog/cal-diy-open-source-to-closed-source
- Cap: https://github.com/CapSoftware/Cap
- Open Higgsfield (Anil-matcha): https://www.mintlify.com/Anil-matcha/Open-Higgsfield-AI
- TikTok: https://www.tiktok.com/@theromanknox/video/7708048476264860961
- Instagram: https://www.instagram.com/nick_saraev/reel/DfeW3F8PIsk/
- Verwant: [[notities/2026-12-03 Eerst open-source zoeken, sterren en onderhoud checken]], [[notities/2026-12-03 HyperFrames HTML naar video voor agents]], [[Fish Audio TTS]]

## Foto's
![[kijkers/beelden/tt-7708048476264860961-1.jpg]]

## Onzeker
- De video heb ik niet bekeken. Het screenshot toont alleen de Semrush-slide (3/9, $139 per maand); de rest komt uit de melding.
- De prijs van DataForSEO per audit staat niet in de README. Zonder die prijs zijn de kosten onbekend.
- Volgens een zoekresultaat heeft OpenSEO nu een map `cloud/` met een andere, commerciële licentie. Dat heb ik niet zelf in de repo gezien; blijf bij zelf hosten uit die map tot het nagekeken is.
- Of de AI-functies van Chatwoot (Captain) onder `enterprise/` vallen of betaald zijn, staat niet op de pagina die ik las.
- Of OpenWhispr goed Nederlands doet, is niet bevestigd ("100+ talen", Nederlands niet apart genoemd). Datum van de laatste release is niet gezien.
- VoiceStudio: de repo zelf heb ik niet geopend; licentie, sterren en de kwaliteitstest komen uit zoekresultaten (ecosyste.ms, MindStudio). De Instagram-reel gaf geen tekst, dus het vijfde repo uit de lijst ken ik niet.
- Sterrentellers verschillen per site; ze zeggen niets over kwaliteit.
- Deze notitie gaat over de website-business, niet over de game. Misschien hoort ze in de bronnen van Ondernemen.
