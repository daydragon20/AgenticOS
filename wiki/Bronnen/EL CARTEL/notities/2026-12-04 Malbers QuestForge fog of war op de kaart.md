---
bron: https://malbersanimations.gitbook.io/animal-controller/malbers-questforge/world-map/fog-of-war
datum: 2026-12-04
thema: 1 Kaart en minimap
soort: techniek
licentie: documentatie van een commerciële Unity-asset (Malbers QuestForge); geen code-licentie, prijs en voorwaarden niet op de pagina
commercieel: ja (alleen het idee en de getallen; geen code of tekst overnemen)
tags: [el-cartel, bron]
---

## Wat het is
De handleiding van de fog of war in de wereldkaart van Malbers QuestForge, een betaalde uitbreiding voor Unity. Een doorschijnende mist ligt over de kaart en trekt weg rond ontdekte plekken, rond de speler en langs een spoor van "broodkruimels" dat de speler achterlaat. De pagina beschrijft de werking stap voor stap, met standaardwaarden.

## Waarom waardevol voor EL CARTEL
- Vult precies het gat dat de notitie over AC Shadows openliet (daar stonden geen getallen bij): hier staat een volledige, nabouwbare opzet met cijfers.
- Werking: een alfamasker op de CPU van standaard 512 x 512 (ongeveer 1 MB; 256 voor testen), eerst helemaal vol mist, dan cirkels uitgesneden rond ontdekte plekken, broodkruimels en de speler, en daarna als textuur naar de GPU. Waar cirkels overlappen wint de laagste alfa, dus de kaart kan alleen opener worden.
- Standaardwaarden: straal 100 rond een ontdekte plek, 50 rond de speler, 40 per broodkruimel; elke 10 eenheden een nieuwe kruimel, onbeperkt aantal; zachte rand 20 (aangeraden 15 tot 25 procent van de straal); mist zwart op 85 procent dekking.
- Herbouw alleen als de kaart openstaat en een vlag "vuil" staat: speler meer dan 5 eenheden verplaatst, nieuwe plek ontdekt of nieuwe kruimel gelegd. Het spoor wordt ook bijgehouden als de kaart dicht is.
- Markers zijn alleen zichtbaar binnen een open gebied; markers van actieve opdrachten altijd. Dat past op een vrachtpiloot: wat je overvloog staat op de kaart, opdrachten blijven altijd vindbaar.

## Hoe te gebruiken
Meetlat, niet namaken. In three.js is dit een `DataTexture` of `CanvasTexture` boven de kaart. Twee dingen bewust anders doen: (1) schaal de stralen naar vliegsnelheid en eilandgrootte, want 5 eenheden is bij een vliegtuig minder dan een tiende seconde, en (2) bouw niet elke keer het hele masker opnieuw, maar snij alleen de nieuwe cirkel uit in een blijvend masker; anders groeit de kost met het aantal kruimels. Het masker hoort in de save.

## Links
- Pagina: https://malbersanimations.gitbook.io/animal-controller/malbers-questforge/world-map/fog-of-war
- Verwant: [[2026-12-04 AC Shadows kaartonthulling en pathfinder-lijn]], [[2026-12-02 Exploration by Design icon soup]], [[2026-12-03 Gitlantis minimap en kompas]]

## Onzeker
- De pagina zegt niet in welke eenheden de stralen staan (vermoedelijk Unity-meters) en geeft geen meting van de kost per herbouw.
- Prijs, licentie en hoe het product in de praktijk werkt, niet nagekeken; niets gedownload of getest.
- Het volledige herbouwen bij elke vuile vlag is voor een snel vliegtuig met een lang spoor waarschijnlijk te duur; dat is mijn inschatting, niet gemeten.
