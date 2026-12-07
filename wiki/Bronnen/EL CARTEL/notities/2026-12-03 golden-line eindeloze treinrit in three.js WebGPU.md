---
bron: https://github.com/starknightt/golden-line
melding: https://x.com/prasenx/status/2127035541594296533 (X-post @prasenx, 29 november 2026, 55 seconden video) ; demo https://starknightt.github.io/golden-line/
datum: 2026-12-03
thema: een eindeloze wereld in three.js WebGPU zonder beelden, modellen of opnames, gebouwd met Claude Code
soort: werkend voorbeeld met open code (three.js WebGPU, TSL, Vite) en een README met metingen en eerlijke tekortkomingen
licentie: MIT (LICENSE gelezen: "Copyright (c) 2026 Prasenjit (StarKnightt)")
commercieel: ja (MIT)
tags: [el-cartel, bron]
---

# golden-line: een eindeloze stoomtreinrit, alles in code

## Wat het is
Een webervaring in de browser: een eindeloos, procedureel gemaakte stoomtreinrit door Europees heuvelland, van gouden uur tot schemering. De maker (Prasenjit) zegt dat een Claude Sonnet-model in Claude Code het bouwde op de vraag om "een eindeloze filmische treinrit in three.js". Er zijn geen beeldbestanden, geen 3D-modellen en geen geluidsopnames; ook het geluid wordt in code gemaakt. De repo is wel echt: ongeveer 23.000 regels JavaScript in 107 bestanden, de gebouwde pagina is één `index.html` van ongeveer 1,8 MB. De "Sonnet"-claim komt van de maker zelf; ik kan niet zien welk model wat schreef.

Wat de README zelf zegt:
- **Techniek:** three.js met WebGPU en TSL, Vite, pnpm, Playwright voor opnames en tests. ACES-tonemapping, bloom, 4x MSAA, gelaagde schaduwen. Een GPU-berekening kiest elk beeld uit drie ringen van elk ongeveer 90.000 vaste cellen waar gras en bomen staan.
- **Wereld die meestroomt:** web workers bouwen de grond in stukken van 200 m. Stukken komen binnen 2,5 km voor en tot 1,1 km achter de trein. De oorsprong schuift in stappen van 1.024 m vooruit; de textuurtegels delen die stap, zodat niets zichtbaar springt.
- **Geluid in code:** de beats van de machine volgen de aandrijfwielen, rail-klikken worden getimed per as die een las passeert, fluit, wind, vogels en krekels zijn gesynthetiseerd.
- **Regisseurmodus** (toets D of `?director=1`): snijdt elke paar seconden tussen vijf camera's, kiest de volgende opname vroeg en laat dat stuk spoor alvast inladen, snijdt zodra de opname klaar is (hoogstens na 7 seconden) en timet snedes op een naderend viaduct of tunnel-uitgang.
- **Film:** `pnpm video` rendert een film van 60 seconden beeld voor beeld uit de draaiende rit, elk beeld in 3840 x 2160 teruggeschaald naar 1920 x 1080, met exact 1/60 seconde per stap.
- **Controles:** `pnpm check` (vaste camera's naast referentiefoto's), `pnpm perf` (frametijden per opname) en `tools/shot.mjs` (stopt met een fout bij elke consolefout of WebGPU-waarschuwing).

## Metingen (door de maker, 29 november 2026)
Regisseurmodus, 150 seconden, headless Chromium op 1920 x 1080, NVIDIA RTX 4060:
- 21.985 beelden; frametijd mediaan 6,8 ms, 95e percentiel 9,0 ms, 99e percentiel 11,9 ms, slechtste beeld 48,8 ms, 7 beelden boven 20 ms.
- Piek: 400 draw calls en 5,5 miljoen driehoeken.
- Het laden duurt ongeveer 10 seconden, geen mobiele versie, alleen Chromium op Windows gemeten, de schemering is niet gemeten.

