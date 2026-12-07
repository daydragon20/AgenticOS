---
bron: https://huggingface.co/datasets/scenario-labs/3d-collection
vondst: https://x.com/yuzzy_ai/status/2128222665475596711
aanvulling: https://github.com/DreamTechAI/Direct3D-S2 (vondst https://x.com/dextune/status/2128678176490475838, aangevuld 2026-12-04)
datum: 2026-12-03
thema: 3D-pipeline met agents (generator kiezen)
soort: dataset (1.342 AI-gegenereerde 3D-voorbeelden met invoer en instellingen)
licentie: CC BY 4.0 (naamsvermelding "Scenario"); de aparte Hunyuan-set heeft eigen licenties en vraagt goedkeuring; Direct3D-S2 MIT (code en gewichten volgens de modelkaart)
commercieel: ja met naamsvermelding; voorwaarden van de generatoren zelf apart nalezen; Direct3D-S2 ja (MIT)
tags: [el-cartel, bron]
---

# Scenario 3D-collection: generatoren naast elkaar

## Wat het is
Scenario heeft op Hugging Face een dataset gezet met 1.342 gekozen voorbeelden van AI-gegenereerde 3D, samen ongeveer 39 GB. Per voorbeeld staan in één Parquet-bestand: het invoerbeeld of de prompt, de exacte instellingen, de generator, de uitvoerbestanden met hashes, een ingebedde preview en downloadlinks. De bestanden zelf staan apart.
- **Generatoren** (uit de zichtbare rijen): Meshy, Hitem3D (Sparc3D), Rodin Hyper3D, Tripo (v2.5, P1, v3.0), Trellis en Trellis-2, Direct3D-S2, PartCrafter, Meta SAM 3D Objects, World Labs Marble (splats) en volgens de post ook Claude Opus 5.5 en GPT-6 Astra.
- **Formaten:** 1.271 GLB, 137 Blender-bestanden, 41 SPZ en 23 PLY (splats), 21 VOX, 7 FBX. Texturen tot 8K.
- **Controle door de maker:** de structuur klopt en alle 137 Blender-bestanden openen met automatisch uitvoeren uit. Eén scène mist twee texturen. Uitdrukkelijk niet gecontroleerd: de kwaliteit van renders en animaties.
- Het doelaantal vlakken per generator varieert van 30.000 tot 200.000, één keer 1 miljoen.

## Waarom waardevol
- Je kunt generatoren vergelijken op hun eigen uitvoer, met de invoer en instellingen erbij, zonder één credit uit te geven. Dat is precies de vraag "welke generator?" vóór je betaalt.
- Het vult [[notities/2026-12-03 code-or-generate code tegen Tripo gemeten]] aan: daar één generator tegen code, hier veel generatoren naast elkaar.
- De Blender-bestanden van de taalmodellen tonen hoe een "3D uit een LLM" eruitziet naast een echte generator.

## Hoe te gebruiken (een lat, nooit namaken)
- **Kijken, niet downloaden:** open de dataset-viewer op Hugging Face en vergelijk previews van voorwerpen die op EL CARTEL lijken (voertuigen, meubels, props). De volledige 39 GB nooit binnenhalen (opslagregels: één exemplaar, boven 5 GB vragen). Eén los bestand ophalen mag als het echt nodig is.
- **Lat voor een eigen keuze:** dezelfde invoer, de instellingen vastgelegd, een hash per bestand, en een preview per resultaat. Dat is ook hoe een eigen proef met `tripo` of Hunyuan3D bijgehouden moet worden.
- **Als plaatshouder:** mag commercieel met naamsvermelding aan Scenario. Wel eerst door de glTF-Validator en naar een driehoeksbudget brengen; 30.000 tot 200.000 vlakken is te zwaar voor de meeste props.

