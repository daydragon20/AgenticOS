---
bron: https://claude.com/resources/guides/the-founders-playbook-building-an-ai-native-startup/idea-stage
aanvulling: onderzoek naar gesimuleerde klanten https://arxiv.org/abs/2510.08338
vondst: https://www.instagram.com/claudeai/reel/DgQVPivho5c/ ; https://www.tiktok.com/@signalservice_/video/7707781677036113185
datum: 2026-12-03
thema: een idee toetsen voor je bouwt
soort: ondernemen
licentie: Anthropic-gids, geen open licentie (alleen lezen); ideeën vrij, tekst niet overnemen; arXiv-paper alleen lezen
commercieel: n.v.t. (les, geen materiaal)
tags: [el-cartel, bron]
---

# Je idee laten aanvallen door Claude (Founders Playbook van Anthropic)

## De les
Een AI volgt de richting die je hem geeft. Vraag je hem je idee te bevestigen, dan vindt hij steun. Laat hem het daarom eerst aanvallen, vraag altijd naar beide kanten, en laat de echte bewijzen van gesprekken met mensen komen, niet van de AI en niet van een prototype.

Het officiële Claude-account verwijst in de reel naar de fasen idee, MVP, lancering en schaal. De gids op claude.com is de echte bron. Van die gids heb ik de ideefase gelezen.

## De stappen (ideefase, in eigen woorden)
1. Maak je hypothese scherp: wie heeft het probleem, hoe vaak, hoe erg, en wat doet die persoon er nu aan?
2. Laat Claude eerst het sterkste argument geven waarom het idee mislukt.
3. Breng concurrenten in kaart: direct, indirect, mogelijke kopers en buren in de markt. Laat Claude per concurrent zeggen waarom die wint.
4. Lees klachten in reviews van concurrenten (app stores, Reddit): los jij er een op?
5. Schat de markt met de voorzichtigste aannames, en laat de zwakste aanname aanduiden.
6. Schrijf je interviewvragen zelf, en laat Claude ze nakijken op sturende of toekomstgerichte vragen.
7. Vraag naar het verleden ("wanneer had je dit probleem het laatst?"), niet naar de toekomst ("zou je dit gebruiken?").
8. Na elke vijf gesprekken: laat Claude het bewijs voor en tegen apart oplijsten. Is de lijst erg scheef, wantrouw hem dan.
9. Vraag naar de drie aannames waar alles op rust, en wat er gebeurt als elk ervan fout is.
10. Bouw dan één ding: alleen de kerninteractie, en test die met vijf mensen uit je doelgroep.

Klaar met deze fase als je drie keer ja kunt zeggen: het probleem is echt en specifiek, de oplossing past bij wat de gesprekken toonden, en er is genoeg signaal om te bouwen.

## Aanvulling: je idee testen op "100 gesimuleerde klanten"
Een TikTok van Signal Service zegt dat Claude je idee kan testen op 100 gesimuleerde klanten met één prompt. Het schermbeeld toont een kaart per koper ("koper 100 van 100", een naam, leeftijd en beroep) met velden voor budget, gewoontes en "zegt nee als". De link in de video leidt naar een quiz ("What's your AI type?"): een verkooptrechter. De prompt zelf heb ik niet gezien.

**Wat het onderzoek zegt.** PyMC Labs en anderen (arXiv 2510.08338, "LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings") testten gesimuleerde klanten op 57 echte enquêtes over verzorgingsproducten met 9.300 menselijke antwoorden:
- Vraag je een model direct om een cijfer van 1 tot 5, dan krijg je onrealistische antwoorden.
- Laat je het model eerst in gewone woorden reageren en zet je die tekst daarna om naar een schaal, dan haalden de gesimuleerde klanten volgens de auteurs ongeveer 90 % van hoe betrouwbaar echte mensen zichzelf herhalen.
- Grenzen: het ging om bestaande soorten producten en om gemiddelden. Of de verscheidenheid echt is of uit de trainingsdata komt, is een open vraag. En niets ervan zegt of iemand echt betaalt.

