---
bron: https://github.com/vectorize-io/hindsight
aanleiding: https://www.tiktok.com/@thespenceryan/video/7714077686422834445 (gedeeld geheugen voor agents met Obsidian Sync, Tailscale en Hindsight)
datum: 2026-12-03
thema: geheugen voor AI-agents (werken over meerdere sessies en machines)
soort: open-source geheugenlaag voor agents (database, geen losse bestanden) en een gedeeld-geheugen-opzet uit een TikTok
licentie: Hindsight MIT; Obsidian Sync betaald; Tailscale Personal gratis maar volgens de prijspagina voor niet-commercieel gebruik
commercieel: de code ja (MIT); de opzet uit de video bevat een betaalde dienst
tags: [el-cartel, bron]
---

# Hindsight: een geheugenlaag voor agents, naast Nathans bestanden

## Wat het is
Een TikTok (Spencer Ryan) laat zien hoe agents één gedeeld geheugen krijgen via Obsidian Sync, Tailscale en "Hindsight" als geheugenlaag. Ik kon het transcript niet lezen: de pagina geeft alleen de woorden Obsidian Sync, Tailscale en Hindsight. Hoe de drie samenwerken, weet ik dus niet uit de video. De repo van Hindsight heb ik wel bij de bron gecontroleerd.

**Hindsight** (`vectorize-io/hindsight`, nu onder de naam Hindsight AI, MIT) is een open-source geheugensysteem voor agents. Het bewaart geen gesprekken maar haalt er feiten uit. Het heeft drie handelingen:
- **retain:** nieuwe herinneringen opslaan. Een taalmodel haalt er feiten, tijden, entiteiten en relaties uit.
- **recall:** terugzoeken met vier strategieën tegelijk (betekenis, trefwoord, graaf van relaties, tijd), samengevoegd en opnieuw gerangschikt binnen een tokenbudget.
- **reflect:** een diepere vraag beantwoorden met een lus over het geheugen, in plaats van alleen zoekresultaten.

Herinneringen zitten in **banken**: één geheugen per gebruiker, agent of project, strikt gescheiden ("no cross-bank leakage"). Een optionele regel per bank, **Memory Defense**, scant elke opslag op geheimen en persoonsgegevens met 45 patronen en maskeert of blokkeert de treffer voor ze worden bewaard.

Installatie: Docker (één container met ingebouwde database), pip (`hindsight-api`), een externe PostgreSQL met pgvector, of Kubernetes. Windows, Linux en macOS staan in de lijst. Voor Claude Code is er een installatie die per repo een geheugen opbouwt uit de gitgeschiedenis en eerdere sessies (`npx @vectorize-io/hindsight-coding-agents install claude-code`).

Sterren: de repo-pagina en hindsight.ai noemen ongeveer 64,6k. Een zoeksamenvatting van de ACL-demo-paper noemde 13,3k. Die twee spreken elkaar tegen; ik heb het verschil niet kunnen oplossen.

## Waarom waardevol
- Het is de duidelijkste open voorbeeld-opzet voor een agentgeheugen als aparte laag. Nathans geheugen zit nu in bestanden (de `memory`-map, de wiki, overdrachten van ≤ 10 regels). Dat past bij zijn regel "het geheugen staat in bestanden". Hindsight is de vergelijkingsmaat voor wanneer bestanden te veel worden: de index van `EL CARTEL bronnen.md` telt al ruim honderd regels, en Karpathy's gist zegt dat een index zonder zoeklaag tot ongeveer honderd bronnen goed werkt. Dat is een aanwijzing, geen meting.
- **Memory Defense is dezelfde regel als Nathans "geheimen nooit in logs of chat"**, maar dan als poort vóór het opslaan in plaats van achteraf zoeken. Als lat voor elke geheugenlaag: een testset met nepgeheimen die niet in het geheugen mag belanden.
- **Banken per agent of project** vertalen Nathans "één agent, één onderwerp" naar geheugen: een bouwer ziet alleen zijn eigen bank.
- Onafhankelijke metingen: de README zegt dat de benchmarkdata "independently reproduced" is door onderzoekers van het Virginia Tech Sanghani Center en The Washington Post; scores van andere systemen zijn zelfgerapporteerd. Dat is de bewering van de README, niet door mij nagegaan. De "meest nauwkeurige geheugensysteem ooit getest" is een formulering van de maker.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor een geheugenlaag:** (1) een vaste set vragen met bekende antwoorden over eerdere sessies, blind beoordeeld; (2) een bewust slechtere variant (bijvoorbeeld geen geheugen) die lager moet scoren; (3) nepgeheimen die niet mogen worden opgeslagen; (4) de kosten per opslag en per vraag, want elke opslag is een taalmodel-aanroep.
- Pas uitproberen als bestanden aantoonbaar tekortschieten (agents missen feiten die wel in de wiki staan). Eerst die meting, dan pas een laag erbij.
- Zou Nathan het ooit proberen, dan in een eigen testmap met een nepbank, nooit op echte wiki-inhoud of echte sleutels.
- **Grenzen die erbij horen:**
  - Elke opslag stuurt inhoud naar de gekozen LLM-provider. Dat botst met "Nathans naam en gegevens gaan nooit naar externe diensten" zolang het geen lokaal model is (Ollama, LM Studio en llama.cpp worden ondersteund; of dat vlot loopt op een 1080 Ti is niet gemeten).
  - De provider `claude-code` werkt zonder API-sleutel met een Pro- of Max-abonnement. Dat zou op Nathans eigen inlog draaien. Zijn regels zeggen dat agents op hun eigen afgesproken account draaien, en dat het weekbudget zuinig gebruikt wordt. Dus niet zo instellen zonder zijn akkoord.
  - Docker en een database vragen schijfruimte; de opslagregels (meten vóór je schrijft) gelden.
  - De pagina's die ik las noemen geen telemetrie. Dat is niet hetzelfde als "geen telemetrie".
