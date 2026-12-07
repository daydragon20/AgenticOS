---
bron: https://github.com/remotion-dev/skills
melding: https://x.com/0xnicc0/status/2128474607514530100 (15 repos) ; https://www.tiktok.com/@saraevarchive/video/7714684150149582102 (17 repos, lijst van @flxrnc) ; https://x.com/flxrnc/status/2120207374250049675 (Fable 5.2 Motion Playbook) ; https://x.com/0xPromptz/status/2128481944484610442 (15 repos, citeert de playbook) ; https://x.com/edgrows/status/2128191654222053878 (film van 55 seconden in zes stijlen, Lemo-Opuscar) ; https://x.com/flxrnc/status/2128599726844973359 (12 repos, 2026-12-04) ; https://x.com/0xnicc0/status/2128859471040454967 (18 repos, 2026-12-04)
datum: 2026-12-03
thema: AI-agents en video (ETF-video's met Remotion, trailers voor EL CARTEL)
soort: skills (officiële agent-skills van Remotion) + repolijsten + een playbook van @flxrnc + Lemo-Opuscar (filmstijlen in code)
licentie: remotion-dev/skills: geen LICENSE gevonden (GitHub-API: license null); Remotion zelf: eigen licentie (gratis tot 3 personen); LottieFiles motion-design-skill MIT; browser-use video-use MIT; 3d-model-anything NOASSERTION (gemengd); Lemo-Opuscar: code MIT, stijlteksten en gidsen CC BY-NC 4.0 (niet commercieel), demofilms CC BY 4.0, zelfgemaakte films van de gebruiker; Open Design Apache-2.0; mg-styles-15 MIT; line-art-animation MIT; EffectCraft MIT of Apache-2.0; Motion Canvas MIT; Theatre.js core Apache-2.0, studio AGPL-3.0; anidoodle Apache-2.0; Sakuga VFX MIT; Blender MCP (ahujasid/mcp-for-blender) GPL-3.0 (tot 2.3.4 MIT)
commercieel: Remotion gratis voor individuen en bedrijven tot 3 personen, daarboven betaald; skills-repo onduidelijk (geen licentiebestand), bedoeld om via Remotions eigen installer te gebruiken; Lemo-Opuscar: de code ja, de stijlteksten alleen niet-commercieel zonder aparte licentie; Open Design, mg-styles-15, line-art-animation, EffectCraft, Motion Canvas, anidoodle en Sakuga VFX ja; Theatre.js ja (alleen core komt in de bundel); Blender MCP ja als losse tool (GPL)
tags: [el-cartel, bron]
---

# Remotion Skills, en wat er nog in twee animatielijsten staat

## Wat het is
**Remotion Skills** zijn de officiële agent-skills van het Remotion-team (8,7k sterren, aangemaakt januari 2026, laatste push 2 december 2026). Veertien skills met een slash-commando, onder meer:
- `/remotion-best-practices` (koepel over alles), `/remotion-create`, `/remotion-markup` (compositie, animatie, lay-out, typografie, audio, timing);
- `/remotion-render` (video of still, ook export naar een OpenTimelineIO-tijdlijn), `/remotion-studio`;
- `/remotion-captions` (ondertitels), `/remotion-maps` (kaartanimaties en routes);
- `/remotion-license` (licentie-uitleg), `/remotion-docs` (documentatie opzoeken), `/remotion-upgrade`.

Installeren gaat via Remotion zelf (`npx remotion skills add` in een bestaand project) of `npx skills add remotion-dev/skills`.

**De licentie van Remotion zelf** (officiële prijspagina, gelezen op 3 december): gratis voor individuen en bedrijven **tot 3 personen**. Daarboven: "Creators" 25 dollar per maand per gebruiker, of "Automators" 0,01 dollar per render met een minimum van 100 dollar per maand. Enterprise vanaf 500 dollar per maand.

**De twee lijsten** (X-post van 0xnicc0 met 15 repos, TikTok van saraevarchive met 17 repos van @flxrnc) overlappen grotendeels. Gecontroleerd:
- **HyperFrames** (HeyGen, Apache-2.0): staat al in [[notities/2026-12-03 HyperFrames HTML naar video voor agents]].
- **Impeccable** en **Hallmark**: staan al in [[notities/2026-12-03 Impeccable en Hallmark ontwerpkeurders]].
- **motion-design-skill** (LottieFiles, MIT, 4,1k sterren, laatste push 23 november 2026): richtlijnen voor timing, easing, choreografie en de animatieprincipes van Disney, toegepast op interfaces.
- **video-use** (browser-use, MIT, 31,9k sterren, laatste push 8 oktober 2026): ruwe clips naar een afgewerkte montage, bestuurd door een agent.
- **3D Model Anything** (Wes Bos, 3,2k sterren, oktober 2026): iPhone-LiDAR en foto's naar een bewerkbare three.js-kamer. Licentie volgens GitHub "NOASSERTION" (volgens een secundaire bron: code MIT, voorbeelddata apart). Vraagt een iPhone Pro of iPad Pro met LiDAR.

## Waarom waardevol
- **ETF-video's:** Nathan maakt al video's met Remotion. Officiële skills van de makers zelf zijn betrouwbaarder dan losse community-skills, en worden mee onderhouden met nieuwe Remotion-versies.
- **De licentievraag voor oma's bedrijf is nu concreet:** werken er meer dan 3 mensen, dan is een betaalde licentie nodig (minstens 25 dollar per maand voor één gebruiker). Dat is een geldpoort voor Nathan. Is het bedrijf kleiner, dan is het gratis. Daarom blijft HyperFrames (Apache-2.0) het alternatief zonder die vraag.
- **motion-design-skill** is een lat voor timing en easing in de UI en de HUD van EL CARTEL, los van Remotion.

## Hoe te gebruiken (een lat, nooit namaken)
- Vóór de volgende ETF-video: vraag Nathan in één regel hoeveel mensen er in oma's bedrijf werken (meer dan 3 = betaalde Remotion-licentie of overstappen op HyperFrames). Tot dan: geen nieuwe Remotion-productie voor het bedrijf zonder die check.
- Wil Nathan de skills proberen: eerst de SKILL.md-bestanden lezen, dan pas `npx remotion skills add` in één bestaand ETF-project, met zijn OK. Vergelijk één scène met en zonder skills, blind gekeurd.
- motion-design-skill: lees de regels en vergelijk ze met de animaties van het EL CARTEL-menu. Niet installeren.
- De rest van de lijsten niet installeren. Nieuwe repo's uit zulke lijsten eerst door de controle uit [[notities/2026-12-03 Eerst open-source zoeken, sterren en onderhoud checken]].
- Niets geïnstalleerd.

## Aanvulling 03-12: de Fable 5.2 Motion Playbook van @flxrnc
De lijst met 15 repos van @0xPromptz (3 december) citeert de playbook van @flxrnc ("The Fable 5.2 Motion Playbook: One Prompt, One Film", post van 10 november 2026, ruim 2,2 miljoen weergaven). Het is een artikel op X met negen lessen uit 40 afgewerkte films. Het artikel zelf kon ik niet laden; ik las de samenvatting van de post en een uitleg van een derde (JQ AI Systems), dus alles is tweedehands. De lessen:
1. **Effort kiezen per taak.** De post zegt: High in plaats van Max, want Max kost meer en is niet altijd beter. De uitleg van de derde zegt: Medium voor plannen en proberen, High voor de hoofdbouw. Dat is de voorkeur van de maker.
2. **Meetbare keuzes in plaats van bijvoeglijke naamwoorden**, bijvoorbeeld een onderwerp van minstens 170 pixels breed in een hoofdshot van 1080p.
3. **Een veer beschrijven met een dempingsverhouding** (1,0, 0,8 en 0,5 geven drie verschillende landingen).
4. **Beweging testen als beweging.** Stilstaande beelden bewijzen niet dat tussenbeelden bewegen; combineer frames, bewegingsmeting en afspelen. Een keurder meet beweging.
5. **Eerst de timing schrijven**, in één tijdlijn voor sneden, klappen en geluid; "klaar" is een geëxporteerde film die expliciete controles haalt.
6. **Gerichte instructies:** oude beperkingen schrappen, en zeggen wat de agent zelf mag beslissen.
7. **Maak 3D-voorwerpen te onderzoeken:** het bronscript, herbruikbare exports en een draaiblad, bekeken van meerdere kanten en op kijkgrootte.
8. **Bouwen en keuren scheiden:** iemand die de scène niet bouwde, keurt hem.
9. **De iteraties begroten:** het kader nakijken vóór een lange render, een uitgavelimiet, het dure model alleen waar het nodig is.

Wat dat voor Nathan betekent:
- Lessen 4, 8 en 9 staan al in Nathans werkregels (meten, niemand keurt eigen werk, harde limieten); het is bevestiging, geen nieuws. Les 1 botst met zijn regel "autonome agents op xhigh": geen meting aan onze kant, dus Nathans regel wint tot een eigen meting anders zegt. Zie [[notities/2026-12-03 Claude Code standaard-effort medium]].
- **Les 2, 3 en 5 zijn nieuw en bruikbaar** voor de HUD, de menu-animatie en de camerabewegingen van EL CARTEL: afspreken met getallen (pixels, dempingsverhouding, tijd per beweging) en een test die beweging als beweging meet (bijvoorbeeld de verschuiving per frame bij vlieg- en vaarcamera), niet alleen een still.
- Les 7 komt overeen met Nathans eis om voorwerpen vanuit meerdere hoeken te bekijken (zie [[notities/2026-12-03 Blender Skills 94 skills voor Blender]]).
- Van de 15 repos van @0xPromptz zijn HyperFrames, Remotion, Remotion Skills, Impeccable en Blender MCP al bekend of hierboven genoteerd. Taste Skill, huashu-motion en ui-ux-pro-max heb ik niet gecontroleerd. Excalidraw, Magic UI, Manim, Rough.js, GSAP, three.js en FFmpeg zijn bekende algemene bibliotheken. Het "alles gratis" van de post klopt niet voor Remotion boven 3 personen; dat zegt het artikel zelf.

## Aanvulling 03-12 (2): Lemo-Opuscar, films in code zonder videomodel
Uit de lijst van de playbook kwam al de naam Lemo-Opuscar, een "open source bibliotheek met 99 filmstijlen". Een volgende X-post (@edgrows, 3 december) toont er een film van 55 seconden mee in zes stijlen: Brick Toy (stop-motion blokjes), Microgame Frenzy (drie minispelletjes), Ukiyo-e (houtsnede met een golf), Tilt-Shift Miniature (een modelstad), Neon Tubes (regenstraat met gebogen glazen buizen) en Paper Pop-up Book. Het bijbehorende artikel op X kon ik niet laden; de tekst van de post en de links kwamen uit een openbare spiegel (fxtwitter), en de zes stijlen uit de beschrijving daar. De repo zelf heb ik wel gelezen.

**Wat de repo is** (`lemomo-ai/lemo-opuscar`, 24,7k sterren, 3,3k forks, 151 commits bij het bezoek):
- Een Claude Code-plugin (of een repo die je opent met `claude`) waarmee een agent een korte film regisseert, tekent, van muziek voorziet en mixt, **alleen met code**. De README zegt: geen videomodel en geen stockbeelden. Beelden worden beeld voor beeld in canvas of WebGL gerenderd, de muziek komt uit vrije samplebibliotheken, de verteller uit tekst-naar-spraak.
- **99 stijlen in 15 categorieën** (waaronder Games, 3D en miniatuur, Schermen en interfaces, Licht en lijnen, Data en kaarten), elk met een demofilm, stills en een `STYLE.md` die de agent volgt. Een bijgesloten spelfilm van 6 minuten 31 laat zien hoe de agent 98 Oscarwinnaars elk in een andere stijl tekent; de README zegt dat Claude Opus 5.5 elk beeld in code schreef. Dat is de bewering van de maker.
- De agent leest eerst drie gidsen (`DIRECTOR.md`, `TECHNIQUE.md`, de `STYLE.md` van de stijl) en vraagt vooraf naar ontbrekende onderwerpen, eigen stem of muziek en of er eerst een storyboard moet komen. Bij eigen stijlen keurt hij zijn film één keer na en herstelt hij die. Een film kost volgens de README ongeveer 30 tot 60 minuten.
- **Vereist:** Node 20+, ffmpeg 7+ en Python 3.11+ (of uv). Drie stijlen vragen ook een beeldgenerator. Volgens de README werken Fable, Opus en Sonnet op effort high; andere modellen geven de stijl misschien niet goed terug. Geen eis voor Opus.

**Licentie, gelezen in de README van de repo** (de licentiebestanden zelf niet geopend): de code (`core/`, `tools/`, `styleboard/`, scripts, de code van elke demo) is MIT. De stijlteksten, gidsen en prompts zijn **CC BY-NC 4.0, dus alleen niet-commercieel met naamsvermelding**; voor commercieel gebruik is een aparte licentie nodig. De demofilms en hun beelden zijn CC BY 4.0, zes verteltracks vallen erbuiten. Films die je er zelf mee maakt, zijn van jou, ook commercieel.

**Wat dat voor Nathan betekent**
- Het doet iets verwants aan wat EL CARTEL zelf al kan: een film uit een draaiende canvas- of WebGL-wereld halen. Voor een trailer van EL CARTEL is de vorm de lat: een vaste tijdstap per beeld, geluid in één tijdlijn, en een storyboard dat Nathan vooraf mag goedkeuren. Zie ook [[notities/2026-12-03 golden-line eindeloze treinrit in three.js WebGPU]], dat laat zien hoe een film beeld voor beeld uit de draaiende wereld komt. (HyperFrames hierboven doet iets vergelijkbaars vanuit HTML; ik vergeleek de twee niet.)
- De **stijlteksten zijn niet commercieel**. EL CARTEL wordt mogelijk verkocht, en ETF is een bedrijf; dan mag Nathan de `STYLE.md`-bestanden niet zomaar als sjabloon gebruiken. De code (MIT) mag wel. Als lat om te lezen en op te letten hoe een stijl in getallen wordt beschreven, is er geen bezwaar.
- De stijlen zelf (houtsnede, miniatuur, neon) passen weinig bij het tropische eiland-spel. Dit is een bron voor het maken van een trailer, geen stijl voor het spel.
- **Niet installeren** zonder Nathans OK; het schrijft volgens een zoekresultaat (niet in de README bevestigd) naar `~/lemo-opuscar` en wil ffmpeg en Python. Lees eerst `DIRECTOR.md`.

## Aanvulling 2026-12-04: de lijst van 12 repos van @flxrnc
Op 4 december postte @flxrnc een eigen lijst van 12 repos ("Design. Styles. Characters. 3D. Cuts. Motion."). Ik las de tekst via de openbare spiegel fxtwitter. De post citeert de playbook hierboven en hangt de repos aan een vaste pijplijn: **brief, dan shots, dan animatie, dan review, dan publicatie**. Lemo-Opuscar, three.js, Blender MCP, video-use, HyperFrames, Remotion en FFmpeg staan al in deze notitie of in [[notities/2026-12-03 Vijf open repos voor 3D uit een foto]]. Nieuw nagekeken:

| Repo | Wat het doet | Licentie | Stand |
|---|---|---|---|
| **Open Design** (`nexu-io/open-design`) | Een lokale werkplek waar je bestaande coding-agent (Claude Code, Codex, Cursor) een prototype, site, dia's of video maakt volgens een design system in een `DESIGN.md`. Er zit zelf geen agent in. Export naar HTML, PDF, PPTX en MP4 (via HyperFrames). | Apache-2.0 | ~110,9k sterren, 3.890 commits. Desktopapp voor macOS en Windows, of Docker. |
| **mg-styles-15** | 15 motion-stijlen, elk een film van 10 seconden, door Opus 5.5 in code geschreven op één prompt. Prompts en broncode zitten erbij. | MIT voor code, prompts en films. De geluidssamples zijn CC0, de lettertypen zitten er niet in en hebben een eigen licentie. | 4,4k sterren, 35 commits |
| **line-art-animation** | Een Claude-skill en TypeScript-bibliotheek voor lijntekeningen in SVG die lopen en reageren, met een dag-nachtcyclus | MIT | 1,5k sterren, maar slechts 7 commits |
| **EffectCraft** | Een motion-graphics- en compositing-programma in Rust: lagen, keyframes, 308 effecten, 3D-camera's, Lottie in en uit | MIT of Apache-2.0 | Eerste commit op 1 oktober 2026. De maker noemt het **alpha, niet voor klantwerk**. |
| **GSAP** | De bekende animatiebibliotheek voor het web | niet apart nagekeken | - |

**Wat dat voor Nathan betekent**
- **De pijplijn is de les, niet de lijst.** Brief, shots, animatie, review en publicatie: dat is dezelfde volgorde als "eerst de timing schrijven" en "bouwen en keuren scheiden" uit de playbook. Voor een trailer van EL CARTEL of een ETF-video: een shotlijst met getallen vóór er code komt, en een aparte keurder vóór de export.
- **mg-styles-15 is de bruikbaarste lat in deze lijst:** de prompt en de broncode staan naast de film, en alles is MIT. Je kunt dus zien welke prompt welk resultaat gaf. Dat kan in tegenstelling tot de stijlteksten van Lemo-Opuscar ook voor commercieel werk.
- **Open Design** overlapt met wat Impeccable en Hallmark al doen (een design system in een bestand dat de agent volgt). Het is een lat voor hoe je een `DESIGN.md` opzet, geen reden om een nieuwe werkplek te installeren.
- **EffectCraft** is te jong (2 maanden, alpha). Pas opnieuw bekijken als er een stabiele release is.
- Niets geïnstalleerd.

## Aanvulling 2026-12-04 (2): de lijst van 18 repos van @0xnicc0
Op 4 december postte @0xnicc0 een tweede, langere lijst: 18 repos "voor animaties die niet naar AI ogen", met als werkwijze storyboard, animeren, polijsten, exporteren, posten. Ik las de tekst via fxtwitter; de video van 35 seconden bij de post heb ik niet gezien. De post citeert een artikel van @seeconvm ("Motion Design with Fable 5.2"), dat ik niet gelezen heb.

Al bekend uit deze notitie of andere notities: HyperFrames, Remotion, Remotion Skills, GSAP, three.js, Manim, Rough.js, line-art-animation, Impeccable en Hallmark. Nieuw nagekeken op de GitHub-pagina:

| Repo | Wat het doet | Licentie | Stand |
|---|---|---|---|
| **Motion Canvas** | TypeScript-bibliotheek die vectoranimaties met generators programmeert, plus een editor met live preview om ze met een voice-over te synchroniseren | MIT | 20,7k sterren, 955 commits; datum laatste commit niet gezien |
| **Theatre.js** | Keyframes in de browser, ook voor three.js en React Three Fiber | Core Apache-2.0, de editor (studio) AGPL-3.0; alleen de core komt in je eindbundel | 13,2k sterren. **De README zegt dat de ontwikkeling "tijdelijk" naar een privérepo is verhuisd.** De openbare repo staat dus stil |
| **anidoodle** | Skill en engine voor handgetekende stijl in code (32 stijlen), deterministisch renderen via Playwright, Remotion of HyperFrames, three.js voor 3D | Apache-2.0 | 2,7k sterren, 316 commits; optioneel geluidspakket van ± 373 MB |
| **Sakuga VFX** | Twaalf gewone UI-knoppen en schuifjes die met anime-effecten indeuken, overschieten en vonken. Eén bestand per knop, zonder afhankelijkheden, alles op één canvas boven de pagina | MIT | 1,5k sterren maar **slechts 4 commits**. De lettering is met GPT Image geschilderd en overgetrokken |
| **Blender MCP** | Laat Claude scènes in Blender bouwen. De link in de post wijst naar `ahujasid/mcp-for-blender` (zonder doorverwijzing), dezelfde maker als het bekende `blender-mcp` | **GPL-3.0**; tot versie 2.3.4 was het MIT | 37,2k sterren |

Motion (React-animaties), anime.js en Lottie-web zijn bekende bibliotheken; hun licentie heb ik niet apart nagekeken.

**Wat dat voor Nathan betekent**
- **Sakuga VFX is de enige directe lat voor EL CARTEL:** hoe knoppen en schuifjes in een menu of HUD reageren met veerkracht en een klein effect. Lees hoe de veer en de effectlaag gebouwd zijn; niets overnemen, het zijn maar 4 commits.
- **Theatre.js** zou keyframes voor tussenfilmpjes in three.js geven, maar de openbare repo staat stil. Niet op bouwen zolang de ontwikkeling privé is.
- **Blender MCP is van licentie veranderd (MIT naar GPL-3.0).** Voor gebruik als losse tool maakt dat weinig uit, maar wie code eruit kopieert, moet het weten. Controleer welke versie in `C:\Dev\3D_PIPELINE` draait, mocht dat ooit belangrijk worden. Let ook op de repo-naam: gebruik de naam die de maker zelf noemt, niet een naam uit een post (zie [[notities/2026-12-03 slopsquatting verzonnen pakketnamen]]).
- **anidoodle** en **Motion Canvas** zijn alternatieven voor uitlegvideo's (bijvoorbeeld voor de ETF-video's), naast Remotion en HyperFrames. Geen reden om ze nu te installeren; eerst één echte vergelijking met wat er al draait.
- De lijst zelf herhaalt vooral de vorige lijsten. De werkwijze (storyboard, animeren, polijsten, exporteren) is dezelfde als die van @flxrnc hierboven.
- Niets geïnstalleerd.

