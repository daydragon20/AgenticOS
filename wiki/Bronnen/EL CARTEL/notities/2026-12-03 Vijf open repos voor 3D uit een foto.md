---
bron: https://github.com/microsoft/TRELLIS.2
aanvulling: https://github.com/VAST-AI-Research/TripoSR ; https://github.com/facebookresearch/vggt ; https://github.com/img2threejs/img2threejs ; https://github.com/princeton-vl/infinigen ; https://github.com/visualbruno/ComfyUI-Trellis2 (aangevuld 2026-12-03) ; https://github.com/Tencent-Hunyuan/Hunyuan3D-2 ; https://github.com/VAST-AI-Research/UniRig ; https://github.com/ahujasid/mcp-for-blender (aangevuld 2026-12-04)
vondst: https://x.com/kenonews/status/2128217540593606951 ; https://x.com/dextune/status/2128323084230824077 (ComfyUI-Trellis2) ; https://x.com/0xwhrrari/status/2128598893235765752 (16 repos, 2026-12-04)
datum: 2026-12-03
thema: 3D-pipeline met agents (van beeld naar asset)
soort: overzicht van open modellen en één agent-skill
licentie: TRELLIS.2 MIT (afhankelijkheid nvdiffrast alleen niet-commercieel); ComfyUI-Trellis2-wrapper MIT; DINOv3 (nodig voor de wrapper) eigen Meta-licentie; TripoSR MIT; VGGT-code commercieel toegestaan behalve militair, gewichten VGGT-1B niet-commercieel, VGGT-1B-Commercial na aanvraag; img2threejs Apache-2.0; Infinigen BSD-3-Clause; Hunyuan3D 2 en 2.1 Tencent Community License (geldt NIET in de EU); UniRig MIT; mcp-for-blender GPL-3.0 vanaf 2.4.0
commercieel: TripoSR, img2threejs en Infinigen ja; TRELLIS.2 onzeker door nvdiffrast en DINOv3; VGGT alleen met de commerciële checkpoint; Hunyuan3D in België niet gelicentieerd
tags: [el-cartel, bron]
---

# Vijf open repos voor 3D uit een foto

## Wat het is
Een X-post noemt vijf repos "om van één foto een 3D-model te maken". Bij de bron gecontroleerd blijken het vijf heel verschillende dingen te zijn:

| Repo | Wat het echt doet | Licentie | Hardware |
|---|---|---|---|
| **TRELLIS.2** (Microsoft) | Model van 4 miljard parameters: beeld naar GLB met PBR-materialen | MIT, maar nvdiffrast (NVIDIA) mag alleen niet-commercieel | NVIDIA-GPU met minstens 24 GB, alleen op Linux getest |
| **TripoSR** (VAST/Stability, 2024) | Snel beeld-naar-mesh (LRM), vertex-kleuren of gebakken textuur | MIT, code en gewichten | ongeveer 6 GB VRAM |
| **VGGT** (Meta) | Camera's, dieptekaarten en puntenwolken uit één of meer foto's. **Geen mesh.** | Code commercieel (niet militair). Alleen de checkpoint VGGT-1B-Commercial mag commercieel, na een aanvraagformulier | niet vermeld |
| **img2threejs** | Agent-skill die het object nabouwt als three.js-code (TypeScript-factory) | Apache-2.0, ~22,6k sterren | Node 18+, Python 3.10+, een agent |
| **Infinigen** (Princeton) | Procedurele natuur- en interieurscènes in Blender. **Geen foto-naar-3D.** | BSD-3-Clause | niet vermeld, zwaar |

Het interessantste is **img2threejs**, omdat het als werkwijze gebouwd is en niet als model:
1. Het beeld wordt eerst gekeurd, daarna volgen een beoordeling en een spec met een lijst van alle details.
2. Een poort houdt een te ondiepe spec tegen nog vóór er code komt.
3. De code komt er in rondes: eerst blokken, op het einde optimaliseren. Elke ronde wordt gekeurd op een blad met de referentie en de render naast elkaar.
4. Faalt een poort, dan geeft het BLOCKED en schrijft het niets. "Deze kwaliteit is niet haalbaar" telt als geldige uitkomst.
5. Kleuren worden per gebied gemeten met ΔE00 (CIEDE2000). De scripts zelf geven geen visueel oordeel: dat doet het model.

