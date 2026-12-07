---
bron: https://docs.flightsimulator.com/msfs2024/retail/sound/audio-mixing-standards/index.md
datum: 2026-12-03
thema: 12 Geluid
soort: meetlat (officiële SDK-documentatie, MSFS 2024)
licentie: © Microsoft, geen open licentie
commercieel: ja (alleen de getallen als richtwaarden; tekst niet kopiëren)
tags: [el-cartel, bron]
---

## Wat het is
De pagina "Audio Mixing Standards" uit de MSFS 2024-SDK geeft luidheidsdoelen waarmee makers van vliegtuigen hun geluid in de sim moeten mixen. Per vliegtuigklasse (zuigermotor, turboprop, turbofan, gevechtsjet, helikopter, zweefvliegtuig) staat een doel in short-term LU, apart voor cockpit en buiten, en per vluchttoestand (stationair op de grond, vol gas op de grond, kruishoogte).

## Waarom waardevol voor EL CARTEL
- Een getallen-meetlat voor de mix, waar we nu alleen gevoel hebben. Voor de vliegtuigen die bij een vrachtpiloot passen:
  - Zuigermotor, cockpit: −33 LU stationair, −22 LU vol gas, −23 LU op kruishoogte. Buiten: −30 / −21 / −23 LU.
  - Turboprop, cockpit: −32 / −20 / −23 LU. Buiten: −25 / −19 / −20 LU.
- Algemene norm voor alle audio: geïntegreerd −24 LKFS (±2 LU), true peak maximaal −2 dBTP, gemeten volgens ITU-R BS.1770-3.
- Daaruit volgt een testbare poort: neem in de browser een vaste vlucht op (stationair, startrol, kruisvlucht), meet de luidheid per stuk en vergelijk met de tabel. Het verschil tussen cockpit en buiten (bv. turboprop stationair −32 tegenover −25 LU) zegt hoeveel de cabine dempt.
- Aanvulling (2026-12-04, Designing Sound-interview met Garry Taylor van Sony, 30-07-2012): Sony's ASWG legde −23 LUFS vast voor PS3 en −18 LUFS voor de handheld PS Vita (±2 LU), gemeten over minstens 30 minuten representatieve gameplay. Kleine speakers krijgen dus een luider doel; dat ondersteunt een aparte, luidere mix voor gsm en laptop in de browser. Bron: https://designingsound.org/2012/07/30/video-games-and-loudness-standards-interview-with-sonys-garry-taylor/
- Vult de notitie over motorgeluid uit samples aan: die gaat over hoe je het geluid bouwt, deze over hoe hard het mag zijn.

## Hoe te gebruiken
De getallen als richtwaarden in een eigen meetscript (bv. een opname uit de game door een EBU R128/BS.1770-meter halen, zoals `ffmpeg -af ebur128`). Geen tekst of tabellen letterlijk overnemen; de waarden zijn feiten uit de documentatie en dienen als meetlat, niet als product.

## Links
- Pagina: https://docs.flightsimulator.com/msfs2024/retail/sound/audio-mixing-standards/index.md
- ITU-R BS.1770 en EBU R128 (door de pagina zelf genoemd als achtergrond)
- Verwant in de notities: MSFS motorgeluid uit samples met RPM-blend, Freesound Pilatus PC-6 opname, Designing Sound motorgeluid racegames

## Onzeker
- De pagina heeft geen datum of versienummer; ze staat in het MSFS 2024-retailgedeelte.
- De doelen zijn gemaakt voor de MSFS-mix (Wwise, met normalisatie op een bovenliggende mixer) en voor speakers of koptelefoon op pc; een browsergame op een laptop of gsm kan andere niveaus nodig hebben.
- Watervliegtuigen of drijvers worden niet apart genoemd.
- "Short-term LU" is relatief; hoe het precies tegenover de −24 LKFS-norm staat, legt de pagina niet uit. Niet zelf nagemeten.
