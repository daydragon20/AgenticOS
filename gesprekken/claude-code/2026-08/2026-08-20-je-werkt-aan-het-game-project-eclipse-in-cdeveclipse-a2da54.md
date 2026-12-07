---
bron: claude-code
datum: 2026-08-20
titel: "Je werkt aan het game-project ECLIPSE in C:\Dev\ECLIPSE_GDD (Unreal En"
beurten: 17
id: a2da5439
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Borderlands als vaste meetlat: BORDERLANDS_MEETLAT uitgewerkt"
---

# Borderlands als toetsbare meetlat (BORDERLANDS_MEETLAT.md)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Borderlands als vaste meetlat: BORDERLANDS_MEETLAT uitgewerkt

## Kern
- Nathan (20-08): "de echte referentie blijft bij alles Borderlands". Die losse zin werd een toetsbare wet in `phase0/BORDERLANDS_MEETLAT.md`: per onderwerp wat Borderlands doet, waarom het werkt, wat ECLIPSE nu doet en een toets die van buiten op een frame of opname meetbaar is.
- Acht onderwerpen: silhouet, kleur en waarde, inktlijn en celband, textuur, terrein en horizon, HUD en menu's, wapengevoel en treffer-feedback, gevoel van een plek. Eis: onder 20 KB (uiteindelijk 19.979 bytes), 22 genummerde toetsen.
- Gemeten uitgangspunt: `referentie_stand.json` telt 16 externe beelden en nul Borderlands-stijlbeelden.

## Uitgewerkt
- Toets 1a, overlapproef: twee archetypen zwart over elkaar, geen paar boven 85% overlap, minstens één paar onder 70%. Kleur is opgelost (15/29/39%), silhouet niet: acht archetypen zijn vijf wezens (V-12).
- Toets 3c, schaduw van de celband: twee slots met `SlotWaarde`-factor 2 of meer moeten op de schaduwkant minstens 12 van 255 verschillen; nu 0,3 terwijl de tabel factor 3 zet.
- Toets 3b, binnenlijnproef: `PP_EclipseInk` is een Laplaciaan op scènediepte, dus jasnaden en dergelijke geven geen lijn.
- Voorbeeldtoets uit het project: sterkste horizontale randen per beeldkolom tellen; meer dan 26% op dezelfde hoogte betekent een omheining.
- Slot: sectie "wat we nog niet kunnen meten" en vijf gebiedende regels voor de bouwer.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
