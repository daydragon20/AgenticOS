---
bron: claude-code
datum: 2026-09-04
titel: "Drie besluiten over de hinderlaagsite van M1.1, alle drie doorgemeten."
beurten: 36
id: b598d0ea
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Drie besluiten over de hinderlaagsite van M1.1, elk met keuze en reden (36 beurten)."
---

# ECLIPSE: drie besluiten over de hinderlaagsite van M1.1

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Drie besluiten over de hinderlaagsite van M1.1, elk met keuze en reden (36 beurten).

## Kern
- De bouwer vroeg een KEUZE (met reden) op drie punten: (1) de speler kan het speelveld uitlopen via de walschouder (27 cellen, S-218), (2) de 161 mondcellen waar de vallei de doos uitloopt, (3) de zaagtand van S-209 blijkt een quadtrap, geen toewijzingsfout.
- De agent mat alles na en legde de besluiten vast in `phase0/specs/SPEC-P3-02_de_grond_van_missie_1.md`, nieuwe §12L (BESLISSING W-16).
- Twee premissen uit de vraag bleken onwaar: `Site_Overwatch` ligt dwars op t = 35,0 m (niet 3900; dichtstbijzijnde plek bij de rugflank is `Entry_Main` op 184,4 m), en het konvooi komt nergens van buiten de doos binnen.
- Vondst: de speelvelddoos hoeft niet te groeien, ze staat op de verkeerde plek in het dal; alle 189 lekcellen liggen buiten de 331 m die de missie speelt.
- Vervolg: W-16a en W-16b zijn gebouwd (189 beloopbare randcellen naar 0, raster 181x141 naar 180x137). Een botsing met een geauthorde vlakke "bank" (55 x 55 m) is beslist in §12L.7: de bank verdwijnt, en de knol gaat mee.

## Uitgewerkt
- Besluit 1: de drie knoppen (doos groter, walvoet naar binnen, `WalBreed` kleiner) doorgerekend; advies van de bouwer was walvoet naar binnen (`Tn`-basis 26000 naar 24000); `WalBreed` valt af (88 graden is een muur).
- Besluit 3: keuze tussen fijner rasteren op de grens of de band in het materiaal mengen, met de beperking dat bandgrenzen vastliggen (`BAND_HI` blijft 0,55, owner-besluit 23-07).
- Herkomst van de bank: slotbeeldplatform uit §2.3 en §7.2; die functie verhuisde al op 21-08, alleen het vlak bleef liggen.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
