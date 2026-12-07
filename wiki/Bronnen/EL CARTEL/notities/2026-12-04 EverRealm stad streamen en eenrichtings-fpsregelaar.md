---
bron: https://discourse.threejs.org/t/everrealm-a-first-person-open-world-retro-fantasy-rpg/94518
datum: 2026-12-04
thema: 11 Browsergames die indruk maken
soort: techniek (forumpost met ontwerpgetallen)
licentie: forumpost, geen licentie; geen code beschikbaar, alleen feiten gebruiken
commercieel: ja (feiten en aanpak; geen tekst overnemen)
tags: [el-cartel, bron]
---

## Wat het is
Een open-wereld-RPG in three.js (Vite, cannon-es, three.quarks), gepost op 21-09-2026 met een update op 05-10-2026, speelbaar op itch.io. De maker beschrijft hoe een stad van ongeveer 1.700 gebouwen en 1.800 inwoners in de browser loopt: streaming in vakken van 64 eenheden, één InstancedMesh per model per vak, en inwoners die van billboard naar volledig personage wisselen.

## Waarom waardevol voor EL CARTEL
- Streaming met concrete regels: per frame hooguit één vak synchroon bouwen, laden binnen 2 vakken van de speler, weggooien voorbij 3. Het verschil tussen laad- en losafstand voorkomt heen-en-weer laden. Voor havens en dorpen op onze eilanden bij het naderen is dat direct bruikbaar.
- Botsing goedkoop houden: ver weg simpele dozen, dichtbij de echte driehoeksvormen.
- Menigte met hysterese: binnen ongeveer 40 eenheden wordt een billboard een volledig geanimeerd personage, pas voorbij 65 weer een billboard. Zo flikkert de grens niet.
- De fps-regelaar is bewust eenrichtingsverkeer: hij verlaagt de kwaliteit maar verhoogt nooit vanzelf. Meten gebeurt alleen tijdens het spelen, in vensters van 6 seconden, met de mediaan; frames boven 500 ms tellen niet, er is 10 seconden opwarmtijd, twee slechte vensters na elkaar zijn nodig onder 30 fps, en na elke stap volgt 3 seconden rust. Vier niveaus verschuiven tegelijk resolutie, zichtafstand, grasdichtheid, anti-aliasing en shaderopties. Dat is een ander ontwerp dan de tweerichtingsregelaar in [[2026-12-03 world-explorer nachtlicht en kwaliteitsregelaar]], en het vergelijken van beide is nuttig.

## Hoe te gebruiken
Als meetlat: zet onze eigen streaming- en regelaardrempels naast deze getallen en meet welke variant op een schoollaptop het minst schokt. De regels zijn ideeën, geen code; die is niet vrijgegeven. Niet namaken: zij lopen te voet door een stad, wij vliegen met honderden km/u, dus onze vakken en afstanden moeten veel groter zijn.

## Links
- Forumpost: https://discourse.threejs.org/t/everrealm-a-first-person-open-world-retro-fantasy-rpg/94518
- Speelbaar: https://wirelessjava.itch.io/everrealm
- Verwant: [[2026-12-02 three.js forum pixelRatio op basis van fps]], [[2026-12-03 Vortelli pizza-bezorgspel eilandchunks en 5 MB]], [[2026-12-02 InstancedMesh2 instanced-mesh]]

## Onzeker
- De zoeker meldde "LOD 40/65" voor bomen; bij de bron gaan 40 en 65 over de wissel van inwoners, niet over bomen. LOD-afstanden voor bomen en de grootte van terreinvakken staan er niet.
- Geen draw-call-, driehoeks- of geheugencijfers, en geen hardware genoemd.
- Ik heb het spel niet zelf gespeeld of gemeten.
