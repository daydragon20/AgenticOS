---
bron: https://github.com/mshumer/Claude-of-Duty
datum: 2026-12-03
bron-datum: enige code-push 2026-07-25 (2 commits); 3.542 sterren
thema: 6 AI-agents die games bouwen
soort: open repo met bouwgeschiedenis en meetgereedschap (three.js r180, WebGL2)
licentie: MIT (LICENSE-bestand, copyright 2026 mshumer)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een first-person shooter in three.js, naar eigen zeggen ongeveer 55.000 regels in 11 subsystemen, gebouwd door een vloot AI-agents onder aansturing, zonder één kunstbestand: alle texturen, meshes, animaties en geluid ontstaan procedureel bij het laden. De repo is vooral interessant om het harnas in `tools/` en de eerlijke eindbeoordeling in de README. De bewering klopt: er zijn `capture`, `shotset`, `baseline` (elke opname in een eigen schone pagina, vast aantal frames, bit-identiek), `imagediff` (per-pixel poort die faalt als één pixel verschuift), `profile` (frametijdverdeling en toeschrijving van haperingen via het aantal WebGL-programma's per frame) en `playtest`.

Wat de README zelf meldt (door de maker, niet door mij uitgevoerd):
- Een benchmark met stilstaande camera gaf 94 fps terwijl het spel onspeelbaar was; echte gameplay op retina-dichtheid draaide 12-17 fps met haperingen van 728-1236 ms door 34+ shadercompilaties midden in een frame. Na een pre-warm van shaders: p50 28-30 fps, slechtste frame 66-82 ms, 0 compilaties tijdens het spelen.
- Twee opnamereeksen waren niet gelijk: het hergebruik van één pagina liet partikels en belichting doorlekken, waardoor twee identieke runs op 10 van 11 beelden verschilden.
- Elf onafhankelijke "criticus"-agents beoordeelden de beelden tegen Call of Duty: 3,59 naar 5,05 van 10; in een blinde A/B koos elke criticus in elke ronde het echte beeld. De README zegt zelf dat het doel, het niveau van een modern Call of Duty, niet gehaald is.
- Procesles: opeenvolgende rondes met één eigenaar per samenhangend onderdeel (tonemapping, lucht, indirect licht) verbeterden de score met +1,00 en de fouten van 66 naar 26, terwijl drie rondes van zes parallelle agents +0,46 gaven en de fouten hoger lieten.

## Waarom waardevol voor EL CARTEL
- Het is bijna letterlijk onze werkwijze, en gemeten: een blinde A/B met een echt referentiebeeld, een pixelpoort, een benchmark op echte gameplay (niet een statische camera) en één eigenaar per gekoppeld onderdeel. Dat bevestigt de regels "meet eerlijk", "keur echt blind" en "één schrijver per werkboom" met een voorbeeld op dezelfde techniek.
- De opgemerkte valkuilen staan op onze weg: mediane frametijd verbergt haperingen (naast [[2026-12-03 stats-gl GPU-tijd meten]] en [[2026-12-03 ProceduralTerrains water wolken en shadercompilatie]]), en niet-reproduceerbare opnames maken een beeldvergelijking waardeloos.
- De eigen conclusie dat procedurele texturen bij dichtbij kijken "als ruis" lezen past bij onze regel eerst een beeld te zoeken en echte bronnen te gebruiken ([[2026-12-03 ambientCG]], [[2026-12-03 Poly Haven]]).

## Hoe te gebruiken
- MIT: de scripts in `tools/` zijn te lezen en als meetlat te gebruiken (bijvoorbeeld `baseline.mjs` en `imagediff.mjs` als ontwerp voor een eigen reproduceerbare opname en pixelpoort); niet het spel namaken of de procedurele stijl overnemen.
- Naast [[2026-12-03 Claude Code Game Studios rigor-meting]] en [[2026-12-03 WorldBench three.js-werelden keuren]] is dit het concrete harnas dat bij hun cijfers hoort.

## Links
- Repo: https://github.com/mshumer/Claude-of-Duty
- Harnas: https://github.com/mshumer/Claude-of-Duty/tree/main/tools
- Contract voor de agents: https://github.com/mshumer/Claude-of-Duty/blob/main/ARCHITECTURE.md
- De opdracht: https://github.com/mshumer/Claude-of-Duty/blob/main/prompt.md

## Onzeker
- Alle cijfers komen uit de README van de maker; niets is door mij uitgevoerd of nagemeten. De "elf critici" zijn agents, geen mensen.
- Eén push van 25 juli 2026 (2 commits) en geen verdere updates: het is een momentopname, geen onderhouden project. Gemeten op één Apple-silicon-laptop.
- Een first-person-schieter in een straat van ~120 x 120 m lijkt weinig op een open vliegwereld; de les zit in het harnas, niet in het spel.
- Het blijft een enkele bron met een eigen verkoopverhaal (nieuwsbrief); de eerlijkheid in de README maakt het geloofwaardiger, maar bewijst niets.
