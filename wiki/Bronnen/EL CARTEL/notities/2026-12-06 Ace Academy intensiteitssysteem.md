---
bron: https://www.gamedeveloper.com/design/using-intensity-to-drive-player-engagement
datum: 2026-12-06
thema: 10 Open-wereld-verhaal en missies
soort: werkwijze (postmortem-artikel op Game Developer, gepubliceerd 25-07-2017)
licentie: geen; © de auteur en Game Developer, alleen ideeën en structuur gebruiken
commercieel: ja (alleen de ideeën; geen tekst overnemen)
tags: [el-cartel, bron]
---

## Wat het is
Craig Thomas beschrijft het intensiteitssysteem van Ace Academy: Skies of Fury, een vliegspel over gevechten in de Eerste Wereldoorlog, geïnspireerd op de AI Director van Left 4 Dead. Het systeem meet hoe intens de speler het spel ervaart en stuurt het spawnen van tegenstanders bij om dat rond een doel te houden. Het is een vliegspel, dus de aanpak past op luchtverkeer en luchtdreiging.

## Waarom waardevol voor EL CARTEL
- **Concrete ingangen voor de intensiteit** van één speler: geraakt worden (sterker naarmate de gezondheid lager is), tegenstanders raken (hoger naarmate de tegenstander moeilijker is, met een kleine piek bij een vernietiging), en **verval richting nul** zodra er een tijdje niemand in het vizier was. Voor een vrachtpiloot: storm, motorstoring, achtervolging of dreigende brandstofnood kunnen dezelfde rol spelen.
- **Doelcurve:** de ideale sessie stijgt steeds, met korte rustpunten; stijgende fases wisselen af met kortere dalende fases.
- **Spawnbudget uit de intensiteit:** het systeem weegt "meer tegenstanders" tegen "moeilijkere tegenstanders" af. Handig voor een open wereld waarin een piratenbende of een patrouille niet willekeurig verschijnt.
- **Teamintensiteit** werd toegevoegd omdat individuele waarden een te lokaal beeld gaven en tot extreme toestanden leidden. Ze combineert het verschil in aantal tegenstanders, het verschil in moeilijkheid, de gezondheid van de vliegtuigen en het gemiddelde van de spelersintensiteiten. Voor ons: een "wereldstand" naast de spelerstand, zodat de dreiging per regio niet alleen van de speler afhangt.
- **Terugkoppeling via richtprioriteit:** hoge intensiteit verlaagt de kans dat tegenstanders de speler kiezen, lage intensiteit verhoogt die. Dat dempt zichzelf, zonder dat de speler merkt dat het spel ingrijpt.

## Hoe te gebruiken
Als meetlat naast de dreigingsschaal van RimWorld en de missiestructuur van X4: leg ons eigen spanningsmodel (ingangen, verval, doelcurve, budget) ernaast en schrijf op waar we afwijken. We bouwen eigen formules en meten ze met een speelsessie; het artikel geeft er geen. Geen tekst of figuren overnemen. Het is een meetlat, niet iets om na te maken.

## Links
- Artikel: https://www.gamedeveloper.com/design/using-intensity-to-drive-player-engagement
- Verwant: [[2026-12-05 RimWorld storytellers dreigingsschaal en adaptatie]], [[2026-12-04 X4 Mission Director cue-levenscyclus]], [[2026-12-03 Valve Response Rules dynamische dialoog]]

## Onzeker
- Het artikel geeft geen getallen, formules of drempels (ik heb dat nagekeken; het is alleen kwalitatief). Of het systeem in de praktijk goed werkte, of speltests het bevestigden, staat er niet in.
- Het is van 2017 en gaat over een mobiel survival-spel met teams, niet over een rustige vrachtvlucht; de spanningsbooggedachte past, de gevechtsspecifieke ingangen niet allemaal.
- Ik heb alleen de pagina gelezen, geen GDC-slides of video.
