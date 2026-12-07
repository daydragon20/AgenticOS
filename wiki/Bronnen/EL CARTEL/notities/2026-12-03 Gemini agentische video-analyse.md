---
bron: https://aistudio.google.com/docs/video-understanding
aanvulling: aankondiging https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-agentic-video-in-gemini/ (1 september 2026)
vondst: https://www.tiktok.com/@jackroberts____/video/7685847969844808993
datum: 2026-12-03
thema: AI-agents die beeld keuren (video)
soort: API-functie (Gemini API, `processing: "agentic"`)
licentie: dienst van Google, gewone API-voorwaarden; geen open licentie
commercieel: ja, via de betaalde API; gratis laag met beperkingen
tags: [el-cartel, bron]
---

# Gemini: agentische video-analyse in de API

## Wat het is
Normaal knipt de Gemini API een video op 1 beeld per seconde en stopt alles tegelijk in de context ("static"). In de agentische stand kiest het model zelf waar het kijkt: het springt door de tijdlijn, leest het transcript waar nodig, en past beeldfrequentie en resolutie aan de vraag aan. Je zet het aan met `"processing": "agentic"` op het videodeel van de invoer. In het antwoord staan dan extra stappen (`processing_call`, `processing_result`), het bewijs dat de agentische stand echt gebruikt werd.

**Cijfers van Google** (beste geval, lange video's): tot 88 % minder tokens, tot 66 % lagere kosten, tot 7 % betere kwaliteit. Op één benchmark daalde een vraag over een video van een uur van ongeveer 397.600 naar 47.700 tokens.

**Wanneer niet:** bij clips korter dan 5 minuten of bij brede vragen kan de agentische stand trager zijn en zelfs meer tokens kosten, omdat het zoeken zelf denkwerk vraagt. Google raadt de gewone stand aan voor korte clips, en de agentische voor video's vanaf ongeveer 5 à 10 minuten of voor "zoek die ene plek"-vragen.

**Kosten en grenzen:** gewone tokenprijs, geen extra toeslag. Het zoeken telt als denk-tokens, de geladen beelden, audio en transcripten als tool-tokens. Bestanden via de File API tot 2 GB (gratis) of 20 GB (betaald). Openbare YouTube-links mogen (in preview), in de gratis laag tot 8 uur YouTube per dag.

**Modellen** volgens de docs: onder meer 3.8 Flash, 3.6 Flash en 3.5 Flash-Lite, plus de Gemini 4-modellen. Nathans bestaande sleutel gebruikt `gemini-3.6-flash` voor tekst; dat model staat in de lijst.

## Waarom waardevol
- **Keuren van lange opnames:** een speelsessie van EL CARTEL van 20 minuten opnemen en vragen "waar haperen de beelden, waar zakt de camera door de grond, waar flikkert licht?" wordt betaalbaar. Gemini is ook een ander model dan de bouwer, wat Nathans keurregel vraagt.
- **Referenties en onderzoek:** lange GDC-talks of gameplay-video's doorzoeken naar het ene moment dat telt, zonder het hele uur in tokens te betalen.
- Nathans Gemini-sleutel werkt al voor tekst (niet voor afbeeldingen maken). Video begrijpen is invoer, geen beeldgeneratie, dus de beeld-quota van 0 speelt hier niet. Wel zelf testen.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor video-keuring:** de keurder geeft per gevonden probleem een tijdstip, en dat tijdstip wordt nagekeken met een still. Een oordeel zonder tijdstip telt niet ("klaar is bewijs").
- Kies de stand naar de lengte: korte clips (onder 5 min) gewoon, lange opnames agentisch. Meet de tokens uit het antwoord (`total_thought_tokens`, `total_tool_use_tokens`) bij een eerste proef in plaats van op de 88 % te vertrouwen.
- Gemini is een extra mening naast de stills-werkwijze uit [[Werkwijze visuele QA]], geen vervanging.
- Niets ingesteld of gedraaid.

## Links
- Docs: https://aistudio.google.com/docs/video-understanding (oud adres https://ai.google.dev/gemini-api/docs/video-understanding)
- Aankondiging: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-agentic-video-in-gemini/
- TikTok: https://www.tiktok.com/@jackroberts____/video/7685847969844808993
- Verwant: [[Werkwijze visuele QA]], [[notities/2026-12-03 VideoGameQA-Bench]], [[Gratis afbeeldingen-API als Gemini-alternatief]], [[Bronnen/TikTok als onderzoeksbron]]

## Foto's
![[kijkers/beelden/tt-7685847969844808993-1.jpg]]

## Onzeker
- De 88 %, 66 % en 7 % zijn cijfers van Google zelf, als maximum op lange video's. Hoe 88 % minder tokens maar "slechts" 66 % minder kosten oplevert, legt Google niet uit; waarschijnlijk verschuift een deel naar duurdere denk-tokens.
- De modelnamen in de docs (Gemini 4, 3.8 Flash) en in de blog (3.7 Flash) verschillen; de docs zijn nieuwer.
- Privacy: bij de gratis laag van de Gemini API mag Google de inhoud volgens mijn kennis gebruiken om producten te verbeteren. Niet nagekeken in de huidige voorwaarden. Upload geen opnames met persoonlijke gegevens of iets van Nathan zelf zonder die voorwaarden te lezen.
- De TikTok heb ik niet bekeken; alleen het schermbeeld ("Claude leest alleen het transcript van een video") en de melding van de kijker.
- Niet getest met Nathans sleutel.
