---
bron: https://github.com/bilawalsidhu/gods-eye-view
aanvulling: https://www.tiktok.com/@billyfx/video/7683571519200578830
datum: 2026-12-03
thema: kaart en wereldglobe in de browser, live data, sensor-filters
soort: open-source repo (MIT) + TikTok van de maker
licentie: MIT (LICENSE gelezen: Copyright (c) 2026 Bilawal Sidhu); de datasets en kaarttegels erin hebben eigen voorwaarden (DATA_SOURCES.md, niet gelezen)
commercieel: de code ja (MIT); Google 3D-tegels via Cesium ion alleen gratis voor persoonlijk niet-commercieel gebruik, Google Maps vraagt facturering
tags: [el-cartel, bron]
---

# God's Eye View: een echte globe met live vluchten en schepen, en de technieken eromheen

## Wat het is
Een browsergame-achtige wereldweergave van Bilawal Sidhu: een 3D-globe met open live-data (vluchten, schepen, satellieten, branden, aardbevingen, verkeerscamera's, weer) en schermfilters in de stijl van een spionagesatelliet. De README zegt: "A spy-satellite simulator in your browser. Except the data is real."

Nagekeken op 3 december 2026:
- Repo bestaat, MIT-licentie in het bestand zelf. (De GitHub-API meldt "NOASSERTION"; ik lees het LICENSE-bestand als MIT.) 67.972 sterren volgens de API, aangemaakt op 22 juni 2026, laatste push 3 december 2026. De bewering "nummer 1 op GitHub Trending" heb ik niet zelf kunnen nameten; de sterrenaantallen in de repo ondersteunen een enorme populariteit, maar dat is geen kwaliteitsmaat.
- **Geen three.js.** De globe is gebouwd met CesiumJS en Google Photorealistic 3D Tiles. De rest: Vue 3, Pinia, Vite, GLSL-filters. Ruim 6.600 commits.
- Eisen: Node 24 of 26, daarna `npm ci` en `npm run dev`. Er is geen sleutel nodig om te starten.
- Data: OpenSky en adsb.lol (vluchten), CelesTrak (satellieten), AISStream (schepen, gratis aanmelding), NASA FIRMS (branden), USGS (aardbevingen), TomTom (verkeer, gratis laag), plus keyloze bronnen (NOAA, GDELT, enzovoort). Voor de fotorealistische planeet is Cesium ion of Google Maps nodig.
- De README zegt zelf: niet gebruiken voor vlucht- of scheepsnavigatie of noodhulp; de data kan vertraagd of fout zijn.

## Waarom waardevol
EL CARTEL speelt op verzonnen tropische eilanden, niet op de echte aarde. De repo zelf kan er dus niet in. Maar sommige technieken uit de README zijn een goede lat voor een kaart, radar of wereldscherm in het spel, en voor schepen en vliegtuigen die niet elk frame een nieuwe positie krijgen:
- **Uitgesmeerde posities.** Het beeld loopt een beetje achter op de echte tijd, interpoleert tussen metingen en schat tussen gaten (dead reckoning). Dat is hoe je schepen of vliegtuigen van andere spelers of AI soepel laat bewegen als updates schaars komen.
- **Pictogrammen die niet draaien met de camera.** Vliegtuigen en schepen krijgen hun echte koers via projectie per frame, zodat het icoon naar de goede kant wijst.
- **Pictogram wordt model.** Binnen 3 km van de camera wissel je van platte glyph naar een 3D-model (niveau van detail).
- **Budgetten voor aanvragen.** Een "creditbewaker" voor OpenSky, een daggrens voor TomTom, TLE's op schijf bewaard. Dat is dezelfde gedachte als Nathans regel om grenzen aan elke bron te zetten.
- **Deelbare staat.** Een link bevat camera, stijl, lagen en één gevolgd doel.
- **Sensorstijlen als schermfilter** (CRT, nachtzicht, thermisch met Ironbow-palet, zwart-wit) en een detectielaag met kadertjes. Dat is een concreet voorbeeld voor een nachtzicht- of thermisch-scherm in een speelbaar voertuig.

## Hoe te gebruiken (een lat, nooit namaken)
Niets installeren of draaien vanuit deze notitie.
1. Leg de lijst hierboven naast de kaart en radar van EL CARTEL: is er een plek waar bewegende dingen schokken, verspringen of draaien met de camera, dan zijn dit de technieken om te vergelijken.
2. Voor een eigen kaartstijl: neem het idee van lagen met een tijdlijn en een deelbare toestand, niet de code, het merk of de interface.
3. Zijn de echte vluchten of schepen ooit interessant (een scherm in een "wereld buiten het spel"), dan zijn de bronnen met gratis, keyloze toegang (CelesTrak, USGS, NOAA) de veiligste; schepen en Google-tegels hebben eigen voorwaarden.
4. De sensorfilters als beeldreferentie voor de lookdev: zet de filters naast een eigen render, niet andersom.

## Links
- Repo: https://github.com/bilawalsidhu/gods-eye-view
- TikTok: https://www.tiktok.com/@billyfx/video/7683571519200578830
- Gegevensbronnen en voorwaarden: DATA_SOURCES.md in de repo (niet gelezen)
- Verwant: [[2026-12-03 threejs-devtools-mcp]]

## Foto's
![[kijkers/beelden/tt-7683571519200578830-1.jpg]]
Beeld uit de TikTok: titelkaart met "I open sourced God's Eye View. It hit #1 on GitHub Trending" en een venster met "MONITOR EVERYTHING". Een openingsbeeld van de maker.

## Onzeker
- "Nummer 1 op GitHub Trending" en wat er daarna "interessant" werd (de TikTok zegt dat dingen interessant werden) heb ik niet kunnen controleren; de video zelf is niet geladen.
- Zoekresultaten gaven wisselende sterrenaantallen (17k tot 60k) door verschillende meetdata; het cijfer uit de API van vandaag is 67.972.
- De licentie van de datasets en tegels is niet nagelopen (DATA_SOURCES.md). Gebruik van Google 3D-tegels, Cesium ion en AISStream in een spel dat Nathan publiceert, vraagt eigen controle. Het gebruik van camerabeelden van mensen op straat is niet nagegaan.
- Welke hardware de globe nodig heeft, staat niet in de README.
- De filters zijn GLSL op CesiumJS; hoe ze zich vertalen naar three.js of WebGPU is niet bekeken.
