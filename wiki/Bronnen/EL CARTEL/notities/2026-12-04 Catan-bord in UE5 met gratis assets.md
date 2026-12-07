---
bron: https://www.youtube.com/watch?v=eVdiy-C8ZUI
datum: 2026-12-04
thema: 3D-wereld in Unreal (terrein, begroeiing, water) met gratis assets
soort: video-tutorial / devlog (Taylor S. Ellis)
licentie: video: YouTube, auteursrecht bij de maker; Megascans: Fab Standard License (sinds november 2026 weer gratis)
commercieel: Megascans onder de Fab Standard License ja (geen losse herverdeling); de video zelf n.v.t.
tags: [el-cartel, bron]
---

# Een "next-gen" Catan-bord in UE5 met gratis assets

## Wat het is
Een YouTube-video van **Taylor S. Ellis** ("I Made Next-Gen Catan For $0"; kanaal bevestigd via YouTube oEmbed). Hij bouwt een bordspelwereld op zeshoekige tegels in Unreal Engine 5, alleen met gratis materiaal. De werkwijze uit de video (uit het transcript, niet zelf gezien):
1. Eén **zeshoekige tegel modelleren in Blender** en die in Unreal herhalen.
2. Een **blend-materiaal met mesh paint**, zodat je op de tegel lagen (gras, aarde, rots) in elkaar kunt schilderen.
3. **Bergen van Megascans** als kant-en-klare rotsen.
4. **Nanite foliage:** het gras zag er pas goed uit toen Nanite aanstond.
5. **Windsterkte omlaag** voor klein gras, omdat het anders onnatuurlijk zwiept.
6. **Water als vlak**, met het gat in de tegel gemaakt in de modeling mode van Unreal zelf.
7. Vaak opslaan, want de editor liep vast.

Nagekeken bij de bron:
- **Megascans zijn weer gratis.** In november 2026 maakte Epic de hele Megascans-bibliotheek op Fab (volgens Digital Production meer dan 23.000 assets) weer gratis, onder de **Fab Standard License**: commercieel gebruik mag, losse herverdeling van de assets niet. De nieuwe voorwaarden staan ook toe dat de assets gebruikt worden om AI-modellen te trainen. Wie sinds 1 januari 2025 Megascans kocht, krijgt tegoed op zijn Epic-account. In 2025 was alleen een selectie van ongeveer 1.500 assets gratis.
- **Nanite Foliage is experimenteel.** De documentatie (UE 5.9) waarschuwt: wees voorzichtig als je ermee uitbrengt. Je zet het aan in Project Settings > Rendering, en daarna moet de editor herstarten. De wind werkt niet via World Position Offset maar via **botten met Nanite Skinning** (de Dynamic Wind-plugin, ook experimenteel): er is maar één globale windrichting, geen botsing met spelers en geen simulatie dichtbij. Kleine objecten stoppen automatisch met animeren (`Animation Min Screen Size`).

## Waarom waardevol
- Het volgt precies de rolverdeling van de 3D-pipeline: **het voorwerp (de tegel) in Blender, de systemen (begroeiing, wind, water) in Unreal**, en eerst kijken of het al bestaat (Megascans).
- De opmerking "gras pas goed met Nanite" en "wind omlaag voor klein gras" zijn concrete knoppen voor een eiland met gras en palmen, zoals in EL CARTEL.
- Dat Megascans weer gratis zijn, verandert de afweging "bestaat het al?": rotsen, kliffen en strandmateriaal hoeven niet gegenereerd te worden.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor begroeiing:** zet in een testlevel hetzelfde gras één keer met en één keer zonder Nanite Foliage, met dezelfde camera, en leg de beelden naast elkaar. Meet ook de frametijd: het is experimenteel, en de 1080 Ti is een oudere kaart.
- **Lat voor wind:** windsterkte per soort plant (gras laag, palmbladeren hoger), afgesproken in getallen en gekeurd als beweging, niet als still (zie de playbook in [[notities/2026-12-03 Remotion Skills en animatierepo-lijsten]]).
- **Megascans:** neem eerst een Megascans-rots of -klif voor je iets genereert of modelleert. Lees vóór gebruik in een verkocht product de Fab Standard License zelf, en de AI-trainingsclausule.
- Niets gedownload of geïnstalleerd. Of EL CARTEL in Unreal gebouwd wordt, heb ik niet nagekeken; voor ECLIPSE geldt het zeker.

## Links
- Video: https://www.youtube.com/watch?v=eVdiy-C8ZUI
- Kanaal: https://www.youtube.com/@TaylorSEllis
- Nanite Foliage (Epic-documentatie): https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-foliage
- Megascans weer gratis (Digital Production, 13-11-2026): https://digitalproduction.com/2026/11/13/quixel-megascans-free-again
- Megascans weer gratis (CG Channel): https://cgchannel.com/2026/11/epic-has-made-megascans-free-again-for-good-this-time
- Megascans in 2025 (Unreal-forum): https://forums.unrealengine.com/t/megascans-update-march-2025/2419561
- Verwant: [[notities/2026-12-03 Vijf open repos voor 3D uit een foto]], [[notities/2026-12-04 Tale's Edge spelwereld met vijf mensen]], [[referentie-eerst-3d]]

## Foto's
Geen foto bij deze vondst.

## Onzeker
- De video zelf heb ik niet gezien; de stappen komen uit de samenvatting van het transcript die bij de vondst zat. De YouTube-pagina gaf geen beschrijving of datum.
- "Voor $0" geldt voor de assets; de tijd en de hardware van de maker staan er niet bij.
- De CG Channel-pagina weigerde de verbinding (403); de Megascans-gegevens komen uit Digital Production en een zoekoverzicht.
- Vanaf welke UE-versie Nanite Foliage bestaat, staat niet in de documentatie die ik las (5.9).
