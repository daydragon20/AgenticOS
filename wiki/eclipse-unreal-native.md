# ECLIPSE — Unreal-native

*Aangemaakt 04-09-2026. De dag dat de ECLIPSE-pipeline omdraaide.*

## Wat er veranderde

ECLIPSE bouwde tot 04-09-2026 zo: **Claude schrijft een Blender-script → mesh → import in
Unreal**. Unreal was de renderer aan het eind van de keten.

Vanaf nu is Unreal de **bouwomgeving zelf**, aangestuurd via de officiële UE 5.8-MCP. Zie
[[eclipse-controletoren]] voor hoe dat in de bredere ECLIPSE-machinerie past.

## De vier getallen die het besluit droegen

Alle vier gemeten met de draaiende editor, niet uit documentatie overgeschreven.

| meting | uitkomst |
|---|---|
| toolsets in de MCP | **52**, met **830 tools** |
| static meshes klaar in Content | **≥ 3500** (24 packs, 16,8 GB) |
| uassets uit 16 Blender-generatoren, ooit | **40** (0,3% van 13.516) |
| eigen speelbare kaarten | **1**, en die was leeg |

De laatste rij is de kern. `GrayboxDistrict` bevatte zeven actors, geen daarvan geometrie. Een
screenshot ervan was zwart met alleen het assenkruis. Dezelfde opname op
`/Game/Factory_Pack_V1/Maps/Demo` — een demokaart die al maanden meeliep — gaf een industriële
hal met golfplaat, zonlicht en slagschaduw.

> De kwaliteit stond al in het project. Er is nooit een wereld omheen gebouwd.

## Wat er nu staat

**`/Game/Maps/M1_1_FoundryOverpass`** — de site van missie M1.1 *Thirteen Bullets*: een
verkeersoverbrugging boven een transitcheckpoint in het Foundry District van Kessara. 367
actors, gebouwd via de MCP: straat, hallen als straatwand, brug met trap, checkpoint met
containermuur, dekking langs de route, sodium-lantaarns met echte puntlichten, skyline van
schoorstenen, acht personages en de missiehaken die `MT_M11` vraagt.

De kaart start in Play-In-Editor. De game heeft een werkend titelscherm.

## Wat dit voor de rest betekent

- **PCG is scriptbaar.** `CreateGraph` → `AddNode` → `ConnectNodePins` werkt via de MCP;
  Unreal voegt zelf ontbrekende typeconversies in. Grootschalige wereldopbouw hoeft dus niet
  met de hand.
- **De gestileerde kunstrichting is losgelaten.** "Borderlands-leunend" was gelockt en is op
  dezelfde dag vervangen door *hoogste haalbare met de assets die er zijn* — fysiek
  geloofwaardig, met de eigen Content Browser als meetlat.
- **Blender is niet weg**, maar gedegradeerd tot specialist-fallback: alleen wanneer Unreal
  het aantoonbaar niet kan, en dan met de reden erbij.

## Waar het staat

- `C:\Dev\ECLIPSE_GDD\phase0\UNREAL_NATIVE.md` — de MCP, PCG, wat er klaarstaat, de valkuilen
- `C:\Dev\ECLIPSE_GDD\phase0\MASTER_BIBLE.md` — de nieuwe kern met routeringstabel per taak
- `C:\Dev\ECLIPSE_GDD\Eclipse\Tools\mcp\ue_mcp.py` — de client die altijd werkt
- `C:\Dev\ECLIPSE_GDD\phase0\referentie\m11\` — de bewijsbeelden
