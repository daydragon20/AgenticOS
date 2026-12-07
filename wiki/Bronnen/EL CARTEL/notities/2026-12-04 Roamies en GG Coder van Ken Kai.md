---
bron: https://github.com/KenKaiii/Roamies
aanvulling: https://github.com/KenKaiii/gg-framework
vondst: https://www.youtube.com/watch?v=bl9646MVDA4
datum: 2026-12-04
thema: werken met AI-agents (desktop-assistent met stem, eigen agent-framework)
soort: twee open repos van één maker (Ken Kai) + video
licentie: Roamies AGPL-3.0; gg-framework AGPL-3.0
commercieel: gebruiken mag; code overnemen in een eigen product verplicht dat product ook onder AGPL te delen (ook als netwerkdienst)
tags: [el-cartel, bron]
---

# Roamies en GG Coder van Ken Kai

## Wat het is
Een YouTube-video ("a JARVIS that actually works", kanaal "Ken Kai does AI", bevestigd via YouTube oEmbed) toont een open desktop-assistent en het eigen agent-framework van de maker. Beide repos bestaan en zijn nagekeken op GitHub:

**Roamies** (`KenKaiii/Roamies`, 542 sterren, 147 forks, 266 commits, AGPL-3.0)
- Een AI-assistent als klein figuurtje op je scherm. Je praat via een sneltoets of je typt. Het onthoudt wat je wilt doen en herinnert je eraan, kan naar dingen op het scherm wijzen, en kan in sommige apps klikken of typen.
- **Stem:** antwoorden via Fish Audio of een Gemini-stem, met je eigen sleutel.
- **Model:** inloggen met een Claude- of ChatGPT-abonnement, een API-sleutel (bijvoorbeeld Gemini of Grok), of een **lokaal model via Ollama of LM Studio** (dan zijn er geen cloudsleutels nodig).
- **Platformen:** macOS 13.5+, Windows 10+, Linux in beta.

**GG Coder / gg-framework** (`KenKaiii/gg-framework`, 321 sterren, 2.317 commits, v0.102.0, AGPL-3.0)
- Een desktop-codeeragent met een CLI (`@kenkaiiii/ggcoder`) en losse pakketten. Hij werkt met abonnementen (Claude, ChatGPT, Kimi Code, MiniMax, MiMo), met elke API-sleutel of met lokale modellen.
- De repo noemt zichzelf de "snelste en slankste van 20 geteste agents". Dat is een eigen benchmark van de maker (4 november 2026, op Claude Haiku 5.5).

## Waarom waardevol
- Nathan bouwt zelf **JARVIS** (`C:\Dev\JARVIS`). Roamies is een uitgewerkt, open voorbeeld van dezelfde soort assistent: stem in en uit, herinneringen, wijzen naar het scherm, en een keuze tussen cloud en lokaal model. Dat maakt het een goede meetlat voor wat JARVIS al wel en nog niet kan.
- **Kosten:** de maker zegt dat de stem (Fish Audio) na twee weken ongeveer 2 dollar kostte. Dat is een orde van grootte om mee te rekenen, geen meting van ons.
- Het lokale pad (Ollama of LM Studio, geen sleutels) past bij "eerst gratis".

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor JARVIS:** maak een lijstje van wat Roamies volgens de README kan (sneltoets om te praten, herinneringen, wijzen op het scherm, klikken in apps, kiezen tussen een cloud- en een lokaal model) en zet naast elk punt of JARVIS het kan, met bewijs. Wat ontbreekt, wordt een brief, geen kopie.
- **Geen code overnemen.** Beide repos zijn AGPL-3.0: wie code overneemt in JARVIS en het ooit deelt of als dienst aanbiedt, moet JARVIS ook onder AGPL openbaar maken. Alleen de structuur gebruiken.
- **Veiligheid:** een assistent die in apps klikt en typt, heeft veel macht op de pc. Nathans regels (alles te pauzeren, de mens beslist, een noodstop) gelden dan zeker. Kijk hoe Roamies dat oplost, voor je zoiets in JARVIS bouwt.
- **GG Coder** niet installeren: Nathan werkt met Claude Code, en de snelheidsclaim is niet onafhankelijk gemeten.
- Niets geïnstalleerd.

## Links
- Roamies: https://github.com/KenKaiii/Roamies
- gg-framework (GG Coder): https://github.com/KenKaiii/gg-framework
- Video: https://www.youtube.com/watch?v=bl9646MVDA4
- Kanaal: https://www.youtube.com/@kenkaidoesai
- Verwant: [[notities/2026-12-04 ECC agent-harness voor Claude Code]], [[notities/2026-12-04 Second brain repos naast AgenticOS]]

## Foto's
Geen foto bij deze vondst.

## Onzeker
- De video heb ik niet gezien; de YouTube-pagina gaf geen beschrijving, links of datum. "Ongeveer 2 dollar na twee weken" komt uit de samenvatting van het transcript en is de bewering van de maker.
- De datum van de laatste commit stond op geen van beide pagina's.
- Hoe goed het klikken en typen in apps werkt, en hoe veilig dat is afgeschermd, staat niet op de hoofdpagina. Niet getest.
- Of de video gesponsord is of een cursus of community verkoopt, heb ik niet kunnen nagaan.
