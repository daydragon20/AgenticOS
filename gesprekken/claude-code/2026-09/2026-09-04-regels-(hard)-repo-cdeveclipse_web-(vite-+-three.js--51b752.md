---
bron: claude-code
datum: 2026-09-04
titel: "Regels (hard): repo C:\Dev\ECLIPSE_WEB (Vite + Three.js r185, alles pr"
beurten: 19
id: 51b752ab
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Bouwopdracht voor ECLIPSE-webgame met toon-pipeline (19 beurten)."
---

# ECLIPSE webgame: act 3 aan elkaar haken (M3.1 tot M3.10)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Bouwopdracht voor ECLIPSE-webgame met toon-pipeline (19 beurten).

## Kern
- Opdracht: act 3 van de webgame aan elkaar haken en bewijzen dat het start. Per missie M3.1 tot M3.10 een scene, de regisseur ingehaakt, de hub-keten na `m29_done`, debrief-varianten (dawnbreak en bunkrow) en registratie in `main.js`.
- Een eerdere poging was op een gebruikslimiet gestrand; de agent keek eerst wat al bestond en bouwde daarop voort.
- Resultaat: 10 van 10 act-3-scenes laden zonder paginafouten (rooktest met eigen build en preview op poort 5210).
- Nieuw: `shipbase.js` (gedeelde basis voor de interieurscenes), `m32.js`, `m310.js`, `m36.js`, `m37.js`, `m38.js`; regisseurs ingehaakt in vijf bestaande scenes (o.a. m33 tot m35, m39).
- Gerepareerd onderweg: de hub-spawn landde in een schot op het schip (spine-anker en spawn aangepast).

## Over Nathan
- Werkt met harde regels per bouwopdracht: geen `dist/` aanraken, eigen poorten, geen npm-installs, geen commit door de agent, niets in `ECLIPSE_GDD`, en nooit een scene registreren waarvan het bestand niet bestaat.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]]
