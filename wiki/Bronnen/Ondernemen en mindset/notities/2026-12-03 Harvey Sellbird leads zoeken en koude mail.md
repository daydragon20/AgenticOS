---
bron: https://github.com/ethanplusai/sellbird (de repo heette eerst harvey; https://github.com/ethanplusai/harvey verwijst ernaar)
melding: https://www.tiktok.com/@jackroberts____/video/7701766152866860321
datum: 2026-12-03
thema: leads zoeken en koude e-mail met een agent (voor Nathans website-business)
soort: ondernemen (open-source outreach-agent), met juridische kanttekeningen voor België
licentie: AGPL-3.0 (releases tot 0.3.x waren MIT)
commercieel: ja als je de AGPL-regels volgt (bij een dienst voor anderen moet de broncode van wijzigingen beschikbaar zijn)
tags: [ondernemen, bron]
---

# Harvey, nu Sellbird: een agent die bedrijven zoekt en koude mails schrijft

## De les
Een agent kan het hele zoekwerk voor klanten doen (bedrijf vinden, eigenaar vinden, adres controleren, persoonlijke mail schrijven, antwoorden lezen), zolang er een mens tussen zit die elke mail goedkeurt. Het sterke ontwerp is de poort, niet de automatisering.

## Wat het is (gecontroleerd op 3 december)
- Harvey is hernoemd naar **Sellbird** (ethanplusai/sellbird, ongeveer 8.000 sterren, laatste push op 3 december, AGPL-3.0). De releases tot 0.3.x waren MIT.
- Het draait op de eigen pc en gebruikt een Claude- of ChatGPT-abonnement in plaats van een API-sleutel.
- **Werkwijze volgens de README:** bedrijven zoeken via OpenStreetMap (gratis) of een betaalde bron met de kosten vooraf; kopen-signalen van de bedrijfssite lezen; maximaal twee personen per bedrijf (eigenaar of manager) van de eigen pagina's van het bedrijf; het e-mailpatroon leren en elk adres markeren (geverifieerd, riskant, gok, ongeldig); een korte reeks mails schrijven; verzenden via Gmail, Microsoft 365 of SMTP binnen een dagquotum en kantooruren; antwoorden lezen en opzeggen meteen respecteren.
- **De poorten:** standaard wacht elke mail in een postvak "Outbox" op goedkeuring. Een controle vóór verzending zonder model weigert oningevulde velden, verboden zinnen, te lange mails, extra links en onbezorgbare adressen. Autopilot is een keuze en houdt mails met links naar domeinen die je niet bezit toch tegen. `sellbird sending pause` stopt alles.

## De stappen (zoals Nathan ze zou doen, nog niets uitgevoerd)
1. Eerst beslissen of dit past: wie is de klant (bedrijven met een eigen site die een nieuwe nodig hebben) en wat kan Nathan echt leveren, bij voorkeur eerst voor een proefklant uit zijn eigen omgeving.
2. De README en het hoofdstuk "Legal and deliverability" lezen. Niet installeren.
3. Alleen als de juridische punten hieronder zijn uitgezocht (wetgeving, eigen regels, leeftijd, AGPL), een droogloop doen met een eigen testadres.
4. Daarna een klein aantal, met de hand goedgekeurde mails, van een eigen zakelijk adres, nooit van Nathans persoonlijke account.

## Wanneer bruikbaar voor een solo builder van 15
**Nu niet.** Redenen:
- **Belgische regels voor mail aan bedrijven.** Het Wetboek van economisch recht (art. XII.13) eist voorafgaande toestemming voor reclame per e-mail. De Gegevensbeschermingsautoriteit citeert dat artikel in advies 120/2023. Uitzonderingen volgens een secundaire bron (Claeys & Engels, 2019): bestaande klanten en onpersoonlijke adressen van rechtspersonen zoals info@. Een mail naar de naam van een eigenaar is een persoonsgegeven en valt waarschijnlijk niet onder die uitzondering. Ik heb de wettekst en de FOD-pagina niet kunnen lezen; het is niet bevestigd. Vraag een volwassene of een jurist, of lees de checklist en aanbeveling 01/2025 van de Gegevensbeschermingsautoriteit.
- **Nathans eigen regels:** "geen persoonsgegevens massaal verzamelen", "agents draaien niet op Nathans persoonlijke accounts", "wat naar buiten gaat is een droogloop tot een poort opengaat". Sellbird zoekt namen en adressen van mensen bij bedrijven en mailt vanuit een eigen mailbox.
- **Leeftijd:** zelfstandig ondernemen als minderjarige heeft eigen regels (ouders, toestemming). Dat is hier niet uitgezocht.
- **AGPL:** wie het aanpast en als dienst voor anderen draait, moet de broncode van de wijzigingen delen.

## Wat alleen de bewering van de maker is
- "Draait op je Claude- of ChatGPT-plan": of een extern programma een abonnement mag gebruiken volgens de voorwaarden van Anthropic en OpenAI, is niet nagegaan.
- Dat de gevonden adressen "geverifieerd" zijn en de mails goed zijn, is niet getest. Het aantal antwoorden en klanten dat het oplevert, staat nergens.
- De TikTok (jackroberts____) kon ik niet laden; wat hij belooft, weet ik niet.
- De "Legal and deliverability"-gids is niet gelezen. De README bevat affiliate-links van de maker (TrulyInbox).

## Nuttig zonder installeren
Het ontwerp is een lat voor Nathans eigen n8n-automatisaties: een Outbox met goedkeuring als standaard, een controle zonder model vóór het verzenden, opzeggen meteen verwerken, een noodstop (`sending pause`) en een dagquotum.

## Links
- Repo: https://github.com/ethanplusai/sellbird
- GitHub-gegevens: https://api.github.com/repos/ethanplusai/harvey
- TikTok: https://www.tiktok.com/@jackroberts____/video/7701766152866860321
- Gegevensbeschermingsautoriteit, advies 120/2023: https://dataprotectionauthority.be/publications/advies-nr.-120-2023.pdf
- Gegevensbeschermingsautoriteit, checklist direct marketing: https://autoriteprotectiondonnees.be/publications/checklist-direct-marketing.pdf
- Claeys & Engels over toestemming voor direct marketing: https://legalnews.be/handel-consument/toestemming-voor-elektronische-direct-marketing-claeys-engels/
