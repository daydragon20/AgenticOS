---
bron: https://arxiv.org/abs/2611.09017
datum: 2026-12-06
bron-datum: paper 6 november 2026 (arXiv, cs.CV, nog geen congres); repo Einsia/Frontier3D laatste codecommit 27 november 2026 (rubriek-fix), 50 sterren
thema: 6 AI-agents die games bouwen (keuring van 3D-werk)
soort: benchmark met open keurcode (Blender en Unreal Engine)
licentie: paper CC BY 4.0; keurcode Apache-2.0 (LICENSE-bestand aanwezig); de taakbestanden (afbeeldingen, meshes, Blender-bestanden) behouden elk hun eigen licentie en zijn dus GEEN blanket CC0 (zo zegt docs/en/licenses.md); de dataset op Hugging Face (Einsia/Frontier3DBench, ongeveer 8 GB) staat als "other"
commercieel: ja voor de code; per taakbestand nakijken voor de assets
tags: [el-cartel, bron]
---

## Wat het is
Een benchmark die meet hoe goed codeeragenten 3D-werk maken. 145 taken in drie lagen: 65 objecten (Blender), 65 scènes (Blender, ook bewerken van een bestaande scène en nabouwen van een foto) en 15 interactieve werelden in Unreal Engine (vijf uit tekst, tien uit referentiebeelden). De score combineert de lagen met gewichten 30, 30 en 40 procent. Elf combinaties van model en harnas zijn gemeten; bovenaan staat GPT-6.1-sol (Codex) met 66,02 van 100, daarna GPT-6-astra met 63,85, en Claude Opus 5.5 (Claude Code) derde met 62,29. De repo bevat de taken, de keurcode (`python -m benchmark run`), de scoreregels en de herkomst van alle assets.

## Waarom waardevol voor EL CARTEL
- Dit is een bron die meet op onze eigen keten: Blender voor voorwerpen en Unreal voor werelden. Wat ik in de notities-map zag (WorldBench en andere) gaat over three.js-werelden en spelspecificaties, niet over Blender- of Unreal-werk.
- De keuring is een voorbeeld van "bewijs, geen melding": de score is een mengsel van harde metingen aan de scène zelf (aantallen, afmetingen, ruimtelijke relaties, uitvoering met meerdere seeds), een beeldvergelijking met de referentie, en een beeldmodel-rubriek met vooraf vastgelegde punten. Het beeldmodel (GPT-6-astra op medium effort, zonder te weten welk model het werk maakte) heeft in de L1/L2-formules een rubriekgewicht van 20 of 60 procent (daarnaast gebruiken de detail- en lokalisatiemetingen ook beeldmodel-waarnemingen); de rest zijn metingen aan de scène en het beeld. De formules staan in docs/en/scoring.md.
- De uitkomst voor de wereldlaag is leerzaam: gemiddeld 83,08 op losse mechanismen, maar slechts 30,26 op ketens met een bewaarde toestand en 20,82 op bewegingsruimte. Dat geeft een lat om de eigen poort tegen te leggen: test niet alleen of een onderdeel werkt, maar of een hele activiteit loopt.
- Menselijke ijking is aanwezig: acht beoordelaars rangschikten 45 items uit vier referentietaken (360 rankings). Automatische score tegen mens: Kendall tau-b gemiddeld 0,727, 79,2 procent dezelfde winnaar, 44,7 procent exact dezelfde volgorde. Mens tegen mens: tau-b 0,679 over 1260 paren. De metingen vergelijken dus de combinatiescore met mensen, niet het beeldmodel alleen; en alleen voor taken met een referentie.

## Hoe te gebruiken
- Als meetlat en voorbeeld voor onze eigen keurders, niet om na te bouwen: de lagen (harde scènemetingen, beeld naast referentie, een rubriek met vaste punten) zijn de moeite waard; de taken zelf (een schoen, een Minecraft-dorp) zijn dat niet.
- Licentie: de Apache-2.0-code mag, ook commercieel. Voor de taakbestanden geldt per taak een eigen CREDITS-bestand; wat er niet gedocumenteerd is, blijft ongeclaimd. Leg geen assets uit deze set in ons spel.
- De dataset is ongeveer 8 GB: volgens de opslagregels eerst vragen voor we haar ophalen. De repo zelf (zonder grote bestanden) volstaat om de scoreregels en de manier van keuren te lezen.

## Links
- Paper: https://arxiv.org/abs/2611.09017
- Projectpagina met ranglijst: https://lab.einsia.ai/frontier3dbench
- Code: https://github.com/Einsia/Frontier3D
- Scoreregels: https://github.com/Einsia/Frontier3D/blob/main/docs/en/scoring.md
- Assetlicenties: https://github.com/Einsia/Frontier3D/blob/main/docs/en/licenses.md
- Dataset: https://huggingface.co/datasets/Einsia/Frontier3DBench

## Onzeker
- Niets gedraaid. De benchmark vereist Blender en Unreal Engine plus modelaccounts; de kosten per run heb ik niet gezien.
- Zelfde modelfamilie als juryrol en als kandidaat: GPT-6-astra beoordeelt en staat ook zelf op plaats twee. Het paper verbergt welk model het werk maakte, maar zelfvoorkeur is niet uitgesloten en niet gemeten.
- De menselijke ijking is klein (45 items, vier families, acht raters) en geldt niet voor de wereldlaag (L3) of voor tekstopdrachten zonder referentie. Zeggen dat de hele keuring door mensen is geijkt, is dus te veel.
- Het is een preprint van een maand oud, nog zonder congres en zonder onafhankelijke herhaling; de auteurs zijn verbonden aan Navers Lab, Einsia.AI en Tsinghua University.
- Het kandidaatverhaal in de opdracht noemde een "VLM-jury"; dat is te enkel. In het paper is dat beeldmodel maar een van meerdere meetonderdelen.
- Alleen de Blender- en Unreal-taken zijn open; er is geen three.js-onderdeel.