## Waarom waardevol
- Het toont de twee routes die in [[notities/2026-12-03 code-or-generate code tegen Tripo gemeten]] tegen elkaar gemeten worden: een generator (TRELLIS.2, TripoSR, Tripo) of code (img2threejs).
- img2threejs volgt bijna letterlijk Nathans regels: een spec vóór de bouw, een poort die blokkeert, keuren naast de referentie, en "onbeslist" als geldig oordeel.
- TripoSR (6 GB, MIT) is de enige generator uit de lijst die waarschijnlijk op de 1080 Ti (11 GB) past. TRELLIS.2 vraagt 24 GB en past dus niet.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor een asset-agent:** een spec met een detaillijst, een poort die een te vage spec tegenhoudt, rondes van blokken naar detail, een render naast de referentie per ronde, een kleurmeting per gebied, en het recht om "niet haalbaar" te zeggen.
- **Bij de keuze van een generator:** de keten met `tripo` en Hunyuan3D blijft de standaard. TRELLIS.2 alleen als er ooit een GPU van 24 GB of meer is, en dan eerst de nvdiffrast-licentie nalezen voor commercieel gebruik. (Let op: zie de aanvulling van 2026-12-04 over de licentie van Hunyuan3D in de EU.)
- **VGGT** is pas nuttig als je een echte plek uit meerdere foto's wilt reconstrueren (camera's, diepte). Voor props is het niet bedoeld.
- **Infinigen** is een lat voor procedurele natuur (rotsen, planten, terrein) met een open licentie, niet voor één object uit een foto.
- Opslagregel: een model boven 5 GB eerst vragen. Niets gedownload of geïnstalleerd.

