---
bron: claude-code
datum: 2026-09-02
titel: "ELITE-RONDE (owner V-43 / CLAUDE.md regel 14) — het ONTWERP van de luc"
beurten: 3
id: 257c8ba4
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Elite-ronde: ontwerp van de lucht van Kessara (owner V-43)."
---

# Elite-ronde: spec voor de warme lucht van Kessara

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Elite-ronde: ontwerp van de lucht van Kessara (owner V-43).

## Kern
- Opdracht (subagent, geen code): `phase0/specs/SPEC-P3-10_de_warme_lucht.md` schrijven, zodat het frame de lucht van `elite_kessaran_foundry_dagploeg.png` haalt.
- Probleem: de wereld staat op de aarde-standaard van `ASkyAtmosphere` (Rayleigh blauw-dominant), waardoor zelfs een zon op -25 graden blauw is. Kessara is een gieterijdistrict onder sodium-smog.
- Geleverd: spec van 34,8 KB, plus `meet_lucht.py` (reproduceert de nulmeting van de opdrachtgever exact) en een luchtmodel in `Eclipse\Tools\luchtmodel\`. Niets gecommit.

## Uitgewerkt
- **Eisen aan het ontwerp:** Rayleigh/Mie/absorptie-verhouding met echte setterwaarden uit `SkyAtmosphereComponent.h`; de verte (`SetAerialPespectiveViewDistanceScale(8.0f)` maakt `#4C4D51` op het scherm `#B3AEAB`, honderd sRGB-punten lichter, bekend als R-02); de mist als één geheel met de atmosfeer.
- **Tegeneis:** de grond (S-179) mag niet meeschuiven: binnen 3 graden tint en 0,03 waarde.
- **Niet aanraken:** `EclipseSun.h` r49-50 (`SunRotation` is gedeeld met `LightDir` van het toon-materiaal).
- **Meetlat:** beide foundry-doelbeelden hebben zestien dominante clusters tussen tint 20,4 en 45,9 (nul groen, blauw, paars); daaruit moest een getal in de spec komen als toets.
- **Vorm:** per stap waarde, reden, meetbare uitkomst met tolerantie, en een poort die kan zakken.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]]
