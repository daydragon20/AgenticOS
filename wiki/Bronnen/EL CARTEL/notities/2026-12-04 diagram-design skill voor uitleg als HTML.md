---
bron: https://github.com/cathrynlavery/diagram-design
vondst: https://x.com/mikenevermiss/status/2128777088723304903
datum: 2026-12-04
thema: werken met AI-agents (uitleg en schema's voor Nathan)
soort: skill (Claude Code en andere agents)
licentie: MIT
commercieel: ja (MIT)
tags: [el-cartel, bron]
---

# diagram-design: schema's als één HTML-bestand

## Wat het is
Een skill van Cathryn Lavery die een agent nette schema's laat tekenen vanuit een gewone vraag ("teken de stroom van een missie"). Stand op 4 december: MIT, ± 78.900 sterren, 521 commits.
- **54 soorten schema's** in een vaste, rustige stijl: geen schaduwen, alles op een raster van 4 px.
- **Uitvoer:** één los `.html`-bestand met de SVG erin. Exporteren naar SVG, PNG of PDF kan met meegeleverde Python-scripts.
- Kan bestaande schema's uit draw.io, Mermaid, Excalidraw en PlantUML opnieuw tekenen, en kan de kleuren en letters van een website overnemen ("brand onboarding").
- Er zitten controlescripts bij (zelfcontrole, geometrie) en een optionele MCP-server.
- **Netwerk (volgens `PRIVACY.md`):** geen telemetrie, geen server. Het bestand laadt wel lettertypes van **Google Fonts** zodra je het opent. Brand onboarding haalt alleen de site op die jij opgeeft.

## Waarom waardevol
Nathans regel: "Uitleg maak je als lokaal .html-bestand, open het zelf en noem het volledige pad." Deze skill maakt precies dat soort bestand, met een vaste stijl die niet naar standaard-AI ogt. Bruikbaar voor:
- de statuspagina en uitleg voor Nathan (hoe de bouwlijn loopt, wie wat keurt);
- EL CARTEL-ontwerpwerk: missieverloop, de keten Blender naar Unreal, het economiesysteem;
- de website-business: een procesplaat voor een klant.

Het nuttigste idee is **de vaste stijlgids plus controlescripts**: de agent tekent niet zomaar, hij volgt regels die een script nakijkt.

## Hoe te gebruiken (een lat, nooit namaken)
- Lat voor elke uitleg-HTML: één bestand, werkt offline, leesbaar op gsm-breedte, één kijkpunt, geen interne codes.
- **Let op Google Fonts in de EU:** het laden van Google Fonts stuurt het IP-adres van de lezer naar Google. Voor iets wat naar buiten gaat (klantsites, publieke pagina's) systeemletters gebruiken of de lettertypes zelf meeleveren. Voor Nathans eigen lokale uitleg maakt het weinig uit.
- Installeren alleen na Nathans OK. Lees eerst de scripts; de installatie via `/plugin marketplace add` haalt code van GitHub. De MCP-server is niet nodig om de skill te gebruiken.
- Geen stijl van een ander merk overnemen: de regels lezen, de eigen huisstijl van Nathan houden.

## Links
- Repo: https://github.com/cathrynlavery/diagram-design
- Privacy: https://raw.githubusercontent.com/cathrynlavery/diagram-design/main/PRIVACY.md
- X-post: https://x.com/mikenevermiss/status/2128777088723304903
- Verwant: [[notities/2026-12-03 Impeccable en Hallmark ontwerpkeurders]], [[notities/2026-12-03 Lot Map live kaart van een Claude Code-sessie]], [[notities/2026-12-03 Claude Install as app voor artifacts]]

## Foto's
Geen.

## Onzeker
- De X-post heb ik niet geopend; de link was ingekort tot `cathrynlavery/…`. Dit is de enige repo van die maker over schema's met Claude Code, dus waarschijnlijk de bedoelde.
- Het aantal soorten schema's verschilt per bron (13 tot 54); de repo noemt nu 54.
- De datum van de laatste commit heb ik niet gezien. De scripts heb ik niet gelezen.
- Niets geïnstalleerd of gedraaid.
