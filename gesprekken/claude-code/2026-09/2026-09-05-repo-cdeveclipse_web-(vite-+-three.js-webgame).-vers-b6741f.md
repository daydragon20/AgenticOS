---
bron: claude-code
datum: 2026-09-05
titel: "Repo: C:\Dev\ECLIPSE_WEB (Vite + Three.js webgame). Verslag in het Ned"
beurten: 6
id: b6741f06
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "ECLIPSE_WEB: act-3-camerastanden komen niet aan door lerp tegen volgcamera; fix in alle tien act-3-regisseurs."
---

# ECLIPSE_WEB: act-3-camera komt nooit op zijn plek

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — ECLIPSE_WEB: act-3-camerastanden komen niet aan door lerp tegen volgcamera; fix in alle tien act-3-regisseurs.

## Kern
- Probleem: in act 3 komt elke vaste camerastand maar ~20% van het doel, omdat `player.update` de camerapositie elk frame terugzet naar de volgcamera en de lerp in `mission_m31..m310.js` elk frame opnieuw begint.
- Opdracht: de camerapositie eigen staat geven (zoals `_look` al had), identiek in alle tien regisseurs, met een nette terugval als `camTarget` null wordt.
- Daarna per missie minstens drie frames bekijken en de standen bijstellen volgens de bouwplannen `M31_PLAN` t/m `M310_PLAN`; rapporteren (niet repareren) of de HUD tijdens cutscenes aan hoort te staan.
- Uitkomst: oorzaak bevestigd in `player.js` (niet gewijzigd); `this._camPos` houdt nu eigen staat en wordt als laatste naar `camera.position` geschreven; vier standen van M3.10 aangepast; alles gemeten en opgeruimd.

## Over Nathan
- Werkt met agents die zelfstandig in zijn repo meten en repareren; eist verslag in het Nederlands en Engelse speltekst.
- Strenge werkregels voor agents: geen npm-installs, geen commits (de eigenaar commit), eigen poorten en build-mappen, opruimen na afloop.

## Uitgewerkt
- Oorzaak: `updateCamera()` draait onvoorwaardelijk (ook bij `frozen`), `baseUpdate` loopt vóór `mission.update`.
- Tweede probleem: de standen waren uitgerekend alsof de camera er meteen stond (voorbeeld M3.10 cam 5: document ~22 graden onder het beeldmidden bij halve beeldhoek 25 graden).
- Fix: een blok van 22 regels, identiek in alle tien bestanden; een snede (nieuwe scene) zet de camera meteen.
- Meetmethode: eigen build `dist_cam`, preview op poort 5311, `tools/run.mjs` met `--every/--max`.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
