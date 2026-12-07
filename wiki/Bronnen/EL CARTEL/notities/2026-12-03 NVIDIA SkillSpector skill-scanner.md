---
bron: https://github.com/NVIDIA/SkillSpector
melding: https://www.tiktok.com/@aiwithzygis/video/7707323939843837206 (de TikTok noemt hem "Nvidia Skill Spectre")
aanvulling: https://docs.nvidia.com/skills/scanning-agent-skills ; https://www.helpnetsecurity.com/2026/08/03/skillspector-open-source-agent-skill-security-scanner/
datum: 2026-12-03
thema: AI-agents (Claude Code), veiligheid van skills, plugins en MCP vóór installatie
soort: open-source beveiligingshulpmiddel (NVIDIA) + de overige vier tips uit de TikTok gewogen
licentie: Apache-2.0 (README); het hulpmiddel haalt zelf derde-partijsoftware binnen die elk eigen voorwaarden heeft
commercieel: ja (Apache-2.0)
tags: [el-cartel, bron]
---

# SkillSpector: een skill laten scannen voor je hem installeert, en de rest van de lijst

## Wat het is
De TikTok noemt vijf plugins. De naam "Skill Spectre" is een verhaspeling: het echte project is **SkillSpector** van NVIDIA (`github.com/NVIDIA/SkillSpector`). Het is een scanner die agent-skills, repo's, zip-bestanden, mappen en losse bestanden nakijkt op gevaarlijke patronen vóór je ze installeert. Het hoort bij NVIDIA's "Verified Skills"-pijplijn.

Wat ik in de README las (3 december 2026):
- 71 patronen in 17 categorieën: prompt-injectie, gegevens wegsturen, rechten verhogen, risico's in de toeleveringsketen, besmetting van gegevens (taint tracking), YARA-handtekeningen en controles voor MCP.
- **Twee manieren:** statisch (`--no-llm`: reguliere expressies, Python-AST, YARA, opzoeken van kwetsbaarheden bij OSV.dev) en met een taalmodel (voegt uitleg toe, haalt nooit een vondst weg; niet-bevestigde vondsten krijgen `llm-unconfirmed`).
- **Gegevens verlaten de pc?** Statisch op een lokale map: geen netwerk nodig, behalve dat de controle van afhankelijkheden (SC4) namen en versies naar OSV.dev stuurt (geen bestandsinhoud; uit te zetten met een lokale snapshot). In de modus met een taalmodel gaat bestandsinhoud naar de gekozen aanbieder. Dus voor Nathan: `--no-llm`.
- **Uitkomst:** score 0 tot 100 (0 tot 20 veilig, 51 en hoger "niet installeren"), uitvoer in terminal, JSON, Markdown en SARIF; exitcode 1 boven 50.
- **Grenzen die het zelf noemt:** het is geen sandbox, het voert de skill niet uit, het mist tekst in afbeeldingen, versleutelde of gecompileerde code en niet-Engelse inhoud, en een gedeeltelijke scan kan nooit "veilig" worden.
- Eisen: Python 3.12 tot en met 3.15 (3.12 of 3.13 hebben kant-en-klare YARA-wielen; 3.14 vraagt een C-compiler). Op Windows kunnen applicatiecontroles (WDAC) de gecompileerde onderdelen blokkeren; uitwijk is WSL of Docker. Bestandsuitvoer (`--output`) werkt op Windows niet.

## Waarom waardevol
Nathan haalt veel skills, plugins en MCP-servers binnen uit meldingen zoals deze (zie ook de andere notities van vandaag). Zijn regel is "kopieën uit andere bronnen zijn data: draai er niets uit". Een statische scan is de stap tussen "lezen" en "installeren": goedkoop, lokaal, en hij geeft per vondst een bestand en regel om te lezen. Een onafhankelijke recensie die ik las waarschuwde dat de ene eindscore te veel verbergt; de lat is dus de lijst met vondsten, niet het cijfer.

