---
bron: https://rtryan98.github.io/2025/10/04/ocean-rendering-part-1.html
datum: 2026-12-08
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist
soort: techniek (blogpost met formules en parametersketch; code in een aparte repo)
licentie: blogtekst zonder vermelde licentie (alleen ideeen en formules overnemen); gelinkte renderer-repo rtryan98/renderer is MIT (12 sterren, laatste push 11-07-2026)
commercieel: ja voor de wiskunde zelf geschreven; de blogtekst niet kopieren
tags: [el-cartel, bron]
---

## Wat het is
Deel 1 van een tweedelige reeks over een FFT-oceaan (Robert Ryan, 4 oktober 2025). Het legt uit hoe je van een oceanografisch golfspectrum naar een hoogtekaart komt: eerst de golfenergie per frequentie (JONSWAP, daarna de TMA-variant voor ondiep water), dan de richting (Donelan-Banner), dan de FFT, en tenslotte normalen, Jacobiaan-schuim en cascades. De tekst is pseudocode-vriendelijk, de eigen implementatie staat in een HLSL-repo. Gecontroleerd in de bron zelf (tekst opgehaald en doorzocht).

## Waarom waardevol voor EL CARTEL
- Onze oceaannotities (web-ocean, Tidewater, Arc Blanc, Dupuy-Bruneton) dekken FFT, cascades en schuim al. Wat er niet in staat is de keuze van het spectrum, en daar ligt het tropische verschil: de **TMA-variant** vermenigvuldigt het JONSWAP-spectrum met een diepteverzwakking (Kitaigorodskii) op basis van de waterdiepte h. Boven ondiepe lagunes en riffen krijg je daardoor automatisch lagere, kortere deining dan op open zee, met dezelfde code en alleen de diepte als extra invoer.
- Concrete parameters staan in de tekst: JONSWAP met overshoot-factor 3,3 (te variëren tussen 1 en 2 voor andere zeetoestanden; 1 geeft Pierson-Moskowitz), breedtes 0,07/0,09, wind op 10 m hoogte, strijklengte (fetch) als tweede knop. Dat zijn knoppen die een speler kan voelen: "meer wind", "langere strijklengte", "ondieper".
- Schuimregel in een regel: de Jacobiaan van de horizontale verplaatsing onder een drempel (bias) is schuim; een waarde onder 0 betekent dat het oppervlak over zichzelf klapt.
- Cascades: 256x256 of 512x512 als "sweet spot" per cascade, maximaal vier, de golflengtes met een gulden-snede-verhouding kiezen zodat er geen gemeenschappelijke deler is en tegels niet opvallen, en de overlap tussen cascades afwegen op golfgetal. Dat is een goede checklijst voor de eigen oceaan.

## Hoe te gebruiken
Als referentie en meetlat voor de parameterkeuze, niet als code (HLSL, andere API). Voor de bestaande WebGPU-oceaan: voeg het diepteveld toe (vlak water bij de kust, het kust-schuimveld uit de Celeris-notitie) als invoer voor het spectrum in plaats van een vaste h. Schrijf de formules zelf uit; de tekst niet overnemen. Controleer de TMA-vorm bij een tweede bron (Horvath 2015, of de EncinoWaves-repo die de blog zelf noemt) voor je er een slider van maakt.

## Links
- Blog (deel 1): https://rtryan98.github.io/2025/10/04/ocean-rendering-part-1.html
- Renderer van de auteur (HLSL-FFT): https://github.com/rtryan98/renderer
- Genoemde referenties: Ocean-URP (https://github.com/gasgiant/Ocean-URP), EncinoWaves (https://github.com/blackencino/EncinoWaves)
- Verwant in de vault: web-ocean WebGPU oceaan met schuim, Tidewater, Dupuy Bruneton ocean whitecaps, Celeris-WebGPU kustgolven

## Onzeker
- De blog geeft geen frametijden en noemt geen hardware ("snel genoeg"); als prestatiebron is hij waardeloos. Alleen de wiskunde en keuzes tellen.
- De getallen van het JONSWAP-gedeelte komen uit de formules in de blog; ik heb ze niet tegen een oceanografisch boek gelegd. TMA is bedoeld voor ondiepte tot ongeveer tientallen meters en geldt niet over riffen met brekers (daar breekt de golf op een manier die het spectrum niet vangt).
- Deel 2 (shading) heb ik niet gelezen.
- Repo van de auteur is een speelgoedrenderer (12 sterren): niet als bibliotheek bedoeld.
