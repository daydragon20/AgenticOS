---
bron: https://github.com/GoogleChrome/omnitone
datum: 2026-12-03
thema: 12 Geluid
soort: bibliotheek
licentie: Apache-2.0 (gecontroleerd via gh)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Omnitone van Google Chrome rendert ambisonics (FOA, 4 kanalen, en HOA) binauraal in de browser met de Web Audio API. Gecontroleerd: 919 sterren, niet gearchiveerd, versie 2.0.0 uitgebracht op 19 september 2026 door Hongchan Choi (met correcties, ESM/UMD-uitgangen en CSP-vriendelijk laden). Dus wél onderhouden; de latere push in oktober is van een bijwerk-tak.

## Waarom waardevol voor EL CARTEL
- Omgevingsgeluid als 360-gradenopname (zee, regenwoud, haven) laten meedraaien met de camera: `setRotationMatrixFromCamera()` en `setRotationMatrix4()` nemen de matrix van een three.js-camera over.
- Echte ambisonische veldopnames gaan zo voor op losse mono-loops; past bij de regel dat echte opnames voorgaan.
- Voor puntbronnen (andere vliegtuigen, boten) verwijst de README naar de Resonance Audio Web SDK; Omnitone is vooral voor het achtergrondveld.

## Hoe te gebruiken
Apache-2.0: mag als afhankelijkheid mee, met behoud van licentie en NOTICE. Gebruiken voor een ambient-bed per gebied; zelf ambisonische opnames zoeken met een geschikte licentie (zie GELUIDBANK of CC0-bronnen). Eerst meten wat het kost op een zwakke laptop.

## Links
- Repo: https://github.com/GoogleChrome/omnitone
- Resonance Audio Web SDK (genoemd in de README): https://github.com/resonance-audio/resonance-audio-web-sdk

## Onzeker
- CPU-kosten van HOA in de browser niet gemeten; FOA is waarschijnlijk genoeg.
- Of er goede, vrije ambisonische opnames van tropische omgevingen te vinden zijn, is niet gecontroleerd.
- De Resonance Audio Web SDK waar de README naar verwijst, is gearchiveerd (laatste push maart 2022); voor puntbronnen is de ingebouwde PannerNode (HRTF) van Web Audio of three.js `PositionalAudio` de veiligere weg.
