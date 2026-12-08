---
bron: https://github.com/vercel-labs/vgpu (docs/topics/agent-browser-webgpu.docs.md)
datum: 2026-12-08
thema: 6 AI-agents die games bouwen (keuring: schermbeeld van een WebGPU-canvas dat niet zwart is)
soort: repo en werkwijze
licentie: MIT (LICENSE in de repo, gecontroleerd met gh api)
commercieel: ja
tags: [el-cartel, bron]
---

## Wat het is
vgpu is een TypeScript-bibliotheek van Vercel Labs voor ruwe WebGPU (geen three.js): getypeerde WGSL-imports, één `Gpu`-context, draait in de browser, headless in Node (Dawn) en met een deterministische mock voor tests. Aangemaakt 05-05-2026, laatste push 05-12-2026, ruim 2.800 sterren, MIT. Het deel dat voor ons telt zit niet in de bibliotheek maar in één docspagina: een uitgeschreven recept om met een agent een WebGPU-canvas te fotograferen en te controleren.

## Waarom waardevol voor EL CARTEL
- De pagina noemt de valkuil die elke agent-keuring van een WebGPU-spel raakt: gewone headless Chrome zonder `--webgpu` laat WebGPU weg en levert stil een zwart canvas. Op Linux geeft zelfs headless mét `--webgpu` een zwart beeld (volgens de docs een upstream-beperking), dus `--headed` met een virtueel scherm.
- Het recept eindigt met een poort die we direct kunnen overnemen: een schermbeeld telt pas als de standaardafwijking van de pixels boven nul ligt, en fout-overlays ("WebGPU is not available", "No WebGPU adapter") worden apart gelezen. De docs zeggen zelf dat `screenshot` slaagt terwijl het beeld zwart is.
- Past op onze regel "klaar is bewijs, een beeld": een zwart of effen beeld mag nooit als geslaagde keuring tellen, ook niet in de blinde keuring.
- De meetwachttijd is concreet: ongeveer zes seconden en twee `requestAnimationFrame`-rondes voor een zwaar beeld op softwarematige Vulkan (SwiftShader).

## Hoe te gebruiken
MIT, vrij te gebruiken, ook commercieel. Wij gebruiken de bibliotheek zelf niet (EL CARTEL draait op three.js): neem alleen de werkwijze over als checklist voor onze eigen screenshot-lus: WebGPU-vlag expliciet, wachten op twee frames, pixelspreiding meten, foutoverlay lezen. Een meetlat, geen mal. Aanvullend op de al bestaande notities over three.js e2e-tests en software-GPU in CI.

## Links
- Repo: https://github.com/vercel-labs/vgpu
- Het recept: https://github.com/vercel-labs/vgpu/blob/canary/docs/topics/agent-browser-webgpu.docs.md
- Docs en agentmanifest: https://vgpu.sh (en https://vgpu.sh/agents.md)
- Het gebruikte hulpmiddel: https://github.com/vercel-labs/agent-browser (staat al in de notitie over Impeccable en Hallmark)

## Onzeker
- Niets uitgevoerd: ik heb de claim alleen bij de bron gelezen, niet zelf op onze machine herhaald. Op Windows met een echte GPU kan de valkuil anders uitpakken; de beschreven gevallen gaan over Linux en containers.
- De `agents.md` van vgpu.sh zegt zelf niets over zwarte canvassen; het staat alleen in de repo-docs. De zoeker noemde "visuele verificatielus", dat is hier een recept voor schermbeelden, geen eigen testharnas.
- "Upstream-beperking" wordt niet verder onderbouwd met een Chromium-bugnummer.
- Het eigen agent-evalspoor in de repo (`apps/agent-evals`) heb ik niet beoordeeld.
