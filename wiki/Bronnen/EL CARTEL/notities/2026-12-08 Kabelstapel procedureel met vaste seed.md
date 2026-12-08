---
bron: https://www.tiktok.com/@loudbox.games/video/7716348312026123534
datum: 2026-12-08
thema: procedurele generatie met vaste seed (voorwerpen op stapels, oplosbaar door constructie)
soort: video (TikTok van een spelontwikkelaar); techniek als lat, geen code
licentie: standaard TikTok; geen code of repo
commercieel: nee voor de video; een techniek (idee) is vrij te gebruiken
tags: [el-cartel, bron, tiktok]
---

# De kabelstapel die het spel zelf bouwt

## Wat het is
Een korte TikTok van het account Loudbox Games ("I didn't build my game's cable pile. The game did."). Het beeld toont een serverzaal met een berg gekleurde kabels, waarvan sommige naar poorten in de rekken lopen. De uitleg die de dirigent uit de video haalde: in plaats van een stapel van 6.000 kabels met de hand te maken, wordt hij gegenereerd. De poorten worden geschud, paren poorten worden verbonden met een kabel van de juiste lengte, de kabels worden over zes stapels verdeeld, en een vaste seed zorgt dat elke speler dezelfde chaos krijgt. Het spel heet volgens de dirigent "untangle the internet" en staat op Steam.

## Waarom waardevol
De kern is een omgekeerde volgorde: eerst de opgeloste toestand (welke poort bij welke poort hoort, met de juiste kabellengte), en daaruit de wirwar. Dan is het spel per constructie oplosbaar en hoeft niemand het te controleren. Met een vaste seed is de wereld ook voor iedereen gelijk, en dat is te toetsen. Dat is een nuttig denkpatroon voor elk deel van EL CARTEL dat willekeurig gevuld wordt (verspreide voorwerpen, drukte, opstellingen).

## Hoe te gebruiken (een lat, nooit namaken)
- Lat voor generatie: laat de agent eerst bewijzen dat dezelfde seed twee keer dezelfde uitkomst geeft (een hash van het resultaat) en dat een andere seed een andere geeft, en laat hem een beeld van de uitkomst tonen.
- Genereer vanuit het doel (de juiste opstelling) en maak daar de wanorde van, niet andersom, zodat een opdracht altijd haalbaar is.
- Gebruik een eigen deterministische willekeurgenerator met seed; `Math.random()` is niet te herhalen.

## Links
- Video: https://www.tiktok.com/@loudbox.games/video/7716348312026123534

## Foto's
Beeld uit de video: een serverzaal met een kabelhoop en gekleurde kabels naar de rekken, met de ondertitel "every port in".

![[kijkers/beelden/tt-7716348312026123534-1.jpg]]

## Onzeker
- De TikTok-pagina gaf mij geen tekst; de uitleg (6.000 kabels, zes stapels, vaste seed, poorten schudden) komt van de dirigent en is de bewering van de maker.
- Het spel "untangle the internet" op Steam heb ik niet kunnen vinden. De zoekresultaten gaven andere kabelspellen (onder meer The Cable Guy, Network Engineer Simulator, Knode); Loudbox Games komt er niet in voor. Of het spel bestaat, is dus niet bevestigd.
- Er is geen code, en de natuurkunde van het uitpluizen (of de kabels fysiek worden gesimuleerd) is onbekend.
- Niets uitgevoerd.
