---
aliases: ["Werkwijze visuele QA"]
tags: [tornyol, threejs, film]
---

# Werkwijze visuele QA

Hoe je een real-time 3D-film (of -scene) in de browser **meetbaar** beter maakt in plaats van op gevoel.
Ontwikkeld tijdens [[Tornyol Cinematic]] (26-09-2026); bruikbaar voor elk Three.js-project, ook
[[ECLIPSE webgame]].

## De lus
1. Bouw een laag (architectuur → wereld → held-asset → vegetatie → water → licht → camera → effecten).
2. Schiet **stills op vaste tijdstippen** (niet live kijken, maar dezelfde frames telkens opnieuw).
3. Benoem de **drie zwakste zichtbare elementen**. Repareer die. Herhaal.
4. Twijfel je of een laag überhaupt rendert: maak hem **felrood** en verberg de rest (zie de oceaanles hieronder).

## Gereedschap (in `C:\Dev\TORNYOL_CINEMATIC\tools\`)
- `shot.mjs <label> <T1,T2,...> [--params "..."] [--eval "js"]` — één headless Edge-sessie mét GPU (ANGLE D3D11),
  laadt de film één keer, zoekt elk tijdstip, wacht 40 frames, schiet `shots/<label>_<T>.png`, en print shotnaam,
  verhaaltijd, fps, draw calls en driehoeken. `--eval` voert JS uit in de pagina (probes, metingen).
- `refshot.mjs <url> <out.png> [--video-time t]` — referentiebeelden en videoframes van het internet bekijken.
- `probe_foam.js` — voorbeeld van een **shaderprobe**: vervang de output van een shader door een tussenwaarde
  (schuim, golfhoogte) en kijk wat hij echt berekent.
- `?inspect=drone|mosquito|cam` — asset-inspectie in het echte licht (orbit, afstand, f-getal, slow-motion van de
  rotors via `ts=`).
- `tools/blender/check_glb.py` — importeer de geëxporteerde GLB terug en meet elk onderdeel in mm.

## Wat niet werkt (gemeten)
- **Screenshots van het ingebouwde browserpaneel** zijn onbetrouwbaar: ze tonen oude frames of time-outen als het
  venster achter een ander staat. Gebruik de headless tool.
- **Drie headless GPU-sessies tegelijk** → alle drie time-outen. Na elkaar draaien.
- **Heredoc met backslashes** in bash verminkt `\n` in code → patchscripts altijd met de Write-tool schrijven
  (zie ook de memory "Heredoc vreet backslashes").

## Meten wat "smooth" is (26-09-2026)
- `tools/camcheck.js` loopt de hele film af op 60 Hz en meet per shot de **draaisnelheid** van de kijkrichting
  (°/s), de **schok** (°/s²), rol, fov-verandering en hoe hard de drone door het beeld schuift. Richtwaarden: p95 <
  40 °/s, max < 90 °/s. Een harde snede telt niet mee.
- Drie ontwerpregels die de meting opleverde: (1) meng standpunten als **boog rond het onderwerp** (azimut,
  elevatie, log-afstand), nooit als rechte lijn; (2) meng het **kijkpunt naast het onderwerp** en bereken de
  richting vanaf de echte camerapositie — gemengde richtingen missen het onderwerp halverwege een boog; (3) laat
  het kijkpunt pas vóór het onderwerp lopen als de camera ver genoeg weg is (van 10 cm is 70 cm vooruitkijken een zwiep).
- Tussen twee onderwerpen die ver uit elkaar liggen (drone → mug) is er alleen lucht: daar **snijden**, niet bewegen.

## Prestaties meten in headless Edge
- Na een tijdje geeft headless Edge nog maar **1 beeld per seconde** (rAF). Elke meting duurt dan ±1000 ms per
  beeld — dat is de meetopstelling, niet de film. Meet de echte kosten met `?perf` (`gl.finish()` per beeld,
  `tools/perfcheck.js`) en teken beelden direct met `window.__renderAt(T, n)`.
- Een andere GPU-sessie op dezelfde kaart (andere agent) maakt laadhangers vaker → `tools/shoot.mjs` probeert 5×.

## Lessen die elk een uur kostten
- **"Het water ziet er vlak uit" was geen shaderprobleem**: de driehoeken van het oceaanrooster stonden met de
  normaal omlaag en werden weggeculld. Wat er als water uitzag was de zeebodem met caustics door de mist. Pas een
  felrode probe met verborgen terrein liet zien dat er níéts getekend werd.
- **Omgekeerde dieptebuffer in Three.js r185 keert de tekenlijsten om** (renderOrder inbegrepen): de hemel werd
  als laatste over alles getekend en de twee waterpassen in verkeerde volgorde. Oplossing: eigen sorteerfuncties
  met het tegengestelde teken (`engine.js`).
- **Macro-scherptediepte**: de dunne-lensformule met (S − f) in de noemer laat een full-frame camera niet dichter
  dan de brandpuntsafstand scherpstellen → een mug op 3 cm was altijd onscherp. Gebruik `A·f/S`.
- **Een held-asset op 20 m is 5 pixels**: een drone van 9,5 cm moet in voorgrond/middengrond op 1–4 m staan.
- **Eerst echte referenties**, dan modelleren: zie [[Tornyol drone referentie]].

## Zie ook
[[Meten wat er echt gebeurt]] · [[Three.js cinematische technieken]]

## Presentaties (.pptx) renderen zonder PowerPoint
Op deze pc staat geen PowerPoint en LibreOffice installeren vraagt admin. Pak het LibreOffice-MSI uit
met `msiexec /a <msi> /qn TARGETDIR=<map>` en render met `<map>\program\soffice.exe --headless --convert-to pdf`.
Gebruikt voor [[Schoolpresentatie Juszkiewicz]] (04-10-2026).
