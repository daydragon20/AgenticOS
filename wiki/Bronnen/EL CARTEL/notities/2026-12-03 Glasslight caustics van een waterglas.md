---
bron: https://github.com/Aureliengmz/glasslight
aanvulling: demo https://aureliengmz.github.io/glasslight/
vondst: https://x.com/Aurelien_Gz/status/2128158126171881721
datum: 2026-12-03
thema: water en licht (caustics, refractie)
soort: open demo (één HTML-bestand, WebGL 2)
licentie: MIT (LICENSE in de repo)
commercieel: ja (MIT)
tags: [el-cartel, bron]
---

# Glasslight: echte caustics van een glas water

## Wat het is
Een realtime scène van een glas water op een houten tafel in de late zon. Alles staat in één HTML-bestand van 68 KB (27 KB gezipt), zonder bibliotheken, buildstap of externe bestanden. Geen three.js: ruwe WebGL 2. De eigenlijke motor is 46,7 KB (16,2 KB gezipt).

De technieken volgens de README:
- **Caustics worden berekend, niet geschilderd.** Een dicht raster zonnestralen breekt door de buitenwand, het bewegende wateroppervlak en de dikke bodem, en valt dan op de tafel. Rood, groen en blauw hebben een licht verschillende brekingsindex, wat warme kleurranden geeft. Stralen die het glas raken, worden uit het directe zonlicht gehaald: zo ontstaat de schaduw.
- **Water:** een kleine golfsimulatie op de GPU in het glas. Het glas verschuiven laat het water klotsen; tikken laat een druppel vallen.
- **Glas:** geraytraced in de fragment shader, met taps toelopende wanden, Fresnel-reflecties, breking van de tafel en druppels aan de binnenkant.
- **Tafel:** procedureel hout. De caustics worden waziger naarmate ze verder van het glas liggen, omdat de zon geen punt is.
- **Nabewerking:** filmische tone mapping, bloom op de hotspot, anti-aliasing, vignet, korrel.
- **Prestaties:** het aantal stralen en de resolutie passen zich aan het toestel aan om de framerate te halen. Werkt ook op gsm.

De maker zegt in zijn post dat hij de scène met het model "Fable 5.2" maakte op basis van een filmpje van een echt glas.

## Waarom waardevol
- Caustics zijn wat ondiep tropisch water en zwembaden geloofwaardig maakt. Hier zie je ze fysisch berekend, met kleurschifting en een zachter wordende rand, in minder dan 20 KB motorcode.
- Het is een klein voorbeeld van "kwaliteit regelt zichzelf": minder stralen op een zwak toestel in plaats van haperen. Dat past bij de kwaliteitsregelaar uit [[notities/2026-12-03 world-explorer nachtlicht en kwaliteitsregelaar]].
- Voor binnenscènes (een bar, een villa) is een glas op tafel met lichtvlekken precies het soort detail dat een scène echt maakt.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor caustics in EL CARTEL:** ze bewegen mee met het water, hebben een lichte kleurrand, worden zachter met de afstand en schalen terug op zwakke hardware. Een statische, rondschuivende caustic-textuur haalt die lat niet.
- **Werkwijze:** de maker vertrok van een filmpje van een echt glas. Dat is Nathans "eerst een beeld, dan bouwen": film of zoek eerst echt water in de zon, en keur daarna naast dat beeld.
- Het is geen three.js. Wie het idee overneemt, leest de techniek en bouwt opnieuw in de eigen renderer. MIT laat overnemen met naamsvermelding toe, maar Nathans regel blijft: structuur overnemen, geen code als mal.

## Links
- Repo: https://github.com/Aureliengmz/glasslight
- Demo: https://aureliengmz.github.io/glasslight/
- X-post: https://x.com/Aurelien_Gz/status/2128158126171881721
- Verwant: [[notities/2026-12-03 linegel water-optics en sky-haze skills]], [[notities/2026-12-03 WaterThreeJS tropische ondiepte en kustschuim]], [[notities/2026-12-03 Tidewater tropisch eiland en oceaan in WebGPU]], [[Three.js cinematische technieken]]

## Foto's
Geen.

## Onzeker
- Niet gedraaid of gemeten. Hoeveel stralen en welke framerate op Nathans pc, is onbekend.
- Het gaat om één glas op een tafel. Of de aanpak (een raster stralen per frame) schaalt naar een hele baai, is niet getoond; daar is waarschijnlijk een andere techniek nodig.
- Jonge repo (32 sterren). Welk model "Fable 5.2" precies is en hoeveel de mens zelf deed, staat niet in de README.
