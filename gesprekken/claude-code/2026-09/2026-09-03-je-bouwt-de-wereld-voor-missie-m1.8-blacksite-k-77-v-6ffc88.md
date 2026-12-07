---
bron: claude-code
datum: 2026-09-03
titel: "Je bouwt de wereld voor missie M1.8 'Blacksite K-77' van de ECLIPSE-we"
beurten: 9
id: 6ffc88f1
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Bouw van de wereld voor missie M1.8 Blacksite K-77 in de ECLIPSE-webgame."
---

# Wereld van missie M1.8 Blacksite K-77

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Bouw van de wereld voor missie M1.8 Blacksite K-77 in de ECLIPSE-webgame.

## Kern
- Een agent bouwt het blacksite-complex: een bewegende servicelift (6 x 4 m kooi, drie stops: straat, kantoor op +18 m, K-77 op -14 m), een kantoorgang met glazen wanden, K-77 met 12 cellen (Petra's cel is nummer 11) en een extractiegang met drie schotdeuren plus een laatste deur met hendel.
- Opgeleverd: `src/world/blacksite.js` (445 regels) en scène `m18.js`; main.js niet aangeraakt, de eigenaar registreert de scène.
- Meting na fixes: site op 1,91 m hoogte; vrije afstand langs de hele route >= 1,06 m (daarvoor -0,45 en -0,23, dus eerst doorgang); liftrit 8,9 s; 25 ms per frame, 1246 obstakels, geen fouten. Een roze zweem op de frames is weggewerkt met een neutrale schaduwband.
- Palet: witgoud (Dominion), glas en gepolijst beton; geen natrium binnen.

## Over Nathan
- Eist dat agents zuinig werken (geen lange logs, geen herhaalde volledige leesbeurten) en meten in plaats van gissen.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]]
