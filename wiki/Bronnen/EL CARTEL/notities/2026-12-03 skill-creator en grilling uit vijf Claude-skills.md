---
bron: https://github.com/anthropics/skills/tree/main/skills/skill-creator
aanvulling: https://code.claude.com/docs/en/costs (vondst TikTok @thehypekevin, 2026-12-03); https://code.claude.com/docs/en/checkpointing (vondst TikTok @claudegids, 2026-12-03); https://quesma.com/blog/does-rtk-make-ai-coding-cheaper/ (RTK-meting, vondst X @0x_kern, 2026-12-03); https://github.com/anthropics/skills (webapp-testing, doc-coauthoring, documentskills) en https://github.com/OthmanAdi/planning-with-files (vondst TikTok @vibecodingiseasy, 2026-12-03); https://github.com/DietrichGebert/ponytail en https://github.com/safishamsi/graphify (vondst TikTok @ai.gustas, 2026-12-03); https://x.com/martynov014/status/2128476369919299864 (licentie en inhoud van anthropics/skills per map, vondst X @martynov014, 2026-12-03)
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: werkwijze (Claude-skills; goedgekeurd uit drie TikTok-lijstjes) + meetlat tokenverbruik
licentie: skill-creator, webapp-testing, doc-coauthoring en docx/pdf/pptx/xlsx Apache-2.0 (LICENSE.txt per map; doc-coauthoring heeft zelf geen licentiebestand, zie aanvulling 6); mattpocock/skills MIT; planning-with-files MIT; ponytail MIT; graphify MIT + Apache-2.0; Anthropic-docs geen open licentie (alleen lezen); RTK Apache-2.0 + BUSL-1.1 (niet installeren)
commercieel: ja (de skills); docs: n.v.t.
tags: [el-cartel, bron]
---

## Wat het is
Een TikTok van @nocode.joshua noemt vijf "must-have" Claude-skills. Per skill nagekeken bij de echte repo; twee zijn nuttig voor Nathans agentwerk, drie niet.

**Goedgekeurd**
- **Skill Creator** (Anthropic, `anthropics/skills`, Apache-2.0). Maakt en verbetert skills met een echte meetlus: 2-3 testprompts met controleerbare eisen, per test twee subagents tegelijk (met en zonder skill, of oude tegen nieuwe versie als basismeting), een keurder-agent per eis, een benchmark van slaagkans, tijd en tokens (gemiddelde en spreiding), een optionele blinde vergelijking door een onafhankelijke agent, en het afstellen van de beschrijving op 20 vragen (helft moet triggeren, helft net niet) met een 60/40-splitsing train/test om overfitten te vermijden.
- **Grill Me / grilling** (Matt Pocock, `mattpocock/skills`, MIT). `grill-me` roept `grilling` aan: een interview over een plan in rondes, met genummerde vragen die elk een aanbevolen antwoord hebben (een "ja" neemt het over). Feiten zoekt de agent zelf op met een verse subagent; alleen beslissingen gaan naar de mens. Hij voert niets uit tot het begrip gedeeld is. Het model kan de skill niet zelf starten, alleen de mens.

**Afgewezen voor dit doel**
- **Caveman** (JuliusBrussee/caveman, Apache-2.0, niet MIT zoals sommige lijsten zeggen). De "75 % minder" staat niet in de eigen README; de onafhankelijke meting van JetBrains (86 taken) vond 8,5 % minder antwoordtokens, en de eigen n=10-test laat /caveman maar 3 % korter zijn dan gewoon "antwoord beknopt". Nathans werkregels besparen op model en weekbudget, niet op leesbaarheid; en `caveman-compress` herschrijft CLAUDE.md en stuurt dat naar de provider. Zie de aanvulling hieronder: waarom korte antwoorden weinig opleveren.
- **Humanizer** (blader/humanizer, MIT, 26 patronen uit Wikipedia "Signs of AI writing"). Degelijk, maar Engelstalig en voor schrijfwerk, niet voor agentwerk; Nathans teksten zijn Nederlands. Mogelijk later voor Engelse marketingtekst.
- **Marketing Skills** (coreyhaines31/marketingskills, MIT, 53 skills, dus "30+" klopt; de naam is Haines, niet Haynes). Hoort bij de website-business, niet bij EL CARTEL of agentwerk.

