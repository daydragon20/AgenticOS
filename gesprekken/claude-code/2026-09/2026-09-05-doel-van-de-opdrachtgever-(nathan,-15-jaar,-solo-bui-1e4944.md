---
bron: claude-code
datum: 2026-09-05
titel: "DOEL VAN DE OPDRACHTGEVER (Nathan, 15 jaar, solo builder, Belgie, Nede"
beurten: 3
id: 1e4944f9
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Onderzoeksspoor 6: sci-fi HUD en Jarvis-dashboard front-ends; geen goede onderhouden kit."
---

# Jarvis-onderzoek spoor 6: sci-fi HUD en dashboard-front-ends (verificatie)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - JARVIS]] — Onderzoeksspoor 6: sci-fi HUD en Jarvis-dashboard front-ends; geen goede onderhouden kit.

## Kern
- Een verificatie-agent kreeg ronde 1 over HUD-kits om te toetsen. Ronde 1 concludeerde: er bestaat geen serieuze, onderhouden "Jarvis HUD"-kit; Arwes is door de maker zelf doodverklaard (laatste release augustus 2023, npm stil sinds februari 2025, alleen React 18).
- Het alternatief is een bouwdoos van onderhouden delen: React Bits, three.js + react-three-fiber + drei, pmndrs/postprocessing, ECharts of visx voor echte data.
- De controletoren is live gecontroleerd (HTTP 200 op 127.0.0.1:8377, JSON op /api/toren, /api/state, /api/leren, /api/mandaat); de datalaag is dus klaar en het spoor is puur front-end.
- Het gesprek is afgekapt; de verificatie-uitkomst staat er niet in.

## Over Nathan
- 15 jaar, solo builder, Belgie; wil een echt sci-fi/Jarvis-dashboard (donker, gloeiend, reactief) waarbij de balkjes echte data tonen.
- Heeft een GTX 1080 Ti, goed voor WebGL-shaders omdat die fp32 gebruiken.

## Uitgewerkt
- React Bits (~46,8k sterren; MIT + Commons Clause): kopieer-plak-componenten zoals FaultyTerminal, DecryptedText, ElectricBorder, GlassSurface. Niet alles tegelijk aanzetten: kies drie effecten.
- three.js + react-three-fiber + drei (alle MIT, actief): 3D voor sfeer en een of twee signature-objecten, DOM voor alles wat leesbaar moet blijven; `frameloop="demand"` zodat de GPU vrij blijft voor Whisper.
- pmndrs/postprocessing (Zlib): SelectiveBloom laat alleen HUD-lijnen gloeien en houdt tekst scherp; ook ChromaticAberration, Scanline, Glitch.
- Arwes afgeraden; neem alleen de ideeën over: Animator (gefaseerde opbouw) en Bleeps (geluidje per statuswissel).
- Grafana en Streamlit afgeraden omdat ze hun eigen uiterlijk opleggen.
- Ontwerpreferenties: FUI-studios (Territory Studio, Jayse Hansen, hudsandguis.com, pushing-pixels.org/fui).

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]] · [[controletoren-eclipse|Controletoren ECLIPSE]]
