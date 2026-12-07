---
bron: https://developers.poki.com/guide/requirements-quality
datum: 2026-12-04
thema: 11 Browsergames
soort: techniek (platformeisen + blogartikel van een grote webgameportal)
licentie: © Poki B.V., geen open licentie (alleen feiten en eisen gebruiken)
commercieel: ja (eisen en cijfers als meetlat; tekst niet kopiëren)
tags: [el-cartel, bron]
---

## Wat het is
Twee bronnen van Poki, een van de grootste portals voor browsergames. De pagina "Requirements & quality" somt op waaraan een spel moet voldoen om er te staan. Het blogartikel "Building web browser games in 2026" (5 juni 2026) is een verslag van een podcastgesprek met Poki-engineer Erik Dubbelboer over WebGL, WebGPU en downloadgrootte.

## Waarom waardevol voor EL CARTEL
- **WebGPU-bereik, gemeten:** volgens Poki had in juni 2026 ongeveer 68 % van hun spelers een toestel met WebGPU-steun. Oudere gsm's en grafische drivers zijn de grootste beperking. Voor EL CARTEL betekent dat: wie alleen WebGPU ondersteunt, sluit op een groot portal ongeveer een derde van de spelers uit. Een WebGL-terugval (three.js `WebGPURenderer` met WebGL2-backend) blijft dus een vloer.
- **Laadtijd:** de eisenpagina zegt dat spelers naar een ander spel gaan als laden langer dan 10 seconden duurt, en dat ze van overal ter wereld laden. Dat is een harde poort voor de eerste download van een open wereld: eerst een klein startpakket, de archipel daarna in stukken.
- **Downloadgrootte:** Dubbelboer schat dat je per extra megabyte "een paar procent" spelers verliest. Dat is een vuistregel van de engineer, geen gepubliceerde meting. Samen met de 5 MB-grens uit de Vortelli-notitie geeft het een richting voor het startbudget.
- **Geen externe verzoeken:** Poki blokkeert standaard alle externe verzoeken; lettertypen, assets en bibliotheken moeten in de build zitten. Een three.js-spel dat three.js, fonts of HDRI's van een CDN laadt, werkt daar niet. Goed om nu al zo te bouwen, ook als EL CARTEL nooit op Poki komt.
- **Kleinere eisen die ook los nuttig zijn:** 16:9-beeld, geluid automatisch stil tijdens een advertentie, ESC of spatie voor pauze bij toetsenbordspellen, op tablets automatisch de mobiele besturing.

## Hoe te gebruiken
Als meetlat en als poort in de eigen tests: meet de tijd tot het eerste speelbare beeld op een trage verbinding (doel onder 10 s), tel de bytes van de eerste download, en laat de test falen als er een verzoek naar een ander domein vertrekt. Of EL CARTEL op Poki komt, is een beslissing voor Nathan (richting en mogelijk geld); deze notitie gaat alleen over de eisen als lat.

## Links
- Eisen: https://developers.poki.com/guide/requirements-quality
- Blog (5 juni 2026): https://poki.com/blog/building-web-browser-games-2026
- Verwant: notities "Vortelli pizza-bezorgspel eilandchunks en 5 MB", "detect-gpu GPU-tier voor standaardinstellingen", "WebGPURenderer trager bij veel meshes"

## Onzeker
- De eisenpagina heeft geen datum; zelf opgehaald op 4 december 2026.
- De 68 % geldt alleen voor Poki-spelers en is niet per toestelsoort uitgesplitst; voor een ander publiek kan het hoger of lager liggen.
- De "paar procent per megabyte" en de 10 seconden zijn geen gepubliceerde metingen met methode; het zijn ervaringsregels van het platform.
- Het blog is een samenvatting van een podcast; de volledige opname is niet beluisterd.

## Aanvulling 2026-12-05: CrazyGames, het tweede grote portal
Bron: https://docs.crazygames.com/requirements/technical/ (eigen documentatie van CrazyGames, geen datum op de pagina; zelf gelezen op 5 december 2026).
- **Harde grenzen in getallen:** eerste download hoogstens 50 MB op desktop en hoogstens 20 MB om op de mobiele startpagina te mogen staan; totaal hoogstens 250 MB; hoogstens 1500 bestanden. Met hun SDK telt de eerste download tot de gebeurtenis "Gameplay start"; zonder SDK telt het totaal. Voor extern geladen bestanden kijkt de keuring naar de tijd tot spelen: hoogstens 20 seconden.
- Ruimer dan Poki (10 seconden, geen externe verzoeken), maar de 20 MB voor mobiel en de 1500 bestanden zijn nuttige extra poorten voor een open wereld die in stukken laadt: veel kleine eilandstukken kunnen tegen de bestandsgrens lopen.
- **Toestellen:** moet werken in Chrome en Edge; spellen die slecht draaien in Safari worden daar uitgeschakeld; op Chromebooks uitgeschakeld als ze niet vlot draaien op een toestel met 4 GB RAM. Dat laatste is een concrete ondergrens voor de zwakke-laptop-meting.
- **Kleine eisen:** alleen relatieve paden; `user-select: none` op de body op mobiel; op iOS de `AudioContext` hervatten in een gebaar van de speler; mobiele besturing tonen via hun systeeminfo, niet via aanraakdetectie. Over WebGL of WebGPU zegt de pagina niets.
- Onzeker: geen datum op de pagina; of EL CARTEL op een portal komt, is een beslissing voor Nathan.
