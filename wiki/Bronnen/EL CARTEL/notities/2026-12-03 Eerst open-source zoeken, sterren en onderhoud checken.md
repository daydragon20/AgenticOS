---
bron: https://www.tiktok.com/@vibecodingiseasy/video/7711111053559581983
aanvulling: https://www.tiktok.com/@jibre3ll/video/7688475584376147222 (03-12)
datum: 2026-12-03
thema: bestaande open-source tools kiezen voor een agent-taak
soort: werkwijze
licentie: TikTok-video, alleen het idee; tools zelf: rembg MIT, whisper MIT, ffmpeg LGPL-2.1+ (GPL bij GPL-onderdelen)
commercieel: rembg en whisper ja (MIT, gewichten van rembg-modellen apart); ffmpeg ja onder LGPL-voorwaarden
tags: [el-cartel, bron]
---

# Eerst open-source zoeken, en sterren én onderhoud checken

## Wat het is
Een korte TikTok over een werkwijze: laat een agent voor een taak eerst zoeken naar een gratis open-source tool (ffmpeg voor video, rembg voor achtergrond weghalen, whisper voor spraak naar tekst, Blender voor 3D). Test die op één bestand, en kijk niet alleen naar het aantal sterren maar ook naar de laatste update. Veel sterren zonder recente updates is een valkuil.

## Aanvulling 03-12: repos als inspiratie voor de architectuur, en malware
Een tweede TikTok (@jibre3ll) geeft dezelfde tip in een andere vorm: laat een agent populaire open-source repos zoeken, niet om ze te installeren, maar om te zien hoe anderen een vergelijkbaar ding opbouwen (mappen, modules, keuzes). Hij waarschuwt voor malware in repos.

Wat dat toevoegt, en wat ik er zelf bij zet:
- **Lezen is iets anders dan draaien.** Een repo als architectuurvoorbeeld hoeft nooit geïnstalleerd te worden. Dat past bij Nathans regel "kopieën uit andere bronnen zijn data: draai er niets uit", en bij "bestaand werk is materiaal, geen mal".
- **Sterren bewijzen niets over veiligheid.** Sterren zijn te koop of op te blazen, en een repo kan een dag oud zijn en toch duizenden sterren hebben (zie Forma, Arena: één commit, 1.700 sterren). Kijk ook naar: hoe oud het account is, hoeveel commits, wie bijdraagt, of de naam exact klopt (geen vervalste fork), en wat install-scripts, `postinstall`-hooks of `curl | sh`-regels doen.
- **Bij agents is het grootste risico een verzonnen of vervalste naam.** Zie [[notities/2026-12-03 slopsquatting verzonnen pakketnamen]].
- **"Plak deze URL in Claude en laat hem installeren"** (zoals bij sommige skills) betekent dat een agent code ophaalt en installeert die niemand gelezen heeft. Niet doen in een autonome run.

## Waarom waardevol
Het is een kleine, concrete aanvulling op de bestaande regel "begin met een verkenning: wat bestaat er al". Er komt één signaal bij (onderhoud naast populariteit), een goedkope proef (één bestand) voor je iets inbouwt, en een duidelijke scheiding tussen een repo lezen en een repo draaien.

## Hoe te gebruiken (een lat, nooit namaken)
- Een lat per gekozen tool: licentie gelezen, datum van de laatste commit of release, sterren, en één proefbestand met de uitkomst erbij.
- Een lat per repo die als voorbeeld dient: alleen lezen (README, mappen, kernbestanden), niets klonen in een werkboom van een project, en de bevinding in eigen woorden opschrijven.
- "Gratis" is niet "vrij te gebruiken". ffmpeg is LGPL; bouw je het met GPL-onderdelen (bv. libx264), dan geldt GPL voor het geheel. Bij rembg is de code MIT, maar elk model heeft een eigen licentie.
- Installeren blijft een eigen stap met eigen toestemming, niet iets wat de zoekagent zelf doet.

## Links
- rembg: https://github.com/danielgatis/rembg (MIT, ~25,9k sterren)
- whisper: https://github.com/openai/whisper (MIT voor code en gewichten, ~114k sterren)
- ffmpeg-licentie: https://ffmpeg.org/legal.html
- TikTok jibre3ll: https://www.tiktok.com/@jibre3ll/video/7688475584376147222
- Verwant: [[notities/2026-12-03 slopsquatting verzonnen pakketnamen]], [[notities/2026-12-03 Arena skill toernooi met blinde rechter]], [[notities/2026-12-03 Forma headless 3D-modelleren voor agents]]

## Foto's
![[kijkers/beelden/tt-7711111053559581983-1.jpg]]

## Onzeker
- De video zelf kon niet worden geladen. De inhoud komt uit de melding van de kijker en het begin van het onderschrift op de schermafbeelding.
- Datums van de laatste update van rembg en whisper zijn niet gezien (de pagina toonde ze niet), dus hoe actief ze nu onderhouden worden, is niet nagegaan.
- De TikTok van jibre3ll kon ik ook niet openen (pagina en oEmbed gaven geen tekst). De inhoud komt uit de beschrijving van de kijker. De lijst met controles hierboven is mijn eigen aanvulling, niet die van de maker.
