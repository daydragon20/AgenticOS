---
bron: https://github.com/kevintngo/last-lantern
melding: https://x.com/kevin_t_ngo/status/2128480691809890782
aanvulling: demo https://kevintngo.github.io/last-lantern
datum: 2026-12-03
thema: een kleine three.js-game met AI-kunst, een balanssimulator en trailer-opname
soort: open game-repo (TypeScript, Vite, three.js)
licentie: MIT (LICENSE in de repo); lettertypen Alegreya en Berkshire Swash onder SIL Open Font License; hoe de met fal gemaakte kunst en het geluid gelicenseerd zijn, staat nergens
commercieel: de code ja (MIT); de gegenereerde kunst en het geluid onduidelijk
tags: [el-cartel, bron]
---

# The Last Lantern: tower defense met een simulator die elk level speelt

## Wat het is
Een met de hand getekend lijkende tower defense in de browser, met acht landen. TypeScript, Vite en three.js voor het beeld. De repo is klein (6 sterren, geen forks) maar compleet gemaakt: de game, de kunstpijplijn en de opnamegereedschappen zitten er allemaal in.
- **Kunstpijplijn in Python:** `make_*_spec.py` schrijft een reeks opdrachten, `gen.py` voert ze uit op fal.ai (vraagt een `FAL_KEY`), `pack.py` en `trace.py` maken er de bestanden in `public/` van. De ruwe kunst (`art-src/`) staat niet in de repo, dus het is niet opnieuw te maken. De opdrachtbrief staat in `PROMPT.md`.
- **`npm run sim`:** een balanssimulator zonder scherm. Een gescripte bevelhebber speelt elk level, zodat de golven afgesteld kunnen worden. De code staat in `tools/sim/`; wat hij precies rapporteert, staat niet in de README.
- **`tools/film/`:** neemt de trailer en schermafbeeldingen op uit de echte game, beeld voor beeld, in headless Chrome. ffmpeg maakt de montage.
- **`?debug`** achter het adres laadt controles uit `src/debug/`.

## Waarom waardevol
- Het is een compact voorbeeld van een game die door één persoon met agents is gebouwd en die zichzelf meet en filmt, ook al is de stijl (2D-schilderijen) anders dan EL CARTEL.
- **De simulator is de les.** Een economie of voortgang in EL CARTEL (handel, bouwen, brandstof) kun je niet afstellen met gokken; een script dat het hele spel speelt, geeft getallen.
- **Trailer uit de echte game.** Beeld voor beeld opnemen uit de draaiende game is hoe een eerlijke trailer gemaakt wordt, en past bij de bestaande film- en Remotion-lijn.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor balans:** een headless script dat een volledige speelronde doet en uitkomsten meldt (wat verdient de speler per uur, waar loopt hij vast). De regels van het spel moeten dan in code staan, niet alleen in de interface.
- **Lat voor opnames:** een vaste opnameweg per frame met een vaste tijdstap, zodat een trailer reproduceerbaar is.
- **Wat niet:** de kunst en het geluid niet gebruiken; de licentie van door fal gegenereerd materiaal is niet vastgelegd. En fal kost geld (poort voor Nathan).
- Niets installeren of draaien.

## Links
- Repo: https://github.com/kevintngo/last-lantern
- README: https://raw.githubusercontent.com/kevintngo/last-lantern/main/README.md
- Demo: https://kevintngo.github.io/last-lantern
- Post: https://x.com/kevin_t_ngo/status/2128480691809890782

## Foto's
Geen.

## Onzeker
- De post zegt dat het met fal en Fable gemaakt is. In de README staat Fable niet; fal wel. Of Fable de code schreef, heb ik niet kunnen nagaan (`PROMPT.md` niet gelezen).
- De demo-pagina gaf bij het ophalen alleen een titel; ik heb de game niet gespeeld. Of hij goed speelt, weet ik niet.
- Ik las alleen de README, niet de simulator. Wat `npm run sim` precies meet, is onbekend.
- Een tests-map is niet beschreven.
