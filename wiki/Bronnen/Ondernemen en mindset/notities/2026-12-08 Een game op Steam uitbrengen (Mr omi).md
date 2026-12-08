---
bron: https://www.youtube.com/watch?v=r2z01arn2aE
datum: 2026-12-08
thema: een game uitbrengen en verkopen (Steam)
soort: ondernemen
licentie: YouTube-video, auteursrecht bij de maker (alleen samengevat). Regels en cijfers zijn nagekeken bij Valve en bij derden
commercieel: n.v.t. (het zijn regels, cijfers en stappen)
tags: [ondernemen, bron]
---

# Een game met Claude Code op Steam uitbrengen (Mr omi)

## De les
Een game bouwen is niet hetzelfde als een game uitbrengen. Steam is een bedrijf met papierwerk, wachttijden en regels, en de grootste moeilijkheid is niet het bouwen maar gezien worden. De video is van Mr omi ("How to Make a Game With Claude Code and Publish It on Steam", volledige werkwijze). Ik kon de video niet openen (de pagina gaf alleen de titel), dus onderstaande beweringen komen uit de melding. Ik heb ze bij Valve en bij onafhankelijke bronnen nagekeken.

## Wat ik kon nakijken
Bij Valve zelf (Steamworks-documentatie, 8-12-2026):
- **$100 per game**, niet terugbetaalbaar, behalve dat het wordt verrekend zodra de game minstens **$1.000 aangepaste brutoomzet** heeft op Steam. Klopt. Het geldt per game, niet per ontwikkelaar. Alleen iemand met beheerrechten op een Steamworks-account kan betalen.
- **Papierwerk**: je tekent digitaal de geheimhoudingsovereenkomst en de distributieovereenkomst, en geeft identiteit, bankgegevens en een belastingformulier. De naam op de bankrekening moet gelijk zijn aan je wettelijke naam. Een belastingformulier voor een land met verdrag is een W-8BEN-achtig formulier.
- **Wachttijden**: de video zegt "30 dagen". Valve zegt iets anders en ingewikkelder: de controle van identiteit, bank en belasting duurt volgens de Steam Direct-pagina ongeveer 15 tot 30 dagen (de FAQ zegt 2 tot 7 werkdagen voor de belastinggegevens), en daarnaast geldt voor de eerste games een **wachttijd van 21 dagen** tussen betalen en uitbrengen. De "30 dagen" van de video is dus vooral de controlefase, en ze klopt halfweg.
- **Coming-soon-pagina minstens twee weken** zichtbaar voor de release. Klopt (Valve: "at least two weeks").
- Controle van store page en build duurt ongeveer 1 tot 5 dagen.
- **AI-melding**: de vragenlijst (content survey) vraagt je te beschrijven of je game AI gebruikte tijdens de bouw of in het product. Het zwaartepunt ligt op wat de speler te zien, horen of lezen krijgt: beeld, geluid, verhaal, vertaling. Valve zegt dat het de uitkomst beoordeelt zoals elke andere inhoud. Volgens nieuwsberichten van januari 2026 zijn hulpmiddelen die het ontwikkelen sneller maken (zoals een codeerassistent) vrijgesteld; de vragenlijst zelf zegt: "efficiency gains … is not the focus of this section". Een melding geeft geen vrijbrief: de inhoudsregels gelden altijd. De video noemt het "verplicht": de vragenlijst invullen is verplicht; of je iets moet melden hangt af van wat er in het spel zit.

Cijfers uit de video, bij derden nagekeken:
- **21.000+ games in 2026**: een telling (3 november) geeft 25.988 uitgebrachte games dit jaar. Past.
- **1 op 3 met AI-melding**: een analyse van ongeveer 53.600 uitgaven vond 30,8 % tot juli 2026; een andere telling geeft 40,1 % tot begin november en 49,9 % voor oktober alleen. "1 op 3" klopt voor het midden van het jaar en is nu te laag. Het zijn onafhankelijke tellingen van winkelgegevens, geen officiële Valve-census, en ze meten wat ontwikkelaars melden, niet al het AI-gebruik. Bij kleine games is de melding veel vaker (47 % bij titels met minder dan 10 beoordelingen).
- **"Top 1 % pakt 94 %"**: niet bevestigd. Twee studies geven voor betaalde games ongeveer **84,5 %** voor de top 1 %. De 94 % ligt dichter bij het cijfer voor de top 5 % (96,9 %) of top 10 % (98,8 %). Een mogelijke verwarring; ik heb de oorsprong niet gevonden.
- **5.000 tot 7.000 wishlists**: 7.000 wordt veel genoemd als doel om in de lijst "Popular Upcoming" te komen (Chris Zukowski en derden), maar ik vond geen bevestiging van Valve of van Zukowski zelf. Andere bronnen geven 5.000 als laagste niveau. Valve zegt dat er geen minimum aantal wishlists is. De Video Game Insights-data noemt 100.000 als drempel die een lancering echt verandert.

