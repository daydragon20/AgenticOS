---
bron: claude-code
datum: 2026-09-05
titel: "Je leest echte berichten die Nathan (15, solo builder, Nederlands) aan"
beurten: 2
id: 1571b58d
project: C--Dev-BREIN
tags: [gesprek, claude-code]
samenvatting: "Extractie van duurzame regels en voorkeuren uit Nathans eigen berichten; werkregels over hoe AI moet werken."
---

# Regels destilleren uit Nathans berichten (eind augustus)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - AGENTICOS]] — Extractie van duurzame regels en voorkeuren uit Nathans eigen berichten; werkregels over hoe AI moet werken.

## Kern
- Een extractieprompt moest uit Nathans echte berichten (30 aug - 3 sep) duurzame regels halen: voorkeuren, werkwijzen, verboden, beslissingen en feiten; bij twijfel niet opnemen.
- Het antwoord is een JSON-array met soort, tekst, waarom en bewijs (citaat van max 25 woorden), of `[]`.
- De berichten zelf laten zien hoe Nathan werkt: veel herhaalde testvragen, dagelijkse start van de autonome ECLIPSE-lus, en een scherp oog voor kwaliteit.

## Over Nathan
- Werkt met een autonome bouwlus voor de ECLIPSE-game en start verse chats met de vaste opdracht "Lees NIEUWE_CHAT_PROMPT_AUTONOOM.txt en phase0/DAGRAPPORT.md en volg ze. Ik stuur niet, meld alleen wat af is."
- Vraagt dat agents echt gegenereerde referentiebeelden gebruiken en de game "exact zo" nabouwen, geen 1% kwaliteit minder.
- Wil bewijs dat iemand heeft gekeken (beeldrechter met letterlijke mapnaam), geen tijdstempel als bewijs.
- Wisselt tussen modellen (Opus 5, Sonnet 5, Fable 5, Fable 5.1) en vraagt kritisch of het model echt is wat het zegt.
- Zette een doel: de volledige game in WebGL/HTML bouwen, maximale kwaliteit, daarna deployen naar Vercel.

## Uitgewerkt
- Zijn kritiek op een Duolingo-achtige leer-app: te simpel en generiek, voelt als een audit-dashboard met quiz; de home moet zeggen wat je NU moet doen (dagdoel, pad, startknop).
- Gepland stappenplan uit een bijgevoegd advies: G7.kaartclaims niet groen maken met een zwakkere test, 83 niet-gedraaide poorten aanpakken, 99 presence-checks classificeren als aanwezigheid versus gedrag, daarna principe-ontdekking.
- Start-script van ECLIPSE: bij opstarten opende alleen een Visual Studio-venster; Nathan vroeg waarom en liet het uitzoeken.

## Verwant
[[eclipse-webgame|ECLIPSE webgame]] [[controletoren-eclipse|Controletoren ECLIPSE]] [[discipline-systemen|Discipline Systemen]]
