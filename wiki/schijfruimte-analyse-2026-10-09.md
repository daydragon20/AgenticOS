# Schijfruimte-analyse 9-10-2026

Doel (Nathan, /goal): de machine zoveel mogelijk vrije plaats geven, preventieve regels voor
wat Claude aan opslag verbruikt, en per vondst zeggen of het weg kan en waarom. Eenheden:
decimale GB (10^9 bytes) tenzij anders vermeld; getallen met `~` komen van de Haiku-agents en
kunnen ~7% afwijken (sommigen rekenden in GiB). Alle duplicaten zijn met **volledige SHA-256**
bevestigd, niet alleen op begin en eind.

> **Bijgewerkt 09-10-2026 (uitvoering):** de analyse hieronder is eerst alleen gemeten. Daarna gaf
> Nathan akkoord om uit te voeren, met deze grenzen: **Steam-games, films/series/torrents en
> `media.db` van de Examencommissie blijven staan**; JARVIS moet functioneel blijven; kopieën en
> overbodige dingen in de ECLIPSE- en JARVIS-mappen mogen weg; de rest mag weg of verplaatst als het
> op een manier terug te halen is. Het resultaat staat in "Uitvoering" direct onder "Stand". Elke
> verwijdering staat met pad, grootte en reden in `AgenticOS\schijf-verwijderd.log`.

## Uitvoering 9-10-2026: vrij van 0,48 naar 212,4 GB (+211,9 GB)

> **Aanvulling na Nathans reactie (zelfde dag):** (1) SideTap-opnames mochten weg: `opnames`
> (4,86 GB, 23.968 JPEG-frames) is verwijderd; de KROON-code, kaartdatabase en sjablonen in
> `SideTap\app\agent-workspace` staan er nog. `kroon_bench.py` heeft geen testframes meer.
> (2) Nathan vermoedde dat er JARVIS-modellen waren weggehaald. Het register (`runtime/registry.json`)
> bevestigde het: precies één van de 10 ontbrak, **Hunyuan3D-2.1**. Die is met
> `python AI/services/haal_modellen.py hunyuan3d` teruggehaald (7,37 GB, gelijk aan de grootte van
> daarvoor, 2,4 minuten). Alle 10 geregistreerde modellen en alle 21 modelbestanden (71,3 GB) onder
> JARVIS staan er nu. Weg gebleven: het fp16-Parakeet-experiment en de FLEURS-testset (geen register,
> JARVIS draait int8).