## De stappen (in eigen woorden)
1. Bouw eerst iets klein dat af is; speel het zelf en laat anderen het spelen.
2. Zet vroeg een store page online (minstens twee weken vóór release, beter maanden), met één duidelijke zin, goede beelden en een trailer, en verzamel wishlists.
3. Doe het papierwerk op tijd: de controle van identiteit, bank en belasting kan weken duren, en de 21 dagen tellen vanaf de betaling.
4. Vul de AI-vragenlijst eerlijk in: noteer tijdens het bouwen welk beeld, geluid of welke tekst uit AI komt.
5. Upload de build, wacht op controle (1 tot 5 dagen) en plan de release.
6. Meet daarna wat er gebeurt: wishlists, verkoop, terugkomende spelers.

## Wanneer bruikbaar voor een solo builder van 15
- **Leeftijd is een poort, en ik heb geen officieel minimum gevonden.** Steamworks noemt geen leeftijdsgrens voor ontwikkelaars (het Steam-abonnement zelf vraagt minstens 13). Praktisch heb je een volwassene nodig: je tekent contracten (geheimhouding en distributie), je hebt een bankrekening op je wettelijke naam, een belastingformulier en identiteitscontrole. Naar Belgisch recht kan een minderjarige in principe geen geldig contract sluiten; dat heb ik niet juridisch nagekeken. Dit beslist Nathan met zijn ouders, geen agent. Mensen beslissen over geld, accounts en juridische zaken. Wie zou het account en de rekening op zijn naam hebben, en wie krijgt de omzet en de belasting? Eerst die vraag, dan pas de $100.
- **Eerst gratis en zonder contracten**: een webversie van EL CARTEL op itch.io of een eigen site, met retentie en speelduur gemeten (zie [[notities/2026-12-04 Wat een solo-game met 1 miljoen downloads opbracht (Endurance)]]).
- **EL CARTEL is een browsergame.** Steam levert programma's uit via SteamPipe; een webgame moet dus in een eigen venster verpakt worden (bijvoorbeeld met Electron). Of dat met WebGPU goed werkt, heb ik niet nagekeken. Steam is ook niet de enige weg: het eerste bezoek aan de site kost niets, een Steam-release kost minstens $100, weken papierwerk en een ouder.
- **Verwachting**: de mediaan van een betaalde game in 2026 is volgens één rapport ongeveer $1.700 bruto, en de top 1 % pakt ongeveer 85 % van alle omzet. Bouw voor het leren en voor het bereik, niet voor een snel inkomen.
- **AI en EL CARTEL**: Claude Code als codeerhulp hoeft volgens de regels van januari 2026 niet gemeld; AI-gemaakt beeld, geluid of tekst in het spel wel. Houd dat bij, ook voor de eigen regel dat AI-afbeeldingen alleen met reden in een spel horen.

## Wat alleen de bewering van de maker is
- Alle beweringen over wat in de video werkt (de volledige werkwijze, de tijd en kosten, wat Claude Code zelf deed): niet gecontroleerd, video niet bekeken.
- De "30 dagen" (zie hierboven: halfweg juist) en de "94 %" (niet bevestigd).
- Dat de 5.000 tot 7.000 wishlists "genoeg" zijn: een veelgenoemde richtlijn zonder primaire bron.

## Links
- Video: https://www.youtube.com/watch?v=r2z01arn2aE
- Steam Direct (stappen en tijden): https://partner.steamgames.com/steamdirect
- Kosten en terugbetaling: https://partner.steamgames.com/doc/gettingstarted/appfee
- Onboarding: https://partner.steamgames.com/doc/gettingstarted/onboarding
- Content survey (AI-melding): https://partner.steamgames.com/doc/gettingstarted/contentsurvey
- Verwant: [[notities/2026-12-03 Resultaat verkopen en ondernemen onder 18 (Iman Gadzhi)]], [[notities/2026-12-04 Het personage is het bezit (AI-personagekanaal)]]

## Foto's
Geen.

## Onzeker
- De video zelf is niet bekeken (alleen de titel gelezen). Kanaalnaam, datum en beschrijving niet kunnen controleren.
- De AI-tellingen komen van nieuwssites en analyses van derden, niet van Valve; de bronnen verschillen in methode (30,8 %, 40,1 %, 49,9 %).
- De regels van Valve kunnen veranderen: lees de Steamworks-pagina's opnieuw vlak voor een echte aanmelding. De wachttijd van 21 dagen geldt "voor de eerste titels"; hoeveel titels precies, staat niet op de pagina.
- De bewering over minderjarigen is geen juridisch advies. Of Valve een ontwikkelaar van 15 weigert of via een ouder toelaat, heb ik niet kunnen vaststellen.
- Of Electron-verpakking van een WebGPU-game bij Steam goed werkt, is niet getest.
