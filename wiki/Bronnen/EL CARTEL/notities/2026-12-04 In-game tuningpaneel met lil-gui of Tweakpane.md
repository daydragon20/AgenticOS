---
bron: https://github.com/georgealways/lil-gui ; https://github.com/cocopon/tweakpane
vondst: https://www.youtube.com/watch?v=VG_HKh-zfOs ("Three.js Game Development & Claude Code is NUTS", DesignCourse)
datum: 2026-12-04
thema: 6 AI-agents die games bouwen (mens en agent samen afstellen)
soort: werkwijze (afstellen in het spel zelf) met twee open bibliotheken
licentie: lil-gui MIT; Tweakpane MIT; de video alleen als aanleiding
commercieel: ja (MIT)
tags: [el-cartel, bron]
---

# Afstellen in het spel zelf, niet heen en weer met de agent

## Wat het is
In een video van DesignCourse (Gary Simon) bouwt de maker met Claude Code in twee dagen een three.js-spel ("LaserNuke"). Zijn belangrijkste tip volgens de kijker: laat de agent een **editor in het spel** bouwen met schuifregelaars, zodat je zelf waarden afstelt (snelheid, zwaartekracht, kleur, licht) en die meteen vastlegt. Dat is beter dan telkens aan de agent vragen "iets sneller" en dan opnieuw te kijken.

Dat idee bestaat al lang, met kleine open bibliotheken:
- **lil-gui** (MIT, ~1,7k sterren, 7,9 kB gzipped). De opvolger van dat.gui, en wat de officiële three.js-voorbeelden gebruiken. `gui.save()` geeft een object met alle huidige waarden; `gui.load()` zet ze terug. Dat object is gewone JSON (behalve bij een keuzelijst met niet-eenvoudige waarden). `onChange` vuurt bij elke wijziging, `onFinishChange` pas als je de regelaar loslaat: handig voor zware herberekeningen.
- **Tweakpane** (MIT, ~4,8k sterren, zonder afhankelijkheden). Rijker: mappen, tabbladen, grafieken en plugins. `pane.exportState()` en `importState()` bewaren en herstellen de stand.

## Waarom waardevol
- **Een agent kan niet voelen hoe een spel speelt.** Gevoel (hoe zwaar een boot draait, hoe snel een watervliegtuig opstijgt, hoe fel de zon is) moet een mens beoordelen. Met een paneel doet Nathan dat in seconden, zonder telkens een beurt van de agent. Dat spaart tokens en tijd.
- **De waarden worden data, geen code.** De agent bouwt het systeem en leest de waarden uit een bestand; Nathan stelt af. Dat past bij Nathans regels "de AI stelt voor, de mens beslist" en "alles moet te pauzeren, aan te passen en over te nemen zijn".
- **Het past bij wat al in de notities staat:** de MANIFEST-skill (één bestand waar alles uit leest) en de getallen-in-plaats-van-bijvoeglijke-naamwoorden uit de papercraft-skill. Een tuningbestand is die ene bron voor gevoel en look.

## Hoe te gebruiken (een lat, nooit namaken)
- **Lat voor elk systeem met gevoel in EL CARTEL** (voertuigfysica, camera, wind, water, licht, HUD-animatie): de afstelbare waarden staan in één JSON-bestand in de repo, het spel leest ze bij het opstarten, en in de ontwikkelmodus is er een paneel dat ze live verandert en terug kan schrijven.
- **Het bestand gaat in git.** Dan zie je in de geschiedenis wie wat veranderde, en kan een keurder twee standen blind naast elkaar zetten.
- **Een vaste test:** het spel start met de waarden uit het bestand, ook als het paneel uit staat (de productiebouw toont geen paneel). Een mutant die het bestand negeert, moet de test laten falen.
- **Keuze tussen de twee:** lil-gui als het klein en snel moet zijn (en three.js-voorbeelden het al gebruiken); Tweakpane als je mappen, grafieken (bijvoorbeeld fps of snelheid) of plugins nodig hebt. Beide MIT.
- Terugschrijven naar het bestand vraagt een klein lokaal eindpunt in de ontwikkelserver, of gewoon een knop "kopieer JSON" die Nathan in het bestand plakt. Dat laatste is het eenvoudigst en heeft geen schrijfrechten nodig.

## Links
- lil-gui: https://github.com/georgealways/lil-gui (docs: https://lil-gui.georgealways.com/)
- Tweakpane: https://github.com/cocopon/tweakpane (state bewaren: https://tweakpane.github.io/docs/misc/)
- Video: https://www.youtube.com/watch?v=VG_HKh-zfOs
- Verwant: [[notities/2026-12-03 MANIFEST skill één klok en manifest]], [[notities/2026-12-03 xikhar papercraft skill meetlus]], [[notities/2026-12-03 Simon Willison vibe game development]], [[notities/2026-12-03 Willison Raccoon Heist]], [[notities/2026-12-03 Claude Code Game Studios rigor-meting]]

## Foto's
Geen.

## Onzeker
- **De video zelf** heb ik niet kunnen bekijken of lezen. Alleen de titel en het kanaal (DesignCourse) zijn bevestigd via YouTube. Of het spel "LaserNuke" heet, of het in twee dagen gemaakt is en hoe zijn editor precies werkt, komt van de kijker en is niet nagekeken. Het spel vond ik niet online.
- **lil-gui:** de licentie staat op GitHub (MIT, LICENSE.md); de releasedatum van de laatste versie kon ik niet zien.
- **Tweakpane:** hoe het object van `exportState()` eruitziet, beschrijven de docs niet. Niet getest.
- **Dat een paneel tokens spaart,** is een redenering, niet gemeten. Een eerlijke proef: dezelfde afstelklus één keer met het paneel en één keer via de agent, en het aantal beurten en de tijd tellen.
