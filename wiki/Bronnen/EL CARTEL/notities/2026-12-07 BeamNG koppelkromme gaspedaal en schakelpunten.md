---
bron: https://beamng.com/game/news/blog/throttle-torque-curves
datum: 2026-12-07
thema: 3 voertuigen
soort: techniek (devblog van 14-02-2023 plus de officiële documentatie van de voertuigbesturing, laatst gewijzigd 24-01-2025)
licentie: geen licentie bij de blog en de documentatie (alles-rechten-voorbehouden aangenomen)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Twee pagina's van BeamNG.drive. (1) Het devblog "Modelling part-throttle torque curves": hoe het spel de koppelkromme bij deels ingedrukt gas berekent. Het begint met een opzoektabel voor vol gas (toerental naar koppel) en rekent de rest in realtime; het oude model uit 2013 schaalde het koppel simpelweg met de gaspedaalwaarde, het "constant power"-model uit 2016 laat het gas het vermogen schalen in plaats van het koppel. (2) De documentatiepagina van de `vehicleController`: de instelbare schakelpunten van een automaat met standaardwaarden.

## Waarom waardevol voor EL CARTEL
- Letterlijk bij de bron gecontroleerd: een voorbeeldkromme voor vol gas, toerental/koppel in N·m: 0/0, 500/165, 1000/295, 2000/396, 3000/435, 4000/395, 5000/338, 6000/257, 7000/200, 8000/85. Mijn eigen rekensom (vermogen = koppel x hoeksnelheid): topvermogen ongeveer 177 kW rond 5000 tpm, 165 kW bij 4000, 161 kW bij 6000. Dat is een geloofwaardig verloop van een benzineauto: een kromme om een motor tegen te meten of na te bouwen als eigen tabel.
- De inzichten die overdraagbaar zijn: een gaspedaal dat het koppel lineair schaalt, geeft een auto die moeilijk te doseren is: soms is veel gas nodig voor een bepaald koppel en bij heel weinig gas blijft de auto stilstaan (BeamNG over de eigen aanpak uit 2013), en een model dat het vermogen schaalt voelt natuurlijker. De post noemt de vier invoerwaarden (maximaal vermogen, maximaal koppel bij het huidige toerental, toerental, gaspedaal) maar geeft de formule niet; de rest moet je zelf afleiden. Het is het stuk "wat doet het gas bij deellast"; of de andere voertuignotities in deze map dat al dekken, heb ik niet nagelopen.
- Schakelpunten van een automaat (standaardwaarden uit de documentatie, letterlijk gecontroleerd): `lowShiftDownRPM` 2000 en `lowShiftUpRPM` 2500 bij minder dan volgas, `highShiftDownRPM` 3500 en `highShiftUpRPM` 5000 bij vol gas; `shiftDownRPMOffsetCoef` 1,3 verplaatst automatisch berekende terugschakelpunten voor minder heen en weer schakelen; `gearboxDecisionSmoothingDown` (standaard 2) en `gearboxDecisionSmoothingUp` (standaard 5) bepalen hoe snel de besturing op gasverandering reageert; `calculateOptimalLoadShiftPoints` rekent de punten uit de koppelkromme en de overbrengingen. Het principe, schakelpunten afhankelijk van het gas met een verschil tussen op- en terugschakelen, is goed bruikbaar voor een geloofwaardige auto of truck.

## Hoe te gebruiken
Alleen kennis en cijfers als meetlat; geen licentie, dus niets letterlijk overnemen (de getallen zelf als feiten gebruiken om een eigen motor mee te vergelijken is iets anders dan de tabel kopiëren en uitleveren). Opzet: bouw een motor met een koppel-toerental-tabel, een deellast-model dat het vermogen schaalt, en een automaat met twee schakelsets (laag gas en vol gas); laat een testrit zien hoe vaak er heen en weer wordt geschakeld bij een helling en bij 30, 60 en 100 procent gas. Het is een meetlat voor autos op het eiland; voor het vliegtuig niet bedoeld (zie Onzeker).

## Links
- Blog: https://beamng.com/game/news/blog/throttle-torque-curves
- Documentatie: https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/main/vehiclecontroller
- Verwant: [[2026-12-03 Trigger Rally voertuigmodel]], [[2026-12-03 ecctrl voertuigen en drones]], [[2026-12-03 Designing Sound motorgeluid racegames]], [[2026-12-03 Voertuigfysica in three.js cannon-es Jolt en Rapier]]

## Onzeker
- De blog geeft geen formule en geen andere voertuigen dan één tabel; hoe "constant power" precies wordt benaderd ("niet precies constant", zegt de blog) blijft open. Mijn lezing dat het ongeveer koppel = gas x vermogen / toerental is, begrensd door de koppelkromme, is een afleiding.
- De tabel komt uit een bestand (jbeam) van het spel en is gebaseerd op openbare bronnen over echte motoren (zegt de blog); welke auto is niet genoemd. Het is één kromme, geen verzameling.
- Documentatiegetallen zijn standaardwaarden; het spel overschrijft ze per voertuig (het voorbeeld in de docs gebruikt 1000 en 1800). Het zijn dus geen "goede" waarden, alleen een startpunt.
- Het blog is van 2023; nieuwere BeamNG-versies (v0.40, oktober 2026) kunnen het model hebben aangepast, en de belofte van "volgende verbeteringen" is niet gecontroleerd.
- Mogelijk relevant voor een propellermotor (vermogen schalen met de gas-hendel), maar dat is niet getoetst: een vliegtuigmotor met vaste-toerentalpropeller werkt anders.
