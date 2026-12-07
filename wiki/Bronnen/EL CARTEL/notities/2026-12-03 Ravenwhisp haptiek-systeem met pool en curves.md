---
bron: https://ravenwhisp.github.io/Ravenwhisp/blog/haptics-system-deep-dive
datum: 2026-12-03
thema: 8 Vliegen en landen voelt echt
soort: techniek (devlog met codefragmenten)
licentie: onbekend (blog; geen licentie bij de code vermeld)
commercieel: onbekend
tags: [el-cartel, bron]
---

## Wat het is
Een devlog van Ravenwhisp Studios (Anand Ramnarain, 6 mei 2026) over hun trilsysteem voor controllers in een eigen motor met SDL. Gameplay vraagt een effect op naam aan; een kleine laag mengt alle lopende effecten per frame en stuurt het resultaat naar de motoren en triggers.

## Waarom waardevol voor EL CARTEL
- Een concreet ontwerp dat we in de browser kunnen namaken in eigen code: een pool van hooguit 16 effecten; is die vol, dan verdrijft een nieuw effect alleen het zwakste als het zelf een hogere prioriteit heeft, anders valt het weg.
- Vier curves (Punch, Exponential, Sustain, Linear) plus een opbouw (attack), en per frame optellen van links/rechts/triggers, maal een schaal per effect, afgekapt op 0 tot 1. Zo voelt een harde landing anders dan motorgebrom of turbulentie, zonder dat ze elkaar wegdrukken.
- Tijd loopt op ongeschaalde delta (slow motion verandert het trillen niet); pauze stuurt nul maar bewaart de lopende effecten.
- Effecten staan in een JSON-bestand dat bij de eerste start uit standaardwaarden wordt aangemaakt, dus afstellen zonder code te wijzigen. Voorbeeld uit de post: een voetstap van 0,06 s met sterkte 0,25/0,1.

## Hoe te gebruiken
Als ontwerp, niet als code: de licentie is onbekend en de motor is SDL, niet de browser. In EL CARTEL vertaalt het naar een eigen mixer die per frame (of per korte tik) `gamepad.vibrationActuator.playEffect('dual-rumble', ...)` aanroept met de gemengde `strongMagnitude`/`weakMagnitude` en een korte `duration` (zie de notitie over MDN Gamepad vibrationActuator). Voor vliegen: aparte effecten voor motor, turbulentie, touchdown, schade.

## Links
- Post: https://ravenwhisp.github.io/Ravenwhisp/blog/haptics-system-deep-dive
- Studio op GitHub: https://github.com/Ravenwhisp (geen repo van dit systeem gevonden)
- Browser-API: [[2026-12-02 MDN Gamepad vibrationActuator]]

## Onzeker
- De browser-API is veel armer dan SDL: geen aparte waarden per frame, alleen effecten met een duur; vaak opnieuw aanroepen kan afgekapt of vertraagd worden. Niet getest in Chrome, Edge, Firefox of Safari.
- `trigger-rumble` werkt in de browser alleen op sommige controllers en browsers; niet nagekeken welke.
- Geen metingen of spelersoordeel in de post; het is een ontwerpbeschrijving van een (vermoedelijk klein) team.
- De betekenis van het laatste argument (32) bij de SDL-aanroepen wordt in de post niet uitgelegd.
