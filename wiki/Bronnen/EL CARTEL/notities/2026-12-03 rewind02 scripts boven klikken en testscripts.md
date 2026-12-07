---
bron: https://x.com/rewind02/status/2128095336522477593
aanvulling: https://x.com/rewind02/status/2127733426195247188
datum: 2026-12-03
thema: 6 AI-agents die games bouwen / 3D-pipeline (voertuigen, props, sets)
soort: werkwijze (twee X-posts van één maker, 1 en 2 december 2026, elk met een video van ~21,5 s)
licentie: geen (posts); gebruikte diensten hebben elk hun eigen voorwaarden (zie Onzeker)
commercieel: alleen de werkwijze; Suno-muziek op een gratis plan niet; Seedream en Houdini niet nagelezen
tags: [el-cartel, bron]
---

## Wat het is
Twee korte werkverslagen van @rewind02 (dezelfde maker als de personage-pijplijn en het Unreal-MCP-artikel). In beide stuurt Claude Fable 5.2 Blender en Unreal aan via Python, niet via klikken. Ik heb de posts gelezen via de openbare spiegel api.fxtwitter.com, omdat X een 402 gaf.

**Post 1 (1 december): een neo-noir straat in de regen in Unreal 5.8**, volgens de maker realtime op een RTX 4090. Negen stappen in eigen woorden:
1. Een referentiebeeld per prop (voertuigen, straatmeubilair, borden), gemaakt met Seedream.
2. Tripo zet die beelden om in 3D-props.
3. Gebouwen, gevels en straatdelen worden gemodelleerd in Blender via MCP.
4. Het level wordt met Python-scripts in Unreal gebouwd.
5. Licht, materialen en camera worden ook met scripts gezet.
6. Alleen de rookinstellingen worden met schermbediening afgesteld, omdat een script daar niet bij kan.
7. Regen is een aparte stap: plassen, druppels en strepen op glas en auto's, en rondwaaiend afval.
8. Muziek en geluid komen van Suno, samen met het model.
9. De mens vergelijkt elke shot met de referentiebeelden en geeft feedback.

**Post 2 (2 december): een VFX-shot van een vliegende auto in Blender**, met een video van ~21,5 s (de tekst zegt 18 s). Tien stappen in eigen woorden:
1. Acht referentiefoto's van het voertuig, uit verschillende hoeken.
2. Het model bouwt de auto onderdeel voor onderdeel in Blender-Python. Er is geen gegenereerd mesh.
3. Een subagent leest richtlijnen voor hard-surface-modelleren. Het model krijgt drie vaste bevel-maten en paneelspleten van 4 mm.
4. Een beeldmodel maakt tien ontwerpschetsen van de cockpit, die het model daarna met scripts modelleert.
5. Testscripts laten de deuren door hun beweging lopen en controleren op clipping en op onderdelen die door het glas steken.
6. Een Python-"straatkit" bouwt de set: wandvakken, brandtrappen, leidingen, borden en kabels.
7. De animatie van het opstijgen kostte vier versies.
8. De straalmotoren krijgen pyro uit Houdini 22, met 1.400 deeltjes papier en gruis. Dit staat niet in de melding van de kijker, wel in de post.
9. Het beeld wordt in lagen opgebouwd (licht, jets, rook, hittetrilling, flare) en met Cycles op cloud-GPU's gerenderd.
10. Het geluid bestaat uit zeven lagen publiek-domeinmateriaal, gemengd met ffmpeg.

De twee kernregels van de maker:
- **Laat het model in scripts werken, niet in klikken.** Een script kun je opnieuw draaien en aanpassen. Klikken is alleen voor de paar instellingen die een script niet bereikt.
- **Schrijf testscripts, niet alleen modellen.** Een script dat het eigen werk nakijkt, vangt clipping voor een mens die ooit ziet.

## Waarom waardevol
- **Voertuigen zijn de kern van EL CARTEL** (vliegen, varen, rijden). "Onderdeel voor onderdeel in Blender-Python, met vaste bevel-maten en paneelspleten" is een concrete lat voor een eigen vliegtuig, boot of auto als voorwerp. Het past bij Nathans regel "Blender = voorwerpen", en levert een script op dat je kunt bijsturen, waar een gegenereerd mesh opnieuw gegenereerd moet worden.
- **Een vaste maatset** (drie bevels, 4 mm spleet) maakt een hele vloot consistent. Dat is hetzelfde idee als "een look vastleggen in harde getallen" uit [[2026-12-03 xikhar papercraft skill meetlus]].
- **Testscripts voor geometrie** zijn een poort die een script kan doen: bewegende delen doorlopen en botsingen tellen (deur door glas, wiel door spatbord, propeller door de romp). Dat sluit aan bij [[2026-12-03 glTF-Validator als asset-poort]] en bij de regel "wat een script kan, doet een script".
- **Een straatkit als script** komt overeen met "Unreal = systemen": herbruikbare onderdelen die een script plaatst, geen losse meshes met de hand.
- **Regen, VFX en geluid als aparte lagen of stappen** houden elke laag apart te keuren en te vervangen. Dat is bruikbaar voor tropisch weer, kielzog, rook en motorgeluid.
- **Geluid uit gelaagde vrije opnames** is precies wat `C:\Dev\GELUIDBANK` al mogelijk maakt (Sonniss en Kenney), zonder een betaalde muziekgenerator.

