---
bron: https://github.com/rock-biter/force
aanvulling: https://rock-biter.github.io/force/ (demo's, lab en benchmark); showcase https://rock-biter.github.io/force/showcase/#floating-cloth; npm `force-gpu`
vondst: https://x.com/__rockbiter/status/2128128595646128321
datum: 2026-12-03
thema: natuurkunde (doek, touwen, deeltjes)
soort: techniek en bibliotheek (vroeg stadium)
licentie: MIT
commercieel: ja
tags: [el-cartel, bron]
---

# FORCE: GPU-natuurkunde voor doek en touwen

## Wat het is
FORCE is een natuurkunde-engine voor het web die op de GPU draait met **WebGPU-compute-shaders**. De maker is Gianluca Lomarco (creative developer bij Studio Freight). Hij simuleert deeltjes, touwen en doeken die met veren aan elkaar hangen. De beperkingen worden opgelost in groepen die geen deeltje delen, zodat ze parallel kunnen. De rendering in de showcase gebeurt met three.js, maar de engine zelf hangt van geen renderer af.

De maker zegt zelf dat het nog niet klaar is voor productie: versie 0.1.0, "early development", en de API kan zonder waarschuwing veranderen. Voorbeelden met three.js "volgen nog".

Eigen cijfers uit de README: een hoop van 50.000 deeltjes kost 8 ms per stap (was 13 ms), de celopslag is altijd 1 MB, en de demo haalt tot een miljoen deeltjes. Er is een benchmarkpagina waar je je eigen toestel meet; toen ik keek, waren er 31 runs ingestuurd.

## Waarom waardevol voor EL CARTEL
- Doek en touwen komen overal terug op tropische eilanden: vlaggen, zeilen, zonneschermen, hangmatten, meertouwen in een haven, wasgoed. Op de GPU kan dat voor veel objecten tegelijk zonder de CPU te belasten.
- De opbouw is leerzaam: veren die één deeltje overslaan tegen plooien, groepen zonder gedeelde deeltjes, een lab met metingen en een logboek. Dat is een goede manier om een eigen simulatie te documenteren.
- Een tegenhanger van de goedkope CPU-aanpak die al in de map staat (touwen met punten en afstandsbeperking).

## Hoe te gebruiken (een lat, nooit namaken)
- Lat: wat kost een vlag of zeil per frame, en hoeveel tegelijk passen er in het budget? Vergelijk de CPU-aanpak uit de touw-notitie met een GPU-aanpak op dezelfde scène.
- Niet als afhankelijkheid gebruiken zolang het 0.1.0 is. Wel de code lezen (MIT) om te leren hoe veren en groepen op de GPU werken.
- Alleen relevant als EL CARTEL op WebGPU draait. Zie de notitie dat de WebGPURenderer trager kan zijn bij veel meshes.
- Niets geïnstalleerd.

## Links
- Repo: https://github.com/rock-biter/force
- Hoofdpagina (demo's, lab, logboek, benchmark): https://rock-biter.github.io/force/
- Showcase met zwevend doek: https://rock-biter.github.io/force/showcase/#floating-cloth
- Post: https://x.com/__rockbiter/status/2128128595646128321
- Verwant: [[notities/2026-12-03 Touwen en wormen met punten en afstandsbeperking]], [[notities/2026-12-03 WebGPURenderer trager bij veel meshes]]

## Foto's
Geen.

## Onzeker
- De npm-pagina gaf 403; de licentie en versie komen uit de GitHub-repo.
- De datum van de laatste commit staat niet op de pagina (138 commits). 18 sterren.
- Welke solver het precies is (veren met substappen, geen naam als XPBD), staat er niet bij.
- De demo's heb ik niet gedraaid; de cijfers zijn van de maker, op een toestel dat niet vermeld wordt.
