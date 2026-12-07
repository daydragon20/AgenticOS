---
bron: https://github.com/chingswy/unrender
vondst: https://x.com/chingswy/status/2129598778407551175
datum: 2026-12-07
thema: 3D uit een foto, Blender als voorwerpenbouwer
soort: tool (agent-skill)
licentie: MIT (LICENSE-bestand gelezen: "Copyright (c) 2026 chingswy")
commercieel: ja (MIT)
tags: [el-cartel, bron]
---

# unrender: een foto wordt Blender-code, laag voor laag gekeurd

## Wat het is
Een agent-skill van de maker chingswy. Je geeft één of meer foto's van een voorwerp, een straat of een binnenruimte. De agent schrijft daar **Blender-Python-code** voor, rendert die in Cycles op de camerastand van de foto, en rendert daarna nieuwe nabije standpunten (draaitafel, camerabaan, rijdende camera) als beeld of video. De README is stellig: geen 3D-reconstructie, geen diepte-, normaal- of segmentatienetwerken, geen geïmporteerde modellen. Elke mesh, elk materiaal en elk licht is code.

Zo werkt de lus volgens de SKILL.md:
- De hoofdagent plant en keurt. Per fase start hij een **verse sessie** (S0 ontwerp, S1 camera en indeling, S2 geometrie, S3 materialen en licht, S4 camera-effecten, S5 oplevering).
- Na elke fase kijkt de hoofdagent naar het resultaat (contactbladen, naast de foto, video) en stuurt correcties naar dezelfde sessie tot het klopt.
- Elke ronde gaat als commit in git met een `code.diff`. Lessen worden terug in de skill zelf geschreven.

Stand op 07-12-2026: 61 sterren, 3 forks, 3 commits, MIT. Drie voorbeelden in de README (brug, meeuw, tunnel); de renders zelf staan niet in de repo.

## Waarom waardevol
- Het is dezelfde keuze als in Nathans pijplijn: **Blender = voorwerpen**. Hier zijn de voorwerpen volledig code, dus herhaalbaar, te diffen en met een vaste maatset te keuren. Dat past bij "scripts boven klikken".
- De **volgorde in lagen** (camera, indeling, wit model, materiaal en licht, effecten) met een controle tegen de foto na elke laag is een bruikbare keurlus. Eerst het silhouet en de verhoudingen goed, pas dan het uiterlijk, hetzelfde als "eerst vervorming goed, dan materialen".
- Elke fase begint met een verse agent en één taak: dat is Nathans regel "elke bouwer begint vers" in de praktijk.
- "Klaar" is een beeld naast de referentie, geen melding.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor een foto-naar-voorwerp-opdracht in Blender:** fasen in vaste volgorde, elke fase vergeleken met de referentie vóór de volgende begint, elke ronde in git. Neem de volgorde als meetlat voor een eigen brief, niet de skill zelf.
- **Lat voor "klaar":** een draaitafel of drie vaste camerastanden naast de foto, niet één plaatje.
- **Proef die iets bewijst:** één echt voorwerp uit EL CARTEL (een gevel, een hut, een boot) met een referentiefoto, dezelfde opdracht met en zonder gefaseerde lus, blind gekeurd. Pas dan kiezen tussen handwerk, deze aanpak of foto-naar-mesh-tools, zie [[notities/2026-12-03 Vijf open repos voor 3D uit een foto]] en [[notities/2026-12-03 Agent maakt 3D-asset tot het in de engine draait]].
- **Niets installeren vanuit deze notitie.** De skill laat de agent zelf gegenereerde Blender-Python uitvoeren zonder beschreven afscherming; draai zoiets alleen in een wegwerpmap en eerst met SkillSpector erover ([[notities/2026-12-03 NVIDIA SkillSpector skill-scanner]]).

## Links
- Repo: https://github.com/chingswy/unrender
- SKILL.md: https://github.com/chingswy/unrender/blob/main/SKILL.md
- LICENSE: https://raw.githubusercontent.com/chingswy/unrender/main/LICENSE
- Post waaruit de vondst kwam: https://x.com/chingswy/status/2129598778407551175 (niet zelf kunnen openen)

## Foto's
Geen.

## Onzeker
- **Draait op de verkeerde agent voor Nathan.** De README en SKILL.md sturen **Codex-sessies** aan via tmux (`tmux-agent-team`); de README noemt ook een `--claude`-optie bij de installatie, maar ik heb niet uitgezocht of de fasen dan door Claude Code lopen. tmux draait op Windows alleen via WSL. Beide staan niet in Nathans keten.
- Eisen volgens de README: Blender 5.1 (voorbeelden getest op 5.1.2), Python 3.12, FFmpeg, tmux en de Codex CLI.
- **Geen bewijs van kwaliteit:** drie commits, geen gecommitte renders. Dat het resultaat er fotorealistisch uitziet, is de bewering van de maker.
- Of "alleen code, geen geïmporteerde modellen" een wintocht is voor gebouwen met veel detail, is niet getoond. Voor EL CARTEL blijft eerst de vraag of het voorwerp al bestaat (Content Browser, Fab, Poly Haven).
- Niet gedraaid, de codebestanden (`scripts/`, `unrender/`) niet gelezen; alleen README, SKILL.md en LICENSE.
