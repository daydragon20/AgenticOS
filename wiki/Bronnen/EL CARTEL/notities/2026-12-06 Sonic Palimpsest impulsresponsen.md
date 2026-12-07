---
bron: https://research.kent.ac.uk/sonic-palimpsest/impulse-responses/
datum: 2026-12-06
thema: 12 Geluid in games
soort: dataset (gemeten impulsresponsen, WAV en ambisonics)
licentie: CC BY 4.0 (pagina: "Sonic Palimpsest Impulse Response library © 2022 by Sonic Palimpsest team is licensed under CC BY 4.0"; naamsvermelding vereist)
commercieel: ja (CC BY staat commercieel gebruik toe, met naamsvermelding)
tags: [el-cartel, bron]
---

## Wat het is
De Sonic Palimpsest-groep (University of Kent en partners, AHRC-project, Historic Dockyard Chatham) mat impulsresponsen op zeven plekken in de historische scheepswerf van Chatham. Er zijn "deconvolved" WAV-bestanden voor convolutiegalm, dezelfde set voor Altiverb, en first-order ambisonics (B-format, Soundfield ST450). De metingen gebruikten een sweep of een korte burst, met DPA 4061, Neumann KM184 en Soundfield ST450.

## Waarom waardevol voor EL CARTEL
- Echte galm in plaats van een synthetische ruimte voor `ConvolverNode` in Web Audio, passend bij Nathans regel dat echte opnames voor synthese gaan.
- **Plekken die iets betekenen voor het spel:** *Number 3 Covered Slip* (1838, overdekte scheepshelling, boven- en benedenniveau) is het dichtst bij een grote hangar; de *Air Raid Shelter* (1939) bij een grot of tunnel; de *Ropery* (1786) bij een lange gang; de messes van *HMS Cavalier* (voor en achter) en *HM Submarine Ocelot* (voor en achter) bij kleine stalen ruimtes, bruikbaar voor een cabine of een scheepsruim. Er is geen buitenruimte of haven: de pagina's noemen alleen binnenruimtes.
- De Commissioners House-kamers (kelder, biljartkamer en andere) zijn ruimtes van een huis, bruikbaar voor een kantoor of een café op het eiland.
- Metingen in B-format maken het mogelijk om voor een binnenruimte een ruimtelijke galm te laten horen in de hoofdtelefoon, mits we dat bouwen (zie de Omnitone-notitie).

## Hoe te gebruiken
CC BY 4.0: gebruiken mag, ook commercieel, met vermelding in de credits (maker, titel, licentie). Aanpassen (inkorten, normaliseren, naar OGG) mag, met vermelding van die wijziging. Eerst luisteren in onze eigen scène en alleen de IR's gebruiken die echt passen; een scheepshelling blijft een scheepshelling. Het is een meetlat en een bron voor galm, geen zelfgemaakte geluidsbibliotheek.

## Links
- Pagina: https://research.kent.ac.uk/sonic-palimpsest/impulse-responses/
- Download (Google Drive, zip "Sonic Palimpsest -Impulse Response Library.zip"): https://drive.google.com/file/d/1utDu8wCdpj6fj0AlXNMXMIeWgn93arEF/view?usp=sharing
- Altiverb-versie: https://drive.google.com/file/d/1_jwj9PVNx8ZtpGzWMjoW-0u0prMnHc66/view?usp=sharing
- Verwant: [[2026-12-03 MSFS motorgeluid uit samples met RPM-blend]], [[2026-12-03 Omnitone ambisonics in de browser]]

## Onzeker
- Download zonder account: een HEAD-aanvraag op de directe link gaf een doorverwijzing naar de downloadserver van Google zonder inlog, maar ik heb het bestand niet gedownload (omvang onbekend, Google Drive kan bij veel verkeer een quotumpagina tonen).
- Bemonsteringsfrequentie en bitdiepte staan niet op de pagina; ook niet hoeveel IR's er precies zijn. Eerst een bestand openen.
- De pagina vermeldt geen afmetingen of beschrijving van de ruimtes en geen opnamedatum (alleen © 2022). Of de overdekte scheepshelling echt als hangar klinkt, moeten we horen; het is dezelfde soort grote overdekte ruimte, niet bewezen vergelijkbaar.
- De ruimtes zijn Engelse militaire en maritieme binnenruimtes uit 1703-1962; voor tropische open lucht of een haven biedt de set niets.
