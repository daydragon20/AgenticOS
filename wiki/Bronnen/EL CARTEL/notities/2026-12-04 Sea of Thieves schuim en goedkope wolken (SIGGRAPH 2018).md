---
bron: https://history.siggraph.org/wp-content/uploads/2022/09/2018-Talks-Ang_The-Technical-Art-of-Sea-of-Thieves.pdf
datum: 2026-12-04
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist in real-time
soort: voorbeeld
licentie: © 2018 de auteurs (ACM SIGGRAPH Talks, DOI 10.1145/3214745.3214820); kopie voor persoonlijk gebruik toegestaan, de techniek mag je nabouwen
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Een tweepagina-samenvatting van de SIGGRAPH 2018-talk van Rare (Ang, Catling, Cifariello Ciardi, Kozin) over de technische kunst van Sea of Thieves: oceaan, ondiep water, wolken, touwen en gebakken vertex-animatie. De PDF is zelf geopend en gelezen (2 pagina's). Het spel draait volgens de auteurs van laptops met geïntegreerde GPU tot de snelste pc's.

## Waarom waardevol voor EL CARTEL
- **Wolken zonder raymarching.** Gewone wolkenmeshes met eenvoudige belichting per vertex worden apart gerenderd, naar een kwart resolutie teruggebracht en vervaagd (Gauss op kleur, box-blur op diepte in alfa), en dan op een scherm-quad teruggezet met mist, doorschijnendheid, een vervormingstextuur en ruis die met de afstand wisselt. Dat is een goedkoop alternatief voor de volumetrische wolken van takram en Tidewater: precies het lage kwaliteitsniveau dat een zwakke laptop nodig heeft.
- **Wolkenveld rond de speler.** Wolkenmeshes liggen over een vierkant van enkele mijlen, schuiven met de wind en springen rond de speler mee. Hoge- en lagedrukzones duwen ze weg of trekken ze samen, zodat level-ontwerpers open en bewolkte stukken kiezen. Handig voor een archipel met heldere en stormachtige zones.
- **Schuim.** FFT-oceaan (Tessendorf); schuim op golftoppen en rond voorwerpen in het water via een vergelijking met de dieptebuffer, in een venster rond de camera, dat met terugkoppeling steeds verder vervaagt (het schuim lost zo op). Meer schuim bij storm, alleen schuim rond voorwerpen bij kalm water. Bruikbaar voor rotsen, steigers en drijvers van een watervliegtuig.
- **Waterkleur.** Mengen tussen diepe kleur en een onderwaterkleur op basis van kijkhoek, zonrichting en een golftop-masker uit de FFT-verplaatsing: golftoppen tonen meer doorschijnend licht.

## Hoe te gebruiken
Alleen als meetlat en ideeënbron: de tekst en beelden zijn van de auteurs, de technieken mag je zelf nabouwen in three.js. De stijl van Sea of Thieves is gestileerd; neem de structuur (offscreen-wolken op kwart resolutie, schuim-feedbackbuffer) over en stel ze af op onze realistischere look. Vergelijk het wolkenpad met de bestaande volumetrische opties op dezelfde laptop.

## Links
- PDF (SIGGRAPH-geschiedenisarchief): https://history.siggraph.org/wp-content/uploads/2022/09/2018-Talks-Ang_The-Technical-Art-of-Sea-of-Thieves.pdf
- DOI: https://doi.org/10.1145/3214745.3214820
- Verwant: [[notities/2026-12-02 takram three-clouds volumetrische wolken]], [[notities/2026-12-03 Tidewater tropisch eiland en oceaan in WebGPU]], [[notities/2026-12-02 Dupuy Bruneton ocean whitecaps]]

## Onzeker
- Geen enkel getal: geen ms, geen buffergroottes buiten "kwart resolutie", geen aantal wolkenmeshes. Het is een samenvatting, niet de volledige talk.
- Gebouwd in Unreal Engine 4; de feedback-blur van het schuim moet in three.js als ping-pong-rendertarget nagebouwd worden, wat niet getest is.
- De gestileerde wolken kunnen botsen met een realistische lucht; alleen bruikbaar als laagste kwaliteitsniveau of verre achtergrond, als het er goed uitziet naast de referentie.