## Waarom waardevol
- **Het is een bewezen vorm van wat EL CARTEL nodig heeft:** een lange wereld die meestroomt, zwevende oorsprong, camerabeheer en een eerlijke meting in milliseconden per frame met percentielen, niet "het loopt vlot". Het is een kleine lat voor onze eigen frametijdmeting.
- **De README toont wat nog niet goed is.** Stoom te zacht, schaduw van de trein zonder locomotiefvorm, ballast te glad, bemanning als mannequins, en een tweede ronde keurders die zes grote problemen vond zonder derde controle. Dat is precies Nathans regel "meld ook wat niet af is". Een nuttig voorbeeld van een eerlijke lijst bij een demo.
- **Alles in code, ook het geluid.** Relevant voor een spel zonder voorraad aan opgenomen geluid, maar Nathans regel zegt: geen oscillator-piepjes als spelgeluid en eerst de geluidbank (`C:\Dev\GELUIDBANK`). Het voorbeeld toont dat ritmische machinegeluiden uit de beweging kunnen volgen; het is een lat voor die koppeling, geen vervanging.
- **Beeld voor beeld renderen uit de draaiende wereld** met een vaste tijdstap is een goede manier om een trailer van EL CARTEL zelf te maken, zonder schermopname.

## Hoe te gebruiken (een lat, nooit namaken)
- Afspreken dat EL CARTEL dezelfde soort meting krijgt: frametijd (mediaan, 95e en 99e percentiel, slechtste beeld), draw calls en driehoeken, in een vaste 150-secondenrit, op Nathans pc. De getallen van de treinrit zijn geen doel; de RTX 4060 is een andere kaart.
- Lijst van de eigen tekortkomingen bijhouden zoals de README doet, naast referentiebeelden.
- Voor een trailer: onderzoeken of EL CARTEL een vaste tijdstap en een regisseurmodus kan krijgen. Dat is een eigen brief, geen kopie van deze code.
- Een treinrit is een rit op een vast spoor; EL CARTEL heeft vrije besturing. De stroomregels (vooruit inladen, achteraf weggooien) zijn dus niet één op één over te nemen; de oorsprongsstap wel als principe.
- De repo niet downloaden of draaien (WebGPU, grote build, niets installeren zonder OK). De README en de pagina lezen is genoeg. Wil Nathan de demo zelf proberen, dan in een moderne Chrome of Edge op een pc met een eigen videokaart.

## Links
- Repo: https://github.com/starknightt/golden-line
- Demo: https://starknightt.github.io/golden-line/
- README (ruwe tekst): https://raw.githubusercontent.com/starknightt/golden-line/master/README.md
- LICENSE: https://raw.githubusercontent.com/starknightt/golden-line/master/LICENSE
- Melding: https://x.com/prasenx/status/2127035541594296533
- Verwant: [[notities/2026-12-03 Godot planeet met chunked LOD (cuberact)]], [[notities/2026-12-03 Remotion Skills en animatierepo-lijsten]], [[notities/2026-12-02 threejs-game-skills]]

## Foto's
Geen foto gemeld.

## Onzeker
- **Welk model, hoeveel werk.** "Een Claude Sonnet-model maakte dit" en "alles in code" zijn de woorden van de maker. Ik zag geen prompt of sessielog; hoeveel stuurwerk eraan voorafging, is niet na te gaan. De X-post heeft ruim 239.000 weergaven, wat niets zegt over kwaliteit.
- **Alle cijfers komen uit de README van de maker** (één kaart, één pc, headless). Niet nagemeten.
- **Alleen op Windows met een NVIDIA-kaart en Chromium gemeten**; Firefox, Safari en mobiel zijn niet getest. WebGPU is er niet overal.
- Of de zes problemen uit de tweede keuringsronde zijn opgelost, weet de maker zelf niet: er was geen derde ronde.
- De versie van three.js staat niet in de README.
- De demo-pagina zelf liet ik niet draaien; ik kon alleen de laadtekst en de besturing lezen.
- Niets gedraaid, niets geïnstalleerd.
