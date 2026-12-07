---
bron: claude-code
datum: 2026-08-26
titel: "Lees NIEUWE_CHAT_PROMPT_AUTONOOM.txt en phase0/DAGRAPPORT.md en volg z"
beurten: 610
id: 54805aeb
project: C--Dev-ECLIPSE-GDD
tags: [gesprek, claude-code]
samenvatting: "Lange autonome ECLIPSE-bouwlus (610 beurten): leest nieuwe-chat-prompt en dagrapport, werkt backlog af."
---

# Autonome ECLIPSE-bouwlus: grond van het aankomstframe (S-121)

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Lange autonome ECLIPSE-bouwlus (610 beurten): leest nieuwe-chat-prompt en dagrapport, werkt backlog af.

## Kern
- Nathan liet Claude de nieuwe-chat-prompt en het dagrapport volgen en zonder tussenvragen de backlog afwerken ("ik stuur niet, meld alleen wat af is").
- Een stop-hook hield de lus draaiende; Claude moest nooit op de owner wachten en pas stoppen op 90% van de gebruikslimiet.
- Hoofdresultaat: S-121, de open P1 (de grond van het aankomstframe), is opgelost, bewezen met twee onafhankelijke renders.
- Onderweg vond Claude twee nieuwe problemen: de zes personages in de briefing zijn dezelfde figuur (S-122) en de ondertitel brak met weesregels af (S-123, opgelost).

## Uitgewerkt
- **Oorzaak S-121:** `M_EclipseToon` bakt zijn drie celtinten vóór de albedo erbij komt. Op vlakke grond (één normaal, één tint) kon getekende structuur dus nooit meer worden dan een rimpel. Dat verklaarde ook waarom vier tegelrondes van 25-08 telkens `3,44 -> 3,44 %` gaven.
- **Eerste poging afgekeurd op het beeld:** 18,58 % haalde bijna de grens, maar de grond werd een camouflagedeken; de meter telt randen en kent geen richting.
- **Oplossing:** de referentie (Borderlands) toont vlakke grond met een dun scheurnet op twee schalen (fijn ~30 cm plus grovere plaatvoegen); de tegel is daarop herontworpen.
- **Resultaten:**
  - grondopbreking aankomstframe 6,17 % naar 27,75 % (grens 19)
  - roodproef 12K-T4 (`ue rig CUTSHOTGEENBREUK`) geeft 13,40 %, dus de poort kan zakken
  - site-breed 8,24 % naar 19,54 %, 4 van 8 camera's boven de grens (was 1)
  - suite 567 tests, 0 gefaald; `verify` exit 0
- **S-122 (nieuwe P1):** de poel heeft 3 lichamen voor 6 sprekers, verdeeld 1/4/1; alle zes vallen terug op dezelfde generieke rebel. De terugval is nu luid gemaakt.
- **S-123:** ondertitel brak twee keer af; beslissende proef: terugloop uitzetten, dan staat hij zoals de balanceerder bedoelt. Opgelost.
- **S-108 (districtvloer):** vloer op 0,44, +0,95 punt op de mediaan, positief op 5 van 6 camera's.
- **Gereedschap:** tabgrens draagt nu de drie bewijslasten; `check_beeldschuld` drukt zijn eigen testrij niet meer af als bevinding.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]]
