---
bron: claude-code
datum: 2026-09-03
titel: "Eén vraag, en ze is scherp: **is de Trooper op de `Terr_Grond`-band no"
beurten: 36
id: 0ec06bc9
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Beslissing of de Trooper op de Terr_Grond-band nog leesbaar is (waardeijk S-79), 36 beurten."
---

# Is de Trooper op de Terr_Grond-band nog leesbaar? (S-79)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Beslissing of de Trooper op de Terr_Grond-band nog leesbaar is (waardeijk S-79), 36 beurten.

## Kern
- Nathan vroeg een scherp oordeel: de waardeijk-poort (S-79) zakte op de Terr_Grond-band (marge 6,7 waar 15 vereist is) nadat de verte-familie van bijna wit naar #835133 ging (S-186). Is de figuur nog leesbaar, of is het een echte regressie?
- Antwoord van de agent: ja, hij is leesbaar. De 6,7 is een meetfout: ruis in het masker (1.234 losse brokjes, edge-jitter van de renderer) werd mee in de ring gedilateerd. Met de ring beperkt tot de figuur zelf is de marge 14,6.
- De inktlijn doet het werk: 93,0 % van de buitenomtrek draagt een lijn (mediane diepte 31,6), tegen 66,5 % (17,3) bij de linkerarbeider in het doelbeeld.
- Het ruisgedrag kwam door S-186: hoog-contrastranden verhoogden de eigen ruisvloer van de poort. Ook Terr_Wand bleek vertekend (gemeld 40,2, echt 17,3).
- Uitslag naar `phase0/BEELD_OORDEEL.md`, en S-79 en S-190 in BEELDSCHULD.md bijgewerkt; de gates die dat lezen zijn groen.

## Over Nathan
- Eist dat niets wordt verzwakt om groen te worden, en dat de agent zegt als hij dat toch doet.
- Wil dat een mens-oordeel (kijken naar het frame) en een meting samen beslissen.

## Uitgewerkt
- Zwakste stuk van de silhouet: de binnenrand van het linkerbeen, niet de buitenomtrek.
- Twee onafhankelijke telmethodes kwamen binnen 0,5 luma overeen.
- Optie bij echte regressie waren (a) de waardeladder verlagen (SPEC-P3-02 par 12I) of (b) de figuur lichter maken; nu niet nodig.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
