---
bron: https://dataprotectionauthority.be/publications/cookie-checklist.pdf ; https://eur-lex.europa.eu/eli/reg/2016/679/oj ; https://eur-lex.europa.eu/eli/dir/2023/2673/oj
vondst: https://www.tiktok.com/@jesseeisenbart/video/7693284936639450375 ("Vibecoded app checklist")
datum: 2026-12-04
thema: werken met AI-agents (een app die naar buiten gaat: privacy en abonnementen)
soort: werkwijze (keurlijst), getoetst aan Belgische en Europese regels
licentie: wetteksten en richtsnoeren zijn openbaar; de TikTok alleen als aanleiding
commercieel: n.v.t. (regels, geen code)
tags: [el-cartel, bron]
---

# Keurlijst: privacy en abonnementen voor een app die een agent bouwde

## Wat het is
Een TikTok van Jesse Eisenbart geeft een checklist voor wie een app "vibecodet" en ze uitbrengt. Volgens de kijker: een cookiebanner waar je ook kunt weigeren, trackers pas na toestemming, gebruikers hun gegevens laten downloaden en verwijderen, online kunnen opzeggen, en een verlenging vooraf tonen. Ik heb elk punt naast de regels gelegd die voor Nathan in België gelden:

| Punt uit de video | Wat de regel in België en de EU zegt | Bron |
|---|---|---|
| Weigeren in de cookiebanner | Geen knop "alles aanvaarden" zonder een knop "alles weigeren" op **dezelfde laag**. Een knop "instellingen" naast "alles aanvaarden" is niet genoeg. Verder surfen geldt niet als toestemming. Toestemming intrekken moet even makkelijk zijn als ze geven. | Cookie-checklist van de Gegevensbeschermingsautoriteit (GBA); GBA-beslissingen 103/2022 en 22/2024 |
| Trackers pas na toestemming | Niet strikt noodzakelijke cookies en trackers (analytics, advertenties) pas plaatsen na een duidelijke ja. Strikt noodzakelijke (inloggen, winkelmandje) mogen zonder. | GBA-checklist (ePrivacy-regel) |
| Gegevens downloaden | Recht op inzage met een kopie (AVG art. 15) en op overdraagbaarheid in een gangbaar, machineleesbaar formaat (art. 20) | AVG (GDPR) |
| Gegevens laten verwijderen | Recht op gegevenswissing (art. 17) | AVG |
| Online opzeggen | **Gedeeltelijk.** Sinds 19 juni 2026 moet een online verkoper in de EU een elektronische **herroepingsfunctie** hebben (een knop om binnen de wettelijke bedenktijd van een aankoop af te zien). Dat is iets anders dan een lopend abonnement opzeggen. Een algemene Belgische plicht om online te kunnen opzeggen vond ik niet. | Richtlijn (EU) 2023/2673, nieuw artikel 11a van de richtlijn consumentenrechten |
| Verlenging vooraf tonen | **Ja, in België en binnenkort verplicht:** bij stilzwijgende verlenging van een consumentencontract moet je de klant ten laatste 15 dagen voor de laatste dag waarop hij nog kan weigeren verwittigen, per brief, e-mail of sms. Volgens advocatenkantoren is dit de wet van 20 april 2026, van toepassing vanaf 1 mei 2027. | VRT NWS (22 juli 2025, minister Beenders); Cygnus Advocaten en Monard Law via legalnews.be |

## Waarom waardevol
- Nathan bouwt apps met agents (Flow State, de studie-app, sites voor de website-business) en wil ze eerst zelf gebruiken en dan aan anderen geven. Een agent bouwt standaard snel een banner met alleen "OK" en zet analytics meteen aan. Dat zijn precies de twee dingen die de GBA beboet.
- De lijst is concreet genoeg om te **testen**, niet alleen te lezen. Dat past bij Nathans regel "klaar is bewijs" en bij "wat naar buiten gaat, is een droogloop tot een poort opengaat".
- De video komt waarschijnlijk uit de Amerikaanse context. Twee punten zijn in België anders: "online opzeggen" is hier geen algemene plicht (wel de EU-herroepingsknop), en "verlenging vooraf tonen" wordt hier strenger dan in de meeste landen.

