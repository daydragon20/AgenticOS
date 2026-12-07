---
bron: https://discourse.threejs.org/t/why-a-heavy-three-js-scene-tanks-pagespeed-and-it-is-not-your-javascript/94734
datum: 2026-12-04
thema: 9 Prestaties op zwakke laptops
soort: techniek (forumpost met meting, 28-09-2026)
licentie: forumpost, geen licentie; alleen de werkwijze gebruiken
commercieel: ja (werkwijze; geen tekst overnemen)
tags: [el-cartel, bron]
---

## Wat het is
Een post van GroDev op het three.js-forum (categorie Resources, 28-09-2026) over een zware three.js-pagina (deeltjestekst, `EffectComposer`, `UnrealBloomPass`, 14 shaderprogramma's) die op PageSpeed slecht scoorde. De oorzaak bleek niet het JavaScript te zijn, maar het eerste beeld dat alle shaders tegelijk compileert, waarbij three.js na elke compilatie de driver bevraagt en telkens op de GPU wacht. De post geeft de oorzaak, de oplossing en een meetwerkwijze.

## Waarom waardevol voor EL CARTEL
- **Getallen:** één taak van 656 ms bij het eerste beeld en een PageSpeed-score van 73; na de ingreep desktop 73 naar 97, Total Blocking Time van ongeveer 700 naar 140 ms, eerste beeld van 656 ms naar enkele ms. Daarna kon de telefoonversie van 7k naar 72k deeltjes zonder scoreverlies: deeltjes waren dus nooit het probleem, vulkosten (bloom, transparantie, overdraw) wel.
- **Gemeten op SwiftShader** (software-rendering op de CPU in headless Chrome). Dat is het slechtste geval, en volgens de auteur ook wat spelers op een virtuele machine of zonder werkende GPU-driver krijgen. Voor een spel dat op een zwakke schoollaptop moet starten is dat een nuttige ondergrens.
- **Wat bovenop de bestaande compileAsync-notities komt:**
  - zonder `KHR_parallel_shader_compile` geeft `compileAsync` meteen "klaar" terug zonder dat er iets klaar is; een lus met `gl.fenceSync` en niet-blokkerende `clientWaitSync` vertelt pas echt wanneer de driver klaar is;
  - de kleurruimte van het doel hoort bij de programmasleutel: een materiaal dat voor het scherm is gecompileerd en later in de composer-buffer tekent, compileert in het eerste beeld opnieuw. Dus `compileAsync` aanroepen onder exact dezelfde renderomstandigheden als later;
  - elk programma opwarmen met één tekening naar een doel van 1x1 pixel, één per beeld, met een fence ertussen;
  - een softwarerenderer herkennen via `WEBGL_debug_renderer_info`, niet via de user-agent.
- **Meetwerkwijze:** meten met een vers browserprofiel en `--disable-gpu`, want een tweede lading heeft gecachete shaders en verbergt de kosten; de mediaan van drie PageSpeed-runs nemen en verschillen onder 7 punten als ruis zien; de lijst van lange taken lezen op starttijd, want de taak heet naar wie de eerste `requestAnimationFrame` registreerde (daar stond "gsap.min.js" terwijl GSAP onschuldig was).

## Hoe te gebruiken
Als meetlat en controlelijst voor de laadpoort: meet de langste taak bij het eerste beeld met een koud profiel, op een iGPU-laptop én op SwiftShader, en eis dat geen enkel beeld na het laadscherm een shader compileert. De werkwijze zelf uitvoeren; niets kopen. De auteur verkoopt een betaalde agent-skill met kant-en-klare code; die is niet nodig en niet gekeurd.

## Links
- Forumpost: https://discourse.threejs.org/t/why-a-heavy-three-js-scene-tanks-pagespeed-and-it-is-not-your-javascript/94734
- MDN over `KHR_parallel_shader_compile` en fence-polling: https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices
- Verwant: [[2026-12-03 ProceduralTerrains water wolken en shadercompilatie]], [[2026-12-03 Felix Yang meettabel voor een snelle 3D-webscène]], [[2026-12-04 detect-gpu GPU-tier voor standaardinstellingen]], [[2026-12-04 GPU-geheugen budgetteren en context- of apparaatverlies]]

## Onzeker
- De cijfers zijn eigen meldingen van de auteur; geen repo, geen reacties op de post, niet nagemeten. PageSpeed meet een webpagina, geen spel van minuten.
- De post is deels reclame voor een betaald pakket; de gratis tekst bevat volgens de auteur de kern, maar wat in het pakket zit (de "OutputPass define fix", een schaaltabel voor mobiel) is niet gezien.
- Alleen WebGL; voor de WebGPU-backend van three.js gelden andere mechanismen (pipelines), en dat is hier niet behandeld.
