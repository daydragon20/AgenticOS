---
bron: https://github.com/heygen-com/hyperframes
datum: 2026-12-03
thema: AI-agents en video (Remotion/ETF-video's, trailers voor EL CARTEL)
soort: tool (open-source renderframework met Claude Code-plugin en skills)
licentie: Apache-2.0 (LICENSE-bestand in de repo, "Copyright 2026 HeyGen, Inc.")
commercieel: ja (Apache-2.0)
tags: [el-cartel, bron]
---

## Wat het is
HyperFrames is een open-source framework van HeyGen dat HTML, CSS en JavaScript omzet in MP4. Een compositie is een gewoon HTML-bestand. Timing en sporen staan in data-attributen, en de animatie loopt via adapters voor GSAP, CSS, Lottie, three.js, Anime.js en WAAPI. React is niet nodig. Het renderen is deterministisch: dezelfde invoer levert dezelfde frames op. Er is een CLI (preview, render, renderen in de cloud of op AWS Lambda), een gratis desktop-Studio en een catalogus met kant-en-klare blokken. Voor Claude Code bestaat er een plugin met skills, onder meer `/hyperframes`, `/hyperframes-cli`, `/media-use`, `/reverse-any-video`, `/style-sampling` en `/remotion-to-hyperframes`. Je hebt Node 22.19+ en FFmpeg nodig. De repo telt ongeveer 95k sterren en 8.500 commits, dus het project is groot en actief.

De kijker vond het via een TikTok van Arti Miller ("AI video editor in Claude Code: 3 prompts"). Die werkwijze gebruikt een map met `raw`, `references` en `done`, de tools FFmpeg met libass, faster-whisper, yt-dlp, Remotion en HyperFrames, en 3 tot 5 referentiereels als stijlbron. Van die tools heb ik alleen HyperFrames bij de bron gecontroleerd.

## Waarom waardevol
- **ETF-video's:** het is een tweede weg naast Remotion, zonder React en onder een gewone open licentie. Remotion heeft een eigen licentie, waarbij bedrijven boven een bepaalde grootte een betaalde licentie nodig hebben. Voor het bedrijf van oma moet je die drempel zelf nalezen. Met HyperFrames speelt die vraag niet.
- **EL CARTEL:** er is een three.js-adapter. Een trailer of een tussenfilmpje kan dus met dezelfde three.js-kennis gemaakt worden en frame voor frame deterministisch gerenderd worden. Zo'n vaste opname is ook handig om beelden naast elkaar te vergelijken bij visuele QA.
- **Werkwijze:** `/style-sampling` en `/reverse-any-video` passen bij het idee om een look uit referentiereels te halen in plaats van hem in bijvoeglijke naamwoorden te beschrijven.

## Hoe te gebruiken
Gebruik het als lat voor de videopijplijn. Een compositie moet als tekst leesbaar zijn voor een agent, deterministisch renderen en tegen referenties gekeurd worden. Voor de ETF-video's kan een proef met één bestaande Remotion-scène uitwijzen of HyperFrames eenvoudiger is. Dat beslist Nathan, en het gaat pas na een droogloop. De werkwijze van de TikTok (raw, references, done) is een bruikbare mapstructuur en hoeft niet nagebouwd te worden. Niet installeren zonder OK. Let op de schijfregels: renders en tussenframes gaan weg na de eindrender.

## Links
- Repo: https://github.com/heygen-com/hyperframes
- Licentie: https://github.com/heygen-com/hyperframes/blob/main/LICENSE
- TikTok (aanleiding): https://www.tiktok.com/@viralex.aii/video/7703911645583592736
- Verwant: [[notities/2026-12-03 cth9191 animate skill render- en keurlus]]

## Foto's
![[kijkers/beelden/tt-7703911645583592736-1.jpg]]

## Onzeker
- Ik heb de README en de LICENSE gelezen, maar niets gedraaid. Rendersnelheid en kwaliteit zijn niet gemeten.
- Er circuleren veel forks en mirrors. Gebruik alleen `heygen-com/hyperframes`.
- Het is een product van HeyGen. Of de cloudrendering iets kost, heb ik niet nagekeken. Lokaal renderen is de veilige standaard.
- De caption van de TikTok kon ik niet ophalen. De beschrijving van de werkwijze komt van de kijker en uit het schermbeeld.
- De Remotion-drempel voor een bedrijfslicentie heb ik niet opnieuw gecontroleerd.
