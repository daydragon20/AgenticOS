---
bron: https://godotshaders.com/shader/radial-motion-blur-shader-for-propellers-and-wheels/
datum: 2026-12-07
thema: 8 Vliegen en landen voelt echt (propeller, camera)
soort: shader (Godot 4, formule overdraagbaar naar three.js)
licentie: MIT voor de shadercode, volgens de pagina zelf (vrij te gebruiken); afbeeldingen, video en assets vallen er uitdrukkelijk buiten
commercieel: ja (code, met copyrightregel); beeldmateriaal van de pagina niet
tags: [el-cartel, bron]
---

## Wat het is
Een Godot 4 ruimtelijke shader van sphynx_owner (geplaatst 6 augustus 2024, de pagina toont ook een datum 6 november 2026, vermoedelijk een bijwerking). Hij maakt een echte draai-onscherpte: de shader leest het al getekende beeld en de diepte, zet elke pixel binnen een onzichtbare cilinder rond de as terug naar een wereldpositie, draait die positie in stappen om de as, en middelt de kleuren die daar op het scherm staan. Geen zoom-blur, geen losse schijftextuur.

## Waarom waardevol voor EL CARTEL
- Het vliegtuig heeft propellers. Bij lage toeren moeten de bladen scherp zijn, bij hoge toeren een nevel die de wereld erachter laat zien. Een vervaagde schijf als textuur is het goedkope alternatief (dat is mijn opmerking, niet uit de bron); deze aanpak vervaagt de echte, getekende bladen, met correcte kleur en schaduw, en met een draaisnelheid als enige parameter.
- Concrete bouwstenen uit de code:
  1. Rodrigues-rotatie van een punt om een eenheidsas: `c·p + s·(as × p) + (1 - c)·(p·as)·as`.
  2. Steekproefhoek per sample: `(i / N + ruis) · rotation_speed`, met standaard `sample_count = 8`.
  3. Per beeld wisselende "interleaved gradient noise" om de acht samples te spreiden (het ruispatroon verandert elk beeld).
  4. De cilinder wordt beschreven met `shape_radius`, `shape_depth` en `shape_axis_offset`; samples buiten de cilinder en samples die voor het blad liggen krijgen een gewicht of worden vervangen, met een zachte diepte-vergelijking. Zo lekt de scherpe motorkap of de neus niet in de nevel.
- De titel noemt propellers en wielen; dezelfde aanpak past op een landingsgestelwiel of een boot-schroef (mijn gevolgtrekking, niet getest).

## Hoe te gebruiken
MIT voor de code: lezen en porten mag, met de copyrightregel. Doe het als meetlat: de wiskunde (Rodrigues, hoeken met ruis, cilindervolume, diepte-gewicht) opnieuw schrijven in TSL of GLSL en niet de Godot-code letterlijk overnemen; die hangt aan Godot-ingebouwde waarden (`INV_VIEW_MATRIX`, `NODE_POSITION_WORLD`, `hint_depth_texture`). In three.js heb je een kopie van het beeld en een diepte-textuur nodig (extra pass), dus het kost een volledige-scherm-kopie of een gescopeerde pass rond het propellergebied.

## Links
- Pagina met volledige code: https://godotshaders.com/shader/radial-motion-blur-shader-for-propellers-and-wheels/
- De shader verwijst zelf naar twee Shadertoy-bronnen (Rodrigues en gradient noise); niet geopend.

## Onzeker
- Geen tijden of beelden-naast-referentie in de tekst die ik kon lezen; ik heb de shader niet gedraaid. Kosten van acht samples met diepte-lezingen per pixel in het cilindergebied zijn dus onbekend, zeker op een zwakke iGPU.
- Of acht samples met ruis een rustig beeld geven of korrelig blijven zonder temporele filtering: onbekend.
- De code is lang en dicht (eigen variabelennamen, veel `mix` in plaats van `if`); lastig te lezen, en ik heb de logica van de "nearest ahead of mesh"-uitzonderingen niet doorgrond.
- Het 2024-origineel is mogelijk herzien; ik zag alleen de pagina-tekst, geen versiegeschiedenis.
- Geen vergelijking met de eenvoudige schijfmethode; die zou eerst moeten bepalen of de dure route nodig is.
- Twee andere kandidaten uit dezelfde zoektocht zijn afgewezen: een Habr-artikel over een kunstmatige horizon (het is een cockpitinstrument voor een HUD uit 2020 met `THREE.Geometry`, geen gerenderde horizon, zonder licentie) en een gist met een kritisch gedempte quaternion-veer (2018, geen licentie, 10 sterren; de formule is standaard, kies liever de primaire bron van de formule).
