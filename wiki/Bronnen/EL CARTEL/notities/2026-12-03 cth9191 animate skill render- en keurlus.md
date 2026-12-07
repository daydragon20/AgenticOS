---
bron: https://github.com/cth9191/animate
aanvulling: https://x.com/iiiichigo_chan/status/2112952754826039562 (artikel "Make Opus 5.5 Animate Anything", 2026-12-03); repos https://github.com/whaleyxbt/claude-motion , https://github.com/howseen-ai/claude-motion-design , https://github.com/LottieFiles/motion-design-skill
datum: 2026-12-03
thema: AI-agents die beeld maken en zelf keuren (video en animatie)
soort: werkwijze (Claude Code-skill met beat-tabel, storyboard en gemeten controles)
licentie: MIT (LICENSE-bestand in de repo); aanvulling: claude-motion MIT (Remotion eigen licentie), claude-motion-design MIT, motion-design-skill MIT
commercieel: ja (MIT); let op: Remotion vraagt boven een drempel een bedrijfslicentie
tags: [el-cartel, bron]
---

## Wat het is
`animate` is een Claude Code-skill die korte animatievideo's volledig in code maakt. Alles wordt frame voor frame en deterministisch op één canvas getekend, in headless Chromium gerenderd (via Playwright) en met ffmpeg tot MP4 omgezet. De skill werkt in rondes, en na elke ronde keurt de mens:
1. intake;
2. verhaalcheck met een genummerde beat-tabel, waarbij feiten online gecontroleerd worden;
3. 2 tot 4 stijlframes, eventueel naast referenties;
4. een storyboard met één keyframe per beat;
5. de build;
6. de oplevering met gemeten controles.

Die controles kijken of snedes op het beatraster vallen, hoe de loudness verloopt, of tekst afgesneden is of overlapt, en wat het tempo van de voice-over is. Er zijn hulpscripts voor stills op vaste tijdstippen, tegelrasters en contact sheets. Een stijl is een plug-in met een eigen `STYLE.md` (regels, palet, bewegingsgewoonten, framechecklist). Ongeveer 2,7k sterren, maar maar 10 commits.

De kijker vond het via een TikTok van @thinxai over animeren met Claude (een skill, beats per frame, regels, design tokens, een rig, frames uit code renderen en falende frames terugsturen). Die TikTok noemt zelf geen bron die ik kon ophalen. Deze repo is de dichtstbijzijnde echte, open bron voor dezelfde werkwijze.

## Waarom waardevol
- **ETF-video's (Remotion):** de structuur beat-tabel → stijlframes → storyboard → build → gemeten oplevering geeft een poort per stap. Daardoor komen fouten vroeg aan het licht en niet pas in de eindrender.
- **Keuren met metingen in plaats van een gevoel:** snedes op het ritme, geen afgesneden tekst en loudness voor de gsm zijn controles met een ja of nee. Dat past bij "klaar is bewijs".
- **EL CARTEL:** dezelfde lus (stills op vaste tijden, een contact sheet, een checklist per frame) werkt ook voor visuele QA van de game en voor een trailer.

## Hoe te gebruiken
Gebruik het als lat. Een video-agent voor de ETF-video's of voor EL CARTEL moet minstens werken met een beat-tabel, een goedkeuring per stap, stills op vaste tijden en gemeten controles bij de oplevering. Neem de structuur over, niet de code en ook niet de stijlen. Niet installeren. De ElevenLabs-connector kost geld en is een poort.

## Aanvulling 2026-12-03: artikel "Make Opus 5.5 Animate Anything"
Een X-artikel (@iiiichigo_chan) beschrijft dezelfde aanpak in 27 secties en verwijst naar een handvol repos. Het meeste staat hierboven al: een video als programma met `seek(t)`, headless renderen, een stilstaand beeld per beat, een verse subagent als keurder. Dat laatste is al Nathans regel. Ook [[notities/2026-12-03 MANIFEST skill één klok en manifest]] en [[notities/2026-12-03 HyperFrames HTML naar video voor agents]] dekken dit. Nieuw en nagekeken zijn deze punten:

