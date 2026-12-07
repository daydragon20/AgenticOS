---
bron: https://fontsource.org/fonts/devonshire/about
datum: 2026-12-04
thema: 5 Open asset-bibliotheken
soort: lettertypen (twee, via Google Fonts en Fontsource)
licentie: SIL Open Font License 1.1 (OFL.txt in google/fonts gecontroleerd); Devonshire met Reserved Font Name "Devonshire"
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
Twee gratis lettertypen voor tekst die **in de wereld** staat, niet voor de HUD:
- **Devonshire** (Astigmatic, Brian J. Bonislawsky, 2011): een penseelscript met losse letters, in de stijl van oude handgeschilderde uithangborden. Eén gewicht (Regular). Google Fonts-subsets: latin en latin-ext. Laatste wijziging in google/fonts: 4 september 2026.
- **Sedgwick Ave Display** (Pedro Vergani en Kevin Burke, 2017): handgeschreven graffitiletters voor grote formaten. Er is een zusje, Sedgwick Ave, voor kleinere tekst. Subsets: latin, latin-ext en vietnamese. Laatste wijziging in google/fonts: 12 maart 2026.

Beide hebben een OFL.txt in hun map in `google/fonts`, en een eigen upstream-repo met OFL-1.1 (`googlefonts/devonshire`, `googlefonts/sedgwickave`).

## Waarom waardevol voor EL CARTEL
- Dorpjes en havens in een tropische archipel hangen vol met handgeschilderde tekst: cantina- en winkelborden, bootnamen op de romp, prijzen op een kraam. Devonshire past bij die schildertraditie. Sedgwick Ave Display past bij tags en leuzen op betonmuren, loodsen en containers.
- Er was nog geen notitie over tekst in de wereld (borden of decals). Een agent die zelf iets kiest, pakt meestal een standaardletter van het systeem, en dat ziet er meteen nep uit.
- Latin-ext dekt Spaanse tekens (ñ, á, é, ¡, ¿), nodig voor opschriften in het Spaans.

## Hoe te gebruiken
- OFL 1.1: gebruiken, inbouwen en meeleveren mag, ook commercieel. Lever de OFL.txt mee als je het lettertypebestand in de game meelevert. Een aangepaste versie mag niet "Devonshire" heten (Reserved Font Name). Tekst die je vooraf naar een textuur rendert, is gewoon beeld.
- Bak de tekst offline in decal-texturen in plaats van live tekst te tekenen. Werk het daarna af zoals de rest van de wereld:
  - verweerd (afgebladderde verf, zon en zout);
  - een beetje scheef;
  - met een normal map en een roughness die verschilt van de muur.
  Een strak lettertype op een realistische muur valt anders op als een sticker.
- Gebruik ze zuinig: één lettertype per soort bord, met variatie in kleur en slijtage. Niet als UI-lettertype, want de leesbaarheid van een graffitiletter in een menu is slecht.
- Keur in de scène: een screenshot van een haventje naast een referentiefoto van echte handgeschilderde borden. Een blinde keurder moet zeggen welk bord "nep" oogt.

## Links
- Devonshire (Fontsource): https://fontsource.org/fonts/devonshire/about
- Devonshire (bron): https://github.com/google/fonts/tree/main/ofl/devonshire en https://github.com/googlefonts/devonshire
- Sedgwick Ave Display (Fontsource): https://fontsource.org/fonts/sedgwick-ave-display/about
- Sedgwick Ave Display (bron): https://github.com/google/fonts/tree/main/ofl/sedgwickavedisplay en https://github.com/googlefonts/sedgwickave
- OFL-tekst: https://openfontlicense.org
- Verwant: [[2026-12-03 Physically Based API materiaalwaarden]], [[2026-12-02 ambientCG]], [[2026-12-02 Poly Haven]]

## Onzeker
- Niets gedownload of gerenderd. Of de letters er als verweerde decal realistisch uitzien, moet een proef in de scène tonen.
- Sedgwick Ave is gebaseerd op graffiti uit New York. Of dat lijkt op muurschriften in een Latijns-Amerikaans dorp, is een ontwerpvraag. Vergelijk met referentiefoto's voor je het overal gebruikt.
- Eén gewicht per lettertype: weinig variatie. Voor veel verschillende borden zijn meer lettertypen nodig.
