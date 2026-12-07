---
bron: https://github.com/AntonPalmqvist/physically-based-api
datum: 2026-12-03
bron-datum: materials.json bijgewerkt 2026-11-03 (header `updated`); laatste commit 2026-11-09
thema: 5 Open asset-bibliotheken
soort: dataset (JSON, 122 materialen) met API
licentie: CC0 1.0 (LICENSE en `header.license` in de JSON); de schaduwbal in de voorbeeldbeelden is CC BY 4.0 maar zit niet in de data
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een open database van fysiek correcte waarden voor materialen, lichtbronnen en camera's, met een OpenAPI-schema. De materialen (122 stuks in `deploy/v2/materials.json`, ongeveer 340 kB) bevatten per stof basiskleur in sRGB-lineair en ACEScg, metalness, roughness, brekingsindex, complexe brekingsindex (n en k) voor metalen, dichtheid, subsurface-straal, transmissie, dunne-laag-gegevens en per materiaal een lijst bronnen. Bronnen zijn een mengeling: eigen spectrofotometer-metingen van de auteur (bijvoorbeeld Rust, 2026-08-30), de Spectral Materials Database (spectraldb.com), refractiveindex.info, wetenschappelijke papers en Wikipedia. Het is dus geen pure meetset, maar elk getal heeft een bronverwijzing. 493 sterren, 390 commits, actief.

## Waarom waardevol voor EL CARTEL
- Veel materialen die voor een tropische archipel nodig zijn staan erin met een waarde: Sand, Grass, Water, Concrete, Rust, Asphalt (Fresh), Snow, Terracotta, Brick, Skin I tot VI (de zes huidtypen), Tire, Car Paint, Glass, Porcelain, Eye (Cornea, Lens, Sclera). Vergelijk: Sand heeft een lineaire kleur van ongeveer (0,44; 0,39; 0,23), Grass (0,105; 0,133; 0,041), Rust (0,18; 0,06; 0,02).
- Dit is een keurtool. Een renderer die zand op 0,8 albedo zet of gras op fel groen laat de lucht vals ogen; met deze lijst krijgt een keurder een getal om tegen te meten in plaats van een gevoel. Past bij [[2026-12-03 ambientCG]] en [[2026-12-03 Poly Haven]] (beelden en texturen), want dit levert de waarde waarmee je hun textuur controleert, en bij [[2026-12-03 McCurdy emissive en bloom]] voor het licht.
- De zes huidtypen zijn handig voor realistische mensen ([[2026-12-03 MPFB2 realistische mensen uit Blender]]): een spreiding in huidskleur die op echte metingen steunt.

## Hoe te gebruiken
- CC0, geen vermelding nodig; toch een regel in de credits is netjes. Neem de JSON mee in een test of een script (`deploy/v2/materials.json`) of vraag de API (https://api.physicallybased.info/v2).
- Als meetlat: een controle die de gemiddelde albedo van een materiaal in de scène vergelijkt met de lijst en afwijkingen > ~20% markeert, voor je een materiaal "af" noemt. Niet blind overnemen: waar de bron Wikipedia is, is het een schatting.
- Niet bedoeld om textuur te vervangen; het zijn effen waarden.

## Links
- Repo: https://github.com/AntonPalmqvist/physically-based-api
- Site: https://physicallybased.info
- API: https://api.physicallybased.info/v2
- JSON: https://raw.githubusercontent.com/AntonPalmqvist/physically-based-api/main/deploy/v2/materials.json

## Onzeker
- De bewering "gemeten" klopt maar deels: sommige materialen hebben eigen metingen of de Spectral Materials Database, andere alleen literatuur. Per materiaal de `references` lezen.
- Het aantal materialen staat niet in de README; 122 is mijn telling van het JSON-bestand.
- Zeewater, koraal en tropische bladeren heb ik niet als aparte items gezien (wel Water, Sand, Grass); deze moeten dus nog uit andere bronnen komen.
- Niet getest in een renderpijplijn.