## Hoe te gebruiken
Lat, geen mal. Niets installeren of kopen vanuit deze notitie.
1. Leg in de voertuigbrief voor de Blender-bouwer de lat "eigen geometrie in Python, onderdeel voor onderdeel" en een vaste maatset vast. De maten zelf kies je voor de schaal en de stijl van EL CARTEL; neem niet blind 4 mm over. Bij een three.js-game telt ook het driehoeksbudget, dus elke bevel kost iets.
2. Voeg een geometrietest toe als poort na de export: bewegende delen door hun bereik laten lopen en doorboringen tellen, met een melding "ok, leeg of fout" en een telling. Daarna glTF-Validator.
3. Klikken in Unreal of Blender alleen voor wat geen script bereikt, en dat dan noteren in `C:\Dev\3D_PIPELINE\PIPELINE.md`, zodat de lijst met uitzonderingen zichtbaar blijft.
4. Elke shot of elk asset naast de referentie leggen (stap 9 van post 1). Dat is Nathans regel "klaar = het beeld naast de referentie". Keuren doet volgens Nathans regels een verse keurder op een ander model, niet het bouwende model zelf.
5. Niet overnemen zonder poort: Seedream, Suno, Houdini en cloud-GPU's kosten geld of hebben een licentie die eerst nagelezen moet worden. Voor beelden van props heeft Nathan al `tripo` (eerst `--dry-run`) en een klein beeldbudget (zie CLAUDE.md). Eerst kijken of het voorwerp al bestaat: [[2026-12-02 Kenney Car Kit]], [[2026-12-03 Smithsonian Open Access 3D-mirror]].

## Links
- Post 2, vliegende auto: https://x.com/rewind02/status/2128095336522477593
- Post 1, neo-noir straat: https://x.com/rewind02/status/2127733426195247188
- Openbare spiegel (gelezen): https://api.fxtwitter.com/rewind02/status/2128095336522477593
- Houdini 22 (uitgebracht juli 2026, GPU-pyro in Copernicus): https://www.cgchannel.com/2026/07/sidefx-just-released-houdini-22/
- Suno, rechten op een gratis plan: https://help.suno.com/en/articles/9601601
- Claude Fable 5.2: https://anthropic.com/claude/fable
- Verwant (zelfde maker): [[2026-12-03 rewind02 personage-pijplijn vervorming voor materialen]], [[2026-12-03 Epic Unreal-plugin en Unreal MCP in de praktijk]]
- Verwant: [[2026-12-03 Laat de doeltool keuren, versie vast in de prompt]], [[2026-12-03 Scenario skills Blender- en Unreal-experts]], [[2026-12-03 Dagor War Thunder voertuigschade]], [[2026-12-03 Designing Sound motorgeluid racegames]]

## Foto's
![[kijkers/beelden/x-2128095336522477593.jpg]]
Schermafbeelding van post 2, met stap 1 tot 10.

## Onzeker
- Twee posts van één maker met elk een video van ~21 s. Er zijn geen code, scripts, tijden of kosten gedeeld. De testscripts zijn alleen beschreven, niet getoond.
- Het account noemt zichzelf "distribution via AI UGC": de posts zijn ook reclame voor de maker. "Realtime op een RTX 4090" is niet nagemeten, en zegt niets over een browserbudget.
- 18 s in de tekst tegenover ~21,5 s video. Waarschijnlijk zitten er een titel of extra frames in, maar dat heb ik niet nagekeken.
- Hoeveel van het beeld uit Houdini en de cloud-render komt en hoeveel uit het model, is niet te scheiden. Houdini is betaalde software. Of "sparse pyro" een echte functienaam in H22 is, kon ik niet bevestigen (SideFX noemt GPU-pyro in Copernicus).
- De voorwaarden voor commercieel gebruik van Seedream en de Tripo-uitvoer heb ik niet gelezen. Suno: een gratis plan is niet-commercieel, en betaalde plannen geven alleen commerciële rechten op gedownloade nummers (voorwaarden van september 2026).
- In de posts keurt het bouwende model zijn eigen werk met zijn eigen testscripts. Dat is goed als eerste poort, maar geen blinde keuring.