## Links
- Remotion Skills: https://github.com/remotion-dev/skills
- Remotion-licentie en prijzen: https://www.remotion.dev/docs/license/pricing.md
- motion-design-skill: https://github.com/LottieFiles/motion-design-skill
- video-use: https://github.com/browser-use/video-use
- 3D Model Anything: https://github.com/wesbos/3d-model-anything
- Lijst 0xnicc0: https://x.com/0xnicc0/status/2128474607514530100
- TikTok saraevarchive: https://www.tiktok.com/@saraevarchive/video/7714684150149582102
- Playbook-post van @flxrnc: https://x.com/flxrnc/status/2120207374250049675
- Lijst van @0xPromptz: https://x.com/0xPromptz/status/2128481944484610442
- Uitleg van een derde over de playbook: https://www.ai.joaoqueiros.com/blog/fable-5-2-motion-playbook-flxrnc-prompts-15-repos
- Lemo-Opuscar (repo en README): https://github.com/lemomo-ai/lemo-opuscar
- Lemo-Opuscar (README ruwe tekst): https://raw.githubusercontent.com/lemomo-ai/lemo-opuscar/main/README.md
- Melding film in zes stijlen: https://x.com/edgrows/status/2128191654222053878
- Lijst van 12 repos van @flxrnc: https://x.com/flxrnc/status/2128599726844973359
- Open Design: https://github.com/nexu-io/open-design
- mg-styles-15: https://github.com/Vincentwei1021/mg-styles-15
- line-art-animation: https://github.com/JDhruv14/line-art-animation
- EffectCraft: https://github.com/storytold/effectcraft
- Lijst van 18 repos van @0xnicc0: https://x.com/0xnicc0/status/2128859471040454967
- Motion Canvas: https://github.com/motion-canvas/motion-canvas
- Theatre.js: https://github.com/theatre-js/theatre
- anidoodle: https://github.com/alexgreensh/anidoodle
- Sakuga VFX: https://github.com/finktheartist/sakuga-vfx
- Blender MCP: https://github.com/ahujasid/mcp-for-blender
- Verwant: [[notities/2026-12-03 HyperFrames HTML naar video voor agents]], [[notities/2026-12-03 cth9191 animate skill render- en keurlus]], [[notities/2026-12-03 MANIFEST skill één klok en manifest]], [[notities/2026-12-03 Vijf open repos voor 3D uit een foto]], [[notities/2026-12-03 golden-line eindeloze treinrit in three.js WebGPU]], [[notities/2026-12-03 Impeccable en Hallmark ontwerpkeurders]]