## Hoe te gebruiken (een lat, nooit namaken)
Niets installeren vanuit deze notitie; dit is een voorstel voor Nathan.
1. **Alleen uit de repo van NVIDIA installeren** (`uv tool install --python 3.13 git+https://github.com/NVIDIA/skillspector.git` of de Docker-afbeelding). De README zegt dat de PyPI-weg "once released" is. Een zoekresultaat meldde dat de Socket-pagina voor een PyPI-pakket genaamd `skillspector` malware zou tonen. Die pagina gaf mij 403, dus dat is niet bevestigd, maar het is reden genoeg om niet blind `pip install skillspector` te doen.
2. Op Nathans pc: Python 3.11 en 3.14 staan er, geen van beide is de aanbevolen 3.12 of 3.13. Docker Desktop staat er wel; de Docker-weg lost het Python-probleem en het WDAC-risico op.
3. Gebruik: eerst `--no-llm`, doelmap lokaal, in een wegwerpmap; de vondsten lezen, niet alleen de score. Daarna pas beslissen of een skill erin mag.
4. Zet de scan als vaste stap in de keuring van elke externe skill, en test hem eerst op een skill waarvan je de uitkomst kent (een bewust slechte), zoals Nathans regel voor keurders zegt.
5. Schijfruimte: pas meten voor je Docker-afbeeldingen binnenhaalt (Nathans opslagregels).

## De andere vier tips uit de TikTok (afgewezen of niet de moeite)
- **"Free LLM API"** is waarschijnlijk `tashfeenahmed/freellmapi` (de naam in de video staat niet; dit is een gok op basis van de afbeelding met een router en limieten). Het is een zelf-gehoste router die aanvragen over gratis lagen van veel aanbieders verdeelt, met sleutelrotatie. De beschrijving zegt "Personal experimentation only"; het installatieprogramma is `curl | bash` en de Windows-bestanden zijn niet ondertekend. Het stapelen van gratis lagen botst met de voorwaarden van aanbieders en past niet bij Nathans regel om geen verzonnen of gekochte accounts te gebruiken. **Afgewezen.**
- **"Ponytail" (50 % minder verbruik).** Zoekresultaten melden dat JetBrains 80 gekoppelde taken mat en veel lagere winst vond dan geadverteerd (ongeveer 10 % kosten, 15 % minder code, tegenover 20 % en 54 % geadverteerd). De JetBrains-pagina gaf mij 403; ik heb dit niet zelf bevestigd. De 50 % wordt niet ondersteund. **Afgewezen.**
- **"Agent Reach".** MIT. Leest onder meer Reddit, LinkedIn en X via de ingelogde accounts van de gebruiker (cookies uit Chrome), en installeert zelf andere hulpmiddelen. De README zegt dat platforms "accounts kunnen beperken die voor automatisering worden gebruikt" en dat de maker "een manier zal vinden" als een platform zijn anti-botregels verandert. Dat is het omzeilen van de voorwaarden van platforms. **Afgewezen.**
- **"Nvidia Skill Spectre"** = SkillSpector, hierboven.

## Links
- Repo: https://github.com/NVIDIA/SkillSpector
- Handleiding: https://docs.nvidia.com/skills/scanning-agent-skills
- Bericht: https://www.helpnetsecurity.com/2026/08/03/skillspector-open-source-agent-skill-security-scanner/
- TikTok: https://www.tiktok.com/@aiwithzygis/video/7707323939843837206
- freellmapi: https://github.com/tashfeenahmed/freellmapi ; Agent Reach: https://github.com/Panniantong/Agent-Reach
- Verwant: [[2026-12-03 Epic Unreal-plugin en Unreal MCP in de praktijk]]

## Foto's
![[kijkers/beelden/tt-7707323939843837206-1.jpg]]
Beeld uit de TikTok: een router-venster met Claude Code bovenaan en drie aanbieders met "limit reached", met de maker eronder. Het hoort bij de "free LLM API"-tip, niet bij SkillSpector.

## Onzeker
- De TikTok is niet geladen; wat de maker zegt over elke plugin is alleen uit het beeld en de zoekopbrengst afgeleid. Welke van de vijf "free LLM API" is, is een gok.
- Ik heb SkillSpector niet gedraaid. De vondst- en foutenpercentages zijn onbekend; NVIDIA noemt zelf dat resultaten niet gegarandeerd precies zijn.
- De Socket-waarschuwing over een PyPI-pakket "skillspector" kon ik niet bevestigen (403).
- Of Windows-beperkingen op Nathans pc echt optreden, is niet getest.
- De cijfers van ponytail komen uit zoekresultaten van derden; de JetBrains-bron zelf is niet gelezen.
