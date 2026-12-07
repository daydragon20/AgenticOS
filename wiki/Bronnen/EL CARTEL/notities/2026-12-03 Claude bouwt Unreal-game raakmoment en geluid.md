---
bron: https://www.youtube.com/watch?v=rAht11qJka0
datum: 2026-12-03
bron-datum: 2026-11-28
thema: gamebouw met agent, gevechten, geluid, kosten
soort: video (gesponsord) + gratis speelbare game
licentie: video standaard YouTube; game Hinomori zonder vermelde licentie, gebouwd met betaalde assets
commercieel: nee voor de game of de assets; de werkwijze is vrij te gebruiken
tags: [el-cartel, bron, youtube]
---

# Hinomori: twee weken, Claude schrijft de code, geluid is het zwakke punt

## Wat het is
Clydiie bouwt in minder dan twee weken een korte samoerai-game in Unreal Engine 5.8. Claude (Fable 5.2 en Opus 5.5) schrijft bijna alle code, bovenop een bestaand gevechtspakket (Combat Fury) en gekochte assets. Drie dingen zijn nuttig:
- **Het raakmoment per aanval laten markeren.** In dat pakket moet iemand bij elke zwaardzwaai aangeven op welk moment het blad raakt. Claudes idee was elke aanval tegen een rij vijanden af te spelen en elke keer te noteren wanneer het blad iets raakte. Volgens de maker was de timing daarna "perfect".
- **Eigen werk laten testen, en niet op zijn woord geloven.** Bijna alles had meerdere pogingen nodig. Bij het wisselen van het skelet zei Claude dat alles goed was, terwijl de armen uitgerekt en het lichaam verdraaid waren; pas de volgende dag was het opgelost. Claude kende ook de beste methode niet tot de maker zijn eigen tutorial-video gaf.
- **Geluid is het zwakke punt.** Claude kan niet horen en raadt welk geluid waarbij hoort. De maker moest elk geluid zelf aanwijzen of afkeuren. Hij noemt geluid en muziek een van de zwakste delen van de game.

Gecontroleerd tegen het transcript: alle drie staan er (regels 44-45, 42-43 en 54-55). Verder: het bos zat op 18 beelden per seconde tot de verlichting werd aangepast, en de baas heeft twee fases. Een betaalde speelhulp (Aura, de sponsor) zou bugs gevonden hebben in het baasgevecht; dat stuk is reclame.

## Waarom waardevol
Het raakmoment is een meting in plaats van een gok: speel elke aanval tegen dummies af en sla op bij welk beeldje de raakzone iets overlapt. Dat is precies "meet zelf en toon de uitkomst". Het valse "alles is goed" bevestigt waarom een blinde keurder nodig blijft. En geluid kan een agent niet beoordelen: dat blijft een mensenoordeel.

## Hoe te gebruiken (een lat, nooit namaken)
- Lat voor gevechten in three.js: een test die elke aanval tegen een rij dummies afspeelt, het raakmoment uit de overlap tussen zwaardzone en vijand afleest en bewaart, met een beeld van dat moment als bewijs. Kies zelf het hoe.
- Lat voor geluid: laat de agent kandidaten zoeken in `C:\Dev\GELUIDBANK` (met `geluidbank.py zoek`), maar laat een mens luisteren voordat een geluid in het spel komt. Controleer de bronnaam, want CLAP kiest soms de verkeerde soort.
- Een agent die zegt dat iets "goed" is, wordt nagelopen met een beeld naast de referentie en niet met zijn eigen melding.

## Links
- Video: https://www.youtube.com/watch?v=rAht11qJka0
- De game (gratis, ongeveer 2,2 GB, download via de Patreon van de maker): https://clydiie.itch.io/hinomori

## Onzeker
- De video is gesponsord door Aura en bevat reclame. De uitspraken over Aura zijn niet gecontroleerd.
- Er is geen code of repo. "Perfecte timing" is het oordeel van de maker en niet gemeten.
- Het is een Unreal-voorbeeld met een betaald gevechtspakket. Het markeren van het raakmoment is daar een hulpmiddel van het pakket; voor three.js is het alleen een idee.
- Kosten: de maker rekent ongeveer 1.800 dollar aan assets tegen volle prijs, waarvan hij veel al bezat en alleen in de aanbieding koopt, plus een abonnement op het hoogste Claude-niveau (zonder bedrag in de video). Dat is niet te vergelijken met een gemeten tokenprijs.
- De game zelf is niet gedownload of gestart.
