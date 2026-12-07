# Blender-referenties uit Nathans Instagram-likes (EL CARTEL)

> Run van 2026-12-06 (nacht, eenmalig, alleen kijken). Bron: Nathans eigen account, `your_activity/interactions/likes`. Niets geliket, gevolgd, bewaard of gereageerd. Tekst per post gelezen met `fetch` op de publieke post-pagina (`og:description`), 3 s tussen aanvragen. Links: [[EL CARTEL bronnen]] · [[thema's]].
> Eerlijk vooraf: dit is een eerste ronde. De video zelf kon ik niet afspelen; wat in de tabellen staat komt uit de bijschriften (de maker zelf), plus 12 schermbeelden. Alles wat niet in een bijschrift stond, heb ik niet verzonnen.

## Telling
- Miniaturen geladen in de likes-lijst: ≥ 100 (de lijst laadt 28 per keer, daarna scrollen).
- Posts echt geopend en tekst gelezen: **72** (index 0–42 en 43–80 met gaten).
- Bruikbaar voor EL CARTEL (3D, Blender, CGI, game-techniek, sfeer): **± 36**.
- Niet relevant: **29 posts van `papierpresent`** (jute tassen, mei–aug 2026, een zakelijk account) en een paar losse (TI-84 wifi, ballon-raket, editing-reel, `@googlegemini`-grap).
- Niet geopend: 11 miniaturen weigerden de klik (index 54-56, 63-65, 72-74, 81-82; allemaal in het `papierpresent`-blok) en index 83–99 heb ik niet geprobeerd, omdat de likes voorbij index 42 (begin december → mei) alleen `papierpresent` zijn. Er kunnen dus nog oudere relevante likes achter staan.
- Max 150 posts, wachttijd ≥ 3 s, geen waarschuwing, geen CAPTCHA, geen loginpagina. Eén keer vroor de JS-aanroep (45 s time-out) en één keer een batch; de tab bleef bruikbaar. Tab gesloten, groep leeg.

---

## De graafsimulator

**Wat Nathan zag:** een video van een gamestudio met graven in zand: losse korrels bovenop, stukken steen eronder.

**Welke post is dat?** NIET met zekerheid te zeggen. De beschrijving komt uit zijn geheugen en bijschriften zeggen "korrels" of "steen eronder" niet. Drie gelikete posts passen het best:

| Post | Maker | Wat het bijschrift zegt | Beeld |
|---|---|---|---|
| https://www.instagram.com/p/DgiDbGfsNde | sparx.simracing over **Dirt Town** (Skyturns, Early Access 4 dec 2026) | "most insane dirt physics of any simulator… excavator, dozer, wheel loader" | ![[kijkers/beelden/ig-like-1.jpg]] |
| https://www.instagram.com/p/DgIttwFuyBd | siteworks_simulator | graven met een graafmachine in modderige grond, oud spoor afbreken | ![[kijkers/beelden/ig-like-2.jpg]] |
| https://www.instagram.com/p/Dgfywl1thi1 | rockandtorque (Rock & Torque) | "soil runs on Bekker and Mohr-Coulomb terramechanics, own numbers for sand, snow, mud and clay" | ![[kijkers/beelden/ig-like-3.jpg]] |

Ook in de likes: `d1rthouseproductions` (Dirt Town, https://www.instagram.com/p/Df1bE4nOi80), `ridgelinedh` (trail bouwen, https://www.instagram.com/p/DgCHKyrAqeL, ![[kijkers/beelden/ig-like-4.jpg]]), `rockandtorque` devlog kaart uit lidar (https://www.instagram.com/p/DgZhhahRHO4).

**Open vraag aan Nathan (1 regel):** stuur de link van de reel, dan kan een volgende ronde de bijschriften en reacties lezen en de studio vastzetten. Zonder antwoord blijft Dirt Town de beste gok (ONBEVESTIGD).

**Het principe + bouwplan voor three.js:** zie hieronder (onderzoek van een sonnet-agent, 18 zoekopdrachten, 24 pagina's). Kort: meerlaags heightfield (rots, zand, losse hoop, vocht) in een float-texture + schep-pass + avalanche-pass (hoek van rust, massabehoud) + 20-60k korrel-instances rond de schep + terreinshader die zand/steen mengt. Er is **geen openbare techniekuitleg** van Dirt Town, Siteworks of Rock & Torque gevonden: de enige echte uitleg bestaat van Spintires/MudRunner, Farming Simulator 25 en Unigine Earthworks.

### Onderzoek graaf-/zandsimulator (three.js, browser, 30 fps) - 06-12-2026

Methode: openbare bronnen, geen login. 18 zoekopdrachten (alle gaven resultaat, 2 over een kandidaat zonder treffer), 24 pagina-ophalingen: 16 ok, 7 fout (403/redirect/PDF te groot of onleesbaar), 1 leeg. Alles tussen [..] is een bron-url. "ONBEVESTIGD" = geen primaire bron gevonden.

#### 1. Kandidaten (wie, wat is openbaar, welke techniek)

| Kandidaat | Maker | Primaire techniekuitleg? | Wat wel bekend is |
|---|---|---|---|
| Dirt Town | Skyturns (c) Joakim Tall, Early Access 04-12-2026, demo sinds 13-11 | NEE, geen devlog/GDC/blog gevonden. Steam-nieuws: 1 extern bericht, geen techniek. ONBEVESTIGD | "Hele site is een simulatie", gelaagde materialen (zand anders dan klei), vocht beinvloedt grip, water stroomt, rotsen/bomen werken op de grond [https://store.steampowered.com/app/5275590/Dirt_Town]. Eisen: DX12 SM6.2, 6-kern CPU met AVX2, RTX 3060 min [zelfde url] -> zwaar, maar dat bewijst geen GPU- of deeltjesmethode |
| (idem) | | Alleen een review: "aarde breekt in deeltjes en voegt zich weer samen", geen developer-citaat [https://en.univers-simu.com/news/dirt-town-avis-steam-acces-anticipe-235257/] | Wiki-sites (dirttown.wiki) bevatten alleen marketingtaal, geen techniek [https://www.dirttown.wiki/reddit/Dirt-Town-devlog] |
| Siteworks Simulator / @siteworks_simulator | niet gevonden | NEE. Geen Steam-, itch- of webpagina onder die naam in 3 zoekopdrachten. ONBEVESTIGD | Mogelijk verwant: Groundwork Simulator (XYZ Studio): "gedetailleerde bodem- en waterfysica belasten de CPU", hydraulisch gevoel bij graven, geen uitleg over methode, geen devlog [https://store.steampowered.com/app/5306540] [https://groundworksimulator.com] |
| Rock & Torque | onbekende indie, site rockandtorque.com | Geen technische post; 6 korte Instagram-devlogs (winch, lockers, rivier...) [https://rockandtorque.com/] | Op de site: 240 Hz fysica, banden zakken in zacht, modder 2 cm vs nat 9 cm spoor, klei plakt in profiel en vliegt in klonten weg, terrein uit publieke lidar (30 M punten, 1 m raster, rotslaag 12,7 graden gekanteld) [zelfde url]. Bekker/Mohr-Coulomb en eigen waarden per grond staan NIET op de site: ONBEVESTIGD (komt uit Nathans beschrijving). YouTube niet gelezen (cookie-redirect) |
| RidgeLineDH | niet gevonden | NEE (2 zoekopdrachten, alleen andere downhill-games). ONBEVESTIGD | - |
| Spintires / MudRunner / SnowRunner | Saber / Oovee | JA, oude maar echte developeruitleg (Spintires) [https://gamedeveloper.com/programming/mud-and-water-of-spintires-mudrunner] | Per blok van 16x16 m een 2D-modderraster (128x128 textuur met modderhoogte); de CPU tekent "primitieven" (wielposities, penetratie) in die textuur, de GPU verplaatst er de vertices mee; zelf "empirisch"; modderdeeltjes alleen decoratief, op CPU. Voor SnowRunner geen openbare uitleg gevonden |
| Farming Simulator 25 | Giants | JA, ontwikkelaarsinterview [https://www.farming-simulator.com/newsArticle.php?news_id=569] | Vervormingsraster 12,5 cm, alleen tegels met vervorming opgeslagen en gecomprimeerd, geometrie 0,125 m via quadtree, verre vervorming in virtuele textuur; verwerking op de CPU met SIMD |
| Unigine "Earthworks" (demo) | Unigine | JA, korte doc [https://raw.githubusercontent.com/unigine-engine/ai-docs/main/ai_docs/md_docs/sdk/demos/earthworks.md] | Graaf: terreinvolume in de schep wordt gevoxeld; bij storten terug "gebakken" in de heightmap; gestort zand = deeltjessystemen + terreinpenselen. Demo alleen in betaalde Sim-SDK |
| Teardown | Tuxedo Labs | niet onderzocht in deze run (geen bron opgehaald) | Voxel-wereld; voor een open veld te zwaar in browser, niet aanbevolen |

Conclusie eerlijk: de video die Nathan zag is niet met zekerheid te koppelen. Beschrijving "losse korrels + steen eronder" past in gedrag bij Dirt Town (gelaagd + "deeltjes", maar ONBEVESTIGD hoe) en bij het gangbare hybride patroon hieronder. Vraag Nathan de reel-link: dan kan een volgende ronde de beschrijving/reacties lezen.

#### 2. Wat de literatuur en open bronnen zeggen (basis voor het bouwplan)
- Heightfield-zand met hoek van rust: bij te steile helling tussen buurcellen gaat het teveel naar de buren tot de helling klopt [https://arxiv.org/html/2509.06469v1] (beschrijft het Onoue/Nishita-model; origineel CGF 2005 https://diglib.eg.org/handle/10.2312/CGF.v24i1pp051-060, volledige tekst niet gelezen).
- Meerlaagse heightmaps, zand glijdt weg boven de hoek van rust, water/sediment via virtual pipes, ook overhangen [https://diglib.eg.org/items/deefa865-6a25-4463-adcd-d8de2b37507e/full] (VMV 2024, Nilles e.a.; PDF gaf 403, alleen zoek-samenvatting gelezen).
- GPU-heightfield met meerdere materiaallagen en avalanching: Stava 2008 [https://www.cs.purdue.edu/homes/bbenes/papers/Stava08SCA.pdf] (alleen via samenvatting).
- Realtime heightfield zand+water op GPU, operator splitting, SIGGRAPH Asia 2023 [https://history.siggraph.org/?p=214438] (geen framerate-cijfers op die pagina).
- Vrije code: SoilMachine (MIT, C++, lagen per cel als gelinkte lijst, deeltjes-erosie, geen hoek van rust) [https://github.com/weigert/SoilMachine]. three.js (MIT) [https://raw.githubusercontent.com/mrdoob/three.js/dev/LICENSE]. De papers hebben geen (gecontroleerde) codelicentie: alleen idee overnemen, zelf schrijven.
- three.js WebGPU-voorbeeld met 200k GPU-deeltjes: 3 opslagbuffers (positie/snelheid/kleur), een compute-kernel per deeltje, 1 sprite met instancing, 1 `renderer.compute` per frame [https://github.com/mrdoob/three.js/blob/dev/examples/webgpu_compute_particles.html] (licentie: repo is MIT; bestandsheader niet apart gecontroleerd).

#### 3. Bouwplan A (AANBEVOLEN): meerlaags heightfield + korrel-instances
Dit is mijn ontwerp op basis van bovenstaande bronnen; kosten zijn schattingen, NIET gemeten.

Datastructuur (1 float-textuur, RGBA32F, 512x512 = 4 MB; 1024x1024 = 16 MB):
- R = rotshoogte (statisch, behalve breken), G = zanddikte, B = losse-hoop dikte (net gevallen, wil nog stromen), A = vocht/verdichting (0..1). Oppervlak = R+G+B. Twee exemplaren voor ping-pong. Wereld 40x40 m -> cel 7,8 cm.
- Rotsstukken: instanced meshes op de rotslaag; half bedekt door zand = de depth-test regelt het gratis.
- Materiaaltabel (uniforms): hoek van rust zand droog ~34 graden (tan 0,67), nat ~45, grind ~40 (rond getallen, via https://en.wikipedia.org/wiki/Angle_of_repose; tune op gevoel). Rots verplaatst nooit door de avalanche.

GPU-stappen per frame (WebGPU: compute-kernels per cel; WebGL2: full-screen passes met ping-pong render targets, vereist EXT_color_buffer_float):
1. Schep-pass: voor cellen in de schepvoetafdruk (ellips in schep-ruimte, diepte tot de schepbodem): verwijder min(zand, schepdiepte). Schrijf verwijderd volume per cel naar een kleine reductie-RT; 2x2-som-passes tot 1x1 en lees 1 pixel asynchroon (PBO/fence of `readRenderTargetPixelsAsync`) -> `V_verwijderd` weet de CPU 1-2 frames later. Zand wordt NIET direct weggegooid: het gaat in de emmer (scalar `lading`).
2. Lading + korrels: CPU houdt `lading` bij; bij kantelen/storten spawnt het N = lading / v_korrel korrels (v_korrel kies zo dat N <= 20k tegelijk). Korrel-staat in 2 textures (positie, snelheid), 256x256 = 65k plekken, of storage-buffers in WebGPU.
3. Korrelstap: gravitatie, wrijving tegen schepwand (CPU geeft schep-pose als uniforms), botsing met heightfield (1 textuurlezing). Bij contact met oppervlak en lage snelheid: "afzetten" = de korrel verdwijnt en voegt v_korrel toe aan B-kanaal op die cel via een additieve splat-pass (puntensprite 1 px, blending ONE/ONE).
4. Avalanche (thermische erosie), 4-8 iteraties/frame, in 2 passes voor exacte massabehoud: pass 1 per cel voor elk van 4 (of 8) buren: stroom_ij = k * max(0, (h_i - h_j) - dx*tan(phi)), alleen uit B en G (nooit R), geschaald zodat de totale uitstroom <= beschikbare zand van de cel; schrijf de 4 uitstromen in een RGBA-RT. Pass 2: elke cel telt eigen uitstroom af en de instroom van de 4 buren erbij. B-kanaal zakt langzaam naar G (hoop wordt zand, vocht verdicht).
5. Normalen uit centrale differenties in de shader (niet opslaan).

Rendering:
- Terreinmesh 256x256 of 512x512 vertices (~0,13-0,5 M driehoeken); vertex-shader leest hoogte uit de textuur (vertex texture fetch, werkt in WebGL2 en WebGPU).
- Materiaalmenging in de fragment-shader: zanddikte G+B > 2 cm -> zandtextuur met korrelnormaalmap (tegelbaar, triplanar), anders steen; smoothstep over 2 cm. Doorsnede-strata (kleurbanden op wereld-y) voor de wanden van de put.
- Korrels: 1 InstancedMesh of sprite (voorbeeld uit sectie 2) van laag-poly octaëder/kubus 6-8 driehoeken, 20-60k stuks; alleen rond de schep en in de lucht. Op de rest van het oppervlak de normaalmap, geen losse korrels (dat is wat veel games doen: Spintires-modderdeeltjes zijn alleen decoratief).
- Beperking: een heightfield kent geen overhangen of tunnels; wanden worden steil uitgerekt (mits triplanar mooi genoeg). Overhang = meerlaags (Nilles 2024), ruim duurder: niet in versie 1.

Geschatte kost per frame (schatting, niet gemeten; 512x512, 8 avalanche-iteraties):
- ~18 passes x 262k cellen = 4,7 M celupdates x ~10 lezingen -> ruim onder 2 ms op een gewone laptop-GPU, ~3-6 ms op mobiel.
- Korrels 65k + terrein 0,5 M driehoeken: 2-4 ms. Totaal doel <= 8 ms GPU, CPU <= 2 ms (33 ms is het 30 fps-budget).
- Meetpoort voor de bouwer: eigen frame-timer + `EXT_disjoint_timer_query_webgl2`/WebGPU timestamp-query; test op de trage doelmachine, niet alleen op Nathans pc.

Testbaar bewijs (verplicht): (a) massatest: som(G+B) + korrels*v + lading blijft binnen 0,1% na 1000 frames scheppen/storten; (b) hoop zakt naar helling <= phi+2 graden na ~2 s; (c) rots blijft onaangeroerd na graven; (d) 30 fps gemeten op laagste doelmachine; (e) beeld naast een referentiebeeld van de video.

#### 4. Bouwplan B (VEILIGE FALLBACK, CPU): lokaal venster
Gebaseerd op wat Spintires en Farming Simulator openbaar doen (CPU-logica, GPU alleen tekenen).
- Dezelfde lagen als Float32Array (256x256x4, 1 MB), `THREE.DataTexture` met `needsUpdate` voor het gewijzigde rechthoekje (texSubImage via partial update, anders hele 1 MB: past nog).
- Avalanche alleen in een actief venster 64x64 rond schep en recente stortplek (4k cellen x 8 iteraties = 33k celupdates/frame, < 1 ms in JS), venster sluit als niets meer beweegt.
- Korrels: 2-3k sprites op de CPU met simpele kogelbaan, alleen decoratie; afzetten telt volume bij B op. Geen GPU-compute nodig, werkt overal in WebGL2.
- Zelfde renderpad als plan A, dus de bouwer kan A bouwen bovenop B en terugvallen met 1 vlag.

#### 5. Andere technieken (kort, met reden)
- C. Stempel-heightfield (Spintires): schep/wiel tekent een primitief in een textuur, geen relaxatie. Goedkoopste, ziet er "empirisch" uit, geen hopen die inzakken. Goed voor sporen/banden.
- D. Voxel in de schep + terugbakken in heightfield (Unigine Earthworks): geeft echt "deel van de grond zit in de schep"; in plan A vervangen door scalar `lading` + korrels, bijna hetzelfde effect, veel goedkoper.
- E. Volledig deeltjes/continuum (MPM/DEM, mogelijk wat Dirt Town toont): bronnen in zoekresultaat melden dat zelfs GPU-hybride methoden vaak niet realtime zijn [https://par.nsf.gov/servlets/purl/10493926 samenvatting niet leesbaar; zie zoekresultaat]. Niet aanbevolen voor browser/30 fps; ONBEVESTIGD of Dirt Town dit gebruikt.
- F. Height-field zand+water (Su e.a. 2023): GPU-vriendelijk, later uitbreiden voor modder/water; geen code, alleen paper.
- G. Terramechanica (Bekker pressure-sinkage, Mohr-Coulomb, Janosi-Hanamoto): echte wielmodellen voor voertuigen, niet nodig voor een graafschep. Achtergrond: https://dev.to/richard_minsoogo/terrain-conditions-and-wheel-ground-mechanics-ch04-terramechanics-and-soil-interaction-en-2dld . Eventueel later per grondsoort: grond-parameters ~ hoek van rust + stijfheid.

#### 6. Volgorde voor de bouwer en open punten
1. Plan B eerst (1 dag): heightfield + schep + avalanche + terreinshader. 2. Korrels + lading. 3. Plan A GPU-pad achter vlag (WebGPU als `navigator.gpu` bestaat, anders WebGL2-ping-pong met GPUComputationRenderer uit three.js examples (MIT)). 4. Rotsstukken + strata. 5. Meten op de trage machine.
- WebGPU-browserdekking en `readRenderTargetPixelsAsync` zijn in deze run NIET gecontroleerd: bouwer test `navigator.gpu` en valt terug.
- Niet gedaan/onbevestigd: Teardown-uitleg, SnowRunner-techniek, Dirt Town-engine (Unity/Unreal onbekend), Rock & Torque Instagram/YouTube, volledige PDF's van Nilles 2024 en Su 2023 (403/onleesbaar).
- Gebruik van de bronnen: alleen idee en link; geen code gekopieerd.


---

## Per studio

Beelden van studio's heb ik in deze ronde **niet** opgeslagen (de studio-agent had opdracht alleen te lezen; geen enkel studiobeeld gedownload). Eerste ronde = principes en links; beelden zijn een open punt.

| Studio / maker | Post(s) in de likes | Wat ze doen | Openbare uitleg gevonden? |
|---|---|---|---|
| Needle (needle.tools) | https://www.instagram.com/p/DfZ-qlKMNuL | octahedral impostors in three.js: "from a million triangles to just two", 12 draw calls → 1 | JA (docs + MIT-alternatief agargaro/octahedral-impostor). Mesh Baker is betaald. |
| Tiny Glade (Pounce Light) via guiguiw | https://www.instagram.com/p/DeCS8hHhdSX | geluid: echte opnames van voorwerpen; procedurele bouw per onderdeel | JA, via interview en dev diary (spiegel) |
| chillboats.game | https://www.instagram.com/p/Dea-z7mqpnu ![[kijkers/beelden/ig-like-8.jpg]] | "physics based wake system" | NEE (domein bestaat niet, studio niet gevonden). Patroon: wereld-vaste wake-textuur 512², boot stempelt, oceaanshader leest het voor schuim |
| mogmek_games (Waterfall Dreams) | https://www.instagram.com/p/DgfdVlexK-I ![[kijkers/beelden/ig-like-7.jpg]] | stijl-waterval | JA: het is wél een echte simulatie (PB-MPM, GPU-gebonden), niet "0 % water"; dus geen bewijs voor een goedkope fake. |
| FluidNinja LIVE-2 (Andras Ketzer) | https://www.instagram.com/p/DejaL0OTTea | realtime vloeistof/gas/korrels in UE5 (Niagara) | Deels (403 op CG Channel); niet overdraagbaar naar web |
| Promise Valley | https://www.instagram.com/p/DgiLn8_IUV1 | Mars-stofstorm van 10 lagen | NEE (niet gevonden). Eigen aanpak: 3-4 transparante lagen op halve resolutie |
| Rock & Torque | https://www.instagram.com/p/Dgfywl1thi1 | grond/banden-fysica, kaart uit lidar (30 M punten, 1 m raster) | Alleen site (rockandtorque.com); Bekker/Mohr-Coulomb niet bevestigd |
| detechsworkshop | https://www.instagram.com/p/DfddI8qTOh- ![[kijkers/beelden/ig-like-11.jpg]], https://www.instagram.com/p/DfVynZxTg41 | M.E.C.-voertuig: 6 wielen, 2 vering-systemen, eigen animatiesysteem, Blender | NEE (handle niet gevonden) |
| jordan.gizmos | https://www.instagram.com/p/Dfp2a9RoCtV, https://www.instagram.com/p/DfkPjneo5l7 | "Claude bouwde 64.645 gebouwen van Rome in Blender + three.js" (OpenStreetMap) | NEE; alternatieven (three-map-terrain, blender-osm) staan in de bronnenlijst hieronder |
| conceptstudio3d | https://www.instagram.com/p/DgP2DH5M3zm | "Real Tokyo in Blender", plek kiezen op kaart | NEE |
| elasthic.motion | https://www.instagram.com/p/DgS50RrhEpH | Claude bouwde een Boeing 747-8 in Blender uit openbare tekeningen; assembly, hangar, licht, geluid als code | NEE (maker belooft een map via DM) |

Volledig onderzoek met bron-url, ok/leeg/fout per link: zie het blok "Studio-onderzoek" onderaan.

---

## Per post (bruikbaar)

Kolommen: url · maker · onderwerp · techniek/tool (volgens bijschrift) · wat is hier knap.

### Voertuigen
| Post | Maker | Techniek / tool | Wat is hier knap |
|---|---|---|---|
| https://www.instagram.com/p/Ddgvt19pxnx ![[kijkers/beelden/ig-like-9.jpg]] | kenshin.tx | Ford GT40, "built entirely in Blender" | Licht door een betonnen garage: hard zonlicht, diepe schaduw, rode achterlichten. |
| https://www.instagram.com/p/DgPSA7Gu6gq ![[kijkers/beelden/ig-like-10.jpg]] · https://www.instagram.com/p/DgS1_bCO7PS | jeremy_juchno | Porsche, Blender, CGI-animatie (clay/id-pass getoond) | Geparkeerde wagen in volledige omgeving met planten en gebouw. |
| https://www.instagram.com/p/DfddI8qTOh- · https://www.instagram.com/p/DfVynZxTg41 | detechsworkshop | hard-surface rig, 6 wielen, vering, viewport | Ontzettend veel detail aan een voertuig (kabels, vering); rigged voor terrein. |
| https://www.instagram.com/p/Dgfywl1thi1 | rockandtorque | grondfysica (Bekker/Mohr-Coulomb volgens maker) | Wagen glijdt zijwaarts op natte klei. |
| https://www.instagram.com/p/DgS50RrhEpH | elasthic.motion | 747-8 uit openbare tekeningen, scène als code | Boeing als geheel (assembly + hangar + licht) uit bronnen. |

### Water
| Post | Maker | Techniek | Wat is hier knap |
|---|---|---|---|
| https://www.instagram.com/p/Dea-z7mqpnu | chillboats.game | "physics based wake system" | Wake en schuim op open zee, volgt de romp. |
| https://www.instagram.com/p/DgfdVlexK-I | mogmek_games | GPU-simulatie (PB-MPM) volgens 80.lv | Waterval met spetters over stijlvolle rotsen. |

### Zand, terrein, grond
| Post | Maker | Techniek | Wat is hier knap |
|---|---|---|---|
| https://www.instagram.com/p/DgiDbGfsNde | sparx.simracing / Dirt Town | "dirt physics" | Dozer die een heuvel afgraaft, sporen blijven. |
| https://www.instagram.com/p/DgIttwFuyBd | siteworks_simulator | graven, modder | Groot bouwterrein met bos, water, spoor. |
| https://www.instagram.com/p/DgZhhahRHO4 · https://www.instagram.com/p/Dgfywl1thi1 | rockandtorque | lidar → 1 m reliëf + geologische kaart | Echt woestijnpad uit publieke data. |
| https://www.instagram.com/p/DdllXrwpeJv | cgi_ezio | Blender, Gaea (terrein), SpeedTree (planten) | Cinematische wereld uit eigen hand: heuvels, weiden. |
| https://www.instagram.com/p/DgCHKyrAqeL ![[kijkers/beelden/ig-like-4.jpg]] | ridgelinedh | pad bouwen in terrein | Spoor kronkelt door bos op heuvel. |

### Gebouwen en steden
| Post | Maker | Techniek | Wat is hier knap |
|---|---|---|---|
| https://www.instagram.com/p/Dfp2a9RoCtV · https://www.instagram.com/p/DfkPjneo5l7 | jordan.gizmos | Blender + three.js, OpenStreetMap | 64.645 gebouwen als webtoepassing. |
| https://www.instagram.com/p/DgP2DH5M3zm | conceptstudio3d | Tokio uit data | Kiezen op de kaart, stad komt eruit. |
| https://www.instagram.com/p/DeALNoeuY-j | mattbvfx | 3ds Max, Houdini, Maya, V-Ray, Nuke, Forest Pack | Ruimtehaven ("Nomad Spaceport") met veel sfeer. |
| https://www.instagram.com/p/DgaVS63iuEt | _1000___words_ | procedurele shader, V-Ray/Corona, Forest Pack | Hele omgeving uit simpele geometrie en een shader. |

### Natuur en omgeving
| Post | Maker | Techniek | Wat is hier knap |
|---|---|---|---|
| https://www.instagram.com/p/DgD56yduc5h ![[kijkers/beelden/ig-like-5.jpg]] | walt.com00 | "NO AI. Just Blender", fotorealistische tuin | Dichte vegetatie, zichtbaar in de id-pass. |
| https://www.instagram.com/p/DdhDAjMs9Bq | arttelio | Blender, "A Visit to an Old Friend" | Volledige scène in Blender. |
| https://www.instagram.com/p/DeLFksIPwf3 ![[kijkers/beelden/ig-like-12.jpg]] | habelfx | planeet-close-ups in Blender | Planeet uit een plat vlak, uitgelegd stap voor stap. |
| https://www.instagram.com/p/DgQNUxLP9vs | ciupakfilms | Artemis II, Blender van model tot compositing | 8 maanden aan een kortfilm, alles in Blender. |
| https://www.instagram.com/p/DeZALaLIIT3 | nichenovus | Eevee, cyberpunk-visuals ("begint met een kubus") | Veel looks uit één kubus, Eevee dus realtime. |
| https://www.instagram.com/p/Deo3kxCzNfi | d__u__s__s__o__labs | Blender procedureel, Ableton | "Wobbles": procedurele beweging op muziek. |
| https://www.instagram.com/p/DbIw-dzMMg3 | polyfjord | robot in Blender | Korte opbouw van modelleren tot render. |

### Licht, materiaal, personage
| Post | Maker | Techniek | Wat is hier knap |
|---|---|---|---|
| https://www.instagram.com/p/DfSB6m1tDcc ![[kijkers/beelden/ig-like-6.jpg]] | irina_vanilina | CGI voor Jacques du Manoir-horloges, 3D van technische tekening | Goud en diamant: materialen en licht op productniveau. |
| https://www.instagram.com/p/DeAKxPnx_f4 | arma.animation | gezichtsanimatie (Maya, Fox Renderfarm) | Gelaatsuitdrukking en oog, gemaakt over weken. |
| https://www.instagram.com/p/DeZOnLktOvR | mohammed__shaalan | cinematografie, gezichtsrig, licht | Subtiele bewegingen (knipperen, oogbeweging). |
| https://www.instagram.com/p/DfSJVGmIVmj | mikhail_gilydov | sci-fi, Blender | Sfeerbeeld. |
| https://www.instagram.com/p/Dga7C8pzr2c | heyjazzyj | VFX-intro | Titelsequentie. |

### Techniek, tooling en geluid (geen eigen beeld nodig)
| Post | Maker | Wat |
|---|---|---|
| https://www.instagram.com/p/DfZ-qlKMNuL | needletools | octahedral impostors in three.js / Needle Engine |
| https://www.instagram.com/p/DeCS8hHhdSX | guiguiw | geluid van Tiny Glade nagebouwd in Ableton |
| https://www.instagram.com/p/DejaL0OTTea | fluidninjavfx | FluidNinja LIVE-2 (UE5) |
| https://www.instagram.com/p/DgiLn8_IUV1 | promisevalleygame | Mars-stofstorm met 10 lagen |
| https://www.instagram.com/p/DgET48kmRbE | orbit.builders | open-source "telefoonlijn" voor een agent (geen 3D) |

Niet te beoordelen (bijschrift zegt niets): https://www.instagram.com/p/DgQEFl6OEuA (catmac_visuals), https://www.instagram.com/p/Dgj84PGzm13 (aidendjohnston, "day 131"), https://www.instagram.com/p/DemeFMVoXxc (sam.john.creates).

---

## Technieken die terugkomen

Telling over de ± 36 bruikbare posts (bijschriften; "genoemd" ≠ "gezien").

| Techniek | Genoemd in | Kan het in een browsergame op 30 fps? |
|---|---|---|
| Blender zelf (Cycles/Eevee, "made in Blender") | ± 20 | Alleen als bake: Cycles → texturen, AO, lichtkaarten, impostors. Live path tracing: nee. |
| Vegetatie-scatter (Forest Pack, SpeedTree, geometry nodes) | 4 | JA met instancing + LOD + impostors. Palmen als instanced mesh. |
| Octahedral impostors (Needle) | 1 | JA, bewezen aanpak voor verre bomen/gebouwen; open MIT-code bestaat (agargaro). |
| Procedurele shaders / geometry nodes | 3 | JA in GLSL/TSL, rekentijd per pixel is de grens. |
| Oceaan, wake, schuim | 2 | JA: wereld-vaste wake-textuur 512² + Gerstner/FFT in de shader. Meting nodig. |
| Waterval | 1 | Echte simulatie (MPM) NEE. Goedkope strip-mesh + nevel-sprites: JA (aanname). |
| Grond/zand-fysica (heightfield + korrels) | 4 | JA in vereenvoudigde vorm (zie bouwplan). Volledige deeltjes/MPM: NEE. |
| Terramechanica per wiel | 1 | Eén voertuig: sporen-textuur volstaat. Per wiel voor veel voertuigen: te duur. |
| Photogrammetrie/lidar/OpenStreetMap | 3 | Vooraf bakken tot heightmap/tegels: JA. |
| Rigging voor voertuigen | 3 | JA als glTF met losse knoop-animaties (rotor, gestel), niet skinning. |
| Stofstorm, lagen | 1 | 3-4 transparante vlakken op halve resolutie, JA. |
| Volumetrie, displacement | 0-1 | Alleen goedkope varianten. |

Eerlijk: **geen enkele bron geeft fps-cijfers voor three.js**; kolom 3 is eigen inschatting, niet gemeten.

---

## De lat: top 3 per thema

Dit is de meetlat voor EL CARTEL. "Zeker" = bijschrift of beeld toont het; "?" = niet gecontroleerd.

| Thema | # | Voorbeeld | Wat is hier knap |
|---|---|---|---|
| **Water** | 1 | https://www.instagram.com/p/Dea-z7mqpnu (chillboats) | wake die de romp volgt, schuim dat uitwaaiert |
| | 2 | https://www.instagram.com/p/DgfdVlexK-I (Waterfall Dreams) | spetters en schuim over rotsen |
| | 3 | geen derde water-voorbeeld in de likes | zoek er een in de volgende ronde |
| **Zand en terrein** | 1 | https://www.instagram.com/p/DgiDbGfsNde (Dirt Town) | grond die meegeeft onder een dozer |
| | 2 | https://www.instagram.com/p/Dgfywl1thi1 (Rock & Torque) | woestijnzand en glijdende klei |
| | 3 | https://www.instagram.com/p/DdllXrwpeJv (cgi_ezio) | heuvels en weide uit Gaea en SpeedTree |
| **Voertuigen** | 1 | https://www.instagram.com/p/Ddgvt19pxnx (GT40) | licht en reflectie op lak in een betonhal |
| | 2 | https://www.instagram.com/p/DfddI8qTOh- (M.E.C.) | detail en vering aan een terreinwagen |
| | 3 | https://www.instagram.com/p/DgPSA7Gu6gq (Porsche) | wagen op echte plek met planten en gebouw |
| **Gebouwen** | 1 | https://www.instagram.com/p/DeALNoeuY-j (Nomad Spaceport) | grote havensfeer, V-Ray + Houdini |
| | 2 | https://www.instagram.com/p/Dfp2a9RoCtV (Rome in three.js) | 64.645 gebouwen in de browser |
| | 3 | https://www.instagram.com/p/DgP2DH5M3zm (Tokio) | stad uit echte data |
| **Natuur** | 1 | https://www.instagram.com/p/DgD56yduc5h (walt.com00) | dichte tuin, leest als foto |
| | 2 | https://www.instagram.com/p/DdllXrwpeJv (cgi_ezio) | cinematische weide |
| | 3 | https://www.instagram.com/p/DgaVS63iuEt (_1000___words_) | procedurele omgeving uit simpele geometrie |
| **Licht** | 1 | https://www.instagram.com/p/Ddgvt19pxnx (GT40) | hard zonlicht, diepe schaduw |
| | 2 | https://www.instagram.com/p/DfSB6m1tDcc (horloge) | goud en diamant onder studiolicht |
| | 3 | https://www.instagram.com/p/DgQNUxLP9vs (Artemis II) | ruimte, zon en aarde in één opname |

---

## Wat ik niet kon zien

- Geen enkele video is afgespeeld (alleen een still op een willekeurig tijdstip); wat een shot "knap" maakt, haal ik uit de bijschriften.
- De graafsimulator is niet met zekerheid gevonden (zie boven); geen reel-link, geen studio bevestigd.
- Index 83–99 en de oudere likes (voor mei 2026): niet bekeken. 11 miniaturen weigerden te openen (allemaal in het papierpresent-blok).
- Studiobeelden (≤ 6 per studio): niet opgeslagen. Studio-onderzoek vond 5 van de 10 items niet onder hun naam (ONBEVESTIGD).
- Geen fps gemeten; alle haalbaarheid is inschatting.
- Betaald en dus eerst Nathans OK: Needle Mesh Baker, Tidewater ($75), Three.js Water Pro. Niets daarvan nodig om het patroon na te bouwen.
- Teardown, SnowRunner, de engine van Dirt Town, Rock & Torque op Instagram/YouTube: niet gelezen.

---

## Studio-onderzoek (volledig, met bron-url)

### Onderzoek studios/makers voor EL CARTEL (three.js, 30 fps)
Datum 2026-12-06. Alleen openbare bronnen, geen login, niets gedownload. Status per link: ok = pagina gelezen, leeg = pagina zonder de gezochte inhoud, fout = niet bereikbaar/geweigerd.
Eerlijk vooraf: Instagram-handles uit de likes (chillboats, Promise Valley, detechsworkshop, jordan.gizmos, conceptstudio3d) zijn niet op te sporen via open web. Ik heb dan NIETS verzonnen; zulke items staan als ONBEVESTIGD met alternatieven die wel te staven zijn.

#### (a) Needle Engine / needle.tools: octahedral impostors + Mesh Baker
- Maker: Needle (needle.tools). Mesh Baker maakt octahedral en "pixel" impostors, polygoonreductie en texture-baking in de browser. Bron: https://engine.needle.tools/docs/products/needle-mesh-baker [ok]
- Links: https://engine.needle.tools/docs/products/ [ok]; https://needle.click/mesh-baker leidt door naar https://mesh-baker.needle.tools/ [leeg: alleen titel "Polygon Reduction and Texture Baking in your browser"].
- Techniek: een model wordt vervangen door vooraf gebakken beelden die van kijkhoek afhangen; aanbevolen voor verre/herhaalde objecten en als laatste LOD-stap. Meer opnamehoeken = vloeiender overgang maar meer textuurruimte. Export is .glb met fallback-geometrie; het kijkhoek-effect vraagt Needle's impostor-loader. Bron: Needle Mesh Baker-pagina hierboven.
- Licentie: gratis proberen, .glb downloaden vraagt betaalde browserlicentie (eenmalig); batch/CI via aparte CLI-licentie. Bron: zelfde pagina. Dus NIET als gratis bouwsteen te gebruiken; wel als referentie voor wat een goede bake doet.
- Open alternatieven in three.js (eigen opdracht: ze zijn te lezen en MIT):
  - agargaro/octahedral-impostor, MIT-label, 72 sterren, "wip": https://github.com/agargaro/octahedral-impostor [ok, README maar deels gelezen]. Forumdemo: 3072x3072 terrein met 200k bomen, opties `spritesPerSide: 16`, `textureSize: 2048`, `useHemiOctahedron`. LOD-keten: volledige mesh tot 15, vereenvoudigde mesh 15-100, impostor vanaf 100; InstancedMesh2 + BVH-culling. Geen fps genoemd. Bron: https://discourse.threejs.org/t/a-forest-of-octahedral-impostors/85735 [ok]
  - Ctrlmonster/three-octahedral-impostor, MIT, 6 commits, door auteur "very hacky"; runtime ontbreekt nog (blend van 3 sprites via barycentrics, billboard draait fout van boven/onder). Bron: https://github.com/Ctrlmonster/three-octahedral-impostor/ [ok] en https://discourse.threejs.org/t/octahedral-impostors-for-three-js/80318 [ok]. Basis: Ryan Brucks' shaderbits-blog.
  - Tip van een forumlezer: wissel impostor -> mesh pas wanneer de impostor niet meer schermruimte dekt dan zijn bake-resolutie; dan is fade onnodig. Een convex omhulsel van 5 hoekpunten rond de sprites sneed ~30% overdraw. Bron: forest-thread hierboven [ok].
- three.js op 30 fps: JA, dit is bewezen aanpak voor veel verre bomen/gebouwen/palmen (InstancedMesh + impostor). Fps-cijfers heb ik niet gevonden: ONBEVESTIGD voor jouw hardware. Voor EL CARTEL: palmen, kisten, havenschuren, verre boten/vliegtuigen als impostor; zelf meten.

#### (b) Tiny Glade (Pounce Light): geluid en bouwtechniek
- Makers: Anastasia Opara en Tomasz Stachowiak (twee ontwikkelaars), Rust + aangepaste Bevy, eigen Vulkan-renderer. Bron: https://80.lv/articles/exclusive-tiny-glade-developers-discuss-bevy-proceduralism-publishers-cozy-games [ok]. Spel: https://store.steampowered.com/app/2198150/Tiny_Glade/ [alleen via 80.lv-link gezien, niet zelf geopend].
- Bouwtechniek: begon als procedurele muurgenerator; elk bouwelement (muur, dak, raam, brug) heeft een eigen generator/pijplijn in plaats van 1 algoritme; verbouwen gebeurt live. Bron: 80.lv-interview hierboven. Daken: https://80.lv/articles/a-look-at-procedural-tower-roofs-in-tiny-glade [ok, geen techniekdetails]. Een echte techniek-uitleg (GDC/YouTube-talk) vond ik NIET; zoekopdracht gaf geen talk van Pounce Light.
- Geluid: dev diary "The sounds of Tiny Glade" door geluidsontwerper Martin Kvale (NokNok Audio). Opnames van echte voorwerpen (bakstenen, deuren, planken), vervangers (bladeren omslaan = dakpannen, schaakstukken = hekken); gekozen voor tastbaar/echt boven simulatie. Procedurele implementatie staat in een Steam "Save & Sound"-showcase, niet in de post. Bron: https://eprison.de/spiele/tiny-glade/steam-news/5395937983657175292/8065/521.html [ok, spiegel, niet de officiele Steam-pagina]. Licht: "unlimited lighting sources" update, 80.lv https://80.lv/articles/tiny-glade-to-feature-movable-clutter-unlimited-lighting-sources/ [niet geopend].
- three.js op 30 fps: de IDEE (generator per bouwonderdeel, geluid per stuk gekoppeld aan een vervorming) is goedkoop en direct bruikbaar voor havens/kades. Hun GPU-renderer/GI niet; ONBEVESTIGD voor web. Voor geluid: sample-bank met pitch/volume gekoppeld aan snelheid, past bij jouw GELUIDBANK.

#### (c) chillboats.game: boot-wake
- Link https://chillboats.game: [fout: domein bestaat niet, ENOTFOUND]. Zoeken op "chillboats" vond alleen een itch.io-project "chill boat" van yodan1006 (Unity, 3D, Water, game jam): https://yodan1006.itch.io/chillboat [ok, maar leeg: geen beschrijving, geen wake-techniek]. Of dit het spel van de like is: ONBEVESTIGD.
- Wat wel te staven valt voor wakes in three.js:
  - Tidewater (betaald, $75, broncode-zip, geen repo): wereld-vaste wake-textuur van 512x512 waarin de boot stempelt; de oceaanshader leest die voor zowel verplaatsing als schuim; schuim hangt aan oppervlakte-compressie, niet aan ruis. Bron: https://ilikekillnerds.com/2026/05/21/i-built-tidewater-threejs-ocean-kit/ [ok]. Geen fps genoemd.
  - Forum: boot tekent zijn positie wit in een render-target; fragmentshader maakt er schuim van; voor verre boten meerdere targets, en een voorbeeld deed het maar voor 1 boot wegens prestaties. Bron: https://discourse.threejs.org/t/parametric-boat-with-dynamic-water-masking/88150 [ok] (zoekresultaat; licentie niet vermeld).
  - Kelvin-wake + romp-schuim in analytische Gerstner-shader: genoemd in zoekresultaten, bron-URL niet apart geopend: ONBEVESTIGD.
- three.js op 30 fps: 1 render-target (256-512 px) met stempels per boot, scrollend meebewegend met de camera, is goedkoop. Voor tientallen boten: stempels in dezelfde textuur, geen aparte targets. Eigen inschatting; niet gemeten.

#### (d) mogmek_games / "Waterfalls Dream": WAARSCHUWING over de aanname
- Maker: Mogmek (ontwikkelaar+uitgever), Godot, Mac/Windows/Linux. Bron: https://80.lv/articles/this-game-allows-you-to-create-your-own-stylized-waterfalls-with-realistic-behavior/ [ok]
- De aanname "waterval zonder water-simulatie" KLOPT NIET. Bron zegt: een begrensde PB-MPM-simulatie (deeltjes+raster) met schuim dat hetzelfde snelheidsraster deelt; GPU-gebonden; eigen test met ~100 eenden + waterval ~60 fps op een Mac M5 Pro; open-sourcen van de watersim is "bedoeld", niet gebeurd; SteamDB-venster Q3 2027. Bron: https://yelzkizi.org/waterfalls-dream-7-amazing-cozy-builder-secrets/ [ok, secundair blog]. Schuim uit 7 systemen, voxelterrein live te bewerken: 80.lv-artikel hierboven.
- Links: Reddit-post van de maker https://www.reddit.com/r/indiegames/comments/1wvqi5z/i_bet_youd_love_to_build_your_own_cozy_waterfalls/ [fout: niet toegankelijk voor de tool]. Mailinglijst-pagina (niet geopend): https://mogmekgames-bhluvm.subscribepage.io/. Geen devlog-URL gevonden.
- three.js op 30 fps: een echte MPM-simulatie is NIET haalbaar naast een hele archipel. Voor een waterval in EL CARTEL is dit onderzoek dus geen bewijs voor "fake"; ik heb geen bron die een fake-methode van hen toont. Gangbare goedkope aanpak (eigen kennis, ONBEVESTIGD in deze bronnen): verticale strip-mesh met scrollende ruis/flow-textuur, additieve nevel-sprites onderaan, schuimring via wake-textuur uit (c).

#### (e) FluidNinja LIVE-2 (UE5)
- Maker: Andras Ketzer. Release gemeld sept-okt 2026 (bronnen spreken elkaar tegen over datum en UE-versies). Bronnen: https://www.cgchannel.com/2026/09/andras-ketzer-releases-fluidninja-live-2-for-unreal-engine/ [fout 403 bij openen; alleen zoeksamenvatting gelezen], https://80.lv/articles/fluidninja-live-2-for-ue5-showcases-realistic-mud-effects [niet geopend], https://cgworld.jp/flashnews/01-202611-FluidNinjaLIVE2.html [niet geopend]; Fab-listing https://www.fab.com/listings/80fcf53e-49f7-4635-a71c-ba81280c6618 [niet geopend].
- Techniek (uit zoeksamenvatting): Niagara in Blueprints, geen C++; vloeistof, gas, korrelig, volumetrisch; gratis voor niet-commercieel via hun community-Discord, commercieel via Fab.
- three.js op 30 fps: NIET overdraagbaar (UE5 Niagara-gridsim). Alleen inspiratie voor welke effecten de moeite waard zijn (modder, water dat gaten vult). ONBEVESTIGD voor elke web-port.

#### (f) Promise Valley (Mars-stofstorm, 10 lagen)
- Niets gevonden onder die naam (zoek op Steam/itch/80.lv/web) [leeg]. ONBEVESTIGD dat het spel of de 10 lagen openbaar gedocumenteerd zijn.
- Wel te staven vergelijkbare aanpak: stofstorm als gelaagde bol/vlak-shaders met instelbare uitdoving en kleur plus GPU-deeltjes; vlak-opacity loopt 0 -> 1 naarmate de storm nadert. Bron: https://davidflamburis.artstation.com/projects/eowzw [alleen zoeksamenvatting, niet geopend]. Open-source voorbeeld: Forge-Engine "Mars Dust Storm Survival", 1 gedeeld GPU-deeltjessysteem voor stormvlak en stofduivels: https://github.com/iant89/Forge-Engine/pull/86 [niet geopend].
- three.js op 30 fps (eigen redenering, niet gemeten): 10 lagen = 10 grote transparante vlakken met fbm-ruis; overdraw is het risico. Praktisch: 3-4 lagen op halve resolutie in een aparte pass, opgeschaald. Voor tropische storm hetzelfde recept met regenstrepen.

#### (g) detechsworkshop (M.E.C. voertuig-rig in Blender)
- Handle en "M.E.C." niet gevonden [leeg]. Alleen vergelijkbaar werk: Aender Lara, mechanische rig (vier armen, banden, kabels) in Blender, model gratis na afronding op Ko-fi: https://80.lv/articles/complex-mechanical-rig-made-with-blender [ok, geen rig-uitleg]. Dat is NIET bewezen dezelfde maker: ONBEVESTIGD.
- Voor voertuigrigs (vliegtuig/boot) bestaan betaalde Blender-addons zoals Vehicle Rig Ultimate (boten, vliegtuigen, helikopters): https://superhivemarket.com/products/vehicle-rig-ultimate [alleen zoekresultaat].
- three.js op 30 fps: een rig is geen runtime-kost als je naar glTF exporteert met losse knoop-animaties (rotor, landingsgestel, roer) in plaats van skinning. Eigen inschatting; ONBEVESTIGD.

#### (h) jordan.gizmos (Rome in Blender + three.js, OSM-gebouwen)
- Handle niet gevonden [leeg]. Alternatieven die wel te openen waren:
  - three-map-terrain: terreintegels + OSM-gebouwen/wegen/bruggen/water/bomen in three.js, geen API-sleutels nodig; licentie niet vermeld op het forum (repo: https://github.com/whidrubeld/three-map-terrain, niet geopend). Bron: https://discourse.threejs.org/t/three-map-terrain-real-world-3d-terrain-with-openstreetmap-buildings-roads-and-bridges/95771 [ok]
  - Roadarium: 119 steden uit OSM in de browser; lage-RAM-telefoon (Pixel 10) toonde geen decor; laptop met GPU aanbevolen. Bron: https://discourse.threejs.org/t/roadarium-drive-the-real-streets-of-119-cities-in-your-browser/95169 [ok]. Geen LOD/instancing beschreven.
  - Blender: blender-osm (GPL-addon, gebouwen uit hoogte/verdiepingen): https://github.com/vvoovv/blosm [alleen zoekresultaat]. Let op: OSM-data voor delen van Rome is onvolledig (STAG-paper, https://diglib.eg.org:443/bitstream/handle/10.2312/stag20211474/051-060.pdf).
- three.js op 30 fps: gebouwen uit footprints+hoogte samenvoegen tot een mesh per tegel + 1 gedeeld materiaal is standaard haalbaar; geheugen is de grens (zie Roadarium). EL CARTEL heeft geen OSM; wel bruikbaar: haven als generator uit footprints.

#### (i) conceptstudio3d ("Real Tokyo" in Blender)
- Handle niet gevonden [leeg]. Het dichtstbijzijnde bewijs: Hirokazu Yokohara bouwde een Tokio-kopie in Blender uit de gratis puntenwolk/3D-dataset van de stad Tokio (https://info.tokyo-digitaltwin.metro.tokyo.lg.jp/3dmodel/); X: https://x.com/Yokohara_h. Bron: https://80.lv/articles/3d-artist-brought-a-digital-copy-of-tokyo-in-blender/ [ok]. NIET dezelfde maker als conceptstudio3d: ONBEVESTIGD.
- three.js op 30 fps: een hele stad is niet haalbaar; alleen als bake tot impostors/tegels (zie a). Niet relevant voor een tropische archipel, behalve als dichtheidsreferentie voor de haven.

#### (j) Rock & Torque (rockandtorque)
- Site https://rockandtorque.com/ [ok]: rockcrawling-game voor Mac/Windows, "Real suspension, tire and soil physics": banden zakken in zachte grond en laten sporen, natte klei plakt in het profiel, kabel van de lier wikkelt over rotskanten; terrein uit openbare lidar-scans van een echt woestijnpad. Engine niet genoemd. Devlog = korte clips op Instagram, YouTube, TikTok; geen aparte lidar-devlogpagina gevonden. Steam: "Coming soon".
- YouTube https://www.youtube.com/@RockAndTorque/shorts [fout: stuurt naar toestemmingsscherm, niet gevolgd]. Instagram niet geopend (login).
- Techniek: terramechanica (grondgedrag per wiel) + lidar-heightmap. Details over de implementatie zijn niet openbaar gevonden: ONBEVESTIGD.
- three.js op 30 fps: de lidar->heightmap-stap is goedkoop (vooraf bakken, geen runtime-kost). Per-wiel grondsimulatie voor tientallen voertuigen: te duur; voor 1 speler-voertuig op zand/strand kan een eenvoudig sporen-textuur (stempel in heightmap) volstaan. Eigen inschatting.

#### Bonus: bruikbaar voor oceaan/schuim/glas in three.js
- Three.js Water Pro V3 (Dan Greenheck, betaald): WebGPU, FFT-golven, meerlaags schuim, caustics, meerdere LODs; geen fps gepubliceerd; https://80.lv/articles/major-update-released-for-this-three-js-ocean-rendering-system/ [ok]. Betaald = eerst Nathans OK.
- Tidewater (zie c): FFT in 3 banden + Gerstner, WebGPU met WebGL2-terugval, getest op three r184.
- Weerspiegelingen: geen bron gevonden die SSR/planar-methode noemt voor deze makers: ONBEVESTIGD. Gebruikelijke betaalbare keuze (eigen kennis): cubemap/env-map voor glas en verre water, 1 planar reflection op halve resolutie alleen voor nabije zee.

#### Samenvatting (5 regels)
1. Alleen (a) Needle, (b) Tiny Glade, (d) Waterfalls Dream, (e) FluidNinja en (j) Rock & Torque zijn echt gestaafd; (c), (f), (g), (h), (i) zijn niet te vinden onder die namen en staan als ONBEVESTIGD met gestaafde alternatieven.
2. Meest bruikbaar nu: octahedral impostors met MIT-code (agargaro, LOD-keten mesh 15 / vereenvoudigd 100 / impostor daarna) en de wake-textuur van 512x512 uit Tidewater als patroon.
3. Fout in de brief: Waterfalls Dream is wel degelijk een echte simulatie (PB-MPM); dus geen bewijs voor een "nep"-waterval, en voor 30 fps in de browser onhaalbaar.
4. Betaald en dus eerst Nathans OK: Needle Mesh Baker (licentie), Tidewater ($75), Three.js Water Pro; niets daarvan is nodig om het patroon na te bouwen.
5. Geen fps-cijfers in de bronnen voor three.js; alle haalbaarheid op 30 fps is eigen inschatting en moet eerst gemeten worden.

