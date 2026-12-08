---
bron: https://github.com/storytold/craft-anything
melding: https://www.tiktok.com/@maxbraeunlich/video/7715868840608976167
datum: 2026-12-08
thema: 6 AI-agents die games bouwen (de keurlus)
soort: tool en werkwijze (Rust-programma dat een agent laat bouwen en het resultaat met het origineel vergelijkt)
licentie: MIT of Apache-2.0 naar keuze (volgens de README; de licentiedetector van GitHub toont alleen Apache-2.0). De naam en logo's van ArtCraft vallen er niet onder
commercieel: ja voor de code; wat je ermee nabouwt is een eigen auteursrechtvraag
tags: [el-cartel, bron]
---

# Craft Anything: de lus Bestuderen, Bouwen, Controleren, Klaar

## Wat het is
Een open-source programma in Rust (desktopapp, opdrachtregel en MCP-server) dat een website, app of game bestudeert, een codeeragent (eerst Claude Code, met je eigen ingelogde `claude`) een nieuwe versie laat bouwen en dat resultaat daarna met het origineel vergelijkt. De lus heet Bestuderen, Bouwen, Controleren, Klaar. Websites worden op drie schermbreedtes vergeleken; spellen moeten een eigen zelftest halen.

De TikTok van @maxbraeunlich (Frankfurt) zegt "35.000 GitHub-sterren" en "pixel voor pixel vergelijken". Nagekeken:
- **De repo bestaat** onder die naam: `storytold/craft-anything`. Ze had op 8-12 ongeveer 50.000 sterren, 9.900 forks, 358 open issues en 232 open pull requests. Een recensent (andrew.ooo, 8-11) telde 21.635 sterren en op 6-12 49.293. Het getal groeit dus erg snel; "35.000" past tussen die twee. Hoe echt zo'n groei is, kan ik niet beoordelen.
- **"Pixel voor pixel" is te mooi.** De README noemt de methode niet. Volgens de recensies meet ze de gelijkenis als mengsel van indeling (gemiddelde kleuren in tegels van 16 pixels) en detail (SSIM, een maat voor helderheidsstructuur). Dat is een gelijkenisscore, geen pixelvergelijking.
- Status volgens de repo zelf: "early alpha". Laatste stabiele release v0.6.1 van 12-11-2026, nachtelijke builds tot 5-12. Vereist Rust 1.97 of nieuwer en een ingelogde agent.

## Waarom waardevol voor EL CARTEL
Niet als kloontool: wij maken geen kopie van andermans spel. Waardevol is wat een onafhankelijke test over de keuring ontdekte (wavect.io, een jonge blogpost; ze draaide de lus zelf niet, alleen de vergelijker en een broncodelezing):
- Een pagina waarvan de knop niets deed (de klikafhandeling was weggehaald) kreeg **100 % indeling en 100,00 % detail** op alle drie de breedtes. Een verkeerde prijs scoorde 99,80 % en een ontbrekende prijskaart 94,32 %, allebei boven de standaarddrempel van 90. De vergelijker klikt nooit.
- Een aparte klikcontrole met Playwright liet de kapotte knop wel falen.
- De lus kan volgens de schrijver op "Klaar" komen nadat de limiet aan rondes is bereikt, ook als de laatste controle nog mislukte claims of onopgeloste onbekenden had.

Dit bevestigt twee regels die we al hebben: een beeldscore bewijst uiterlijk en geen werking, en "klaar" is een bewijs en geen melding. Het is een concrete, gemeten reden om bij EL CARTEL een beeldmeting altijd naast een speeltest te zetten.

## Hoe te gebruiken (een lat, nooit namaken)
- **Niet installeren.** Het draait de afhankelijkheden van een project (npm-installatiescripts lopen standaard) en "clean room" is volgens de README een beleid van het programma en geen beveiligde omgeving. Bovendien staat Auto-modus standaard aan.
- Neem het patroon over voor de eigen keurlus: vaste kijkbreedtes, een gelijkenisscore als eerste zeef, daarna harde controles die écht iets doen (klikken, besturen, opslaan en herladen) met exacte tekst en uitkomsten, en een klaar-melding die pas telt als de laatste ronde zonder open punten is.
- De referentie is bij ons een eigen lat (het Ocotillo-huis, een foto van een echt eiland of een eigen screenshot van de vorige versie), geen ander spel. Daarmee past dit naast de bestaande beeldmaten: [[notities/2026-12-03 SceneProof beeld naast referentie met feiten]], [[notities/2026-12-04 NVIDIA FLIP perceptuele beeldfout]], [[notities/2026-12-04 DreamSim semantische beeldgelijkenis]] en [[notities/2026-12-03 xikhar papercraft skill meetlus]]. Voor de speeltest: [[notities/2026-12-03 paprika3d three.js MCP en speeltest]] en [[notities/2026-12-03 Claude of Duty harnas en eerlijke keuring]].
- Een spel of site van een ander nabouwen met zo'n tool is een kwestie van auteursrecht en handelsmerk. De README zegt zelf: alleen op software die je bezit of mag onderzoeken, en geen logo's, foto's of tekst overnemen zonder toestemming. Bij EL CARTEL dus niet doen.
- Verwant: [[rea-reverse-engineer-anything]] (REA stopt bij onderzoek; Craft Anything voegt bouwen en vergelijken toe).

## Links
- Repo: https://github.com/storytold/craft-anything
- Releases: https://github.com/storytold/craft-anything/releases
- Onafhankelijke test van de vergelijker: https://wavect.io/blog/craft-anything-website-rebuild-verification/
- Recensie (8-11-2026): https://andrew.ooo/posts/craft-anything-review-rust-reverse-engineering-ai-rebuild/
- TikTok: https://www.tiktok.com/@maxbraeunlich/video/7715868840608976167

## Foto's
![[kijkers/beelden/tt-7715868840608976167-1.jpg]]

## Onzeker
- De video zelf heb ik niet bekeken. De foto toont de invoer "Recreate this website" met "Built by Automatic (Claude Code)" en de tekst "35.000 GitHub-sterren".
- De wavect-test draaide v0.3.0 voor de screenshots en las de broncode van v0.6.0 en v0.6.1; de volledige bouwlus werd niet gedraaid. Ik heb de test niet herhaald. De "Klaar"-bewering komt uit hun broncodelezing.
- De exacte beeldmaat staat niet in de README; ik volg de recensies.
- Een issue in de repo (nummer 21) meldt dat Claude een bepaald spel (Titanfall 2) weigerde na te bouwen. Dat bewijst geen algemeen verbod; niet zelf nagekeken.
- Sterretelling kan snel veranderen en zegt niets over kwaliteit. Ik heb niets uitgevoerd.
