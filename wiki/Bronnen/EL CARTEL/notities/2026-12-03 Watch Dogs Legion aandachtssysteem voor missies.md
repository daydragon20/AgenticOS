---
bron: https://toronto.ubisoft.com/watch-dogs-legion-and-the-player-attention-system/
datum: 2026-12-03
thema: 10 Verhaal en missies
soort: werkwijze (ontwikkelaarsblog)
licentie: blog van Ubisoft Toronto, alle rechten voorbehouden; ideeën vrij te gebruiken, tekst niet kopiëren
commercieel: ja (alleen de ideeën)
tags: [el-cartel, bron]
---

## Wat het is
Een blogpost van Ubisoft Toronto (20 januari 2021) door Jurie Horneman, teamleider missietechniek bij Watch Dogs: Legion. Hij beschrijft het Player Attention System: één centrale plek die beslist wanneer het spel de speler iets mag vragen (een missie starten, een gesprek tussen teamleden afspelen), zodat dingen elkaar niet overlappen of de speler storen op een slecht moment.

## Waarom waardevol voor EL CARTEL
- Een open wereld met missies, radioberichten en praatjes heeft precies dit probleem: een opdracht die binnenkomt terwijl je landt op water, of drie berichten tegelijk. Dit is een eenvoudig, uitgewerkt model om dat te regelen.
- Elk systeem dient een verzoek in met vier antwoorden: wat voor soort (missie, dialoog, iets anders), hoe belangrijk, welke "aandachtsaspecten" er mogen meespelen (vinkjes, bijvoorbeeld: in een verboden zone, tijdens een tussenfilmpje) en hoe lang het maximaal mag wachten.
- Voorbeelden uit de post: een missie is belangrijk, vraagt volle aandacht en mag onbeperkt wachten; een praatje tussen teamleden is niet belangrijk en mag maar 5 seconden wachten, daarna faalt het verzoek en probeert het praatsysteem later opnieuw.
- Als de speler klaar lijkt, kiest het systeem het belangrijkste verzoek en start het een timer per soort. Voorbeeld in de post: maximaal één missie per minuut, dus een timer van 1 minuut waarin andere missieverzoeken wachten.
- Vertaling naar EL CARTEL (eigen voorstel, niet getest): aandachtsaspecten als "landing of opstijgen bezig", "laag boven water", "in een storm", "laden/lossen"; een vrachtopdracht van de radio mag wachten tot je kruishoogte hebt, een opmerking van de copiloot vervalt na enkele seconden.

## Hoe te gebruiken
Als meetlat voor een eigen kleine "aandachtswachtrij" in de game (verzoek met soort, belang, toegestane omstandigheden en maximale wachttijd; een timer per soort). Geen code of tekst van Ubisoft overnemen; het idee zelf is algemeen. De getallen (5 s, 1 minuut) zijn voorbeelden uit de post, geen vaste waarden.

## Links
- Blogpost: https://toronto.ubisoft.com/watch-dogs-legion-and-the-player-attention-system/
- Verwant in de notities: Watch Dogs 2 onderbreekbare missiescenes, Valve Response Rules dynamische dialoog, Mafia III systeemgedreven dialoog

## Onzeker
- De post geeft geen cijfers over hoe goed het werkte bij spelers; alleen de opbouw en voorbeelden.
- De lijst met aandachtsaspecten in de post telt acht punten; welke precies in het spel gebruikt werden, staat niet in detail.
- Niet nagegaan hoe het systeem samenwerkt met opslaan/herladen.