| GB | Wat | Hoe | Terughalen |
|---|---|---|---|
| 89,2 | OneDrive (8.591 bestanden) | online-only gezet (`attrib +U -P`); lokaal staan er 7 bestanden van 0 GB | cloud; bewezen: online-only JPEG van 269 KB in 1,1 s teruggelezen, geldige JPEG-kop, grootte klopt |
| 23,9 | 126 wegwerp-Edge-profielen in `ECLIPSE_WEB` en `ECLIPSE_WEB_clean` | verwijderd | de tools maken ze zelf opnieuw |
| 17,3 | OmniSVG, Qwen2.5-VL, laya, TORNYOL-film | **hardlink** i.p.v. verwijderen (volledige SHA-256 gelijk): beide paden blijven werken | n.v.t. |
| 13,4 | caches en oude versies | `.vs` 3,4, NVIDIA DX/GL 2,2, uv 1,3, CrashDumps 0,9, Ollama-updater 1,6, UE DDC 1,7, Steam-webcache, WinGet, oude Claude/Wispr/claude-code-versies | regenereert vanzelf |
| 12,2 | Epic-voorbeelden `DemonstratingAnimationBlu` en `RayTracedCinematicLightin` | verwijderd (onaangepast: alle bestanden uit een uitpak-batch) | Epic Launcher > Library/Vault > *Create Project*; staat in `ECLIPSE_GDD\ASSETS_IN_WACHT.md` |
| 10,6 | `C:\Users\natha\.git` | verwijderd (geen repository, alleen losse objecten) | de grote blobs hadden een origineel of waren publieke modellen |
| 9,2 | worktrees `ECLIPSE_B54/B44/B112`, `ECLIPSE_WEB_clean`, `SALTWING-polish2` | `git worktree remove`; niet-gecommitte resten in `C:\Dev\_bewaard_van_worktrees` | branches `b44-pure-grens`, `b112-mistproef`, `polish-oil-jetty` bestaan; herstelcommando's in `VOOR_NATHAN.md` |
| 1,6 (was 9,0) | parakeet-fp16 en FLEURS-testset; **Hunyuan3D (7,4) is teruggehaald** | verwijderd | HF `ako101/parakeet-tdt-0.6b-v3-sherpa-onnx-fp16`; FLEURS `nl_nl` |
| 4,9 | SideTap `opnames` | verwijderd (Nathan: mag weg) | n.v.t.; nieuwe sessies maken ze opnieuw |
| 6,3 | transcriptarchief van het brein | 2.810 + 949 bestanden **hardlink** aan origineel/onderling (alleen sessies >2 dagen oud) | n.v.t.; paden en JARVIS-telling ongewijzigd |
| 5,6 | prullenbak | 149 van 158 oude `learning-os`-backups weg, per dag blijft de laatste | levende DB + 17 recente backups |
| 4,4 | ECLIPSE-beeldrondes | 2.710 identieke afbeeldingen **hardlink** | n.v.t. |
| 4,1 | `ECLIPSE_WEB\shots` | 2.217 ongeciteerde testframes; de 89 in docs genoemde bewijsframes bewaard | `tools/shot.mjs` |
| 3,8 | installers in Downloads (al geïnstalleerde programma's) + pnpm-opslag van Flow-State | verwijderd | opnieuw downloaden / `pnpm install` |
| 3,6 | 8 oude Codex-releases (actief: 0.161.0) | verwijderd | Codex haalt ze zelf |
| 4,5 | Fortnite-downloadcache 3,2, CapCut-caches 1,0, VITA `meet_cache` 0,3 | verwijderd | regenereert |
| (12,0, nog niet vrij) | Docker, binnen het .vhdx; op schijf pas na comprimeren (admin): 4 OpenShell/NemoClaw-sandboxes, cluster-image, 2 volumes, node-images | `docker image prune -a`, `volume prune` | lijst in het log; n8n-image en `C:\n8n-data` (workflows) bleven |

**Gecontroleerd na afloop (17 proeven, alle OK):** HF-cache laadt de gelinkte modellen (links=2),
FLUX.2-klein, Qwen3.5-9B, Qwen3.6-35B en de Parakeet-encoder lezen, n8n-database `quick_check=ok` met
2 workflows, `media.db` leesbaar (58.618 rijen, het examenproject is actief), 150 steekproef-
transcripten volledig geldig, en `movies` 79,62 / `tvshows` 20,63 / `completed-torrents` 50,83 /
Steam 99,64 GB zijn precies even groot als voor de opruiming.

**Blijft staan, bewust:** Steam-games (97 GB), films/series/torrents (151 GB), `media.db` (18,4 GB),
`LyraStarterGame`, `ArchVizTemplateLite` en `MetaHumans` (10,6 GB; ECLIPSE noemt ze als
export-bron en Fab-doelproject), FLUX.2-klein (16 GB; productie-ingang `beeld_maken.py`), AnimTOON
(6,2 GB; gemeten "werkt"), Hunyuan3D (7,4 GB; teruggehaald),
Python 3.14 (4,6 GB; er draait een proces onder), `webbridge`-profielen (2,1 GB; inlogsessies).

**Nog open, wacht op admin (de UAC-vraag is geannuleerd):** `C:\Users\natha\AgenticOS\scripts\schijf_admin.ps1`
meet de herstelpunten en de 125 GB onverklaard, verwijdert de twee nul-bestanden in `C:\`
(2,1 GB), ruimt de componentopslag op en comprimeert `docker_data.vhdx` (24,5 GB, nu vrijwel leeg;
verwacht ~20 GB). Met `-Instellingen` zet hij ook hibernate uit (13,7 GB); dat verandert hoe Windows werkt en is daarom niet zonder Nathans akkoord gedaan. De pagefile blijft ongemoeid (zie Laag 2).

## Stand

| | |
|---|---|
| Schijf | één fysieke schijf: Samsung SM961 NVMe 954 GB. Geen tweede schijf, geen ongebruikte ruimte, G: is een lege cd-lade |
| In gebruik / vrij | 1.022,3 GB / **0,84 GB** (0,1%). Windows en Claude Code zelf kunnen bij nul vrij vastlopen |
| Toegewezen door mijn meting | 897,0 GB. **125 GB niet toe te wijzen** (zie "Wat niet gemeten is") |

Het opruimgereedschap dat al bestond (`JARVIS\Tools\ruim_op.py`, taak `JARVIS-opruimen`) dekt
alleen pip-cache, npm-cache, Temp >7 dagen en `__pycache__` (~13 GB bij eerste meting). Hij staat
nu op **Disabled** (laatste run 9-10-2026 05:00). Geen enkele van de grote vondsten hieronder zat
erin.

## Samenvatting: wat er te winnen valt

| Laag | Wat | GB | Risico |
|---|---|---|---|
| 1 | Afval, bewezen dubbel of regenereerbaar | **~80** | geen: geen inhoud van Nathan |
| 2 | Instellingen zonder dataverlies (OneDrive online-only, Windows) | **~125 + onbekend** | laag; één controle per punt |
| 3 | Inhoud die Nathan zelf beslist (games, media, voorbeeldprojecten, modelproeven) | **~330** | Nathans keuze |
| | Totaal haalbaar | **ruim 500 GB** | |

## Laag 1: weg zonder verlies

| GB | Wat | Waarom het weg kan | Bewijs |
|---|---|---|---|
| 23,9 | `ECLIPSE_WEB\tools\edge-profile` (13,3 GB, 70 mappen) + `ECLIPSE_WEB_clean\tools\edge-profile` (10,6 GB, 52 mappen) | Elke testrun maakt `edge-profile\<naam>-<pid>` (0,45–0,65 GB: ProvenanceData 0,18, component_crx_cache 0,19, Default 0,21) en geen script ruimt hem op. Allemaal van 5-9-2026 tussen 04:09 en 13:39. Gitignored; scripts maken ze zelf opnieuw | `tools\run.mjs`, `caltest.mjs`, `licht.mjs` e.a. nemen `--user-data-dir=<profiel>`; geen proces gebruikt ze |
| 10,6 | `C:\Users\natha\.git` | Geen repository: alleen `objects`, zonder HEAD, config of index. 5.901 losse objecten van 27-9 tussen 16:53 en 17:06, waaronder 4 enorme blobs (2,99 / 2,64 / 2,40 / 1,04 GB). Overblijfsel van een mislukte `git add` in de thuismap | `git rev-parse` faalt vanuit de thuismap; geen refs |
| 6,5 | Prullenbak (1.145 items) | 6,06 GB is `EXAMENCOMMISSIE_OS\data\backups\learning-os-*.db` van 19–23 sept. De levende `learning-os.db` en 17 recentere backups bestaan nog. Verwijderen naar de prullenbak geeft **geen** ruimte vrij | `bin_lees.py` leest de originele paden uit de `$I`-bestanden |
| 2,2 | `C:\rtr1FAE.tmp` + `C:\rtrD91B.tmp` (1,07 GB elk) | Twee identieke tmp-bestanden uit jan/feb 2024 in de root | SHA-256 gelijk, geen hardlinks, niets verwijst ernaar |
| 7,7 | HF-cache `models--OmniSVG--…\pytorch_model.bin` | Byte-voor-byte gelijk aan `JARVIS\AI\models\media\omnisvg` (7,69 GB) | SHA-256 `39f36759…`, `links=1` |
| 7,5 | HF-cache `Qwen2.5-VL-3B-Instruct` (2 shards) | Gelijk aan `JARVIS\AI\models\media\qwen2.5-vl-3b` | SHA-256 `41a8895c…` en `365531ff…` |
| 0,8 | HF-cache `laya` tweede snapshot | Twee snapshots met identiek `model.safetensors` | SHA-256 `4fa56de7…` |
| 1,2 | `Desktop\TORNYOL_film.mp4` | Gelijk aan `C:\Dev\TORNYOL_CINEMATIC\TORNYOL_film.mp4` (zie [[Tornyol Cinematic]]) | SHA-256 `593411740…` |
| ~19,7 | Regenereerbare caches en oude versies | Zie hieronder | gemeten op naam, leeftijd, draaiend proces |

Voorwaarde voor de twee modelkopieën: de scripts moeten de JARVIS-kopie laden (`meet_omnisvg.ps1`
en `_haal_basis.py` wijzen daarheen). Anders de andere kopie weghalen. Met
`huggingface-cli delete-cache` of door de snapshot te kiezen, niet met `rm`.

**Caches en oude versies (~19,7 GB):** Temp ouder dan 7 dagen ~3,7 · `ECLIPSE_GDD\Eclipse\.vs`
3,4 (IntelliSense-index, gitignored) · NVIDIA `DXCache` ~2,1 (shaders) · installers in Downloads
van programma's die al staan (Docker, Obsidian, VS Code, Notion, Git, node, NVIDIA-driver na
controle) ~2,5 · UE `DerivedDataCache` 1,75 (eerste shaderbouw wordt trager) · uv-cache ~1,4 ·
Ollama-updatercache ~1,6 · CrashDumps ~0,9 · oude app-versies (`AnthropicClaude\app-2.26454.0`
~0,7, WisprFlow 1.6.1074 ~0,6, claude-code 2.1.289 ~0,25, playwright chromium-1208 ~0,4) ·
npm-cache ~0,6 · WinGet-temp ~0,4 · Steam htmlcache ~0,4 · Claude Code `Code Cache` ~0,4 ·
VS Code VSIX-cache ~0,2.

## Laag 2: zonder verlies via instelling

| GB | Wat | Hoe | Let op |
|---|---|---|---|
| **89,2** | OneDrive staat fysiek op de schijf | Rechtsklik op `OneDrive` > *Ruimte vrijmaken* (of `attrib +U -P` per map). Camera Roll 61,0 (3.461 bestanden), Uploads 8,3, Desktop 4,5, Documents 3,8, Screenshots 2,4, rest ~9 | Nagemeten met PowerShell: 8.591 van de 8.594 lokale bestanden zijn gesynchroniseerde placeholders (`ReparsePoint`, 89,15 GB), 3 zijn gewone bestanden (0 GB), 20.947 zijn al online-only. Dus er gaat geen niet-gesynchroniseerd bestand mee. **Controle:** OneDrive-opslag mag niet vol of over limiet zijn (`LastKnownSubscriptionState=0` in het register, quota niet uit te lezen). Bij een bijna volle gratis opslag zijn "online-only" dan de enige kopieën |
| 13,7 | `hiberfil.sys` | `powercfg /h off` (admin). Staat al op minimumgrootte (40% van RAM) | Hibernate en Snel opstarten verdwijnen |
| 0 | `pagefile.sys` (36,9 GB) | **NIET verkleinen** (gecorrigeerd 09-10-2026) | De commit-lading is 60,7 van 66,2 GB (92%). Vast op 24 GB zou de limiet op 55,8 GB zetten, onder het gebruik. Mijn eerdere advies steunde op de pagefile-piek (11,7 GB), de verkeerde maat. |
| 1–5 | WinSxS-opruiming | `DISM /Online /Cleanup-Image /AnalyzeComponentStore`, daarna `/StartComponentCleanup` (admin) | WinSxS lijkt 20,9 GB maar telt hardlinks mee |
| 0–100? | Herstelpunten / schaduwkopieën | `vssadmin list shadowstorage` (admin); beperken met `vssadmin resize shadowstorage /for=C: /on=C: /maxsize=10GB` | **Vermoeden, niet gemeten**: verklaart mogelijk een deel van de 125 GB |

## Laag 3: Nathans beslissing

| GB | Wat | Voorstel | Waarom |
|---|---|---|---|
| **77,8** | Steam: Homeworld 3 34,0 (laatst 4-3), Eve Online 17,5 (nooit gespeeld; manifest zegt 0,2), EverQuest F2P 14,0 (nooit), Dune Spice Wars 6,1 (2-2025), Sins of a Solar Empire 4,5 (4-2024), Nubs! 1,7 | Verwijderen via Steam; opnieuw installeren kan altijd | Of de saves in Steam Cloud staan is per spel anders en niet gecontroleerd: kijk in Steam bij "Cloud" voor je verwijdert. Kerbal bewaart saves in de gamemap (daarom houden). **Houden:** Schedule I (9-9), Kerbal (2-10), The Walking Dead (23-8), Supreme Commander 2 (13-3) |
| 151,3 | `movies` 79,6 + `tvshows` 20,6 + `completed-torrents` 50,8 (Plex/Radarr/Sonarr draaien) | Naar een externe schijf; de root-paden in Plex/Radarr/Sonarr aanpassen | Geen dubbele opslag: 0 hardlinks, 0 bestanden met gelijke grootte in de bibliotheek. De 89 grote bestanden (40,3 GB) in `completed-torrents` staan dus nergens anders: controleer in Sonarr of ze nog moeten worden geïmporteerd |
| 24,5 | Docker `docker_data.vhdx` (laatst gebruikt 20-4, Docker en WSL gestopt) | Eerst Docker starten en `docker system df` bekijken (staat n8n of een database erin?). Zo niet: Docker Desktop verwijderen (+4,4 GB programma, +0,6 installer) | Inhoud niet geïnspecteerd, daarom hier |
| 22,8 | `Documents\Unreal Projects`: DemonstratingAnimationBlueprints 7,8, RayTracedCinematicLighting 4,4, ArchVizTemplateLite 4,3, LyraStarterGame 3,8, MetaHumans 2,5 | Verplaatsen naar extern of weg; ze zijn opnieuw te halen via Epic | Alle 15 projecten staan buiten git. "Epic-voorbeeld" op naam, niet geverifieerd |
| ~34 | JARVIS-modelproeven van 23-9: flux2-klein 16,0, hunyuan3d 7,4, animtoon 6,2, timm CLIP 1,7, parakeet-fp16 1,3, mmproj 0,9, fleurs 0,4 | Weg of verplaatsen; re-download vanaf Hugging Face | Alleen proefscripts gezien (`meet_modellen.py`, `meet_animtoon.py`), geen productiegebruik. **Houden:** Qwen3.6-35B 17,7, Qwen3.5-9B 5,7, OmniSVG en Qwen2.5-VL (in gebruik) |
| ~9 | Gesloten werkkopieën: `ECLIPSE_B54` 4,8 (0 commits die niet in main zitten), `B44` 1,7 en `B112` 1,7 (elk 1 commit "ONGEBOUWD", al aanwezig in `ECLIPSE_GDD\.git`), `WEB_clean` (zonder profielen 0,5), `SALTWING-polish2` 0,4 | `git worktree remove`; de commits blijven | `phase0\VOOR_NATHAN.md` (regels 52, 74, 212, 252, 277) noemt B44/B54/B112: die tekst moet mee. Geen taak of proces gebruikt ze |
| ~9,3 | Schermafbeeldingen: `ECLIPSE_WEB\shots` 4,3, `SALTWING-polish\shots` 2,0, `TORNYOL_CINEMATIC\shots` 1,6, `SALTWING\shots` 1,0, `WEB_clean\shots` 0,4 | Bewaar de laatste N of de eindversies | Gitignored, niet reproduceerbaar zonder opnieuw renderen |
| 5,0 + 1,9 | `progress_media\beeldrondes` (7 runs van 0,71 GB) + `Eclipse\Saved` | Laatste 1–2 runs houden | Bewijsmateriaal van de lus; oudere runs zijn archief |
| 6–8 | `JARVIS\brein\bronnen\claude-code`: kopie van de Claude-transcripten | Zie "Structureel" | 2.295 sessies gelijk aan `fable-config\projects` (5,1 GB) en 741 aan `~\.claude\projects` (1,1 GB); binnen `brein` zelf nog ~1.100 dubbel (`_live`) |
| 1,2 | `EXAMENCOMMISSIE_OS\data\backups` (17 volledige kopieën, 77–100 MB) | Bewaar 5 | Backups zijn volledige kopieën, geen increment |
| 1,35 | `VITA_ET_PAX\archief_oude_aanpak` | Weg | Past bij de regel "Geen oude versies" |
| ~16 | Overig dat ik niet kon beoordelen op inhoud: SideTap `opnames` 4,5 (23.968 bestanden), Python 3.14 4,8 (met eigen torch), Codex `app-server-daemon` 4,0, Fortnite-download 3,2, CapCut User Data 1,1, `webbridge`-profielen 2,1 | Navragen bij Nathan | Zie "Niet vast te stellen" |

## Moeilijk weg te halen: voorstel per ding

1. **`EXAMENCOMMISSIE_OS\data\media.db` (18,4 GB).** SQLite met audio, video, png en pdf als BLOB:
   52.804 mp3 (8,4 GB), 2.558 mp4 (7,2 GB), 2.286 png, 471 pdf. mp3/mp4 comprimeren niet verder, 36
   dubbele sha256. Voorstel: de DB bewaart alleen pad + sha256 + metadata; de bestanden in een
   `blob\<sha256>`-map, op een extern volume. Ze zijn vervangbaar als het afgeleid is van tekst (TTS,
   zie ook `generated\` 0,75 GB). Video's van H.264 naar H.265 (typisch de helft). De dagelijkse
   volledige DB-backup vervangen door `VACUUM INTO` met rotatie van 5.
2. **Modellen: eén plaats.** `snapshot_download(local_dir=...)` in `haal_modellen.py` en
   `_haal_basis.py` zet elk bestand twee keer (HF-cache + kopie). Gebruik één `HF_HOME` en laat de
   code via `from_pretrained(repo_id)` laden, of gebruik alleen `local_dir` zonder cache. Proefmodellen
   krijgen een vervaldatum in een lijst.
3. **Claude-transcripten (13,3 GB in drie mappen).** `fable-config\projects` 5,4 GB blijft de bron;
   de brein-pipeline moet daar lezen en alleen een index bewaren (nu 8,1 GB kopie). NTFS-compressie op
   de transcriptmappen levert ~2,9 GB (gemeten verhouding 0,47 op 300 MB steekproef). `cleanupPeriodDays`
   staat op 3650: dat is bewust voor het brein, maar zonder tweede kopie hoeft het niet dubbel.
4. **Films en series (151 GB).** Een externe schijf van 1–2 TB als bibliotheek; Plex, Radarr en Sonarr
   wijzen daarna naar de nieuwe root. Plex laat de rest van de schijf met rust. De machine heeft maar
   één NVMe, dus alles wat groot en statisch is hoort extern of in de cloud.
5. **Docker.** Is Docker niet in gebruik: Docker Desktop verwijderen (~29,5 GB totaal). Wel in gebruik:
   `docker system prune -a --volumes` na controle van de volumes, daarna `Optimize-VHD` (admin).
6. **Python-omgevingen met torch.** Vier plaatsen met torch (3.14 global 4,8, `venv-media` 5,2,
   `JARVIS\.venv` 2,6, `.venv-laya`). Eén gedeelde venv of `uv` met hardlinks; Python 3.14 is
   `py`-default maar niets gebruikt hem.
7. **ECLIPSE-structuur.** Eén checkout (`ECLIPSE_GDD`) en worktrees alleen voor de duur van een klus.
   Geen mappen als `ECLIPSE_B54`: dat is 4,8 GB per bouwpoging. Testbrowser-profielen in `%TEMP%`.
8. **Windows.** Opslagbeheer aan met "tijdelijke bestanden na 7 dagen" en "prullenbak na 14 dagen",
   prullenbak-plafond van 2 GB (nu 50 GB: `BitBucket\Volume\MaxCapacity=50849`), OneDrive "ongebruikte
   bestanden na 30 dagen online-only".

## Preventieve regels (voor Claude)

Samengevat in 9 regels in `C:\Users\natha\.claude\CLAUDE.md` en in het geheugen
(`opslagregels-voor-claude`); hier de volledige 13 met het geval waaruit elke komt.

1. **Meet vóór je iets groots schrijft.** Vrij < 50 GB: alleen kleine dingen en meld het. Vrij < 20 GB:
   stop alles dat >100 MB schrijft. Lussen (ECLIPSE, SALTWING, nachtklussen) controleren de vrije ruimte
   bij elke stap. *(Nu 0,84 GB vrij: elke schrijf is risico.)*
2. **Eén exemplaar.** Geen tweede kopie van een model, dataset, transcript of render "voor het gemak".
   Verwijs met pad, hash of hardlink. *(OmniSVG + Qwen: 15,2 GB dubbel; transcripten 6–8 GB dubbel.)*
3. **Grote inhoud hoort niet in een database of repo.** >50 MB per bestand of >1 GB samen: bewaar pad
   + sha256 in de DB en het bestand ernaast op een blob-map buiten de repo; regenereerbare inhoud krijgt
   het regeneratiecommando in plaats van opslag. Geen binair >50 MB in git. *(media.db 18,4 GB; thuis-
   `.git` 10,6 GB.)*
4. **Nooit `git add` of `git commit` zonder te controleren waar je staat.** Eerst
   `git rev-parse --show-toplevel`; staat dat op de thuismap of een schijfwortel, stop dan. Eerst
   `git status --short | head` en een omvangcheck van wat er bijkomt. *(Thuismap-`.git`.)*
5. **Testbrowsers zijn wegwerp.** Profiel in `%TEMP%\<taak>-<pid>`, nooit in een repo. Verwijderen in
   `finally`, en bij elke start alles ouder dan 1 uur vegen. Vlaggen `--disable-component-update
   --disable-extensions`. Gebruik `process.exitCode`, niet `process.exit()` (slaat `finally` over, zie
   geheugen `process-exit-slaat-finally-over`). *(70 + 52 profielen, 23,9 GB.)*
6. **Backups hebben retentie.** Maximaal een vast aantal (bv. 5 + 1 per dag voor 7 dagen) en een plafond
   in GB. Geen volledige kopie van een DB vaker dan per dag; gebruik `VACUUM INTO`. *(17 backups + 6 GB in
   de prullenbak.)*
7. **Kopieer geen projectmap.** Gebruik `git worktree` en ruim hem aan het eind van de klus op
   (`git worktree remove`); schrijf in het eindverslag of dat gebeurd is. Maximaal 2 tegelijk per
   project. *(B44/B54/B112/WEB_clean ≈ 20 GB.)*
8. **Beelden klein houden.** Screenshots als JPEG q80 ≤1600 px, in `%TEMP%` of een map met plafond
   (laatste 50 of 500 MB). Tussenrenders weg na de eindrender; het eindbestand op één plek.
   *(≈9,3 GB shots; TORNYOL op drie plekken.)*
9. **Download je modellen met een plan.** Boven 2 GB: eerst kijken of het er al staat
   (`dir %USERPROFILE%\.cache\huggingface\hub`, `JARVIS\AI\models`), één `HF_HOME`, en vragen als het >5 GB
   is. Proefmodellen krijgen een vervaldatum en gaan binnen 7 dagen weg als ze geen productiegebruik
   kregen. *(flux2/hunyuan/animtoon ≈ 29,5 GB voor één proefrun.)*
10. **Grote dingen verwijder je definitief, met een logregel.** In de prullenbak komt de ruimte niet
    vrij. >100 MB of regenereerbaar: echt weg, met pad + grootte + hash in `verwijderd.log`. Gegevens van
    Nathan blijven wel naar de prullenbak.
11. **Meld wat je schrijft.** Elke klus die >1 GB schrijft meldt het in een regel: "schreef 3,2 GB naar X,
    regenereerbaar: ja/nee".
12. **Zet geen grote nieuwe bestanden in OneDrive-mappen** zonder dat Nathan dat wil; zet "Bestanden op
    aanvraag" aan en laat oud spul online-only worden.
13. **Een schijfwacht.** Dagelijkse taak die bij <40 GB vrij een melding stuurt (JARVIS heeft ntfy) en de
    bekende caches van laag 1 opruimt. De bestaande taak `JARVIS-opruimen` weer aanzetten en uitbreiden
    met deze categorieën (alleen regenereerbaar).

## Wat de bestaande documentatie zei en wat klopt

- Geheugen `ruim-altijd-op` zegt "Draait ook als nachttaak". **Onjuist sinds minstens vandaag:** de taak
  staat op Disabled en dekt alleen 4 categorieën. Bijgewerkt op 9-10-2026.
- `CLAUDE.md` bevatte geen enkele opslagregel. Toegevoegd.
- `C:\Users\natha\.claude\CLAUDE.md` laadt alleen bij sessies onder `C:\Users\natha`; `fable-config`
  (`CLAUDE_CONFIG_DIR`) heeft geen eigen `CLAUDE.md`. Sessies in `C:\Dev\...` krijgen die regels dus
  mogelijk niet: zet een kopie in `fable-config\CLAUDE.md` of in het projectbestand. Niet getest.

## Wat niet gemeten is (de grenzen van deze analyse)

- **125 GB niet toegewezen** (1.022,3 GB in gebruik, 897,0 GB toegewezen). Zonder admin niet te meten:
  `System Volume Information` (schaduwkopieën/herstelpunten, mijn belangrijkste vermoeden),
  `Program Files\WindowsApps`, `Recovery`, `ProgramData\Packages`, `C:\Users\roelc` (toegang
  geweigerd), NTFS-metadata (~3 GB) en cluster-overschot. De scan heeft 614 toegang-geweigerd-meldingen.
  Hardlinks in WinSxS tellen dubbel mee, dus het echte gat is eerder groter.
- Het Docker-volume, `SideTap\opnames`, `Codex app-server-daemon`, de Fab/Uniblocks-herkomst en de
  browserprofielen in `webbridge` zijn niet op inhoud bekeken.
- Of de brein-pipeline `brein\bronnen\claude-code\_live` nog leest, en welke modelkopie elk script laadt.
- Bestanden <500 MB buiten de mapscans staan niet apart in de lijst.
- Haiku-agents deden de bulkanalyse (4 stuks); ik heb hun grootste en riskantste claims opnieuw
  gemeten (hashes, groottes, hardlinks, transcript-overlap, profielen). Het lokale model is niet
  ingezet: meten en hashen is geen taalwerk.

## Aanbevolen volgorde (veilig eerst)

1. Prullenbak leegmaken, thuis-`.git`, `C:\rtr*.tmp`, de Edge-profielen: **~43 GB**, minuten werk, geen
   inhoud van Nathan.
2. OneDrive *Ruimte vrijmaken* (na de quota-controle): **~89 GB**.
3. De vier duplicaten (na het laadpad te hebben gecontroleerd): **~17 GB**.
4. Als admin (`! powercfg /h off`, `DISM`, `vssadmin list shadowstorage`): **~35 GB + herstelpunten**.
5. Steam-games uitzetten die hij niet meer speelt: **~78 GB**.
6. Docker na inspectie, de Epic-voorbeelden, de modelproeven, de gesloten werkkopieën.
7. De structuurwijzigingen (media.db, modellen, transcripten, externe schijf voor films).

Gebruikt: `C:\Users\natha\AppData\Local\Temp\diskscan\` (`dirsize.py`, `verify.py`, `bin_lees.py`,
`compress_sample.py`), die zichzelf niet bijhouden en weg kunnen.

