---
bron: https://github.com/google-gemini/demolab
melding: https://www.tiktok.com/@nicksrv.clips/video/7716500585779907862
datum: 2026-12-08
thema: ontwerp en toegankelijkheid door agents (schermen, menu's, sites)
soort: agent-skills en een specificatie (repos van Google)
licentie: Apache-2.0 (demolab, stitch-skills, design.md, chrome-devtools-mcp)
commercieel: ja (Apache-2.0)
tags: [el-cartel, bron]
---

# Google ontwerpskills: gemini-frontend-design, Stitch-skills en a11y-debugging

## Wat het is
De TikTok van nicksrv.clips ("Google just shared 11 free design resources") noemt vijf namen. De echte bronnen, gevonden en bekeken (de TikTok zelf is een samenvatting door een derde en bevat geen details):

- **gemini-frontend-design** staat in `google-gemini/demolab` (5,1k sterren, 6 commits, Apache-2.0, naast een skill `deep-research`). De README zegt zelf: "niet een officieel ondersteund Google-product", bedoeld voor Gemini 4-modellen. De skill is versie 1.0.0 en schrijft onder andere voor: de stijl afleiden uit het onderwerp, een openingsscherm met maximaal 25 woorden ondersteunende tekst, maximaal twee lettertypefamilies en drie tekstgroottes, tekst niet kleiner dan 13 px boven de vouw, één accentkleur, contrast volgens WCAG AA (4,5 op 1), korte overgangen (140 tot 240 ms), `prefers-reduced-motion` respecteren, en controleren op bureaublad en op 390 × 844. Verboden: kleine bovenkopjes, decoratieve labels of nummers ("01", "LIVE"), meer dan één hoofdknop per sectie, `transition: all`, vage marketingtaal.
- **extract-design-md**, **design-md**, **enhance-prompt** en **taste-design** staan in een andere repo: `google-labs-code/stitch-skills` (17,2k sterren, Apache-2.0, 16 skills in drie plugins). Ze draaien rond Stitch, Googles ontwerptool: een DESIGN.md uit bestaande frontend-code halen, uit een Stitch-project halen, een vage UI-wens omzetten naar een prompt, of een DESIGN.md schrijven die generieke interfaces tegengaat. Er zit ook een skill die met Remotion wandelvideo's van een Stitch-project maakt.
- **DESIGN.md** zelf: `google-labs-code/design.md` (29,7k sterren, Apache-2.0, status alfa). Staat al in een eerdere notitie; nieuw voor mij is dat de CLI `lint` (kapotte verwijzingen en WCAG-contrast), `diff`, `export` (Tailwind, DTCG) en `spec` heeft.
- **a11y-debugging** is **niet** van het Gemini-team maar een skill in `ChromeDevTools/chrome-devtools-mcp` (61,9k sterren, Apache-2.0): eerst een Lighthouse-toegankelijkheidsmeting als basis, de toegankelijkheidsboom als hoofdbron en schermbeelden als steun. Contrast beoordeelt het alleen op het oog, omdat een model geen exacte verhouding uit een beeld haalt.

## Waarom waardevol
De lijst van verboden in gemini-frontend-design is hetzelfde type als Nathans eigen regel "noem de standaardpatronen die je vermijdt" en "één kijkpunt per scherm, weinig tekst". Het geeft concrete getallen om een eigen lijst aan te scherpen. De controle van contrast met `design.md lint` en een toegankelijkheidsmeting met een echte tool is "meten in plaats van gokken".

## Hoe te gebruiken (een lat, nooit namaken)
- Lat voor de menu's, de site en het beginscherm van EL CARTEL: de getallen (aantal lettertypen, groottes, contrast, overgangstijd) naast de eigen ontwerpplannen leggen en de eigen lijst met te vermijden patronen controleren.
- **Niet voor het spel zelf:** de skill gaat over webpagina's en heeft niets over HUD, canvas, spelbesturing of beeldsnelheid; een deel van de regels (geen labels of badges) botst met spelinterfaces.
- `a11y-debugging` past beter bij zijn studie-app (EXAMENCOMMISSIE_OS) dan bij het spel. Zie de telemetrie hieronder voor het afstellen.
- Installeren (`npx skills add ...`, `/plugin install ...`) alleen na Nathans OK. De Stitch-skills vragen waarschijnlijk een Stitch-account (niet nagekeken): agents draaien niet op Nathans persoonlijke account.

## Links
- https://github.com/google-gemini/demolab
- https://github.com/google-labs-code/stitch-skills
- https://github.com/google-labs-code/design.md
- https://github.com/ChromeDevTools/chrome-devtools-mcp
- TikTok: https://www.tiktok.com/@nicksrv.clips/video/7716500585779907862

## Foto's
Beeld uit de TikTok: een meter met "73% of the time" en de tekst "preferred over third-party design skills".

![[kijkers/beelden/tt-7716500585779907862-1.jpg]]

## Onzeker
- **Het getal klopt niet met de README.** De TikTok toont 73 procent; de README zegt dat ontwerpen met de skill in 67 procent van de gevallen worden verkozen boven geen skill en in **75** procent boven populaire skills van derden. Aantal beoordelingen en methode (blind of niet) staan er niet bij. Het is een bewering van Google zelf. Een andere versie van de README kan ik niet uitsluiten.
- Of de lijst echt elf bronnen heeft, heb ik niet nagegaan; ik controleerde de vijf genoemde.
- **Telemetrie:** chrome-devtools-mcp verzamelt standaard gebruiksstatistieken (uit met `--no-usage-statistics`) en kan trace-adressen naar Googles CrUX-dienst sturen (uit met `--no-performance-crux`); updatecontroles staan ook aan. Alleen Chrome is officieel ondersteund; Windows wordt niet genoemd. Een veiligheidsbeoordeling van derden merkt op dat de skill externe pagina's leest en dus onbetrouwbare inhoud kan binnenhalen.
- Niets geïnstalleerd of gedraaid; de volledige SKILL.md van de a11y-skill niet zelf gelezen (alleen een samenvatting door derden).
