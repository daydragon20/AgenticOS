---
aliases: ["Tornyol Cinematic"]
tags: [tornyol, threejs, film]
---

# Tornyol Cinematic

Een automatisch geregisseerde **real-time film** (geen game) in de browser voor een Franse presentatie:
de [[Tornyol drone referentie|Tornyol]]-drone vliegt door een muggenrijk moeras bij zonsondergang, neutraliseert
muggen in slow-motion close-ups, en vliegt dan over de palmgordel naar een witte tropische kust met een grote
zonsondergangzee. Gestart op 26 september 2026.

- **Map:** `C:\Dev\TORNYOL_CINEMATIC`
- **Bekijken:** dubbelklik `START.cmd` → opent http://127.0.0.1:8765/index.html (lokale Python-server)
- **Toetsen:** `F` volledig scherm · `D` verborgen debugpaneel (tijdlijn-scrubber, fps, shotnaam) · `R` herstart ·
  spatie pauze · ←/→ 2 s zoeken · `Q` kwaliteit wisselen · `T` eindtitel aan/uit
- **URL-vlaggen:** `?t=34` start op 34 s · `?q=low|medium|high|ultra` · `?freeze` · `?inspect=drone|mosquito|cam`
  (asset-inspectie, zie [[Werkwijze visuele QA]])
- **Offline:** Three.js r185 zit in `vendor/` (gekopieerd uit ECLIPSE_WEB), dus geen internet nodig.
- **Geen artifact-link:** Nathan kan claude.ai-artifacts niet openen; lokaal of (met akkoord) Vercel.

## De film (±118 s, dan houdt het eindbeeld aan)
| tijd | shot |
|---|---|
| 0–3,6 | pickup: lage camera in het rietkanaal, drone vliegt over de lens het beeld in |
| 3,6–12,8 | hero follow: achter de drone, geleidelijke onthulling, focus van drone naar riet |
| 12,8–19,6 | environment reveal: kraan omhoog over het moeras naar de hotspot |
| 19,6–25,6 | target acquisition: over-de-schouder, sonar-pings, focus-pull naar de zwerm |
| 25,6–56 | drie kills: establish → target track → sneller → extreme close-up in 1 % slow motion → flits |
| 56–64 | montage: slalom door de zwermclusters, 8 kleine kills |
| 64–80 | exit: klimmen over het palmbos, de zee opent zich |
| 80– | finale langs de kustlijn het zonlicht in, drone in voor/middengrond |

## Architectuur (één eigenaar per bestand)
`src/core` (engine met omgekeerde float-diepte, klok T/s, kwaliteit, ruis, texturen, atmosfeer) ·
`src/world` (geo = énige hoogtefunctie, terrein-LOD, water, vegetatie, velden) ·
`src/actors` (drone, mug, zwerm) · `src/fx` (flits/deeltjes/ping/stofjes) · `src/post` (DOF, motion blur,
god rays, bloom, AgX-grading) · `src/cinema` (tijdlijn, vluchtplan, regisseur) · `tools/` (Blender-bouwscripts,
opnametools). Details: `docs/ARCHITECTURE.md` in de projectmap. Technieken: [[Three.js cinematische technieken]].

