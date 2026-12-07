# ECLIPSE webgame

De WebGL/HTML-versie van [[Controletoren ECLIPSE|ECLIPSE]], gebouwd sinds 2 september 2026 in `C:\Dev\ECLIPSE_WEB`
(Vite + Three.js r185, alles procedureel, geen assets), los van de UE-repo. Live op https://eclipse-web-lac.vercel.app
(Vercel-project `eclipse-web`, deploy met `vercel --prod --yes --archive=tgz`). Script en stemmen komen uit de
bible-repo (`ECLIPSE_GDD/Eclipse/Content/Script`, `Audio/Generated`), alleen lezen.

## Stand (3 september 2026)
- Keten titel → setup → proloog → Hollow Point → **M1.1 → M1.2 → M1.3 → M1.4** → debrief → hub, alles end-to-end
  gemeten op de autopiloot (`tools/run.mjs` tegen `vite preview` op 4173), deploy 4.
- **Act 1 is compleet op de autopiloot** (3 september, deploy 5): ook M1.5 *Cells*, M1.6 *The Tithe Train* (drie takken), M1.7 *Under the Ice* en M1.8 *Blacksite K-77* lopen van hub tot debrief; werelden door vier subagents, regisseurs door de eigenaar.
- **Act 2 in aanbouw** (3 september, nacht/ochtend): negen plannen met anchors-contracten (`docs/ACT2_PLAN.md`,
  `M21..M29_PLAN.md`) en negen regisseurs (`src/game/mission_m21.js` … `m29.js`) staan; de **Tarsis-biome**
  (`src/world/tarsis.js`: duinzee, pan, plateau, karkassen aan de horizon, bliksem, hittetrilling) en de
  **M2.1-sites** (`src/world/carcass.js`: wreck-town, werf, The Carcass) staan op het duinveld; M2.1 loopt op de
  autopiloot tot in de romp (twee agentfouten gerepareerd: rechte lijn door een kraam, mess-anker als object).
  Werelden M2.2 (Krad-9) en M2.3 (Shroud/Nym) door agenten. Niet ingesproken: ondertitels + radio-ruis per regel.
  Werkwijze per missie: plan met contract → wereld-agent → eigenaar haakt in (`patch_hook.cjs`) → autopiloot → deploy.

## Werkwijze die werkt
- Per missie: plan-doc met een **anchors-contract** → een wereld-subagent bouwt `src/world/<site>.js` + de scène en
  meet met zes vaste camerastandpunten → de eigenaar schrijft de regisseur (`src/game/mission_mXX.js`) tegen het
  contract → haak → autopiloot-runs per tak → fixes → commit → deploy.
- Meten, niet gissen: `--eval` in `tools/shot.mjs` leest posities, hoogtes en obstakels uit de draaiende pagina;
  `--until` in `tools/run.mjs` kan per seconde loggen.

## Dure lessen
- Agent-werelden altijd zelf booten en zes cams schieten vóór de haak: de M1.7-kelder had een oneindige lus (obRow-stap 0), een merge-fout en een scope-fout; de agent zelf was door de sessielimiet weggevallen.
- Wachten op een positie nooit met setTimeout-tikken: per frame in `update(dt)` (M1.4: de speler liep dwars door het
  venster en zat 5 m verder vast).
- Obstakelcilinders die ruimer zijn dan de geometrie blokkeren gangen voor een autopiloot die niet om obstakels heen
  stuurt; houd routes ≥ 1,5 m vrij en dump de obstakels om het te bewijzen.
- Keuzegroepen in het script hoeven niet aaneengesloten te zijn; de dialoogspeler gaat verder bij de eerste regel na
  de gekozen optie in de nieuwe resolutie (M1.3.S04 zweeg zestig seconden).
- Twee zware pagina's tegelijk meten = slow motion (dt-klem 0,1 s).
- Headless Edge zet de pagina na ~14 s op hidden; de lus en de tools houden haar wakker (`nextTick`, lifecycle-CDP).

Zie ook [[Controletoren ECLIPSE]] voor de UE-kant en de meetfilosofie.

- **5 september: Act 4 staat.** De laatste akte is gebouwd op twee nieuwe werelden (de poort naar de hoofdstad en Aurelion) en zesenveertig scenes op bestaande geometrie; de keten loopt door tot het einde van het spel. Verder: de vaste camera's van act 3 kwamen nooit aan waar ze hoorden, de HUD staat nu uit tijdens cutscenes, en het meetgereedschap kaapte elkaars browser waardoor missies vals als "vastgelopen" werden gemeld.
- **5 september: het zwarte scherm was de nacht.** Gemeten met echte schermafdrukken: M1.2 rendert prima maar is onleesbaar donker. De lichtbron stond onder de horizon, de bouw gaf ander licht dan `setNight`, en nat wegdek weerkaatste een zwarte hemel. Er is nu een maan. Het laadscherm wacht voortaan op het eerste getekende frame. De controller kalibreert zichzelf (CALIBRATE in SETTINGS). Act 3 voor het eerst uitgespeeld: 6 van de 10 halen het einde.
