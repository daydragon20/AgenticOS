---
bron: https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices
datum: 2026-12-04
thema: 9 Prestaties op zwakke laptops
soort: werkwijze (MDN-gids) + bibliotheek (geheugenteller) + techniek (Chrome-wijziging)
licentie: MDN-tekst CC-BY-SA 2.5, codevoorbeelden CC0; webgpu-memory MIT (LICENSE.md); Chrome-blog: alleen feiten
commercieel: ja
tags: [el-cartel, bron]
---

Samengevoegd: https://developer.mozilla.org/docs/WebGL/WebGL_best_practices (laatst gewijzigd 31-10-2026, grote herschrijving), https://github.com/greggman/webgpu-memory en https://developer.chrome.com/blog/new-in-webgpu-140 (François Beaufort, 27-08-2025).

## Wat het is
Drie bronnen over hetzelfde probleem: een iGPU deelt het systeemgeheugen en heeft weinig ruimte, en als het geheugen op is of de driver herstart, verdwijnt de GPU-context. MDN legt uit hoe je videogeheugen schat en context-verlies opvangt. `webgpu-memory` van Gregg Tavares telt hoeveel geheugen buffers, texturen en canvassen in WebGPU innemen (een schatting). De Chrome 140-post legt een wijziging vast die bepaalt hoe je na verlies een nieuw WebGPU-apparaat maakt.

## Waarom waardevol voor EL CARTEL
- **Er is geen API voor het totale videogeheugen** (MDN): je moet zelf conservatief budgetteren en je huidige gebruik schatten. Een open wereld met veel eilandtexturen loopt op een schoollaptop daar het eerst tegenaan.
- **Concrete schattingsregels uit MDN:** diepte- en stencilformaten worden op veel apparaten afgerond naar 4 bytes per pixel, dus `DEPTH_COMPONENT16` bespaart vaak niets tegenover 24 bit; vraag alleen een stencilbuffer als je hem gebruikt; mipmaps kosten ongeveer 33 % extra bij vierkante texturen en sommige drivers reserveren altijd de hele mipketen; GPU-gecomprimeerde formaten zijn kleiner in het geheugen dan JPG/PNG daar ooit worden.
- **Veilige limieten:** MDN geeft de waarden die vrijwel elk systeem haalt, onder meer `MAX_TEXTURE_SIZE` 4096, `MAX_TEXTURE_IMAGE_UNITS` 8, `MAX_VERTEX_UNIFORM_VECTORS` 128 en `MAX_FRAGMENT_UNIFORM_VECTORS` 64. Een ontwikkel-pc met 16k-texturen bewijst niets.
- **Context-verlies:** `webglcontextlost` kan komen als de GPU geen geheugen meer heeft; MDN zegt dat te behandelen en spelers lagere kwaliteit aan te bieden. MDN noemt ook de blokkerende aanroepen (`getError`, `get*Parameter`, `readPixels`) en het asynchrone alternatief met fence-polling.
- **WebGPU-apparaatverlies (Chrome 140):** een adapter is na één geslaagde `requestDevice()` "verbruikt"; een tweede aanvraag op dezelfde adapter wordt nu geweigerd (vroeger kreeg je een apparaat dat meteen verloren was). Herstel na `device.lost` betekent dus: eerst een nieuwe adapter aanvragen, dan een nieuw apparaat, dan alle GPU-bronnen opnieuw aanmaken. Dat vult de Iris Xe-notitie aan, die zegt dat het spel `device.lost` moet opvangen maar niet hoe.
- **Meten:** `getWebGPUMemoryUsage()` geeft bytes per soort (buffer, textuur, canvas, totaal en het hoogste totaal ooit) en tellingen van pipelines en shadermodules. Voor WebGL bestaat de zusterbibliotheek `greggman/webgl-memory` (403 sterren, MIT, laatste commit 27-10-2026). Daarmee wordt "videogeheugen" in de meettabel een echt getal in plaats van een gok.

## Hoe te gebruiken
Als poort en meetlat: leg een geheugenbudget vast voor de zwakste doellaptop, laat een test na het laden van een volle archipel het totaal en `maxTotal` uitlezen (webgpu-memory of webgl-memory, alleen in debug-builds), en faal boven het budget. Bouw een herstelpad: bij `webglcontextlost` `preventDefault()` en alles opnieuw opbouwen bij `webglcontextrestored`; bij WebGPU een nieuwe adapter en een nieuw apparaat aanvragen en terugvallen op een lagere kwaliteit. Test dat pad met `WEBGL_lose_context`. Bibliotheken onder MIT mogen in de debug-build; MDN-codevoorbeelden zijn CC0.

## Links
- MDN WebGL best practices: https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices
- webgpu-memory: https://github.com/greggman/webgpu-memory
- webgl-memory: https://github.com/greggman/webgl-memory
- Chrome 140 WebGPU: https://developer.chrome.com/blog/new-in-webgpu-140
- Verwant: [[2026-12-03 Intel Iris Xe hangt bij WebGPU indirect draw]], [[2026-12-03 Felix Yang meettabel voor een snelle 3D-webscène]], [[2026-12-04 HiDPI en zoom laten de drawing buffer ontsporen]], [[2026-12-02 McCurdy texture formats WebGL WebGPU]], [[2026-12-04 Eerste-frame-piek door shadercompilatie (GroDev)]]

## Onzeker
- webgpu-memory is een schatting (uitlijning en interne eisen per GPU tellen niet mee) en werkt alleen als de code geen WebGPU-fouten geeft; geheugentekorten zelf vangt het niet op. Laatste code-commit 07-05-2025 (19 maanden stil, nog binnen twee jaar), 84 sterren.
- Of de wrapper goed samengaat met three.js' WebGPURenderer, is niet getest; hij moet geladen worden voor WebGPU start.
- De Chrome-post geeft zelf geen herstelrecept; "nieuwe adapter aanvragen" volgt uit de regel, niet uit een tekst van Google. Andere browsers volgen dezelfde specificatie maar zijn niet nagekeken.
- Een concreet geheugenbudget voor Iris Xe staat in geen van de drie bronnen; dat moet op een echte laptop gemeten worden.