## Aanvulling 2026-12-04: Direct3D-S2 zelf nagekeken
Een X-post van @dextune wijst naar Direct3D-S2, een van de generatoren in deze dataset. Bij de bron nagekeken (`DreamTechAI/Direct3D-S2`, ~1,3k sterren):
- **Wat het doet:** van één beeld naar een mesh (alleen vorm, geen textuur in de beschrijving), met "sparse volumes": de rekenkracht gaat alleen naar de plekken waar het oppervlak zit. Daardoor kon het op 1024³ getraind worden met 8 GPU's.
- **Licentie:** MIT. De README zegt "released under the MIT License" en de modelkaart op Hugging Face (`wushuang98/Direct3D-S2`) draagt ook het label MIT. Een aparte licentie voor de gewichten wordt niet genoemd.
- **Hardware:** minstens 10 GB VRAM op resolutie 512, ongeveer 24 GB op 1024. De makers raden 512 zelf af, omdat de kwaliteit merkbaar lager is. Getest op Ubuntu 22.04 met CUDA 12.1; Windows is niet officieel getest (de README verwijst naar issues #11 en #12 met hulp van gebruikers).
- **Onderhoud:** het laatste nieuws in de README is van 3 juni 2025 (v1.2). Sindsdien niets nieuws op de hoofdpagina.
- **Demo:** een Gradio-demo lokaal (`python app.py`) en een online Space op Hugging Face (`wushuang98/Direct3D-S2-v1.0-demo`).

**Wat dat betekent voor Nathan.** Direct3D-S2 is, met TripoSR, een van de weinige beeld-naar-mesh-modellen met een **schone commerciële licentie** (MIT, ook geen EU-uitsluiting zoals bij Hunyuan3D). Maar het past slecht op de 1080 Ti (11 GB): 512 haalt net de grens en is volgens de makers zelf zwakker, 1024 past niet. De eerlijke route om het te beoordelen is dus **kijken, niet draaien**: vergelijk in deze dataset de Direct3D-S2-voorbeelden met Tripo en TRELLIS op voorwerpen die op EL CARTEL lijken, of probeer één beeld in de online Space. Pas installeren als er ooit een GPU van 24 GB is, en dan op Linux of WSL.

## Links
- Dataset: https://huggingface.co/datasets/scenario-labs/3d-collection
- X-post: https://x.com/yuzzy_ai/status/2128222665475596711
- Direct3D-S2: https://github.com/DreamTechAI/Direct3D-S2
- Direct3D-S2, modelkaart: https://huggingface.co/wushuang98/Direct3D-S2
- Direct3D-S2, online demo: https://huggingface.co/spaces/wushuang98/Direct3D-S2-v1.0-demo
- X-post Direct3D-S2: https://x.com/dextune/status/2128678176490475838
- Verwant: [[notities/2026-12-03 Vijf open repos voor 3D uit een foto]], [[notities/2026-12-03 code-or-generate code tegen Tripo gemeten]], [[notities/2026-12-03 glTF-Validator als asset-poort]], [[notities/2026-12-03 meshoptimizer en gltfpack]]

## Foto's
Geen.

## Onzeker
- Alles is AI-gemaakt. Of er auteursrecht op de uitvoer rust en wat de gebruiksvoorwaarden van elke generator zeggen over herverdelen, heeft de dataset niet geregeld. CC BY 4.0 dekt wat Scenario kan geven, niet meer.
- De lijst generatoren komt uit een deel van de rijen en uit de post; de datasetkaart geeft zelf geen volledige lijst.
- De voorbeelden zijn "gekozen": de mislukte pogingen zitten er waarschijnlijk niet in. Het is dus een beste-geval-beeld per generator.
- Niets gedownload of geopend.
- **Direct3D-S2 (aanvulling 2026-12-04):** niets gedraaid, ook de online Space niet. Het LICENSE-bestand heb ik niet zelf geopend; MIT komt uit de README en het label op de modelkaart. De modelkaart noemt v1.0 en v1.1, de README ook v1.2: welke versie de Space draait, is niet nagekeken. De afhankelijkheden (onder meer torchsparse) kunnen eigen licenties hebben; niet nagekeken. Of het op een Pascal-kaart (1080 Ti) werkt, is onbekend. Of het model ook textuur maakt, staat niet in wat ik las; de dataset toont de uitvoer.