- **De rest van de opzet uit de video:** Obsidian Sync kost 4 dollar per maand bij jaarbetaling, 5 dollar maandelijks (prijspagina van Obsidian), dus geld en daarmee een OK-poort voor Nathan. Het is wel end-to-end versleuteld (AES-256). Tailscale Personal is gratis voor maximaal 6 gebruikers, maar de prijspagina zegt dat het plan voor niet-commercieel gebruik bedoeld is; voor de website-business moet dat nagekeken worden. Gedeeld geheugen tussen Nathans pc's kan nu al gratis via git of OneDrive, dus deze twee diensten zijn geen eerste stap.

## Links
- Hindsight: https://github.com/vectorize-io/hindsight
- README: https://raw.githubusercontent.com/vectorize-io/hindsight/main/README.md
- Hindsight OSS: https://hindsight.ai/oss/
- ACL-demo-paper (niet leesbaar via de tool, alleen via een zoeksamenvatting): https://aclanthology.org/2026.acl-demo.27.pdf
- Obsidian prijzen: https://obsidian.md/pricing
- Tailscale prijzen: https://tailscale.com/pricing
- TikTok: https://www.tiktok.com/@thespenceryan/video/7714077686422834445
- Karpathy, LLM Wiki (gist): https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- Verwant: [[notities/2026-12-03 obsidian-skills en kepano vault-regels]], [[notities/2026-12-03 Lot Map live kaart van een Claude Code-sessie]], [[notities/2026-12-03 Horthy onderzoek-plan-bouw en context]]

## Foto's
![[kijkers/beelden/tt-7714077686422834445-1.jpg]]
(Schermopname van de TikTok: een zwart scherm met het woord "project" en een kaartje van een knoop in een netwerk, ondertitel "building a second brain". Geen cijfers of instellingen te lezen.)

## Onzeker
- **Video:** transcript niet gelezen. Of de maker Hindsight zelf draait of de gehoste cloud gebruikt, weet ik niet. Hoe Obsidian Sync (bestanden) en Hindsight (database) samen één geheugen vormen, staat nergens in wat ik kon lezen.
- **Niet gedraaid of geïnstalleerd.** Kwaliteit van de recall, de snelheid en de kosten per opslag zijn niet gemeten.
- **Sterren:** 64,6k tegen 13,3k, zie boven.
- **Benchmarkclaims:** de ACL-paper kon ik niet openen (de tool kreeg een ruwe pdf), dus de cijfers 83,6 % en 83,2 % op LongMemEval en LoCoMo met een model van 20 miljard parameters komen uit een zoeksamenvatting. Wie ze mat, heb ik niet kunnen nalezen.
- **Lokale werking op Nathans pc:** onbekend. De voorbeeldcode van de embedded variant gebruikt nog steeds een OpenAI-sleutel; de pagina zegt niet dat alles offline werkt.
- **Prijs van Hindsight Cloud:** alleen "Start free" en 5 dollar tegoed bij aanmelding met GitHub; verder niet bekeken.
