---
bron: https://github.com/Leonxlnx/taste-skill
melding: https://www.tiktok.com/@sebintel/video/7695026678812167446 ; https://www.tiktok.com/@jordanrobertsai/video/7713742158951501078
aanvulling: https://gsap.com/standard-license/ ; https://github.com/21st-dev
datum: 2026-12-03
thema: webdesign met Claude, referentiebeeld als startpunt, scrollanimatie, anti-slop regels voor schermen en websites van het spel
soort: open-source skill (taste-skill) + twee werkwijzen uit korte video's
licentie: taste-skill MIT (README: Copyright 2026 Leonxlnx); GSAP gratis voor commercieel gebruik onder de "standard license" van Webflow; 21st.dev Magic MCP MIT volgens zoeklijsten, de componenten zelf niet nagekeken
commercieel: ja voor taste-skill en GSAP; 21st.dev-componenten onbekend
tags: [el-cartel, bron]
---

# Webdesign met Claude: een referentiebeeld, een anti-slopskill en scrollanimatie

## Wat het is
Twee korte video's met bijna dezelfde werkwijze, plus de echte bron achter de eerste.
- **sebintel:** Claude als webdesign-werkplaats: open-source skills, de skill "Taste", Figma MCP en Playwright. Het beeld toont een Figma-venster met de titel "so Claude".
- **jordanrobertsai:** een 3D-website met Claude: stap 1 "Toon Claude de look" met een schermafdruk als referentie (voorbeeld: een koffiemerk waar bij het scrollen de zak openbarst en de bonen vliegen), daarna GSAP voor scrollanimatie, een sjabloon van 21st.dev, en testen op de telefoon.

**taste-skill** (`Leonxlnx/taste-skill`, versie 2.5.1) is echt en MIT. De repo bevat één skill, `design-taste-frontend`; de andere zijn naar aparte repo's verhuisd. Wat ze doet: een agent die bedrijfssites bouwt met vaste regels. Voorbeelden uit de README: één sectie per scherm op 1440 x 900, gelijke linker- en rechterranden, gewone tekst zonder opgevulde of verzonnen details, geen bijschriften onder afbeeldingen, **shader-effecten en scrollscènes alleen op software-, tech- en gamingpagina's**, maximaal vier WebGL-contexten met een statische terugval voor telefoons en "verminderde beweging", en controles op lege visuals, kapotte shaders en traag laden. Tests op breedtes van 1440, 1024, 820, 768 en 390 px. Eisen: Node 22 of hoger en een Chromium-browser; geen sleutels. De README zegt zelf dat er geen benchmarks zijn. Sterrentellingen in zoekresultaten lopen uiteen (8k tot 77k); ik heb ze niet gecontroleerd.

**GSAP:** na de overname door Webflow is commercieel gebruik gratis onder de standaardlicentie, ook ScrollTrigger. Verboden zijn onder meer eigen tools die visuele animaties zonder code bouwen en daarmee Webflows animatiebouwer beconcurreren. Door AI geschreven GSAP-code is volgens de FAQ geen verboden gebruik.

**21st.dev:** een markt voor shadcn/ui-componenten; de Magic-MCP is MIT volgens zoeklijsten. Wat voor licentie de componenten zelf hebben, is niet gevonden.

## Waarom waardevol
EL CARTEL is een spel, geen website. Toch heeft het spel schermen en een openbare pagina nodig (menu's, HUD, instructiepagina's, een site voor de uitgave).
- Nathans eigen regel zegt al: "Eerst een beeld, dan bouwen; klaar = het beeld naast de referentie" en "noem de standaardpatronen die je vermijdt". Deze werkwijze bevestigt dat; het is geen nieuw idee voor hem.
- Taste-skill is een gepubliceerde lijst van zulke standaardpatronen met controles. Dat is een goede lat om de eigen ontwerpbrief tegen te leggen: welke regels die ze noemt, staan er al in en welke niet.
- De regel over shaders alleen op tech- en gamingpagina's, het plafond van vier WebGL-contexten en de terugval voor telefoons zijn precies de grenzen die een browserspel met veel scènes moet kennen.

## Hoe te gebruiken (een lat, nooit namaken)
Niets installeren vanuit deze notitie.
1. Lees de README van taste-skill en zet de regels naast Nathans ontwerpregels (§8 van zijn werkregels). Wat nuttig is en ontbreekt, past in de ontwerpbrief.
2. Wil Nathan het ooit proberen: eerst scannen met SkillSpector (zie [[2026-12-03 NVIDIA SkillSpector skill-scanner]]), in een wegwerpproject, en vergelijk het resultaat naast een bouw zonder skill (dezelfde brief, blinde keuring).
3. Voor een scrolleffect: GSAP is bruikbaar voor het openbare deel; test wel op een telefoon en met "verminderde beweging".
4. Niet voor het spel zelf nemen: een scrollscène is geen spelbeeld.

## Links
- taste-skill: https://github.com/Leonxlnx/taste-skill
- GSAP-licentie: https://gsap.com/standard-license/
- 21st.dev: https://github.com/21st-dev
- TikTok sebintel: https://www.tiktok.com/@sebintel/video/7695026678812167446
- TikTok jordanrobertsai: https://www.tiktok.com/@jordanrobertsai/video/7713742158951501078

## Foto's
![[kijkers/beelden/tt-7695026678812167446-1.jpg]]
Figma-venster met de tekst "so Claude", uit de video van sebintel.

![[kijkers/beelden/tt-7713742158951501078-1.jpg]]
Stap 1 "Show Claude the look" met een schermafdruk als referentie (koffiemerk, zak die openbarst bij het scrollen), uit de video van jordanrobertsai.

## Onzeker
- Beide TikToks zijn niet geladen. Wat ze precies beweren komt uit de beelden en het verzoek; niet uit de gesproken tekst.
- Of "Taste" in de video taste-skill van Leonxlnx is, is een aanname (de naam komt overeen, de video noemt geen link).
- De Figma-MCP en Playwright zijn niet bekeken.
- De werkelijke uitkomsten (hoe goed de pagina's worden) zijn alleen wat de makers laten zien. Taste-skill zegt zelf geen meting te hebben.
- 21st.dev: de licentie van de componenten en de voorwaarden van de dienst zijn niet gelezen.
