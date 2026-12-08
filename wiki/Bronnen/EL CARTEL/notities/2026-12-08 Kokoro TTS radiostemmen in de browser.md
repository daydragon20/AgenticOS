---
bron: https://github.com/hexgrad/kokoro
datum: 2026-12-08
thema: 10 Open-wereld-verhaal, missies, radio
soort: bibliotheek + model
licentie: Apache-2.0 (code, kokoro-js, phonemizer-pakket en modelgewichten; bij de bron nagekeken)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Kokoro is een tekst-naar-spraakmodel met 82 miljoen parameters. De map `kokoro.js` in dezelfde repo (npm-pakket `kokoro-js` 1.2.1, mei 2025) draait het volgens zijn eigen README "100% locally in the browser" via Transformers.js, met `device: "wasm"` of `"webgpu"`. De ONNX-versie op Hugging Face (`onnx-community/Kokoro-82M-v1.0-ONNX`) heeft varianten van 326 MB (fp32) tot 86 MB (q8f16) en 92 MB (q8); de stemmen zijn losse `.bin`-bestandjes (af_heart is 522 kB).

## Waarom waardevol voor EL CARTEL
- Radio, havenomroeper en missie-briefings kunnen zo met stemmen gebeuren zonder server en zonder kosten per zin. Dat past bij een eenmansgame zonder backend.
- Er zijn Spaanse stemmen (`ef_dora`, `em_alex`, `em_santa`) naast Amerikaans en Brits Engels, Frans, Portugees en Italiaans. Voor een archipel met een Latijnse sfeer is dat bruikbaar als meetlat voor "hoe klinkt een lokale radiozender".
- De stemmenpagina zegt zelf dat korte zinnen (onder ongeveer 10-20 tokens) zwak klinken en dat het best werkt rond 100-200 tokens. Dat is een echt ontwerpgegeven: korte radio-"barks" liever vooraf renderen of bundelen tot een langere uiting.
- Met `TextSplitterStream` kan tekst gestreamd worden: een radiobericht begint te spelen terwijl de rest nog wordt gegenereerd.

## Hoe te gebruiken
Meetlat en mogelijk gereedschap, geen kopie van andermans stem of spel. Apache-2.0 laat commercieel gebruik toe; vermeld de licentie en de herkomst bij uitbrengen. Aanbevolen proef: de q8-variant (ca. 90 MB) laden op een zwakke laptop en meten hoe lang de eerste zin duurt en of de hoofdthread blijft lopen (in een Worker draaien). Of liever alles vooraf renderen naar Opus-bestanden in de bouwstap: dan zit er geen model in de gamedownload. Let op: de stem klinkt als een goede, vlakke verteller, niet als een rauwe piloot of dronken havenmeester; effecten (bandpass, ruis, knetter) horen in de mix.

## Links
- Repo: https://github.com/hexgrad/kokoro (map `kokoro.js`, demo in `kokoro.js/demo`)
- Modelkaart en stemmen: https://huggingface.co/hexgrad/Kokoro-82M (bestanden `VOICES.md`, `SAMPLES.md`)
- ONNX voor de browser: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Online demo (volgens de README): https://huggingface.co/spaces/webml-community/kokoro-webgpu
- npm: https://www.npmjs.com/package/kokoro-js

## Onzeker
- Activiteit: laatste commit op de hoofdrepo 6 augustus 2025 (16 maanden stil), kokoro-js 1.2.1 van 3 mei 2025. Het model wordt veel gebruikt (Hugging Face-API meldt 13,7 miljoen downloads; periode niet nagegaan), maar er is geen teken van verdere ontwikkeling.
- Trainingsdata: de modelkaart zegt dat een deel "synthetische audio van gesloten TTS-modellen van grote aanbieders" is, plus CC BY-audio (SIWIS, Koniwa). De Apache-licentie staat er wel, maar de herkomst van de data is een juridisch grijs punt; Nathan beslist of dat acceptabel is voor een uitgebrachte game.
- Het pakket `phonemizer` (Apache-2.0 volgens npm en de repo) zet tekst om naar klanken via eSpeak NG (dat zelf GPL is); ik heb niet nagegaan hoe dat in de gebundelde wasm zit. Eerst uitzoeken voor uitbrengen.
- Niet getest: geen meting van snelheid of geheugen in een browser gedaan, en niet beluisterd. De kwaliteitscijfers (cijfers A tot F per stem) komen van de maker zelf. Spaanse stemmen hebben geen kwaliteitscijfer in `VOICES.md`.
- Piper (rhasspy/piper, MIT, in augustus 2025 gearchiveerd; opvolger OHF-Voice/piper1-gpl is GPL-3.0) is een alternatief, maar heeft geen browserpakket in de eigen repo en elke Piper-stem heeft een eigen licentie; hier niet verder uitgewerkt.
