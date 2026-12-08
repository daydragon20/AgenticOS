---
bron: https://github.com/michaelheina/threejs-cinematic-skill-for-agents
melding: https://x.com/s21walker/status/2130073318938366436
datum: 2026-12-08
thema: filmische look in three.js (trailer, wolken, terrein, lenseffecten)
soort: agent-skill met referentiedocumenten en een volledig voorbeeld (`example/last-autumn-on-earth`)
licentie: MIT (LICENSE: "Michael Heina", 2026). Onderdelen van derden hebben eigen voorwaarden, zie Onzeker
commercieel: ja voor de skill en het voorbeeld onder MIT; niet voor onderdelen zonder licentie (zie Onzeker)
tags: [el-cartel, bron]
---

# Threejs Cinematic Skill: een filmlook in three.js, met een bugcatalogus

## Wat het is
Een open skill voor Claude, Codex en andere coding-agents: "geef een agent een beeld en krijg een realtime filmische three.js-scène terug". De echte repo is `michaelheina/threejs-cinematic-skill-for-agents` (de post noemde alleen een ingekorte link): 13 sterren, 2 commits, de enige repo van die account. Licentie MIT bevestigd in het LICENSE-bestand.

Opbouw: `skills/threejs-cinematic-scenes/SKILL.md` (werkwijze en standaardwaarden) met een `references/`-map van elf bestanden: post-chain, lucht/wolken/atmosfeer, terrein en begroeiing, materialen van hoofdobjecten, voertuigen en leven, trailer en geluid, testen, de AI-referentielus, offline render, pagina/UI-oplevering en `lessons.md` (de lijst met valkuilen). Het voorbeeld is een trailer van 64 seconden in de browser (three.js r187), live op michaelheina.com/lab/last-autumn-on-earth (niet geopend). De README noemt in de post-chain god rays, subtiele anamorfe strepen en ghosts en ovale anamorfe bokeh. De offline render gaat beeld voor beeld in 4K met 8 deelbeelden per beeld voor echte bewegingsonscherpte, WebCodecs en ffmpeg.

## Waarom waardevol
- **De workflow past op Nathans regel "eerst een beeld":** de AI-referentielus is: render enkele sleutelbeelden, laat een beeldmodel die als filmstills herschilderen met behoud van de compositie, noteer de verschillen met je render, bouw die verschillen in de scène, en leg na elke stap een render naast de referentie.
- Een apart bestand met geleerde fouten (`lessons.md`) en een testbestand zijn precies het soort geheugen dat zijn werkregels willen ("wat twee keer misgaat wordt een regel").
- Het voorbeeld bewijst dat een filmlook in three.js haalbaar is en geeft een lat voor wolken, terrein en lens-effecten.

## Hoe te gebruiken (een lat, nooit namaken)
- Lat voor de look van een trailer of een sfeerbeeld van EL CARTEL: kijk naar het voorbeeldbeeld en naar de volgorde van de post-chain, en bouw het zelf voor het eigen spel. Geen code of scène kopiëren.
- Let op: de post-chain is GLSL op WebGL (r187). Het spel is WebGPU; het schrijven van een eigen keten blijft nodig, de skill levert de ideeën en de volgorde.
- De referentielus gebruikt een beeldmodel. Nathans regel: een beeld genereren mag alleen als het echt iets toevoegt en binnen het budget (het gratis tegoed is uiterst klein). Doe het per sleutelbeeld, niet per stap.
- Een proef (de skill installeren of de demo bouwen) alleen na Nathans OK; `npm install` is een installatie.

## Links
- Repo: https://github.com/michaelheina/threejs-cinematic-skill-for-agents
- Licentie: https://github.com/michaelheina/threejs-cinematic-skill-for-agents/blob/main/LICENSE
- Post: https://x.com/s21walker/status/2130073318938366436
- Demo: https://michaelheina.com/lab/last-autumn-on-earth
- Verwant: [[notities/2026-12-03 vork render-engine voor agents]]

## Foto's
Geen.

## Onzeker
- Alleen de README en de lijst met bestanden gelezen, niet de referentiedocumenten zelf; wat erin staat over wolken, terrein en bugs weet ik dus alleen uit de README.
- De post kon ik niet openen (toegang geweigerd); de beweringen zijn gecontroleerd tegen de repo. Dat het offline-script 4K MP4 levert, staat in de README als beschrijving; de scriptnaam staat er niet.
- Derden: de boomgenerator ez-tree en de glsl-studies zijn MIT, de boomschors komt van Poly Haven (CC0). De Galata Tower-scène van nolarth heeft **geen vermelde licentie**: niet overnemen. De Pixabay-geluiden zitten niet in de repo; de muziek is van ElevenLabs en wordt alleen als credit genoemd.
- Klein en nieuw (13 sterren, 2 commits, één maker); niets is door een ander getest. Niets geïnstalleerd of gedraaid.
