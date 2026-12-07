---
bron: https://tympanus.net/codrops/2026/12/03/procedural-organic-texture/
vondst: https://x.com/propagande_stud/status/2128449067361444030
datum: 2026-12-03
thema: shaders en stijl in three.js (TSL, WebGPU)
soort: tutorial (Codrops, door studio Propagande)
licentie: artikel niet open (alleen lezen); licentie van de democode onbekend
commercieel: idee vrij; code pas na het nalezen van de licentie
tags: [el-cartel, bron]
---

# Propagande: een procedurele "inkt"-shader in TSL

## Wat het is
De studio Propagande legt op Codrops uit hoe de shader achter hun portfolio werkt: een organische, gedrukte inktlook, geschreven in TSL (Three.js Shading Language) op de WebGPU-renderer, binnen een Nuxt-site. De lagen die het artikel behandelt:
- drijvende Voronoi-vormen;
- arcering (hatching);
- korrel;
- gradient maps om de kleuren te kiezen.

Het ontwerpdoel is dat alles leest als "dezelfde hand": organisch en gedrukt, nooit ruis om de ruis.

De technisch belangrijkste regel: **elke parameter is een uniform, elke curve een textuur en elke modus een keuzewaarde.** Daardoor hoeft de shader niet opnieuw gecompileerd te worden als je van variant of thema wisselt.

## Waarom waardevol
- **Geen hapering bij wisselen.** Shaders opnieuw compileren is een bekende oorzaak van haperen in de browser (zie [[notities/2026-12-03 ProceduralTerrains water wolken en shadercompilatie]]). De regel "alles als uniform, curves als textuur" voorkomt dat bij tijd van de dag, weer of een filter (nachtzicht, flashback).
- **Gradient maps en curves als textuur** maken een look instelbaar door een mens zonder code te wijzigen. Dat past bij Nathans regel dat alles aan te passen en over te nemen moet zijn.
- Een gestileerde inkt- of drukstijl kan dienen voor kaart, menu's of tussenschermen van EL CARTEL, los van de 3D-wereld.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor elke shader in EL CARTEL:** wisselen van thema, tijd of kwaliteit compileert geen shader opnieuw. Meet het: wissel tien keer en kijk in de frametijden of er een piek is.
- Curves en kleurverlopen als kleine texturen of uniforms, niet als constanten in de code.
- Neem de stijl niet over; het is het eigen portfolio van de studio.

## Links
- Artikel: https://tympanus.net/codrops/2026/12/03/procedural-organic-texture/
- Studio: https://www.propagande.studio
- X-post: https://x.com/propagande_stud/status/2128449067361444030
- Achtergrond TSL-texturen (MIT): https://github.com/boytchev/tsl-textures
- Verwant: [[notities/2026-12-03 ProceduralTerrains water wolken en shadercompilatie]], [[notities/2026-12-03 linegel water-optics en sky-haze skills]], [[notities/2026-12-03 stats-gl GPU-tijd meten]]

## Foto's
Geen.

## Onzeker
- **Het artikel zelf kon ik niet lezen** (Codrops gaf 403). Wat hierboven staat, komt uit de RSS-samenvatting van Codrops, een zoekfragment van het artikel en de post. De stappen, prestatiecijfers, de demo en een eventuele repo heb ik niet gezien.
- De licentie van de democode is onbekend. Codrops-demo's hebben vaak een eigen licentie; niet aannemen dat het MIT is.
- Werkt alleen met de WebGPU-renderer van three.js.
