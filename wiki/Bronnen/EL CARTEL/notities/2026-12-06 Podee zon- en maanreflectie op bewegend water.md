---
bron: https://link.springer.com/article/10.1007/s41095-021-0204-1
datum: 2026-12-06
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist
soort: paper (realtime-rendering, Computational Visual Media) + proefschrift van dezelfde auteur
licentie: het paper is CC BY 4.0 (gezien in de PDF zelf en bij Crossref); het proefschrift op HUSCAP zegt alleen "Copyright © Hokkaido University Library All rights Reserved", dus niet herbruikbaar. Er is geen code gepubliceerd.
commercieel: ja voor de beschreven methode zelf (paper, met bronvermelding); geen code om over te nemen
tags: [el-cartel, bron]
---

## Wat het is
Namo Podee, Nelson Max, Kei Iwasaki en Yoshinori Dobashi, "Temporal and spatial anti-aliasing for rendering reflections on water waves", Computational Visual Media, deel 7 nr. 2, juni 2021, blz. 201-215. Het lost het flikkeren op van de weerspiegeling van een felle ronde lichtbron (zon of volle maan) op bewegend water: de golfhelling wordt per pixel benaderd als een ellipsvormige Gaussische verdeling, en de weerkaatsing wordt analytisch over de tijd van één beeld geïntegreerd. De PDF die de zoeker niet kon lezen, is het proefschrift van Podee (Hokkaido University, 110 pagina's, 2021, promotor Dobashi); hoofdstuk 5 is dit paper plus twee vervolgmethoden. De tekst is hier met pypdf gelezen; titel en auteurs op pagina 1 komen overeen.

## Waarom waardevol voor EL CARTEL
- **Het is precies het beeld dat een tropische vlucht bij laag zonlicht nodig heeft:** de glinsterende strook van de zon op de lagune, die niet mag flikkeren als je langs vliegt. Het paper noemt zelf de zon en de maan als doel.
- **Meetbaar, met getallen die je kunt nalopen.** Vier proefscènes met 5, 64, 48 en 32 sinusgolven (eenvoudig, glad, middel, veel detail). RMSE tegen een referentie (een supersample van 8 ruimtelijke bij 4 of 8 tijdelijke samples) in tabel 1: "geen anti-aliasing" 0,0797 / 0,0299 / 0,0315 / 0,0778; 32x MSAA 0,0795 / 0,0287 / 0,0282 / 0,0676; LEAN-mapping 0,0675 / 0,0329 / 0,0298 / 0,0633; deze methode met per-pixel NDF 0,0384 / 0,0192 / 0,0229 / 0,0610. Dus: 32x MSAA helpt amper tegen flikkering, de nieuwe methode wel. Dat bevestigt dat goedkope kantenverzachting niet volstaat voor zonneglinstering.
- **Kosten per beeld op een TITAN RTX** (proefschrift, figuur 5.13, eenvoudige scène): geen anti-aliasing 1,31 ms, MSAA 1,55 ms, LEAN 3,65 ms, deze methode 2,24 ms (uniforme golfverdeling) en 3,68 ms (per pixel); de referentie kost 10 ms; voorberekening eenmalig 4,24 ms. De geheugenkant: een 3D-opzoektextuur van 512 x 512 x 64 en een 2D-textuur van 512 x 64. De overgang tussen "golf is nog te zien" en "golf is te fijn voor het scherm" ligt tussen 0,2 en 0,5 cycli per pixel, vastgesteld door de auteurs door proberen.
- **Bruikbare ontwerpgedachte voor onze zee:** golven die fijner zijn dan de pixel hoeven niet meer als golf te worden gerekend, maar als een gladde verdeling van hellingen; de grote golven blijven wel bewegen. Dat ligt dicht bij het filteren van hellingsverdelingen bij Bruneton en Neyret en bij LEAN/LEADR-mapping (het proefschrift bespreekt ze), maar hier is het uitgewerkt voor een scherpe lichtschijf en voor beweging in de tijd.

## Hoe te gebruiken
Als meetlat: render dezelfde lagune, dezelfde zonnestand en dezelfde camerabeweging, en vergelijk onze glinstering beeld voor beeld met een supersampled referentie, zoals het paper doet (RMSE). Het is geen "bouw dit na": de methode is niet geschreven voor three.js of WebGPU, de code is niet vrij gegeven en het steunt op sommen van sinusgolven, niet op een FFT-oceaan. Wel is het paper onder CC BY 4.0 vrij te gebruiken met bronvermelding; het proefschrift niet.

## Links
- Paper (open): https://link.springer.com/article/10.1007/s41095-021-0204-1 (DOI 10.1007/s41095-021-0204-1; de HTML-pagina stuurt een bot door naar een inlogcookie, de PDF via `link.springer.com/content/pdf/10.1007/s41095-021-0204-1.pdf` is wel te halen)
- Proefschrift: https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82421/Podee_Namo.pdf (handle https://hdl.handle.net/2115/82421, 20,2 MB)
- Verwant: [[notities/2026-12-02 Dupuy Bruneton ocean whitecaps]], [[notities/2026-12-05 Journey zandglinstering (Zucconi)]] (zelfde onderzoeksgroep: [[notities/2026-12-04 Dobashi lichtvervuiling als hemelgloed]])

## Onzeker
- De tijden zijn van een desktopkaart (TITAN RTX) uit 2018; op een schoollaptop met een geïntegreerde GPU is niets gemeten. De beeldresolutie van de metingen staat niet in de tekst die ik las.
- De proefscènes zijn sommen van 5 tot 64 sinusgolven, geen FFT-oceaan met duizenden golven. Of de methode met de golven van ons spel klopt, is niet getoetst.
- Beperkingen volgens de auteurs: de details van verre weerspiegelingen worden uitgesmeerd, onderlinge afscherming en schaduw van golven zijn niet meegenomen, alleen een bolvormige lichtbron. In de eenvoudige scène vond een enquête (22 deelnemers) het resultaat van deze methode het slechtst.
- Het artikel is van 2021; er is geen werk gevonden dat het in WebGPU of three.js heeft overgezet. Ik heb niet gezocht naar een nieuwere opvolger.