## Foto's
![[kijkers/beelden/tt-7714684150149582102.jpg]]

![[kijkers/beelden/x-2128599726844973359.jpg]]
(Schermopname van de post van @flxrnc van 4 december: het begin van de lijst, van Open Design tot three.js. Er is geen resultaat te zien.)

## Onzeker
- **Licentie van de skills-repo:** GitHub vindt geen licentiebestand. Gebruik via Remotions eigen installer is duidelijk bedoeld, maar herverdelen of aanpassen is juridisch niet geregeld. Niet kopiëren naar een eigen repo.
- Oma's bedrijfsgrootte ken ik niet; de drempel van 3 personen komt van de officiële prijspagina, maar lees de volledige licentietekst voor je beslist.
- Uit de lijsten zijn alleen de hierboven genoemde repos gecontroleerd. Niet gecontroleerd: motionmaxxing, huashu-motion, cinetic, onetake, anything2explainer, reanimate, scarlet, OpenScreen, en uit de TikTok-lijst o.a. "anatomy", tldraw, ComfyUI en DESIGN.md. Die tellen niet als goedgekeurd. (Lemo-Opuscar is sinds de tweede aanvulling wel bekeken; mg-styles-15 en EffectCraft sinds de aanvulling van 4 december.)
- De volledige lijst van @flxrnc heb ik niet gevonden; ik las alleen de namen op de schermafbeelding van de TikTok (die is gedeeltelijk afgedekt). De TikTok-tekst kon niet geladen worden.
- **De playbook:** het artikel van @flxrnc is niet gelezen; "40 films", de prompts en de getallen zijn niet nagegaan en komen van de maker, via een samenvatting en een uitleg van een derde. De getallen (170 pixels, dempingsverhoudingen) komen uit die uitleg.
- **Lemo-Opuscar:** de film van 55 seconden en het aantal van "99 stijlen" komen uit de post en de README; ik zag de film niet en draaide niets. Het aantal verschilt per bron: de README zegt nu 99 stijlen, andere lijsten en zoekresultaten noemden 43, 59 of 39 (oudere standen). "Elk beeld door Claude Opus 5.5" en "6 minuten 31" zijn de beweringen van de maker. Of de stijlen er op Nathans model, effort en pc net zo uitzien, is niet getest. De licentiebestanden (`LICENSES/`, `REUSE.toml`) heb ik niet geopend; de licentieverdeling hierboven komt uit de README. De map `~/lemo-opuscar` en het downloaden bij het eerste gebruik komen uit een zoekresultaat, niet uit de README.
- **Aanvulling 4 december:** de video van 34 seconden bij de post heb ik niet gezien. De belofte "nobody can tell my animations are AI anymore" is de bewering van de maker. Van de vier nieuwe repos las ik alleen de GitHub-pagina; datums van de laatste commit stonden er niet bij. Sterren zeggen niets over kwaliteit.
- **Aanvulling 4 december (2):** van de vijf nieuwe repos las ik alleen de GitHub-pagina, zonder datum van de laatste commit. Of `ahujasid/mcp-for-blender` een hernoeming is van `ahujasid/blender-mcp` of een aparte repo, heb ik niet nagekeken; GitHub toonde geen doorverwijzing. De belofte "animaties die niet naar AI ogen" is de bewering van de maker.
- Niets gedraaid of geïnstalleerd.
