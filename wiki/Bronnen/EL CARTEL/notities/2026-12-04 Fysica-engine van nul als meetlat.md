---
bron: https://www.youtube.com/watch?v=nXrEX6j-Mws
aanvulling: https://github.com/erincatto/box2d ; https://github.com/dimforge/rapier
datum: 2026-12-04
thema: fysica in het spel (botsingen, stuiteren, zachte lichamen)
soort: uitlegvideo (Zanzlanz) + twee open fysica-engines als alternatief
licentie: video: YouTube, auteursrecht bij de maker; broncode alleen via Patreon (betaald, niet gezien); Box2D MIT; Rapier Apache-2.0
commercieel: Box2D en Rapier ja; de code van de video onbekend
tags: [el-cartel, bron]
---

# Een fysica-engine van nul (Zanzlanz), als meetlat

## Wat het is
Een YouTube-video ("Coding a Physics Engine from scratch!", kanaal **Zanzlanz**, bevestigd via YouTube oEmbed) waarin de maker een eigen 2D-fysica-engine schrijft. De technieken uit de video (uit het transcript, niet zelf gezien):
1. **Botsing oplossen met de normaal en de restitutie:** de botsingsrichting bepaalt waarheen een object terugkaatst, de restitutie hoeveel snelheid het houdt (0 is een plof, 1 is perfect stuiteren).
2. **Sub-stepping:** ongeveer 20 kleine stappen per frame in plaats van één grote, zodat snelle objecten niet door muren schieten en stapels stabiel blijven.
3. **Veren naar de voorspelde positie** in plaats van de huidige, wat stabieler is.
4. **Zachte lichamen** (soft bodies) als punten met veren, met extra "steunbalken" (diagonale veren) zodat ze niet in elkaar zakken.
5. **SAT** (Separating Axis Theorem) om botsingen tussen convexe vormen te vinden.
6. De broncode staat alleen op Patreon. De maker noemt zelf **Box2D** als volwassen alternatief.

De alternatieven nagekeken:
- **Box2D** (Erin Catto, MIT, ~10,5k sterren): een 2D-fysica-engine voor games in C17, versie 3, met een "Soft Step"-solver, continue botsingsdetectie voor snelle objecten, joints, ray- en shape-casts en character movers. Er bestaan WASM-bindings van derden.
- **Rapier** (Dimforge, Apache-2.0, ~6,2k sterren): 2D- en 3D-fysica in Rust, met JS/TS-pakketten voor het web. Staat ook in [[notities/2026-12-03 Vijf open repos voor 3D uit een foto]].

## Waarom waardevol
- **Zelf schrijven is de verkeerde keuze voor EL CARTEL**, en de video toont waarom: elk van de zes technieken is een eigen bron van fouten. Box2D, Rapier (en Chaos in Unreal) lossen dit al op. Nathans eerste vraag, "bestaat het al?", beantwoordt dit.
- **Maar de begrippen zijn een goede keurlijst.** Wie weet wat sub-stepping, restitutie en tunneling zijn, kan fysicagedrag in het spel echt keuren in plaats van "voelt raar" te zeggen.

## Hoe te gebruiken (een lat, nooit namaken)
- **Keurlijst voor fysica in EL CARTEL** (boten, kisten, voertuigen, wat er ook beweegt), elk punt als test met een getal:
  - **Tunneling:** een snel object (een kogel, een boot op volle snelheid) tegen een dunne muur. Gaat het erdoor? Dan moet continue botsingsdetectie (CCD) of meer sub-steps aan.
  - **Stuiteren:** laat een kist vallen en meet de hoogte van de eerste stuit. Klopt die met de ingestelde restitutie?
  - **Stabiliteit:** een stapel van vijf kisten moet na 10 seconden nog stil staan, zonder te trillen.
  - **Framerate:** hetzelfde gedrag bij 30 en bij 144 beelden per seconde (vaste tijdstap).
- **Bij een keuze voor een engine:** in Unreal de ingebouwde fysica (Chaos); in een web- of three.js-deel Rapier (Apache-2.0); in 2D Box2D (MIT). Eerst een proef met de keurlijst hierboven, dan pas kiezen.
- De Patreon-code niet kopen of overnemen: Box2D en Rapier zijn open en beter getest.
- Niets geïnstalleerd.

## Links
- Video: https://www.youtube.com/watch?v=nXrEX6j-Mws
- Kanaal: https://www.youtube.com/@zanzlanz
- Box2D: https://github.com/erincatto/box2d
- Rapier: https://github.com/dimforge/rapier
- Verwant: [[notities/2026-12-03 Vijf open repos voor 3D uit een foto]], [[notities/2026-12-03 Remotion Skills en animatierepo-lijsten]] (beweging keuren als beweging)

## Foto's
Geen foto bij deze vondst.

## Onzeker
- De video heb ik niet gezien; de technieken komen uit de samenvatting van het transcript die bij de vondst zat. De YouTube-pagina gaf geen beschrijving, Patreon-link of datum. "Ongeveer 20 stappen per frame" is de keuze van de maker, geen algemene regel.
- Box2D: de README noemt het woord "substepping" niet letterlijk; de voorbeeldcode roept `b2World_Step` aan met een tijdstap van 1/60 en de waarde 4, maar wat die 4 is, legt de pagina niet uit.
- Rapier: determinisme en CCD stonden niet op de hoofdpagina; dat moet in de documentatie nagekeken worden vóór een keuze.
- Welke engine EL CARTEL nu gebruikt, heb ik niet nagekeken.
