---
bron: https://www.tiktok.com/@oddblockstudios/video/7713034999129296142
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: testidee (TikTok-prompt) met gangbare praktijk erachter (Roblox-docs, Chrome Page Lifecycle)
licentie: video alle rechten voorbehouden; het idee is vrij; Roblox- en Chrome-docs alleen lezen
commercieel: niet van toepassing (idee, geen materiaal)
tags: [el-cartel, bron]
---

## Wat het is
Oddblock Studios (Roblox-ontwikkelaars) stelt een "Rage Quit Test" voor: een agent (in de video Sonnet) verlaat de game op de slechtste momenten, midden in een aankoop, bij het openen van een kist of net na een beloning, verbindt opnieuw en controleert of er staat verloren of dubbel is, en repareert dat. Het idee zelf is niet nieuw: het is een fouten-injectietest op opslaan en herladen. Het nieuwe is dat een agent het systematisch doet.

## Waarom waardevol voor EL CARTEL
- De gangbare praktijk erachter is goed gedocumenteerd. Roblox laat een aankoop pas als afgerond gelden als de spelerdata echt opgeslagen is (anders "NotProcessedYet", later opnieuw), met een sessielock zodat maar één server tegelijk de data vasthoudt, en een autosave om de 180 seconden als vangnet.
- Voor een browsergame zegt Chrome (Page Lifecycle, bijgewerkt oktober 2026): behandel "hidden" (`visibilitychange`) als het waarschijnlijke einde van de sessie en sla daar op, gebruik `pagehide` en nooit `unload`, en vertrouw niet op `beforeunload`; op mobiel is sluiten vaak niet te detecteren, en een weggegooide tab krijgt geen event.
- Bij bestanden geldt: schrijf naar een tijdelijk bestand en vervang pas daarna (bij IndexedDB: één transactie), zodat een onderbreking altijd de oude of de nieuwe toestand achterlaat, nooit half.
- Dat maakt een harde, meetbare test mogelijk: het past bij Nathans regel "test de echte weg door de draaiende app".

## Hoe te gebruiken
Als testidee en lat, niet als code. Voor EL CARTEL: een Playwright-scenario dat de pagina hard sluit of de context weggooit op de lastige momenten (net na het kopen van een boot of brandstof, midden in een vlucht, tijdens een levering, net na een beloning), opnieuw laadt, en een invariant controleert: geld plus bezit is gelijk aan voor of na de handeling, nooit half en nooit dubbel. Als mutant: een versie die pas opslaat bij `beforeunload` moet deze test laten falen. De scenario's horen in de achtergehouden set van de keurder, niet alleen bij de bouwer.

## Links
- TikTok: https://www.tiktok.com/@oddblockstudios/video/7713034999129296142
- Roblox, spelerdata en aankopen: https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing
- Chrome Page Lifecycle API: https://developer.chrome.com/docs/web-platform/page-lifecycle-api
- Voorbeeld van een half weggeschreven save in Unity: https://discussions.unity.com/t/save-on-suspend-can-catastrophically-fail/674180
- Verwant, al in de notities: threejs-game-skills (Playwright-tests en testhooks), Watch Dogs 2 onderbreekbare missiescenes

## Foto's
![[kijkers/beelden/tt-7713034999129296142-1.jpg]]

## Onzeker
- De TikTok kon ik niet openen (alleen een lege pagina); de inhoud komt uit de melding en de screenshot. De exacte prompt ken ik niet.
- Er is geen meting dat de agent-aanpak bugs vond; het is één maker zijn tip.
- Ik weet niet of EL CARTEL al een opslagsysteem heeft, en waar het opslaat (localStorage, IndexedDB of een server). Dat bepaalt welke onderbrekingen er echt toe doen.
- Roblox werkt met servers en receipts; in een browsergame zonder server is de vergelijking maar half: daar gaat het vooral om lokaal atomair opslaan en het juiste moment.
