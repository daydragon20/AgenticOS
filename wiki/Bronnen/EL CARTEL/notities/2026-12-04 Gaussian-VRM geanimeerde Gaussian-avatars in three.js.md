---
bron: https://github.com/naruya/gaussian-vrm
datum: 2026-12-04
bron-datum: repo gestart 2025-10-22; laatste codewijziging 2026-01-09 (npm-pakket, fix voor subscènes), daarna lib-URL's (mei) en een resultatenpagina (aug-sep 2026); paper arXiv 2510.13978 (okt 2025, SUI 2025 demo)
thema: 4 Realistische mensen en menigtes op het web
soort: repo (three.js-bibliotheek, npm `@naruya/gaussian-vrm` 1.0.2)
licentie: code MIT (LICENSE en README); mappen ./assets en ./examples/assets uitdrukkelijk NIET vrij (alleen onderzoek); zes voorbeeldavatars op Google Drive wel MIT, met een clausule tegen gebruik dat de openbare orde of goede zeden schendt; paper CC BY 4.0
commercieel: ja voor code en de zes Drive-avatars; nee voor de repo-assets
tags: [el-cartel, bron]
---

## Wat het is
GVRM is een three.js-bibliotheek die een Gaussian-splat-scan van een mens als skinned avatar laat bewegen. Ze bouwt op three-vrm en GaussianSplats3D: een avatar wordt een gewoon three.js-object dat je met een FBX-animatie laat lopen, in drie regels (laden, animatie kiezen, elke frame bijwerken). Volgens het paper maak je een avatar uit een smartphonescan in ongeveer vijf minuten, waarvan de omzetting zelf rond 30 seconden duurt. 433 sterren, niet gearchiveerd.

## Waarom waardevol voor EL CARTEL
- Het is de meest directe weg die ik zag naar fotorealistische mensen dichtbij (een grondwerker bij het vliegtuig, iemand aan een balie) in three.js, zonder SMPL of andere modellen met een beperkende licentie; daarom kon de code MIT worden.
- Nieuw ten opzichte van de Aholo-notitie (statische splat-scènes) en de Rocketbox-notitie (klassieke meshes): hier beweegt de splat zelf mee met een skelet, en de animaties zijn uitwisselbaar met elke FBX met een standaard humanoïde skelet.
- De zes voorbeeldavatars plus de ruwe scandata zijn openbaar op Google Drive (de map is zonder aanmelden zichtbaar; .gvrm-bestanden staan erin) en vormen een kant-en-klare proefset om de kwaliteit naast een mesh-figuur te leggen.

## Hoe te gebruiken
- Als meetlat voor "hoe echt kan een mens dichtbij in de browser": de demo openen en het beeld naast onze eigen figuren leggen. Niet namaken.
- Code mag (MIT), ook commercieel. Gebruik nooit iets uit ./assets of ./examples/assets (geen toestemming). Alleen de zes Drive-avatars zijn vrij; noteer bron en licentie bij gebruik.
- Animaties: de README raadt Mixamo aan, maar dat vraagt een Adobe-account en telt hier dus niet; elke vrije FBX met een humanoïde skelet zou moeten werken.

## Links
- Repo: https://github.com/naruya/gaussian-vrm
- Livedemo: https://naruya.github.io/gaussian-vrm/
- Projectpagina: https://gaussian-vrm.github.io/
- Paper: https://arxiv.org/abs/2510.13978
- Voorbeeldavatars (Google Drive): https://drive.google.com/drive/folders/1R9QXjUiDZf0vo7E4GnmnvyB_KB9-N2F8

## Onzeker
- Geen enkele prestatiemeting: geen fps, geen aantal avatars tegelijk, geen splat-aantallen. Splats moeten per frame gesorteerd worden; tien of honderd tegelijk is ongetest. Eerst zelf meten, dan pas als idee voor meer dan een handvol figuren gebruiken.
- GaussianSplats3D is een WebGL-bibliotheek en de repo vraagt three ^0.170; of het samengaat met de WebGPU-renderer van EL CARTEL, is niet gecontroleerd.
- Licht en schaduw: splats dragen het licht van de scan mee. Onder tropische middagzon of 's nachts kan een avatar er "geplakt" uitzien; niet getest.
- De MIT-avatars dragen een extra zedenclausule bovenop MIT; wat die juridisch betekent, is onduidelijk.
