---
bron: https://www.youtube.com/watch?v=Q9HNRzgRT5E
datum: 2026-12-07
bron-datum: 2026-02 (afgeleid uit een samenvattingspagina; de video zelf was niet te lezen)
thema: 3D-pijplijn Blender naar Unreal
soort: video (werkwijze) plus officiële Epic-documentatie
licentie: video onder de standaard YouTube-licentie (alleen de werkwijze overnemen); Epic-documentatie is gewone productdocumentatie
commercieel: ja, het is een werkwijze en geen code of assets
tags: [el-cartel, bron, youtube]
---

# Blender naar Unreal via USD Stage (rileyb3d)

## Wat het is
Een video van het kanaal rileyb3d, "My Indie Blender to Unreal Engine 5 Workflow for Game Environments". De maker bouwt in Blender en haalt de scène niet als losse FBX-bestanden maar als één USD-bestand in Unreal. Volgens een samenvattingspagina van de video (secundair, door een AI gemaakt) gaat het zo:

1. **Export uit Blender** als USD, met "Selection Only" en "Visible Only" aan, animatie en haar uit, en UV's, normalen en materialen aan.
2. **Openen in Unreal** met het USD Stage-venster. Na een wijziging in Blender schrijf je hetzelfde USD-bestand opnieuw weg en kies je in Unreal File > Reload.
3. **Licht gelijktrekken:** een Post Process Volume met oneindig bereik en handmatige belichting (Manual metering); een compensatie van ± 8 wordt als startpunt genoemd, maar het hangt van het project af.
4. **Nanite:** bij het importeren zet een drempel zware meshes automatisch om naar Nanite. De standaard is één miljoen driehoeken; de video zet hem op ± 500.000.
5. **Decals:** materiaal met domein Deferred Decal, en bij objecten die er geen mogen krijgen "Receives Decals" uit.

## Wat is echt nagekeken
- Epics documentatie (UE 5.9) bevestigt de weg: Window > Virtual Production > USD Stage, dan File > Open; dat voegt een USD Stage Actor aan het level toe. Die pagina noemt de functie een **bèta**: "gebruik met voorzichtigheid bij het opleveren".
- Reload en de Nanite-drempel staan niet op die pagina; die komen alleen uit de samenvatting van de video.
- Epic-forum en bugmelding UE-150893 (beide uit 2024, dus mogelijk al opgelost): een verlaagde Nanite-drempel plus Reload zette Nanite soms niet aan; met een drempel van 1000 verdwenen dunne takken en bladeren bij een geïmporteerde boom; met transparante materialen werkt Nanite niet. Nanite per mesh aanzetten kan met een eigen token (`unrealNanite = "enable"`) in het USD-bestand.

## Waarom waardevol
Nathans keten is nu Blender voor voorwerpen, FBX en import (`3D_PIPELINE\PIPELINE.md`). USD Stage is een levend alternatief: een wijziging in Blender komt met een Reload in het level, zonder elke keer her-importeren. Dat is vooral prettig bij het neerzetten van modulaire gebouwdelen (gevels, ramen, kozijnen) die je meerdere keren wilt bijstellen.

## Hoe te gebruiken (een lat, nooit namaken)
- **Eén proef, geen omschakeling.** Neem één modulair gebouwstuk, laat het via USD Stage en via de bestaande FBX-weg in dezelfde testmap komen, en vergelijk: tijd per wijziging, driehoeken, materialen, en of Nanite aanstaat. Een verse keurder kiest blind. Pas bij een duidelijke winst gaat de pijplijn mee.
- **Licht blijft in Unreal.** De regel van Nathan is dat Unreal het licht doet. De exposure-truc is hoogstens een hulp om Blender-schermafbeeldingen met Unreal te vergelijken; zet er geen vaste waarde van 8 in het spel.
- **USD Stage is een weergave van het bestand, geen echte Unreal-assets.** Voor wat in de game moet blijven staan, wil je gewone geïmporteerde assets. Dat is een stap die de video waarschijnlijk uitlegt maar die ik niet kon controleren.
- Gebruik hem alleen als de editor-versie het toelaat: de documentatie noemt hem bèta. Controleer dit in de UE-versie die Nathan echt draait.
- Niets geïnstalleerd of uitgevoerd.

## Links
- Video: https://www.youtube.com/watch?v=Q9HNRzgRT5E
- Samenvattingspagina (secundair): https://readray.ai/en/notes/unreal-engine-5-20260223/indie-blender-ue5-game-environments-workflow
- Epic, USD Stage Editor Quick Start: https://dev.epicgames.com/documentation/en-us/unreal-engine/usd-stage-editor-quick-start-in-unreal-engine
- Epic-forum, Nanite met USD-bestanden: https://forums.unrealengine.com/t/how-to-enable-nanite-with-usd-files/1625124
- Bugmelding UE-150893: https://issues.unrealengine.com/issue/UE-150893
- Verwant: [[notities/2026-12-04 Catan-bord in UE5 met gratis assets]], [[notities/2026-12-03 Laat de doeltool keuren, versie vast in de prompt]]

## Foto's
Geen.

## Onzeker
- **De video zelf was niet te lezen** (de pagina gaf alleen menu's). Alle details van de werkwijze komen uit een samenvattingspagina die zelf door een AI is gemaakt; de cijfers (± 8, 500.000) heb ik niet in de video gehoord. Het kanaal rileyb3d komt uit die samenvatting.
- Of de Epic-documentatie van 5.9 hetzelfde zegt voor Nathans versie, is niet nagegaan.
- De forumbronnen zijn van 2024; het gedrag kan veranderd zijn.
- Hoe de USD-weg zich verhoudt tot FBX voor materialen en UV's in Nathans eigen modellen is niet gemeten.
