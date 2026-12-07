# Stranded-les: Unreal en CC0

Onderzoek 30-10-2026 naar de video "I Spent 100 Hours Making a Game With Claude" (Brendan Jowett): waarom zijn
agentgame in Unreal er beter uitziet dan [[EL CARTEL]] na evenveel uren, en wat [[Eclipse Unreal Native]] destijds misliep.
Volledig verslag met beelden: `C:\Dev\ONDERZOEK_GAMEKWALITEIT\VERSLAG_STRANDED.html`. Voorganger: het Dhruval-onderzoek
van 28-10 (`VERSLAG.html` in dezelfde map).

## Wat hij deed
- Eén ontwerpdoc van één bladzijde; zelfde doc voor 10 min / 1 u / 10 u / 100 u; alleen het tijdbudget verschilde.
- Unreal 5.8 + Blender 5.2 headless (geen MCP), Python/NumPy/SciPy/OpenCV voor terrein, MakeHuman/MPFB2 voor lichamen.
- ± 640 gratis assets, gecrediteerd: Poly Haven 414, ambientCG 151, OpenGameArt 29, ShareTextures 26, Scott Buckley-muziek 14,
  MakeHuman Community 9 (lijst liep door na het afknippen van de video).
- 54 agents per domein + een kunstbeoordelaar op beeld; 25,8 B tokens, $14.095 API-waarde, 19 dagen, RTX 4080 SUPER.
- De 10-uurbuild ($520) zag er al bijna even goed uit: de werkwijze telt meer dan de uren.

## Waar het bij ons vastliep (gemeten)
- Bouwer-Opus 26 % lezen / 21 % testen / 13 % schrijven; 37 % van de commits raakt het spel; 5,4 MB markdown.
- HANDOFF.md bevatte een volledige tweede kopie van zichzelf: bouwerpakket 31,5k → 22,8k tokens na het opschonen.
- Modellen in code waar een CC0-model kon; web op een 1080 Ti haalt Lumen/Water niet.

## Proef op Nathans pc
`C:\Dev\ONDERZOEK_GAMEKWALITEIT\stranded_proef\`: strand uit een hoogtefunctie (Blender), Poly Haven-collectie
**smugglers_cove** (kisten, jerrycans, vaten, rotsen, varens, boei), EL CARTELs eigen palm-GLB's, Unreal Water.
Eén agent, ± 2 u, 6 rondes, 65-90 s per run. Water, zand en props beter dan het web; compositie nog niet.
Valkuilen: `new_level_from_template` weigert stil een bestaande kaart (zwart beeld); de oceaan is alles BUITEN zijn spline
(droog midden wegzetten); Poly Haven geeft maten in mm (coast_rocks_01 = 59 m); een Nanite-mesh teruglezen geeft maar de grove
terugvalmesh; de pier is een bouwdoos; island_tree-bladeren verliezen alfa in 1k-jpg.

## Advies
Web afwerken als spel (regels en data los van three.js, die porten 1-op-1); geen web-look meer naar Unreal-niveau duwen;
V3 klein en vroeg beginnen met deze werkwijze. Zie ook [[ECLIPSE webgame]], [[Werkwijze visuele QA]].