**Twee klokken:** T = filmtijd (camera's), s = verhaaltijd = ∫ timeScale dT (alles wat beweegt). Slow motion
verlaagt timeScale terwijl de camera op T doorbeweegt; s is getabelleerd dus zoeken is exact.

## Assets
- **Drone:** Blender-script `tools/blender/build_drone.py` → `assets/tornyol.glb`, gebouwd op de gemeten maten
  uit VITA_ET_PAX (`BOUWBLAD_A11.md`): 95,0 × 95,0 × 24,0 mm, 91 vakwerkgaten als echte geometrie.
- **Mug:** procedureel in `src/actors/mosquito.js` naar `BOUWBLAD_A10.md` (Culex pipiens ♀), drie LOD's.
- **Vegetatie:** procedureel (riet in 3 groeistadia, lisdodde, zegge, taro, waterlelies, dode bomen, kokospalmen,
  stenen, stammen, strooisel), ecologische zonering + chunk-LOD-instancing.

## Tweede ronde 26-09-2026 (feedback Nathan, letterlijk in `docs/FEEDBACK_2026-09-26.md`)
Nathans regel: "niet direct doen wat ik zeg — zet het in de context van het geheel". Elke opmerking is een
kijkerswaarneming; zoek de oorzaak in het systeem.

| Nathan zag | Oorzaak (gemeten) | Oplossing |
|---|---|---|
| bewegingen niet smooth, draaiende camera's schokken | camera draaide tot **8.987 °/s**: overgangen lerpten posities in een rechte lijn dóór het onderwerp | vooraf gebakken camerasporen (120 Hz), overgangen als **boog rond het onderwerp**, faseloze Gauss-afvlakking in onderwerp-relatieve ruimte, harde sneden waar een regisseur zou snijden → max **94 °/s**, p95 **32 °/s** |
| omgeving vaak vaag | DOF-shader gebruikte de **diameter** van de onscherptecirkel als **straal** → alles 2× te wazig; plus f/1,8–2,8 | factor ½ + lensbeleid per shot: omgeving f/13–16, drone f/11–16, macro "probe-lens" f/22–32 |
| mug stopt ineens met bewegen | tijdschaal viel in < 1 s van 1 naar 0,01 en de camera stond stil | **exponentiële snelheidsramp** (log-lineair tot 0,3 %) terwijl de camera blijft bewegen; daarna "vooruit schieten" tot 1,22× |
| mug botst tegen de drone, explosie niet goed | mug kwam horizontaal op de **ringwand** af | ring schuift ónder de mug door, inzuiging trekt hem 8 mm omlaag door de open bovenkant op het blad (opgelost met 0,000 mm fout); **lichte** kanteling (11°); mug valt in 16 stukken uiteen (kop, borststuk, achterlijf in 2, poten, vleugels) met gesloten-vorm-fysica (luchtweerstand) + glinsterende schubben; geen flits |
| camera stond verkeerd bij de kill | camera aan de rechterkant, knippende propeller linksvoor → hele drone ertussen | per kill de propeller die naar de camera wijst (FL/FR) |
| einde: echt einde, drone verdwijnt, zicht over de map | — | langsvlucht op 30 cm in superslowmotion (2 %) met titel, drone schiet het zonnepad in (19 m/s), camera klimt tot 170 m |
| moeras moet bellen hebben | — | methaanbellen (vaste bronnen, stootjes), dunne-filmkoepels, barsten in rimpels, Minnaert-toon in het geluid |
| zwerm te weinig zichtbaar | subpixelmuggen vielen kwadratisch weg | 1.500 muggen, lineaire dekking, vleugelglans tegen de zon |
| palmen als een hek | losse palmen op kaal zand, gelijke hoogte | palmgroepjes (1–4 stammen, ongelijke hoogte) + **kuststruikgewas** (canopy-laag) dat de stammen afdekt |
| geluid, "goed berekend" | — | volledig procedureel (`src/audio/`): bladpassagefrequentie × toerental met Doppler via looptijd, vleugelslag 350 Hz, slow-mo-conventie, Minnaert-bellen, branding gesynchroniseerd met de golfshader, ingetogen score |

Andere vondsten: de mist gaf **NaN (zwart terrein) op 140 m hoogte** (exp-overloop, herschreven als verschil van
dichtheden); verborgen objecten werden pas bij hun eerste verschijning gecompileerd (seconden hapering vlak voor de
eerste kill) → alles vooraf compileren; headless Edge knijpt rAF na een tijd tot **1 Hz** → `window.__renderAt`.

**Video:** `tools/render_video.mjs` → `TORNYOL_film.mp4` (60 fps, 1920×1080, geluid offline gerenderd met dezelfde
engine uit een log per beeld). **Startscherm** in de browser: "Cliquez pour commencer" (geluid vraagt een klik).

## Zie ook
[[Werkwijze visuele QA]] · [[Three.js cinematische technieken]] · [[Tornyol drone referentie]] ·
[[Meten wat er echt gebeurt]] · [[ECLIPSE webgame]]