## Hoe te gebruiken (een lat, nooit namaken)
Een poort voor elke app of site van Nathan die naar buiten gaat, met een test per punt (bijvoorbeeld met Playwright):
1. **Geen tracker voor toestemming:** laad de pagina in een vers profiel en kijk in het netwerklog. Geen enkel verzoek naar een analytics- of advertentiedomein vóór de klik op "aanvaarden". Mutant: zet het analyticsscript zonder toestemmingscheck, en de test moet rood worden.
2. **Weigeren op de eerste laag:** de banner heeft "alles weigeren" naast "alles aanvaarden", even groot en even zichtbaar. Na weigeren nog steeds nul trackers.
3. **Intrekken:** er is een vaste link (bijvoorbeeld in de footer) om de keuze te wijzigen.
4. **Export:** een ingelogde testgebruiker kan al zijn gegevens downloaden als JSON of CSV, en het bestand bevat alles wat de databank over hem weet.
5. **Wissen:** na "account verwijderen" staat er niets meer van die gebruiker in de databank (back-ups apart melden in het privacybeleid).
6. **Als er ooit betaald wordt:** bij een abonnement met automatische verlenging gaat er 15 dagen voor de opzegdatum een bericht uit, met een test die de datum nabootst; en bij online verkoop een herroepingsknop. Geld en contracten zijn een poort voor Nathan.

## Links
- GBA cookie-checklist (PDF): https://dataprotectionauthority.be/publications/cookie-checklist.pdf
- GBA-beslissing 103/2022: https://www.dataprotectionauthority.be/publications/beslissing-ten-gronde-nr.-103-2022.pdf
- GBA-beslissing 22/2024: https://dataprotectionauthority.be/publications/beslissing-ten-gronde-nr.-22-2024.pdf
- AVG (GDPR): https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Richtlijn 2023/2673 (herroepingsfunctie): https://eur-lex.europa.eu/eli/dir/2023/2673/oj ; uitleg: https://www.hoganlovells.com/en/publications/eu-consumer-protection-law-update-new-mandatory-withdrawal-button-what-online-traders-need-to-know
- Stilzwijgende verlenging: https://www.vrt.be/vrtnws/nl/2025/07/22/stilzwijgende-verlenging/ ; https://legalnews.be/handel-consument/stilzwijgende-verlenging-van-consumentencontracten-binnenkort-niet-meer-zo-stil-cygnus-advocaten/ ; https://legalnews.be/bouw-vastgoed/nieuwe-informatieplicht-bij-stilzwijgende-verlenging-treft-ook-vastgoedbemiddeling-monard-law/
- TikTok: https://www.tiktok.com/@jesseeisenbart/video/7693284936639450375
- Verwant: [[notities/2026-12-03 OpenSEO en Chatwoot voor de website-business]], [[notities/2026-12-03 Claude Security plugin]], [[notities/2026-12-03 Rage Quit Test opslaan en herladen]]

## Foto's
Geen (er was geen beeld van deze video).

## Onzeker
- **Ik ben geen jurist.** Dit is een keurlijst om te testen, geen juridisch advies. Wat Nathan als minderjarige zelf mag verkopen of afsluiten, en wie dan de verkoper is, is een vraag voor Nathan en zijn ouders.
- **GBA-checklist:** het PDF-bestand was niet leesbaar voor mijn hulpmiddel. De zin over de knop op dezelfde laag komt uit een letterlijk zoekresultaat uit dat document, en de beslissingen uit zoeksamenvattingen. De GBA zegt zelf dat de checklist een hulpmiddel is, geen volledige lijst.
- **Verlenging:** de datum 1 mei 2027 en de wet van 20 april 2026 komen van advocatenkantoren, niet uit het Belgisch Staatsblad zelf. De VRT-bron is van juli 2025, toen de wet nog niet gestemd was.
- **Herroepingsfunctie:** of de Belgische omzetting al van kracht is, heb ik niet apart nagekeken (sommige landen waren later). Voor digitale inhoud en diensten gelden uitzonderingen op het herroepingsrecht; welke, heb ik niet uitgezocht.
- **De TikTok** heb ik niet kunnen bekijken; de punten komen van de kijker. Ik weet niet welk land de maker bedoelt.
