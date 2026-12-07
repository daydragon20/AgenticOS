---
bron: claude-code
datum: 2026-08-28
titel: "NEOS uitstap-documenten (Daguitstap, ProCom-planning, Portugalreis) Di"
beurten: 131
id: 9e29ba1d
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Nathan: zoek NEOS-uitstapmail met bijlagen (daguitstap, ProCom-planning, Portugalreis) als context voor Op Stap."
---

# Op Stap gebouwd en live gezet voor Nathans oma

> Onderwerp: [[Onderwerp - Websites-en-klanten]] · Project: [[Project - OP_STAP]] — Nathan: zoek NEOS-uitstapmail met bijlagen (daguitstap, ProCom-planning, Portugalreis) als context voor Op Stap.

## Kern
- Nathan wilde voor zijn oma een app: ze drukt op één knop, praat haar uitstap in en krijgt een net gestructureerde PDF. Simpel en Duolingo-achtig, een mooi logo dat niet AI-achtig oogt, uit te rollen via Vercel en als bladwijzer in Safari op haar iPad.
- Claude vond de Neos-mails in de bijlagencache van de nieuwe Outlook, bouwde de app en zette hem live: `https://opstap-daydragon20s-projects.vercel.app`, publiek gemaakt (Deployment Protection stond aan). PDF met ingebed lettertype en vangnet werken ook op Vercel.
- Bevindingen: `opstap.vercel.app` en `neos.vercel.app` zijn van anderen; Nathan vroeg een nieuwe naam, `neos-uitstap.vercel.app` is vrij.
- Nathans vervolgvraag (afgekapt in de notitie): sleutel van Groq, Claude, Gemini of ChatGPT kiezen in zijn gegevens, groter tekstvak als hoofdfocus, Wispr-dicteren via een knop, en de PDF mailen via Outlook of opslaan met bijlage.

## Over Nathan
- Zijn oma is bestuurslid van de Neos-vereniging; hij bouwt dit voor haar.
- Werkt graag met agents, skills en tools (zoals de Design-skill) en wil eerst een korte uitleg en controlevragen voordat Claude bouwt.

## Uitgewerkt
- **Taalmodel zonder betaalde sleutel:** app werkt met Groq (gratis, geen bankkaart), Gemini of Anthropic, naargelang welke sleutel staat. Nathan zette de Groq-sleutel nog niet; stappen: console.groq.com, API-key maken, in Vercel als `GROQ_API_KEY` zetten en opnieuw deployen.
- **Vangnet zonder sleutel:** regelparser die Vlaams verstaat ("half acht" is 07:30, "kwart voor drie" is 14:45); 41 testen groen.
- **PDF-gebreken:** de voettekst viel buiten het blad (absolute plaatsing stuk in de bibliotheek) en is eruit gehaald.
- **Merk:** palet doorgerekend op contrast en zwart-wit; merkteken herontworpen tot een grote rode N, accent mee in warm Neos-rood.
- **Valkuil:** heredocs aten backslashes in regexes; schrijven met de Write-tool. Een oude server bleef draaien (EADDRINUSE) en gaf verouderde metingen.

## Verwant
[[agency-website-business|Agency Website Business]] [[ai-automation-agency|AI Automation Agency]]
