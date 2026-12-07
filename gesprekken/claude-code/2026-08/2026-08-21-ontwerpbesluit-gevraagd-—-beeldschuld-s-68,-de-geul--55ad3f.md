---
bron: claude-code
datum: 2026-08-21
titel: "ONTWERPBESLUIT GEVRAAGD — BEELDSCHULD S-68, de geul van missie 1. Ik b"
beurten: 28
id: 55ad3fa2
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Ontwerpbesluit over de geul van missie 1 (S-68)"
---

# Ontwerpbesluiten voor missie 1: geul, encounter en dekking

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Ontwerpbesluit over de geul van missie 1 (S-68)

## Kern
- De bouwer ("ik bouw, jij beslist") vroeg de ontwerper-agent om besluiten in `SPEC-P3-02`, steeds als genummerde spec-paragraaf met datum.
- S-68, de geul: van de geul met vier knopen (228 m) haalden 31 van 39 meetpunten de 4,2-5,0 m diepte na een wandhelling van 0,36 naar 1,0; de rest lag dwars over een helling met één oever. Besluit (§12C): geen van de drie opties; de geul wordt een pas (W-6), want de uitsnijding meet zichzelf (bij zes van de acht probleemstations is de diepe oever exact 8,00 m) en G0 ligt 5,3 m van de kamlijn.
- Tweede besluit: de missie stond nog niet op de nieuwe grond; de testnamen zijn die van de districtmissie. De speler moet een hinderlaag leggen op de haalweg tegenover vijf Enforcers te voet met vracht, niet 184 m aanlopen naar een post. Uitwerking in §12C.8, §12C.9 en §12D.
- Derde gat: nul dekking op de hinderlaagsite. Besluit §12E; dekking gaat vóór S-70, S-71 en S-74 (volgorde: dekking, S-71, S-70, S-74).

## Uitgewerkt
- Het kanaal eindigt op r = +25 m; `W3` verhuist naar (5680, 9600); de onbedekte afdaling is 55 m (31,9 m daling, 30,1°), ongeveer 16 s open tegenover ~40 s voor de luide voorflank. Dat verschil is de prijs van de stille route.
- Meting: vijand-AI (`SelectCoverPointAgainst`, `EclipseEnemyController.cpp:746-805`) ziet geen dekking onder 1,45 m of verder dan 2,5 m; trace loopt op ~138 cm boven de grond.
- Met `-EclipseHinderlaag` zakten 13 tests; na reparaties nog 4 en daarna 6 op de kern: de speler start op `Entry_Main` (20000, 27000), vijanden staan bij `Site_ControlPost` (24000, 9000).
- Regel 7 uit CLAUDE.md (is het een betere versie van hetzelfde? dan is het antwoord fout) werd bij elk besluit expliciet beantwoord.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
