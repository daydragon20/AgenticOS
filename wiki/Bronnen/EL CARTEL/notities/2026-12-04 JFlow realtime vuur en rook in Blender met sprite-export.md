---
bron: https://superhivemarket.com/products/jflow
melding: https://x.com/ymt3d/status/2128725191048200658 (via 3dnchu.com/archives/jflow-v1-0/)
datum: 2026-12-04
thema: VFX voor EL CARTEL (vuur, rook, explosies als flipbook)
soort: tool (betaalde Blender-add-on met een eigen simulatie-engine)
licentie: GPL (staat zo op de Superhive-pagina; geldt voor de code van de add-on, over renders en exports zegt de pagina niets)
commercieel: de add-on kost $75 (12 maanden updates); wat je ermee rendert, is normaal van jou, maar dat staat niet uitdrukkelijk op de pagina
tags: [el-cartel, bron]
---

# JFlow v1.0: vuur, rook en explosies realtime op de GPU in Blender

## Wat het is
JFlow is een add-on voor Blender 5.0 tot 5.3 van BeFX Studios. Versie 1.0 kwam uit op 3 december 2026. Vroeger heette het project "VDBLab 2.0". Het werkt zo:
- De simulatie draait in een apart programma (de "JFlow Engine"). Blender start en bestuurt dat programma.
- Op Windows en Linux draait het op elke GPU met Vulkan (NVIDIA, AMD, Intel), op een Mac op Apple Silicon via Metal. Op de CPU kan het ook, maar trager.
- Er is geen vast domein: de simulatie gebruikt een sparse grid en loopt live mee op de tijdlijn, zonder eerst te bakken.
- Drie verbrandingsmodellen, 18 soorten emitters, 21 soorten lokale krachten, deeltjes voor vonken en puin, en een eigen scripttaal (JEL) om per voxel te sturen. Er zitten 26 demoscènes bij.
- **Uitvoer:** bakken naar VDB voor Cycles, of direct renderen zonder te bakken. Volgens 3dnchu kun je ook **sprite sheets met six-way lighting en motion vectors** exporteren, en Niagara-emitters en materialen voor Unreal laten maken. De Superhive-pagina zegt alleen "spritesheets voor Unity en Unreal".

Het project bestaat al langer. Op de Blender-forums (DevTalk en Blender Artists) toonde de maker vanaf 2025 alfaversies. Hij noemde daar een proef op 330³ voxels: Mantaflow deed ongeveer 80 seconden per frame, JFlow op de GPU ongeveer 0,17 seconden. Dat cijfer komt van de maker zelf en geldt voor de alfa.

## Waarom waardevol
- **Vuur, rook en explosies zijn in een browsergame bijna altijd flipbooks**: een reeks vooraf gerenderde beelden op een vlak. Ontploffende boten, brandende auto's en rook boven een haven in EL CARTEL vragen zo'n flipbook. Six-way lighting (de rook reageert op licht uit zes richtingen) en motion vectors (vloeiende overgang tussen frames, dus minder frames nodig) zijn de technieken die grote games daarvoor gebruiken. Een tool die beide exporteert, is een lat voor hoe zo'n flipbook eruit moet zien.
- Het past bij de regel "Unreal = systemen, ook VFX": de Niagara-export zou de Unreal-kant direct van materiaal voorzien. Dat is wel een bewering van 3dnchu, niet nagekeken in de add-on zelf.
- Realtime meekijken scheelt veel tijd tegenover Mantaflow, waar elke aanpassing opnieuw bakken betekent.

## Hoe te gebruiken (een lat, nooit namaken)
- **Kost geld: $75. Dat is een poort voor Nathan.** Niet kopen of installeren zonder zijn OK.
- Eerst de gratis wegen proberen. Kijk of er al vrije flipbooks bestaan (bijvoorbeeld de CC0-reeksen van Kenney of de Unreal-starterpakketten) en of Blender's eigen Mantaflow volstaat voor een paar effecten. Zie ook [[notities/2026-12-03 Effekseer en Material Maker uit tien game-repos]] voor deeltjeseffecten in three.js.
- Wil Nathan het toch: doe één proef. Maak één explosie-flipbook van bijvoorbeeld 8×8 frames met six-way lighting, zet die in EL CARTEL naast het huidige effect, en laat een verse keurder blind kiezen. Meet ook het textuurgeheugen.
- Lees de lat: een goed rookflipbook heeft licht dat meedraait met de zon, geen zichtbaar haperen tussen frames en een loop zonder naad.

## Links
- Superhive-pagina: https://superhivemarket.com/products/jflow
- Artikel 3dnchu (met label "PR"): https://3dnchu.com/archives/jflow-v1-0/
- Melding ymt3d: https://x.com/ymt3d/status/2128725191048200658
- Aankondiging BeFX Studios: https://x.com/BeFXStudios/status/2128585128750309800 (niet geladen)
- Ontwikkeling op Blender DevTalk: https://devtalk.blender.org/t/realtime-gpu-smoke-simulation/13142
- Alfa-draad op Blender Artists: https://blenderartists.org/t/jflow-alpha-gpu-accelerated-fire-and-smoke-simulator/1468381
- Verwant: [[notities/2026-12-03 Effekseer en Material Maker uit tien game-repos]], [[notities/2026-12-03 Epic Unreal-plugin en Unreal MCP in de praktijk]]

## Foto's
Geen.

## Onzeker
- **Het artikel van 3dnchu draagt het label "PR"**, dus het is waarschijnlijk betaald. Six-way lighting, motion vectors en de Niagara-export staan daar, maar niet op de Superhive-pagina. Ik heb ze niet zelf gezien.
- Er zijn geen prestatiecijfers voor v1.0. Het cijfer van 0,17 s per frame komt uit een alfa op de forums en is van de maker. Hoe snel het op Nathans GPU loopt, is niet gemeten.
- De licentie is GPL volgens Superhive. Of dat ook voor de aparte "JFlow Engine" geldt (een los programma), staat er niet.
- Eén beoordeling en ruim 20 verkopen bij het bezoek: nog heel nieuw.
- De video bij de post heb ik niet bekeken. Niets gekocht, niets geïnstalleerd.
