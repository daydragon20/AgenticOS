---
bron: https://github.com/wave-harmonic/crest
datum: 2026-12-07
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist in real-time
soort: techniek (documentatie en broncode van een Unity-oceaan)
licentie: MIT (LICENSE in de repo; geverifieerd met de GitHub-licentiecontrole)
commercieel: ja (MIT), maar het is Unity-code: alleen meetlat voor de techniek, geen bibliotheek
tags: [el-cartel, bron]
---

## Wat het is
Crest Water 4 is een open-source oceaansysteem voor Unity (3955 sterren, laatste push 17-11-2026, laatste code-commit 18-06-2026 met release 4.23.0). De repo bevat de brede, goed uitgeschreven LOD-uitleg in de documentatie (hoofdstuk 16, "system notes"). Het oppervlak is opgebouwd uit concentrische ringen van tegels, elk met een macht van twee als schaal, gecentreerd op de kijker. Golfvorm, schuim en andere gegevens staan in gecascadeerde texturen met dezelfde indeling. De repo is Crest 4; Crest 5 is volgens de README een betaald Asset Store-product, dus dit is een onderhouden maar afgesloten generatie.

## Waarom waardevol voor EL CARTEL
- Een vrachtpiloot vliegt van zeespiegel tot reishoogte en ziet de zee tot de horizon. Het kernprobleem is dat het water dichtbij fijn moet zijn en ver weg goedkoop, zonder zichtbare sprongen tijdens het vliegen. Crest lost dat op met een vaste stap: de ringen schalen met de hoogte van de kijker, hoekpunten worden aan het raster vastgeklikt ("vertex snapping") zodat het oppervlak niet zwemt, en een waarde `lodAlpha` loopt van 0 aan de binnenkant van een ring tot 1 aan de buitenrand (op basis van taxi-afstand). Die waarde stuurt zowel de overgang van het hoekpuntrooster als de menging van de gegevens van deze ring naar de volgende. Normaal- en schuimkaart worden op twee schalen bemonsterd en met dezelfde `lodAlpha` gemengd.
- Standaardwaarden uit de broncode (`OceanRenderer.cs`, master): kleinste schaal 8, grootste schaal 256, 7 LOD's, gegevensresolutie 384 per LOD, geometrie een factor 2 grover dan de gegevens. De documentatie noemt als voorbeeld 256x256 per LOD en een grootste LOD van 4 km in het kwadraat. Dit zijn de instelknoppen die je voor een zwakke laptop zou willen kennen.
- Een bekende beperking staat er eerlijk bij (issue #96): verplaatsing met de golven werkt voor schuim, maar breekt dieptegegevens, waardoor ondiep water met de golven mee lijkt te bewegen. Dat raakt ons precies bij het kustwater rond een eiland.

## Hoe te gebruiken
MIT, maar Unity C#/HLSL: niet overnemen en niet vertalen als bibliotheek. Gebruik het als meetlat voor het ontwerp van een horizonstabiele zee. Vergelijk het met onze keuze: de bestaande notitie over web-ocean beschrijft een CDLOD-oppervlak, dat een andere aanpak is (quadtree in plaats van ringen). Voor EL CARTEL is de bruikbare gedachte: één `lodAlpha` die zowel geometrie als gegevens laat overlopen, in plaats van twee losse regelaars. Eerst meten op een zwakke laptop voor we een van beide kiezen.

## Links
- Repo: https://github.com/wave-harmonic/crest
- LOD-uitleg: https://crest.readthedocs.io/en/4.23.0/user/system-notes.html
- Broncode van de instellingen: https://github.com/wave-harmonic/crest/blob/master/crest/Assets/Crest/Crest/Scripts/OceanRenderer.cs
- Verwant: [[2026-12-02 web-ocean WebGPU oceaan met schuim]], [[2026-12-03 Tidewater tropisch eiland en oceaan in WebGPU]], [[2026-12-03 Arc Blanc oceaan met drijvende voorwerpen en kielzog]]

## Onzeker
- De documentatiepagina geeft geen aantal hoekpunten en geen prestatiegetallen; de enige maten zijn het voorbeeld met 256x256 en 4 km. Er is dus niets gemeten voor een zwakke laptop of voor het web.
- De standaardwaarden komen uit de laatste master van de broncode; of ze overeenkomen met de documentatie van 4.23.0 is niet vergeleken.
- Crest is voor een desktop-GPU in Unity gebouwd; of de ringindeling bij WebGPU met een CPU-beperkte laptop goed schaalt, is onbekend.
