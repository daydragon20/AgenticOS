---
bron: https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-102-contrast
datum: 2026-12-03
thema: 1 Kaart en minimap
soort: richtlijn
licentie: Microsoft-documentatie; licentie niet vast te stellen (de bronrepo is privé). Getallen en werkwijze volgen mag, tekst niet overnemen.
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Xbox Accessibility Guideline 102 van Microsoft: wanneer is contrast tussen beeldelementen en hun achtergrond genoeg voor spelers met slecht zicht. De pagina noemt mini-kaarten en HUD-elementen uitdrukkelijk. De Learn-versie (learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102) is een archief dat zichzelf als "niet meer bijgewerkt" aanmerkt en doorverwijst naar docs.xbox.com; de bewering van de zoeker klopt dus. De getallen staan op beide pagina's.

## Waarom waardevol voor EL CARTEL
- Harde drempels om een minimap en kaartmarkers tegen te meten: 4,5:1 voor standaardgrote elementen, 3:1 voor grote elementen of inactieve tekst, en een hoogcontrastmodus met 7:1.
- Een concreet recept voor markers op een wisselende achtergrond (zee, strand, jungle): een omlijning in twee kleuren (wit buiten, zwart binnen) zodat het symbool op lichte én donkere grond leesbaar blijft. Het archief toont dat bij For Honor en bij de Forza Horizon 4-kaart (gele vulling, zwarte rand, zwarte tekst).
- Bij tekst op een niet-effen achtergrond meet je tegen het slechtst contrasterende vlak, niet het gemiddelde. Dat is precies het geval voor labels op een kaart met eilanden en ondiepten.
- Kleur nooit als enig kanaal, en laat de speler de kleur van sleutelmarkers kiezen (voorbeeld: Battlefield 2042). Raakt direct de keuze van kaarticonen.
- Meettools staan er ook bij (Accessibility Insights, Colour Contrast Analyser), dus een keurder kan de getallen echt narekenen op een screenshot.

## Hoe te gebruiken
Als meetlat en poortcontrole voor de kaart-HUD: meet de markers op een screenshot en vergelijk met de drempels. De richtlijn is een norm, geen asset: er valt niets te kopiëren en dat is ook niet de bedoeling. Eigen tekst schrijven, de getallen en de bron noemen.

## Links
- Actuele pagina: https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-102-contrast
- Archief (met de gamevoorbeelden): https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102
- Aanpalend: XAG 103 over extra kanalen naast kleur (via dezelfde Learn-map)

## Onzeker
- De Forza Horizon 4-kaart als voorbeeld vond ik alleen op de archiefpagina; op docs.xbox.com las mijn leesmiddel geen gamevoorbeelden, dus ofwel verplaatst, ofwel gemist. Het kan zijn dat de nieuwe pagina de voorbeelden anders toont.
- Geen datum op de nieuwe pagina; de archiefpagina draagt een wijzigingsdatum van eind 2026 in de metadata, maar noemt zichzelf zelf verouderd. Ik ga ervan uit dat de getallen stabiel zijn (ze volgen de bekende contrastnormen).
- De licentie van de tekst is niet na te gaan; behandel de pagina als bron, niet als bruikbare tekst.
- Gericht op consoles en UI; of 3:1 of 4,5:1 haalbaar is op een kleine minimap over wisselend water moet een echte meting uitwijzen.