- **Veren in gesloten vorm met vaste presets.** Het artikel geeft vier presets (massa 1):

  | Preset | k (stijfheid) | c (demping) | ζ (mijn rekensom) | Gedrag |
  |---|---|---|---|---|
  | Snappy | 320 | 30 | ≈ 0,84 | licht onderdempt |
  | Default | 180 | 24 | ≈ 0,89 | licht onderdempt |
  | Heavy | 90 | 20 | ≈ 1,05 | net overdempt, geen doorschieten |
  | Playful | 220 | 12 | ≈ 0,40 | duidelijk verende stuit |

  ζ is c / (2·√k). De getallen zijn dus consistent met wat de namen beloven. Gesloten vorm betekent dat de positie op tijdstip t rechtstreeks berekenbaar is, zonder stap-voor-stap-integratie. Daardoor blijft elk frame los te renderen.
  - De repo `howseen-ai/claude-motion-design` (MIT, ~0,9k sterren, 32 commits) noemt die veren ook. Hij heeft daarnaast een remake-modus (een bestaande lanceringsvideo frame-exact namaken om van te leren) en controleert op een naad in de loop en op flitsen van één frame.
- **Afrondingsdrift.** Bij 128 BPM en 60 fps duurt een beat 28,125 frames. Rond je dat af op 28 en tel je op, dan zit je na 64 beats 8 frames naast de muziek (64 × 0,125). Dat klopt, ik heb het nagerekend. De regel: reken elk beat-moment vanaf het begin uit, niet door bij te tellen.
- **Eén tijdlijn voor beeld, geluid en keuring.** `whaleyxbt/claude-motion` (MIT, ~1,1k sterren, 15 commits) zet de beats in één `timeline.json`, die de scènes, het geluid en de review allemaal lezen. Het geluid maakt hij met Python zonder samples, gemasterd op −14 LUFS. De review gebeurt op contact sheets met één frame per beat. Daarop controleert hij botsingen, clipping, wachtmomenten, de veilige zone en of het op een gsm leesbaar is.
- **Ontwerpprincipes los van de renderer.** `LottieFiles/motion-design-skill` (MIT, ~4,1k sterren, 9 commits) bevat Disney's 12 principes vertaald naar UI, de koppeling tussen emotie en beweging, en tabellen voor timing en easing. Die tabellen heb ik niet geopend.

**Voor EL CARTEL:** de veer-presets zijn een bruikbare lat voor beweging die vaststaat. Denk aan UI-overgangen, de camera die na een snede bijtrekt, en het overlay-kompas. Gebruik vaste, benoemde presets in plaats van losse getallen per scherm. De driftregel geldt ook voor alles in de game dat op muziek of de radio gesynchroniseerd is. Niets installeren. De rest van het artikel (effortkeuze, "agentschappen rekenen vier cijfers", "ga door tot elke score 8 is") is niet onderbouwd.

## Links
- Repo: https://github.com/cth9191/animate
- TikTok (aanleiding, bron niet bevestigd): https://www.tiktok.com/@thinxai/video/7701000131071462678
- Artikel (aanvulling): https://x.com/iiiichigo_chan/status/2112952754826039562
- claude-motion: https://github.com/whaleyxbt/claude-motion
- claude-motion-design: https://github.com/howseen-ai/claude-motion-design
- motion-design-skill: https://github.com/LottieFiles/motion-design-skill
- Verwant: [[notities/2026-12-03 HyperFrames HTML naar video voor agents]], [[notities/2026-12-03 xikhar papercraft skill meetlus]], [[notities/2026-12-03 MANIFEST skill één klok en manifest]]

## Foto's
Geen foto meegeleverd.

## Onzeker
- Ik weet niet of de TikTok over deze repo gaat. De caption was niet op te halen. "Rig" en "design tokens" komen niet in deze README voor.
- Ik heb alleen de README gelezen en geen scripts gedraaid. Of de controles betrouwbaar zijn, is niet getoond.
- 10 commits tegenover 2,7k sterren: het project is jong en mogelijk vooral populair, niet beproefd.
- De renderer is HTML/Canvas en niet Remotion. Voor de ETF-video's moet de werkwijze dus vertaald worden, niet gekopieerd.
- **Aanvulling, wat ik niet zag:** het artikel zelf heb ik alleen via een samenvatting van de spiegel (api.fxtwitter.com) gelezen, niet in volle tekst. Rigs met ouder-kind-onderdelen, een hash-controle op determinisme en het meten van dode beats met pixelverschillen staan in het artikel, maar niet in de README's die ik nakeek. Van de stijlpakketten, de muziekvideo-skill en PDoomVideo heb ik licentie en inhoud niet gecontroleerd.
- **Aanvulling, vroeg werk:** alle drie de nagekeken repos hebben weinig commits (9 tot 32). Ze zijn jong, niet beproefd.