## Aanvulling 2026-12-03: waar het tokenverbruik wél zit
Tweede vondst (TikTok @thehypekevin): kort antwoorden helpt weinig, omdat de uitvoer maar een klein deel van het verbruik is. De bewering klopt, en de officiële documentatie van Claude Code zegt waarom.

- **Elke beurt stuurt alles opnieuw.** Claude Code stuurt bij elk verzoek de volledige context mee: systeemprompt met tooldefinities, CLAUDE.md en geheugen, en het hele gesprek met alle tool-uitvoer. Elke toolaanroep is een nieuw verzoek. De prompt-cache maakt het herlezen goedkoop, maar het blijft meetellen.
- **Voorbeeld uit de docs** (één `/usage`-sessie op Sonnet 4.6): 1,2k input, 5,3k output, 940k cache read, 50k cache write, samen $0,55. In tokens is de uitvoer ongeveer 0,5 %. In geld (eigen rekensom met de lijstprijzen, uitvoer kost 50 keer meer dan een cache read) is ze ongeveer 14 %. Cache reads zijn ongeveer 51 % en cache writes ongeveer 34 %. Een stijl die 8,5 % minder antwoordtokens geeft (JetBrains), scheelt hier dus rond 1 % van de kosten.
- **Wat het verbruik opeet** (volgens de docs): lange sessies die nooit gewist worden, cachemissers (een pauze langer dan de cachetijd, wisselen van model, nieuwe MCP-servers of plugins, compaction), subagents en agent teams (elk een eigen context; teams volgens de docs ongeveer 7 keer meer tokens), grote tool-uitvoer (logs, testuitvoer, webpagina's van 2,5k tot 25k tokens) en denktokens. Denktokens worden als uitvoer gerekend en kunnen per verzoek tienduizenden tokens zijn. Een stijl als caveman raakt ze niet.
- **Wat het verlaagt** (volgens de docs): `/clear` tussen losse taken; zelf `/compact` op een natuurlijke pauze, met instructies over wat moet blijven; vaste keuze van model en effort bij de start; zware uitvoer filteren met een hook of afhandelen in een subagent op een kleiner model; CLAUDE.md onder 200 regels en vakinstructies in skills (die laden alleen als ze nodig zijn); ongebruikte MCP-servers uit, en CLI boven MCP; gerichte prompts in plaats van "verbeter de codebase".
- **Meten in plaats van gokken:** `/usage` toont per sessie de cachestatistiek (aandeel uit cache, missers en de waarschijnlijke oorzaak) en op een abonnement een verdeling over skills, subagents en MCP-servers, met aanbevelingen vanaf 10 % van het verbruik. `/context` toont wat de context vult.
- **Onafhankelijke meting** (slima4, DEV Community, MIT-tool ClaudeTUI): in een sessie van 157 beurten was 98 % van alle tokens cache read. De systeemprompt kostte vaste ~14k tokens per verzoek, en elke compaction kost tweemaal (de samenvatting en het herbouwen van de cache). Kleine steekproef.
- **Caveman zelf** is intussen verschoven naar "minder lezen": de eigen README meldt 42,9 % lagere kosten op 32 taken (Sonnet 5.5), vooral door 57 % minder cache writes. Dat is een eigen benchmark, niet onafhankelijk nagemeten. Het bevestigt wel de kern: de winst zit in wat de agent leest, niet in hoe hij praat.

## Aanvulling 2026-12-03 (2): een fout pad terugdraaien in plaats van bijsturen
Derde vondst (TikTok @claudegids, tips voor de Claude-chat). Twee van de drie tips staan hierboven al. Niet van model wisselen midden in een gesprek, want dat is een cachemisser. Geheugen aanzetten doet Nathan al met zijn eigen memory-map. Wat nieuw is: **pas je vorige vraag aan in plaats van te discussiëren.** Elke foute beurt en elke correctie blijft in de context, en die wordt bij elk volgend verzoek opnieuw meegestuurd (zie hierboven). In Claude Code heet dat officieel `/rewind` (of twee keer `Esc` met een leeg invoerveld):
- **Restore conversation** zet het gesprek terug tot een eerdere prompt. Die prompt komt terug in het invoerveld, zodat je hem kunt aanpassen en opnieuw sturen. De code blijft staan. Met **Restore code and conversation** gaat ook de code terug.
- **Summarize from here** perst een uitgelopen debugstuk samen tot een samenvatting. De eerste instructies blijven dan heel. Dat is een gerichte `/compact`, en je kunt meegeven waar de samenvatting op moet letten.
- **Grenzen die Nathan raken** (volgens de docs). Bestanden die alleen een Bash-commando wijzigde, worden niet bijgehouden. Wijzigingen van subagents op de achtergrond komen niet terug. Bestanden met een symlink of **hardlink** worden overgeslagen, en Nathan ontdubbelt juist met hardlinks (pnpm doet dat ook). Het is geen vervanging voor git.
- Voor de chat-app zelf (claude.ai) zegt de officiële helpdesk: denken uitzetten als het niet nodig is, een nieuw gesprek beginnen als een lang gesprek de limiet nadert, vaste documenten in een project zetten (die worden gecachet), en vragen bundelen in één bericht. Over het aanpassen van een eerdere vraag zegt de helpdesk niets.

Voor agentwerk zit het al in Nathans regels ("faalt iets twee keer, dan krijgt een verse agent alleen de kritiek"). Deze aanvulling geldt dus vooral voor zijn eigen interactieve sessies.

## Aanvulling 2026-12-03 (3): uitvoer filteren met een hook bespaart niet vanzelf (RTK)
Vierde vondst: een X-artikel met 100 repos (@0x_kern) zet **RTK** ("Rust Token Killer", ~88k sterren) bovenaan bij "limieten". RTK is een hook die shell-commando's herschrijft (`git status` wordt `rtk git status`) en hun uitvoer inkort. De README belooft 60 tot 90 % minder. Dat is precies de maatregel "zware uitvoer filteren met een hook" van hierboven. Twee onafhankelijke metingen zeggen dat het in de praktijk niets oplevert:

- **Quesma** (primaire bron gelezen):
  - opzet: RTK 0.45.0, Terminal-Bench 2.1, elke taak vijf keer met en vijf keer zonder RTK, 1.740 pogingen;
  - Claude Code met Fable 5.0: slaagkans 84 % → 83 %, totale kosten −5 %, maar bijna alle winst kwam van één taak (zonder die taak minder dan 1 %), per taak +1 %;
  - OpenCode met DeepSeek: 71 % → 69 %, +5 % totaal, +17 % per taak, 18 % meer beurten;
  - `rtk gain` meldde 89 % "bespaard": dat is weggelaten uitvoer, geen gefactureerde tokens.
- **JetBrains** (de blog gaf 403; cijfers via TechTimes, dus secundair):
  - opzet: Claude Code 2.1.201 met claude-sonnet-5, 86 taken, ~$320;
  - effort low: mediaan +7,6 % kosten, +13,8 % beurten, +14,3 % cache reads;
  - effort high: +0,1 %, geen verschil;
  - kwaliteit gelijk;
  - RTK herschreef maar een derde tot de helft van de Bash-aanroepen, goed voor iets minder dan 20 % van de tooluitvoer.

**Wat dat leert.** Weggefilterde uitvoer is geen besparing als de agent daarna extra beurten nodig heeft om terug te halen wat hij miste. Elke extra beurt leest de hele context opnieuw (zie hierboven). De besparing zit in minder beurten en een kleinere context, niet in kortere tooluitvoer op zich. Dat klopt met Nathans regel "zware uitvoer naar een log, en lees alleen het einde". Dat werkt omdat de agent zelf kiest wat hij leest en het volledige log bewaard blijft. Een stille filter kiest voor hem.

**Lat:** een filter-hook of uitvoerregel komt er pas na een paired meting op Nathans eigen taken: dezelfde taken met en zonder, op dezelfde effort, met kosten, beurten en slaagkans, en met de spreiding erbij. De eigen teller van een tool ("X % bespaard") is geen bewijs. RTK niet installeren.

## Aanvulling 2026-12-03 (4): nog een skill-lijst (webapp-testing, planning-with-files, doc-coauthoring)
Vijfde vondst (TikTok @vibecodingiseasy): een lijst met grill-me, superpowers, office-skills, frontend-design, webapp-testing, planning-with-files, co-authoring, skill-creator en awesome-claude-skills. Grill-me en skill-creator staan hierboven. Superpowers en frontend-design hebben een eigen notitie. Het nieuwe:

- **webapp-testing** (Anthropic, Apache-2.0). Een skill om een lokale webapp met Playwright (Python) te testen. Een hulpscript `with_server.py` start en stopt de servers; de agent roept eerst `--help` aan en leest de bron niet. Werkwijze "eerst verkennen, dan handelen": openen, wachten, screenshot of DOM bekijken, dan pas selectors kiezen. **Let op voor three.js:** de skill wacht op `networkidle`, maar Playwright zelf noemt dat **DISCOURAGED** voor tests ("vertrouw op web-assertions"). Een game die blijft streamen of een WebSocket openhoudt, raakt misschien nooit "idle". Voor EL CARTEL is een eigen klaar-signaal in de game beter (zoals de testhooks in threejs-game-skills). Als lat: de verkenningsstap met screenshot vóór selectors.
- **planning-with-files** (OthmanAdi, MIT, ~28k sterren, v3.29.3). Drie bestanden op schijf: `task_plan.md` (fasen met vinkjes, het hervatpunt na `/clear`), `findings.md` (onderzoek en beslissingen) en `progress.md` (sessielog en testresultaten). Hooks steken het plan bij elke beurt opnieuw in de prompt (`UserPromptSubmit`), en er is een stop-poort zolang een fase loopt. Dit is Nathans regel "het geheugen staat in bestanden" als plugin. Maar het plan bij **elke** beurt opnieuw meesturen kost context, en hooks en plugins zijn een cachemisser (zie hierboven). Eigen cijfers (13,3 → 5,0 beurten om weer op te pikken, 29/30 asserties) zijn niet onafhankelijk. Lat, niet installeren: Nathans overdracht van ≤ 10 regels doet hetzelfde zonder hook.
- **doc-coauthoring** (Anthropic, Apache-2.0). Drie fasen: context verzamelen met 5 tot 10 vragen, per sectie opstellen en snoeien, en dan een **lezerstest**. Claude voorspelt 5 tot 10 vragen van een lezer en laat een verse subagent, die alleen het document krijgt, ze beantwoorden. Zo vind je onduidelijkheden en tegenspraak. Dat is een sterke lat voor Nathans **briefs en overdrachten**: een brief is pas goed als een verse agent met alleen die brief de juiste vragen goed beantwoordt.
- **docx, pdf, pptx, xlsx** (Anthropic). Volgens de README van de repo nu open (Apache-2.0); de LICENSE van `pptx` heb ik gelezen. Nuttig voor schoolwerk (presentaties) en examens, niet voor EL CARTEL.
- **awesome-claude-skills** is een lijst, geen skill. Niet beoordeeld; elke skill eruit moet apart gekeurd worden.

## Aanvulling 2026-12-03 (5): "4 plugins tegen tokenverspilling" (ponytail, graphify, RTK, UI UX Pro Max)
Zesde vondst (TikTok @ai.gustas). Per tool nagekeken:
- **ponytail** (DietrichGebert, MIT, ~204k sterren). Geen tokenfilter maar een regelset die de agent **minder code** laat schrijven ("de luiste senior dev"). Validatie, foutafhandeling, veiligheid en toegankelijkheid worden volgens de maker nooit geschrapt. Eigen benchmark: 39 taken, Opus 5.5, elk 5 runs: code -53 %, kosten -26 %, tokens -45 %. Een oudere versie van de README meldde nog n=4 op Haiku. **Onafhankelijk** (JetBrains, 80 gepaarde taken, via zoeksamenvatting want de blog gaf 403): code -15 %, kosten -10,3 %, tijd -11 %. Echt, maar ongeveer de helft van de belofte. De regelset zit in elke sessie en kost dus vaste context. Lat: als Nathan het ooit wil, eerst een gepaarde meting op eigen EL CARTEL-taken, met beeld en test als kwaliteitsmaat. Minder code die niet werkt, is geen winst.
- **graphify** (safishamsi, MIT + Apache-2.0, ~156k sterren). Maakt van code, docs en PDF's een kennisgraaf om te bevragen. De README belooft **geen** tokenbesparing; de benchmarks gaan over terugvinden (bijvoorbeeld 82 % van de kernfeiten tegenover 70,8 % voor grep en lezen). Nathans CLAUDE.md verwijst al naar `/graphify`, maar het staat niet op zijn pc. Twee waarschuwingen. Het PyPI-pakket heet **`graphifyy`** (dubbele y), en de maker waarschuwt voor andere `graphify*`-pakketten: dat is precies het slopsquatting-risico uit de notitie hieronder. En docs, PDF's en afbeeldingen gaan naar een model: via de skill het model van de assistent, headless naar een gekozen provider (ook Kimi, servers in China). Installeren beslist Nathan (CLAUDE.md: "installeer niets zonder Nathans akkoord").
- **RTK**: zie aanvulling (3). Afgewezen.
- **UI UX Pro Max** (nextlevelbuilder, MIT, ~158k sterren). Geen tokenplugin, maar een ontwerpskill met BM25-zoeken in CSV-bestanden met stijlen, kleuren en lettertypes. Hoort niet in dit lijstje. Voor ontwerp heeft Nathan eigen regels (drie echt verschillende richtingen, standaardpatronen benoemen en vermijden). Een databank met kant-en-klare stijlen duwt eerder naar de standaard. Afgewezen; zie de notitie over Frontend Design.

## Aanvulling 2026-12-03 (6): de repo anthropics/skills zelf, 19 mappen en per map een licentie
Zevende vondst (X, @martynov014): de repo `anthropics/skills` heeft volgens de kijker 19 skills, onder meer docx, pptx, xlsx, pdf en skill-creator, onder "Apache 2.0". Dat klopt grotendeels, met drie kanttekeningen. Gecontroleerd op 3 december:

- **Aantal:** 19 mappen onder `skills/`: academy-guide, algorithmic-art, brand-guidelines, canvas-design, claude-api, discernment-nudge, doc-coauthoring, docx, frontend-design, internal-comms, mcp-builder, pdf, pptx, skill-creator, slack-gif-creator, theme-factory, web-artifacts-builder, webapp-testing, xlsx. De paginatekst gaf ook "View all files"; het kan dus zijn dat de lijst bij het ophalen onvolledig was, maar tweemaal telde ik er 19.
- **Licentie per map, niet voor de hele repo.** In de repo-hoofdmap staat **geen LICENSE-bestand** (alleen `README.md`, `THIRD_PARTY_NOTICES.md`, `.claude-plugin/` en `skills/`). De README zegt: "Many skills in this repo are open source (Apache 2.0)", en noemt docx, pdf, pptx en xlsx daarbij uitdrukkelijk als open. In **18 van de 19 mappen** staat een `LICENSE.txt`. Alleen **doc-coauthoring** heeft er geen, dus voor die map is de licentie niet vastgelegd (alleen de algemene README-zin geldt). Inhoud gelezen van de LICENSE.txt in `pdf`, `docx`, `xlsx` en `claude-api`: de gewone, onaangepaste Apache-2.0-tekst; bij `claude-api` is het copyrightregel "Anthropic, PBC" ingevuld. Van `pptx` las ik hem eerder. Van de andere 13 mappen controleerde ik alleen dat het bestand bestaat, niet wat erin staat.
- **De oude "source-available"-melding klopt nu niet meer.** Eerder noemden verhalen de documentskills (docx, pdf, pptx, xlsx) "source-available" in plaats van open. In de README van nu staat dat niet; ze zijn daar open (Apache-2.0). Het bestand `xlsx/LICENSE.txt` heeft een andere hash dan de vijf andere die ik naast elkaar zag; de inhoud die ik las, was gewoon Apache-2.0, dus het verschil zit waarschijnlijk in de copyrightregel.
- **Wat de README er zelf bij zegt:** de skills zijn "voor demonstratie en educatieve doeleinden"; test ze eerst in je eigen omgeving; het werkelijke gedrag van Claude kan afwijken.
- **Twee nieuwe mappen, geen bruikbaarheid voor Nathan:** `academy-guide` raadt (hoogstens één of twee) cursussen van Claude Academy aan als iemand leert hoe hij Claude gebruikt; `discernment-nudge` plakt na een inhoudelijk antwoord twee of drie controlevragen onder het antwoord, hoogstens één keer per gesprek. Beide zijn een soort van antwoordstijl, geen werkwijze voor agents; niet nodig.
- **Wat wel uit de lijst bruikbaar is,** staat al in de notities: `skill-creator`, `webapp-testing`, `doc-coauthoring` (hierboven), `frontend-design` ([[notities/2026-12-03 Frontend Design en Code Review plugins]]). `mcp-builder`, `claude-api`, `web-artifacts-builder`, `algorithmic-art`, `canvas-design`, `theme-factory`, `slack-gif-creator`, `brand-guidelines` en `internal-comms` heb ik niet gelezen; het zijn demonstraties, geen vondst voor EL CARTEL.

## Waarom waardevol voor EL CARTEL
- Skill Creator is de officiële vorm van wat Nathans regels vragen: een basismeting, een verse keurder, een blinde vergelijking en een achtergehouden testset. Een lat voor elke eigen skill van de bouwlijn (bijvoorbeeld een EL CARTEL-stijlskill of een keurskill).
- Grilling past bij de start van een project of richting-keuze ("mensen beslissen over richting"): alle beslissingen in één ronde met voorstellen, feiten zelf opzoeken. Het hoort voor de run, niet erin.
- De aanvulling over verbruik raakt het weekbudget direct. EL CARTEL draait op veel verse subagents en lange bouwruns. Subagents krijgen standaard een cache van 5 minuten en beginnen met een eigen cache. Wisselen van model midden in een sessie leest alles opnieuw in zonder cache. Three.js-buildlogs en Playwright-uitvoer zijn precies de grote tool-uitvoer die de context vult.
- De lezerstest van doc-coauthoring is een meetbare poort voor briefs; webapp-testing toont waarom `networkidle` bij een game misleidt.

## Hoe te gebruiken
Skill Creator: de structuur als lat voor de keuring van eigen skills (met/zonder-skill, train/test-splitsing op de triggerbeschrijving, spreiding melden). Let op: de keurder daar is geen ander model, dus voor Nathans regel "een keurder op een ander model" moet dat apart. Grilling: als voorbeeld voor een brief-gesprek met Nathan, maar ingekort naar zijn regel "een vraag past in één regel". Niets installeren vanuit deze notitie; eerst nagaan of skill-creator al als officiële plugin aanwezig is.

Verbruik: gebruik de lijst als lat bij een eigen meting. Neem eerst een basismeting met `/usage` (cache-aandeel, missers, verdeling per subagent en MCP) op een gewone EL CARTEL-run. Kijk daarna welke van de maatregelen hierboven het meest oplevert, en meet opnieuw. Geen antwoordstijl invoeren om tokens te besparen. Over denktokens en effort xhigh beslist Nathans regel, niet deze notitie.

Terugdraaien: loopt een interactieve sessie de verkeerde kant op, gebruik dan `/rewind` en pas de prompt aan, in plaats van drie keer bij te sturen. Commit eerst als er gewijzigde bestanden met een hardlink of subagentwerk bij zijn, want die komen niet terug.

Briefs: geef een brief eerst aan een verse Haiku- of Sonnet-agent met alleen de brief en drie vragen ("wat is klaar?", "wat mag je niet aanraken?", "hoe meet je?"). Fout antwoord = brief herschrijven voor de bouwer start.

Licentie van `anthropics/skills`: wil Nathan ooit een skill uit die repo in een eigen bouwlijn kopiëren, dan eerst het `LICENSE.txt` van die map openen; bij `doc-coauthoring` en alles zonder bestand: niet kopiëren, alleen als lat lezen. Skills uit de repo in Nathans eigen projectmappen zetten gebeurt niet zonder zijn OK.

## Links
- Skill Creator: https://github.com/anthropics/skills/tree/main/skills/skill-creator
- webapp-testing: https://github.com/anthropics/skills/tree/main/skills/webapp-testing
- doc-coauthoring: https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring
- Repo anthropics/skills (README en mappen): https://github.com/anthropics/skills
- README ruwe tekst: https://raw.githubusercontent.com/anthropics/skills/main/README.md
- Voorbeeld van een LICENSE.txt (pdf): https://github.com/anthropics/skills/blob/main/skills/pdf/LICENSE.txt
- Melding (19 skills, "Apache 2.0"): https://x.com/martynov014/status/2128476369919299864
- Playwright over `networkidle`: https://playwright.dev/docs/api/class-page#page-wait-for-load-state
- planning-with-files: https://github.com/OthmanAdi/planning-with-files
- ponytail: https://github.com/DietrichGebert/ponytail
- JetBrains, ponytail-meting (gaf 403): https://blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested/
- graphify: https://github.com/safishamsi/graphify
- UI UX Pro Max: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Matt Pocock skills: https://github.com/mattpocock/skills (grill-me en grilling onder `skills/productivity/`)
- Installcijfers: https://skills.sh/mattpocock/skills
- Caveman: https://github.com/JuliusBrussee/caveman
- Humanizer: https://github.com/blader/humanizer
- Marketing Skills: https://github.com/coreyhaines31/marketingskills
- TikTok skills: https://www.tiktok.com/@nocode.joshua/video/7700698054067834118
- TikTok verbruik: https://www.tiktok.com/@thehypekevin/video/7709014272319294728
- TikTok chat-tips: https://www.tiktok.com/@claudegids/video/7711321217319406870
- TikTok skill-lijst: https://www.tiktok.com/@vibecodingiseasy/video/7713241373687811359
- TikTok tokenplugins: https://www.tiktok.com/@ai.gustas/video/7708509503066574102
- Claude Code, kosten beheren: https://code.claude.com/docs/en/costs
- Claude Code, prompt caching: https://code.claude.com/docs/en/prompt-caching
- Claude Code, checkpointing en `/rewind`: https://code.claude.com/docs/en/checkpointing
- Claude-helpdesk, limieten goed gebruiken: https://support.claude.com/en/articles/9797557-usage-limit-best-practices
- Claude-helpdesk, hoe gebruik en lengte werken: https://support.claude.com/en/articles/11647753-how-do-usage-and-length-work
- API-prijzen en cachevermenigvuldigers: https://platform.claude.com/docs/en/about-claude/pricing
- Onafhankelijke tracering: https://dev.to/slima4/where-do-your-claude-code-tokens-actually-go-we-traced-every-single-one-423e
- RTK: https://github.com/rtk-ai/rtk
- Quesma, RTK-meting: https://quesma.com/blog/does-rtk-make-ai-coding-cheaper/
- JetBrains, RTK-meting (gaf 403): https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings/
- TechTimes over de JetBrains-meting: https://www.techtimes.com/articles/321223/20260721/rtk-raises-claude-code-costs-low-effort-jetbrains-benchmark-debunks-6090-claim.htm
- X-artikel 100 repos: https://x.com/0x_kern/status/2122772316719304762
- Verwant, al in de notities: threejs-game-skills, CloudAI-X threejs-skills, Nekomancer AI-gebouwde three.js-game (tokenkosten), [[notities/2026-12-03 Chrome DevTools MCP en dcg uit 100-repolijst]], [[notities/2026-12-03 Superpowers werkwijze-plugin]], [[notities/2026-12-03 Frontend Design en Code Review plugins]], [[notities/2026-12-03 slopsquatting verzonnen pakketnamen]], [[notities/2026-12-02 threejs-game-skills]], [[notities/2026-12-03 MarkItDown documenten naar markdown]]

## Foto's
![[kijkers/beelden/tt-7700698054067834118-1.jpg]]
![[kijkers/beelden/tt-7709014272319294728-1.jpg]]
![[kijkers/beelden/tt-7711321217319406870-1.jpg]]
![[kijkers/beelden/tt-7713241373687811359-1.jpg]]

## Onzeker
- De TikTok noemt ~500k installs voor Grill Me; skills.sh toont nu 1,7 miljoen voor grill-me en 1,2 miljoen voor grilling. Installtellers verschillen sterk per site en zeggen niets over kwaliteit.
- De SKILL.md van skill-creator heb ik gelezen, de scripts niet gedraaid.
- De Caveman-metingen van JetBrains, Elastic en Adobe staan in de Caveman-README; de originele rapporten heb ik niet zelf gelezen.
- De video's zelf heb ik niet bekeken, alleen screenshots. De TikTok van @thehypekevin gaf geen leesbare tekst; het beeld toont alleen Caveman (~120k sterren, de repo telt nu 124,6k) naast Gemini CLI (109k).
- Het voorbeeld van $0,55 in de docs is een illustratie, geen meting op Nathans werk. De verdeling in geld is mijn eigen rekensom (5-minuten-cache writes, want die geven precies $0,55). Op Sonnet 5.5 en Opus 5.5 is een cache read nog goedkoper (0,05 keer de inputprijs), dus daar weegt de uitvoer in geld nog zwaarder.
- Hoe een abonnement (Nathans weeklimiet) tokens weegt, staat niet in deze bronnen; `/usage` toont het, de omrekening naar dollars niet.
- Of de 8,5 % van JetBrains ook denktokens meetelt, is niet bekend.
- De meting van slima4 telt weinig sessies en meldt geen spreiding; het jaartal van het artikel staat niet op de pagina.
- De TikTok van @claudegids gaf geen tekst. Het screenshot toont alleen tip 3, "Geheugen aan". De andere twee tips komen uit de melding van de kijker. Dat model wisselen in de chat-app "alles opnieuw laadt", staat niet in de helpdesk. Het klopt wel met de cacheregel uit de Claude Code-docs: elk model heeft een eigen cache.
- Hoeveel tokens `/rewind` echt bespaart, heb ik niet gemeten.
- **RTK, de versies:** de metingen zijn van RTK 0.43 (JetBrains, volgens een zoekresultaat) en 0.45 (Quesma). Nieuwere versies (1.x, met "pipelines" die grote leesacties naar een goedkoper model sturen) zijn niet onafhankelijk gemeten. De eigen benchmark van RTK claimt daarvoor 20,2 % lagere kosten.
- **RTK, de JetBrains-cijfers:** die komen uit secundaire berichtgeving, niet uit het originele artikel.
- **Aanvulling (4) en (5):** de TikToks van @vibecodingiseasy en @ai.gustas gaven geen tekst; de lijsten komen uit de melding van de kijker. Van @ai.gustas is er geen foto. De ponytail-cijfers van JetBrains komen uit een zoeksamenvatting (blog 403); MindStudio bevestigt "ongeveer 10 % per taak". De `docs/evals.md` van planning-with-files en de benchmarkbestanden van ponytail en graphify heb ik niet gelezen. Welke "awesome-claude-skills" bedoeld is (er bestaan er meerdere), is onbekend. Dat de documentskills nu Apache-2.0 zijn, komt uit de README en de LICENSE van `pptx`; vroeger waren ze "source-available".
- **Aanvulling (6):** de mappenlijst komt uit twee ophalingen van de GitHub-pagina en de bestandsboom (de boom werd bij ophalen gedeeltelijk afgekapt en daarna in twee delen gelezen); "18 van de 19 hebben een LICENSE.txt" is dus gebaseerd op die lijst, niet op een eigen telling in een kloon. Of er in de geschiedenis van de repo een andere licentie stond, heb ik niet nagegaan. De post van @martynov014 zelf (en wat die zegt buiten "19 skills" en "Apache 2.0") las ik niet; die twee beweringen komen uit de melding van de kijker. Niets gedraaid.
