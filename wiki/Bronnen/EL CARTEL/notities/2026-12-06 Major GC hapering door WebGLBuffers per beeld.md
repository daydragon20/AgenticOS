---
bron: https://groups.google.com/a/chromium.org/g/chromium-dev/c/YhS26cOBbVc
datum: 2026-12-06
thema: 9 Prestaties op zwakke laptops
soort: forumdraad (Chromium-dev-lijst, 5 berichten, 26 en 27 april 2022, met twee antwoorden van Chromium-medewerkers; hun functie is niet aan een profiel getoetst)
licentie: geen vermeld (publieke mailinglijst); alleen samengevat, niet overgenomen
commercieel: onbekend (alleen kennis)
tags: [el-cartel, bron]
---

## Wat het is
Een draad op de Chromium-dev-lijst, "Why might Major GC cause a CommandBuffer flush and cause more work for the GPU?", van Kallyn Gowdy, met antwoorden van Ken Russell en Michael Lippautz. Een three.js-site draait normaal met "~160 FPS" maar hapert af en toe een fractie van een seconde. In het profiel kost een normaal beeld "~1ms" GPU-tijd, en de GPU-activiteit rond het eerstvolgende beeld na een grote ophaling (Major GC) "~44ms". Gezien in Chrome/Edge 99 en 100 op Windows (Intel) en op macOS (M1 Max); Firefox en Safari lieten het niet zien. Ken Russell zegt dat WebGL-objecten die tijdens een volledige GC worden afgerond, GPU-werk in de wachtrij kunnen zetten. Lippautz: de afrondfuncties van een Blink-object draaien synchroon op de renderthread; een daarvan lijkt `CommandBufferHelper::Flush()` aan te roepen.

## Waarom waardevol voor EL CARTEL
- **Een meetbare oorzaak van zeldzame haperingen**, precies het soort dat op een schoollaptop met weinig geheugen erger is: grote ophalingen komen waarschijnlijk vaker bij krap geheugen (mijn aanname, niet gemeten). De oorzaak lag volgens de auteur in zijn eigen app: elk beeld werd een nieuw `WebGLBuffer` gemaakt; die werden volgens de auteur pas ongeveer elke 10 seconden opgeruimd, en een bibliotheek had een fout in de controle voor hergebruik (`count !== length`, waardoor het hergebruikpad nooit liep). Na vervanging van de bibliotheek was het ongeveer een factor 6 beter (zijn eigen woorden) en verdween de hapering grotendeels.
- **Concrete adviezen die elke three.js-agent nu al moet volgen:** nooit in de beeldlus nieuwe geometrieën, buffers of texturen maken; hergebruik ze, en geef ze expliciet vrij met `dispose()` in plaats van op de ophaling te wachten (het advies van Ken Russell: buffers en texturen hergebruiken en vroegtijdig met de WebGL-API verwijderen). Voor een open wereld die kleine stukken streamt, is dat de regel voor het wisselen van stukken.
- **Een testidee:** een langlopende meting die de framebudgetten per beeld bijhoudt (zeldzame pieken, niet het gemiddelde), en een controle dat er geen nieuwe `BufferGeometry` per beeld bijkomt (te tellen in `renderer.info.memory.geometries`).

## Hoe te gebruiken
Als bewijs voor een poortregel: "geen per-beeld-allocatie van GPU-objecten" en een lange-sessie-test op de zwakste laptop. Het is geen code om over te nemen. Combineer met de officiële handleiding voor `dispose()` ([[notities/2026-12-06 three.js dispose-handleiding]]).

## Links
- Draad: https://groups.google.com/a/chromium.org/g/chromium-dev/c/YhS26cOBbVc
- Genoemd in de draad: MDN WebGL best practices; de reproductiesite en de repo "casualos" van de auteur
- Verwant: [[notities/2026-12-03 stats-gl GPU-tijd meten]], [[notities/2026-12-04 GPU-geheugen budgetteren en context- of apparaatverlies]]

## Onzeker
- **Een correctie op de aanleiding:** de kandidaatregel sprak van "~160 WebGLBuffers/s". In de draad staat "~160 FPS" en één nieuw buffer per beeld; "~160 Times per second" gaat over de VSync-taak van de GPU. Dat het er 160 buffers per seconde waren, is dus een afleiding, geen meting.
- Het is van april 2022 en gaat over Chrome 99 en 100. Of de GC-afronding in Chrome in 2026 nog zo werkt, is niet nagegaan. In de draad staat geen Chromium-bug en geen oplossing aan de Chromium-kant: de ontwikkelaars wezen de app of de bibliotheek aan.
- Eén geval met één auteur; de reproductiesite en het trace-bestand zijn niet bekeken. Het getal 44 ms is van zijn eigen machine met een monitor van 160 Hz, niet van een zwakke laptop.
- De draad is een lezersgeval, geen onderzoek: gebruik het als reden voor een test, niet als bewezen wet.
