---
bron: https://www.youtube.com/watch?v=yRNXk6fORFM
datum: 2026-12-04
thema: agent bestuurt Unreal (import uit Blender, opslaan, testen)
soort: werkwijze (video)
licentie: YouTube-video, auteursrecht bij de maker (alleen samengevat); geen code
commercieel: n.v.t. (werkwijze, geen software)
tags: [el-cartel, bron]
---

# Claude bestuurt Unreal via Python: vijf valkuilen (Mr omi)

## Wat het is
Een video van het kanaal **Mr omi** ("How to Make an Ultra-Realistic Game Using Claude in Unreal Engine (Full Workflow)"). Claude stuurt de Unreal-editor aan via **Python remote execution**, schrijft een rijdende auto in C++ en zet een bos uit Blender (ongeveer 162.000 planten) in de wereld. De waarde zit niet in het eindbeeld maar in vijf fouten die onderweg gebeurden, en die precies in Nathans pijplijn (Blender voor voorwerpen, Unreal voor systemen) kunnen terugkomen:

1. **Schaal: import 100x te klein.** Blender rekent in meter, Unreal in centimeter. Het bos kwam honderd keer te klein binnen.
2. **Collision-kopie zonder weg.** De vereenvoudigde collision-mesh miste de weg, dus de auto zakte erdoorheen. Wat je ziet en waar je op botst, zijn twee aparte meshes.
3. **Wat via Python geplaatst werd, werd niet opgeslagen.** De actors stonden in de scène, maar het level werd niet als "gewijzigd" gemarkeerd, dus Opslaan deed niets en na herladen waren ze weg.
4. **Test de verpakte .exe, niet alleen de editor.** Wat in de editor werkt, kan in de echte build anders lopen.
5. **Unreal vertraagt als het venster niet vooraan staat.** Een agent die op de achtergrond meet of opneemt, krijgt dan lage beelden per seconde. Eén instelling lost dat op.

## Wat ik kon nakijken
- **Python remote execution** bestaat officieel: Project Settings, Python, "Enable Remote Execution" (Python Editor Script Plugin). De engine levert er een `remote_execution.py` bij voor externe programma's.
- **Achtergrond-vertraging:** de instelling heet *Use Less CPU when in Background* (`bThrottleCPUWhenNotForeground`) in Editor Preferences, General, Performance. Volgens gebruikers zakt de editor dan naar ongeveer 3 beelden per seconde, en vanaf 5.4 staat ze standaard aan.
- **Niet-opgeslagen wijzigingen uit scripts** zijn een bekend probleem: Epic schrijft in bug UE-65106 dat elke wijziging uit een script het level "vuil" hoort te maken, en op het forum melden gebruikers dat wijzigingen uit hulpfuncties na Save All en herladen verdwenen. Met *External Actors* (World Partition) wordt het level-pakket zelf niet gewijzigd, maar elke actor apart; ook dat verwart.
- **Meter tegen centimeter** is algemeen bekend (Blender-eenheden tegen Unreal Units).

## Waarom waardevol
Nathans agents bouwen EL CARTEL via de Unreal-MCP en Blender. Precies deze vijf fouten zijn het soort dat een agent "klaar" laat melden terwijl niets werkt: het staat in de scène maar is niet bewaard, het staat er maar is onzichtbaar klein, je ziet de weg maar rijdt erdoor. Elk ervan is met een **script te controleren**, wat beter is dan een agent op zijn woord geloven.

## Hoe te gebruiken (een lat, nooit namaken)
Zet ze als controles in de bouwlijn van EL CARTEL, niet als nieuwe werkwijze:
- **Na elke import uit Blender:** de bounding box meten en vergelijken met de verwachte maat in centimeter (een deur van ongeveer 210 cm, niet 2,1). Verschil van factor 100: rood.
- **Na elke wijziging door een agent:** level opslaan, **opnieuw laden**, en tellen of de nieuwe actors er nog zijn. Klaar is pas klaar na herladen.
- **Collision:** voor elk rijdbaar of beloopbaar oppervlak een lijnstraal naar beneden afvuren en bevestigen dat hij raakt. Of de collision-weergave als beeld naast het gewone beeld leggen.
- **Build-poort:** de belangrijkste speeltest ook in een verpakte build draaien, niet alleen in Play In Editor.
- **Meten en opnemen:** voor een agent op de achtergrond meet of opneemt, nakijken of *Use Less CPU when in Background* uit staat. Anders lijken fps-metingen slechter dan ze zijn (zie ook [[Meten wat er echt gebeurt]]).

## Links
- Video: https://www.youtube.com/watch?v=yRNXk6fORFM
- Epic, Python-instellingen (remote execution): https://dev.epicgames.com/documentation/unreal-engine/python-settings-in-the-unreal-engine-project-settings
- Epic, Python in de editor: https://dev.epicgames.com/documentation/unreal-engine/scripting-the-unreal-editor-using-python
- Epic API, `UEditorPerformanceSettings` (achtergrond-vertraging): https://dev.epicgames.com/documentation/unreal-engine/API/Editor/UnrealEd/UEditorPerformanceSettings?lang=en-US
- Bug UE-65106 (scriptwijziging moet het level vuil maken): https://issues.unrealengine.com/issue/UE-65106
- Forum, achtergrond-instelling: https://forums.unrealengine.com/t/keeping-editor-running-as-normal-when-not-in-focus/367988
- Verwant: [[notities/2026-12-03 Epic Unreal-plugin en Unreal MCP in de praktijk]], [[notities/2026-12-03 Claude bouwt Unreal-game raakmoment en geluid]], [[notities/2026-12-03 Laat de doeltool keuren, versie vast in de prompt]], [[notities/2026-12-03 Agent maakt 3D-asset tot het in de engine draait]]

## Foto's
Geen.

## Onzeker
- De video heb ik niet bekeken. De vijf fouten komen uit de melding van de kijker; de technische punten zijn apart nagekeken in de docs en op het forum.
- Waarom de collision-kopie de weg miste, en welke instelling de maker precies omzette, weet ik niet uit eerste hand.
- Of het opslagprobleem ook gebeurt met de Unreal-MCP die Nathan gebruikt (en niet alleen met remote execution), is niet getest. Daarom: altijd herladen en tellen.
- Gesponsord of niet: niet na te gaan, de beschrijving laadde niet.
