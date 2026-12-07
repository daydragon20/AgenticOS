---
bron: https://advances.realtimerendering.com/s2006/Chapter3-Artist-Directable_Real-Time_Rain_Rendering_in_City_Environments.pdf
datum: 2026-12-04
thema: 7 Tropische eilanden, oceaan, schuim, wolken, mist (regen)
soort: techniek (klassieke cursustekst SIGGRAPH 2006) + skill (three.js WebGPU/TSL)
licentie: cursustekst zonder open licentie (alleen techniek gebruiken); skill ISC (LICENSE in de skill-map)
commercieel: ja (techniek uit de tekst; ISC-skill mag ook commercieel)
tags: [el-cartel, bron]
---

Samengevoegd: https://advances.realtimerendering.com/s2006/Chapter3-Artist-Directable_Real-Time_Rain_Rendering_in_City_Environments.pdf en https://github.com/linegel/threejs-complete-set-of-skill/tree/main/skills/threejs-rain-snow-and-wet-surfaces (ander deel van de repo uit [[2026-12-03 linegel water-optics en sky-haze skills]]).

## Wat het is
1. **Tatarchuk (ATI Research), hoofdstuk 3 van de SIGGRAPH 2006-cursus Advanced Real-Time Rendering**, 42 pagina's, titel en auteur gecontroleerd op pagina 1. Het beschrijft hoe de ToyShop-demo een complete regenachtige stad toonde: vallende regen, druppels die van voorwerpen vallen, spatten, plassen met rimpels, natte reflecties, mistige halo's rond lampen en bliksem die alles verlicht. Een klassieker die nog altijd geciteerd wordt.
2. **linegel `threejs-rain-snow-and-wet-surfaces`**, een agent-skill voor three.js r185 met WebGPU en TSL over regen, sneeuw en natte oppervlakken, met twee referentiebestanden (beweging van neerslag, verwering van oppervlakken), een CPU-controlescript en een demo met rimpels door regen.

## Waarom waardevol voor EL CARTEL
- **Goedkope hoofdregen als één full-screen pass.** Tatarchuk tekent de vallende regen niet als losse deeltjes maar als één compositielaag over de scène, met een 8-bit regentextuur, meerdere lagen met parallax via projectieve texture-lookups, breking en Fresnel per druppel, en een bliksemparameter die de druppels oplicht. Hij noemt zelf het risico: elke pixel gaat door die shader, dus die moet licht blijven. Voor een vliegtuig in een tropische bui is dat precies de vorm die op een iGPU kan.
- **Getallen als meetlat:** 10 à 15 duizend billboard-deeltjes voor druppels die van voorwerpen vallen, met een vooraf vervaagde en uitgerekte normal map in plaats van een echte druppelvorm; vier Kawase-blurpasses voor de mistige gloed; de hele demo paste in 240 MB (54 MB backbuffer en offscreen, 156 MB texturen, 28 MB vertex- en indexbuffers) op een Radeon X1800 XT; van meer dan 500 shaders was ongeveer de helft voor regen en natte materialen.
- **Regen onder lampen:** een quad in het lichtkegeltje met dezelfde scrollende regentextuur, uitgedoofd naar de rand van de kegel. Bruikbaar voor havenlampen en de landingslichten van het vliegtuig.
- **Volgorde van nat worden (linegel):** eerst verandert de basiskleur en ruwheid (nat wordt donkerder en glanzender), dan vullen plassen de lage plekken, en pas bij zware regen komen rimpelnormals en spatten. Eén natheidsmasker stuurt alles, zodat rimpels nooit verschijnen op een oppervlak dat er droog uitziet. Dat is een goede controle voor kades, landingsbanen en daken.
- **Regen rond een snelle camera (linegel):** neerslag in cellen rond de camera, met vaste identiteit en fase per wereldcel (gehasht), zodat een camerabeweging alleen bepaalt welke cellen zichtbaar zijn en de regen niet "meeschuift". Wind moet geïntegreerd worden, niet wind maal totale tijd, anders springt de hele regen bij een windvlaag. Voor een vliegtuig dat snel door een bui vliegt is dat de val om te vermijden.

## Hoe te gebruiken
Tatarchuk als recept en meetlat: de compositielaag, de deeltjesaantallen en het geheugenbudget zijn het ijkpunt; zelf implementeren in TSL of GLSL, geen tekst of figuren overnemen. De linegel-skill als controlelijst voor een bouwer (de tabel "Observable checks" is direct bruikbaar als test), niet als kant-en-klare regen. ISC: overnemen mag met de copyrightregel. Het fysieke deel (neerslag als massaflux in kg per m² per seconde, ingeboekt per ontvanger) is voor EL CARTEL vrijwel zeker te zwaar; neem de natheidsvolgorde en de camera-cellen, laat de massaboekhouding weg.

## Links
- Tatarchuk 2006 (PDF): https://advances.realtimerendering.com/s2006/Chapter3-Artist-Directable_Real-Time_Rain_Rendering_in_City_Environments.pdf
- Skill: https://github.com/linegel/threejs-complete-set-of-skill/tree/main/skills/threejs-rain-snow-and-wet-surfaces (met `references/precipitation-motion.md` en `references/receiver-weathering.md`)
- Demo rimpels door regen: https://threejs-skills.com/demos/rain-generated-ripples/ (de oude github.io-link stuurt hierheen door)
- Verwant: [[2026-12-03 linegel water-optics en sky-haze skills]], [[2026-12-03 Intel Iris Xe hangt bij WebGPU indirect draw]], [[2026-12-03 McCurdy emissive en bloom]]

## Onzeker
- Tatarchuk is uit 2006 (DirectX 9-hardware); de technieken zijn nog bruikbaar, maar frametijden staan niet in de tekst en zijn niet over te zetten naar een moderne iGPU.
- De linegel-skill werkt alleen met de WebGPU-backend (hij gooit een fout op WebGL) en gebruikt voor dichte regen compute en indirect-argumentbuffers; dat raakt het Intel-hangprobleem met indirect draw. Op zwakke laptops is een WebGL-pad nodig.
- De regendemo niet zelf gedraaid of gemeten. Repo: 19 sterren, laatste push 24-09-2026.