**De les:** gesimuleerde klanten zijn een oefenronde, geen bewijs. Ze helpen je bezwaren te verzamelen en je interviewvragen te scherpen vóór je met echte mensen praat. Precies wat stap 6 en 7 hierboven vragen.

**Stappen:**
1. Laat Claude een tiental verschillende klanten maken met concrete details: budget, gewoonte, en wanneer ze nee zeggen.
2. Laat elk in gewone woorden reageren op je aanbod. Vraag geen cijfer en geen "zou je kopen?".
3. Tel de **bezwaren**, niet de ja's. Een stapel ja's van een AI zegt niets (zie de notitie over sycofantie).
4. Neem de drie meest genoemde bezwaren mee naar vijf echte gesprekken.
5. Kijk of echte mensen dezelfde bezwaren hebben. Zo niet, dan wist de simulatie het niet.

## Wanneer bruikbaar voor een solo builder van 15
- Meteen, en gratis: stap 2, 8 en 9 kosten alleen een gesprek met Claude. Ze passen bij de website-business (wil een lokale zaak echt een site?) en bij elk app-idee, zoals de Flow State App.
- Stap 7 (vragen naar het verleden) werkt ook bij familie en kennissen, de eerste klanten van een solo builder.
- Gesimuleerde klanten: handig als voorbereiding vóór je een lokale zaak aanspreekt, om te weten welke bezwaren je kunt verwachten (prijs, "ik heb al Facebook", geen tijd). Een betaalde dienst is daarvoor niet nodig; een gewone Claude-chat volstaat.
- Het sluit aan bij Nathans eigen regel "zeg niet zomaar 'je hebt gelijk': toets het eerst". Zie ook de notitie over sycofantie bij EL CARTEL.
- Grens: een prototype is geen bewijs, alleen een hulpmiddel om gesprekken te voeren. Een simulatie evenmin. En: code rond een fout idee ziet er even mooi uit als code rond een goed idee.
- Klanten interviewen en gegevens bewaren: let op de GDPR. Een ouder beslist mee over geld en contracten.

## Wat alleen de bewering van de maker is
- De gids is van Anthropic zelf, en die verkoopt Claude. Dat Claude een idee "even grondig aanvalt als bevestigt", is hun eigen woord.
- De voorbeeldprompts zijn adviezen, geen geteste methode met cijfers.
- De fasen MVP, lancering en schaal heb ik niet gelezen. De gids verwijst naar een MVP-pagina; een aparte schaalfase zag ik niet. De reel zelf gaf geen tekst.
- "Test je idee op 100 klanten" is de bewering van Signal Service, dat er iets mee verkoopt. Hun methode en resultaten zijn niet na te gaan.
- De 90 % uit het paper is de eigen meting van de auteurs (PyMC Labs bouwt zelf zulke tools), op verzorgingsproducten. Het volledige paper heb ik niet gelezen, alleen de samenvatting en persstukken.

## Links
- Ideefase: https://claude.com/resources/guides/the-founders-playbook-building-an-ai-native-startup/idea-stage
- MVP-fase: https://claude.com/resources/guides/the-founders-playbook-building-an-ai-native-startup/mvp-stage
- Reel: https://www.instagram.com/claudeai/reel/DgQVPivho5c/
- Paper gesimuleerde klanten: https://arxiv.org/abs/2510.08338
- TikTok Signal Service: https://www.tiktok.com/@signalservice_/video/7707781677036113185
- Verwant: [[notities/2026-12-03 Wachtlijst voor bouwen, playbook Searchable]], [[notities/2026-12-03 Eerste gebruikers uit je eigen netwerk (Ben Cera)]], [[Bronnen/EL CARTEL/notities/2026-12-03 Niet je ja-knikker, sycofantie bij agents]]

## Foto's
![[kijkers/beelden/tt-7707781677036113185-1.jpg]]