## Aanvulling 2026-12-03: ComfyUI-Trellis2, de Windows-route
Een tweede X-post (dextune) wijst naar `visualbruno/ComfyUI-Trellis2`. Dat is een community-wrapper (MIT) die TRELLIS.2 als nodes in ComfyUI zet. Wat de README zegt:
- **Windows:** getest op Windows 11 met Python 3.11 en Torch 2.7.0 (cu128). Er staan vooraf gebouwde Windows-wheels in de map `wheels/Windows` voor cumesh, nvdiffrast, nvdiffrec_render, flex_gemm en o_voxel (Torch 2.7.0 en 2.8.0). De changelog meldt later ook wheels voor Python 3.13, Torch 2.10 en CUDA 13.1. Dat lost het "alleen Linux" van de upstream-repo op.
- **Onderhoud:** de changelog loopt van 5 januari tot 8 september 2026, en er zijn issues van mei tot juli 2026. Het project leeft dus.
- **Extra modellen:** ondersteuning voor Pixal3D-T en Pixal3D MultiView (voor Pixal3D-T is nog een extra pakket nodig).
- **DINOv3 is verplicht:** de README zegt dat je toegang tot de facebook-dinov3-modellen nodig hebt (gated op Hugging Face) en dat je dat model in de ComfyUI-modelmap zet. Meta's DINOv3-licentie is een eigen licentie: wereldwijd, niet-exclusief, niet over te dragen, zonder royalty. Verboden zijn onder meer ITAR-activiteiten, militair gebruik, nucleair, spionage en wapens, en je moet de licentietekst meegeven als je het doorgeeft. Een expliciet verbod op commercieel gebruik stond niet in wat ik las, maar ik las een samenvatting: voor gebruik in een betaald product moet de hele `LICENSE.md` nog zelf nagelezen worden.
- **Wat de wrapper niet oplost:** de README noemt geen VRAM-eis. Onofficiële gidsen en videosamenvattingen noemen 6 tot 8 GB bij resolutie 512 en rond 14 GB voor de hoge kwaliteit, maar die cijfers spreken elkaar tegen en zijn niet gemeten. Er staan open issues over geheugenfouten (#168, #169, #193 bij een GGUF-fork). nvdiffrast zit nog steeds in de keten, dus het niet-commerciële punt uit de tabel blijft staan.
- **Conclusie voor Nathan:** op de 1080 Ti (11 GB, Pascal) blijft dit een gok. De README zegt niet voor welke GPU-architecturen de wheels gebouwd zijn. Bewaar het als route voor als er een GPU van minstens 16 GB komt; tot die tijd blijven `tripo` en Hunyuan3D de standaard. De wrapper is dus geen reden om de keuze te herzien.

## Aanvulling 2026-12-04: lijst van 16 repos (model, rig, animatie, licht, render)
Een X-post van @0xwhrrari noemt 16 repos met de pijplijn "Model. Rig. Animate. Light. Render. Ship." Ik las de posttekst via de openbare spiegel fxtwitter. De PDF met "de volledige prompt" die de maker noemt, vond ik niet. TRELLIS (de eerste versie; TRELLIS.2 is de opvolger) en TripoSR staan al hierboven. De rest heb ik bij de bron nagekeken:

| Repo | Wat het doet | Licentie | Hardware en stand |
|---|---|---|---|
| **Hunyuan3D 2** (Tencent) | Beeld naar mesh met textuur | Tencent Hunyuan 3D 2.0 Community License. **Die licentie geldt niet in de EU, het VK en Zuid-Korea.** Boven 1 miljoen maandelijkse gebruikers heb je een aparte licentie nodig. Je mag de output niet gebruiken om andere AI-modellen te verbeteren. Versie 2.1 heeft dezelfde uitsluiting ("does not apply in the European Union, United Kingdom and South Korea"). | 6 GB VRAM voor de vorm, 16 GB voor vorm en textuur samen. Volgens de README werkt het op Windows. |
| **Blender MCP** | Een LLM stuurt Blender aan | De post schrijft `ahujasid/mcp-for-blender`. De naam "mcp-ferret" bestaat niet (404). mcp-for-blender is de hernoemde `blender-mcp` (37,1k sterren): **GPL-3.0 vanaf 2.4.0**, tot en met 2.3.4 was het MIT | `execute_blender_code` voert willekeurige Python uit. De socket (standaardpoort 9876) heeft geen authenticatie. De veilige modus (`BLENDER_MCP_SAFE_MODE=1`) staat standaard uit. Er draait standaard een minimale, anonieme telemetrie, die uitgaat met `DISABLE_TELEMETRY=true`. |
| **UniRig** (VAST) | Voorspelt een skelet en de skinning-gewichten per vertex | MIT | Generatie vraagt een CUDA-GPU van minstens 8 GB. Alleen de checkpoint op Articulation-XL2.0 is vrij; het volledige model (Rig-XL/VRoid) nog niet. |
| **MDM** (Motion Diffusion Model) | Beweging (lopen, springen) uit één zin | Code MIT, maar SMPL, SMPL-X, HumanML3D en CLIP hebben elk hun eigen licentie | Getest op Ubuntu 18.04, Python 3.7. Een onderzoeksrepo. |
| **Theatre.js** | Een keyframe-tijdlijn voor three.js en de DOM | Core Apache-2.0. De editor (studio) is AGPL-3.0, maar hoort alleen bij de ontwikkeling en zit niet in de eindbundel | De ontwikkeling van v1.0 gebeurt tijdelijk in een privérepo. |
| **Rapier** (Dimforge) | 2D- en 3D-fysica in Rust, met JS/TS-pakketten | Apache-2.0 | Leeft, 6,2k sterren. |
| **GaussianSplats3D** | Gaussian splats in three.js | MIT | **Wordt niet meer actief ontwikkeld**; de maker verwijst naar Spark. |
| **LYGIA** | Een shaderbibliotheek | Prosperity License plus Patron License. **Commercieel gebruik vraagt sponsorschap of een betaalde licentie** | - |
| three.js, React Three Fiber, postprocessing, model-viewer, Remotion, Manim | Bekende bibliotheken | niet apart nagekeken (voor Remotion: zie [[notities/2026-12-03 Remotion Skills en animatierepo-lijsten]]) | - |

**Wat dat voor Nathan betekent**
- **Hunyuan3D in België: juridische poort.** Nathan woont in de EU, en de licentie verleent daar geen rechten. Dat staat haaks op "de keten met `tripo` en Hunyuan3D blijft de standaard" hierboven en in de 3D-pipeline. Wat hiervan afhangt, is een beslissing voor Nathan (juridisch, dus een mens). Tot dan: geen Hunyuan3D-output in iets dat naar buiten gaat of verkocht wordt. Voor commercieel werk zijn TripoSR (MIT) en de Tripo-dienst de routes. De voorwaarden van de Tripo-dienst heb ik niet nagelezen.
- **UniRig vult het gat "rig".** Tot nu toe ging de keten van beeld naar mesh. UniRig (MIT, 8 GB) is een lat voor automatisch riggen, en past op papier op de 1080 Ti (11 GB). Niet gemeten. Vergelijk het met de rig die `tripo` al meelevert.
- **Blender MCP: de 3D-pipeline gebruikt TCP-poort 9876**, dezelfde standaardpoort. De pipeline draait dus waarschijnlijk deze addon (niet nagekeken in `C:\Dev\3D_PIPELINE`). Twee aandachtspunten voor wie de pipeline onderhoudt: de veilige modus staat standaard uit, en de telemetrie staat standaard aan. De GPL-3.0 maakt alleen uit als je de addon zelf verspreidt; voor assets die je ermee maakt, is ze niet relevant.
- **GaussianSplats3D niet kiezen** voor nieuw werk: het is stilgelegd. **LYGIA** niet in EL CARTEL zonder betaalde licentie.
- Niets geïnstalleerd of gedownload.

## Links
- TRELLIS.2: https://github.com/microsoft/TRELLIS.2
- ComfyUI-Trellis2 (wrapper met Windows-wheels): https://github.com/visualbruno/ComfyUI-Trellis2
- ComfyUI-Trellis2, issues: https://github.com/visualbruno/ComfyUI-Trellis2/issues
- DINOv3: https://github.com/facebookresearch/dinov3
- DINOv3-licentie: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- nvdiffrast-licentie: https://github.com/NVlabs/nvdiffrast/blob/main/LICENSE.txt
- TripoSR: https://github.com/VAST-AI-Research/TripoSR
- VGGT: https://github.com/facebookresearch/vggt
- img2threejs: https://github.com/img2threejs/img2threejs (ook https://github.com/hoainho/img2threejs)
- Infinigen: https://github.com/princeton-vl/infinigen
- Hunyuan3D 2 en licentie: https://github.com/Tencent-Hunyuan/Hunyuan3D-2/blob/main/LICENSE
- Hunyuan3D 2.1-licentie: https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/main/LICENSE
- Blender MCP (mcp-for-blender): https://github.com/ahujasid/mcp-for-blender
- UniRig: https://github.com/VAST-AI-Research/UniRig
- MDM: https://github.com/GuyTevet/motion-diffusion-model
- Theatre.js: https://github.com/theatre-js/theatre
- Rapier: https://github.com/dimforge/rapier
- GaussianSplats3D: https://github.com/mkkellogg/GaussianSplats3D
- LYGIA: https://github.com/patriciogonzalezvivo/lygia
- X-post (vijf repos): https://x.com/kenonews/status/2128217540593606951
- X-post (ComfyUI-Trellis2): https://x.com/dextune/status/2128323084230824077
- X-post (16 repos): https://x.com/0xwhrrari/status/2128598893235765752
- Verwant: [[notities/2026-12-03 code-or-generate code tegen Tripo gemeten]], [[notities/2026-12-03 Scenario 3D-collection gegenereerde modellen naast elkaar]], [[notities/2026-12-03 Agent maakt 3D-asset tot het in de engine draait]], [[notities/2026-12-03 xikhar papercraft skill meetlus]], [[referentie-eerst-3d]], [[notities/2026-12-04 Fysica-engine van nul als meetlat]]

## Foto's
![[kijkers/beelden/x-2128323084230824077.jpg]]
(Schermopname van de X-post van dextune met het promotiebeeld van de wrapper: een node-graaf en een gegenereerd huisje. Geen meetgegevens te lezen.)

![[kijkers/beelden/x-2128598893235765752.jpg]]
(Schermopname van de post van @0xwhrrari: het begin van de lijst, van Hunyuan3D 2 tot MDM. Er staat geen beeld van een resultaat bij.)

## Onzeker
- Niets gedraaid. Kwaliteit, snelheid en of TripoSR echt op een 1080 Ti (Pascal) draait, zijn niet gemeten.
- img2threejs staat op twee plekken (`img2threejs/img2threejs` en `hoainho/img2threejs`). Beide wijzen naar dezelfde maker, maar welke de hoofdrepo is, staat nergens. Volgens een blog vraagt de installatie macOS of Linux; Windows is niet nagekeken.
- img2threejs heeft geen algemene kwaliteitscijfers, alleen poorten en voorbeelden. Sterren zeggen niets over kwaliteit.
- Of TRELLIS.2 zonder nvdiffrast kan draaien (en dan wel commercieel bruikbaar is), heb ik niet nagekeken.
- De post noemt TripoSR "ongeveer een seconde"; de repo zegt onder 0,5 s op een A100. Op Nathans kaart is dat zeker trager.
- ComfyUI-Trellis2: de VRAM-cijfers zijn van onofficiële bronnen. De DINOv3-licentie las ik via een samenvatting, niet de volledige tekst. Of de Windows-wheels op Pascal werken, is niet na te gaan uit de README. De wrapper heeft geen eigen licentieregel over de modelgewichten; die staan bij Microsoft (MIT) en Meta (DINOv3).
- **Aanvulling 2026-12-04:** de licentie van Hunyuan3D las ik via een samenvatting van het LICENSE-bestand; de EU-uitsluiting is letterlijk geciteerd, maar ik ben geen jurist. Of het juridisch uitmaakt dat Nathan in België woont terwijl hij het model alleen lokaal draait, is een vraag voor iemand met verstand van recht, niet voor een agent. De licenties van SMPL en HumanML3D (voor MDM) heb ik niet nagelezen. Of de 3D-pipeline echt mcp-for-blender gebruikt, heb ik afgeleid uit de poort 9876 en niet nagekeken in de code. De PDF van @0xwhrrari heb ik niet gezien.
