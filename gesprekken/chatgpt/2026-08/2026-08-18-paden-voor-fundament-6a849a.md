---
bron: chatgpt
datum: 2026-08-18
titel: "Paden voor fundament"
beurten: 2
id: 6a849a85-b540-83ed-973e-41f6ca825299
tags: [gesprek, chatgpt]
samenvatting: "Prompt om het fundament (filosofie en werkregels) in een project in te voeren"
---

# Prompt: fundament invoeren in een project

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - FUNDAMENT]] — Prompt om het fundament (filosofie en werkregels) in een project in te voeren

## Kern
- Nathan bewaarde een prompt om de werkkit "fundament" (filosofie, werkregels, scripts) in een ander project in te voeren.
- Het uitgangspunt: niet alles overnemen. Eerst begrijpen wat het project is, dan per onderdeel beslissen wel, niet of later, met een reden per onderdeel.
- De bewaarde tekst bevat de prompt met de geplakte inhoud van FILOSOFIE.md. Een antwoord van de AI staat niet in het bestand.

## Uitgewerkt
- Stap 1, verkennen: wat is het project, hoe wordt er gebouwd (git-log), wat is er al (tests, CI, CLAUDE.md), waar draait het, en wat ontbreekt. Een halve pagina in gewone zinnen.
- Stap 2, kiezen: negen onderdelen op volgorde van opbrengst, elk wel/niet/later met één zin reden en het nummer uit FILOSOFIE.md. Wees vooral streng op dure onderdelen.
- Stap 3, invoeren: volgens INSTALLEER.md, elk stap kleiner dan tien minuten. Plaatshouders vullen met de werkelijkheid van het project, niet raden. Uitleg in de bestanden niet weggooien.
- Stap 4, bewijs: draaien en de uitvoer tonen. Foutenregister testen met een verse sessie, sessie-overdracht testen, de keurmeester draaien tegen een oude commit met een bekende fout (vindt hij niets, dan is de keurmeester stuk), tokenrapport met echte getallen.
- Stap 5, opleveren: wat het project is, wat wel en niet is ingevoerd, het bewijs, wat open blijft, en één alinea over welke overtuiging uit de filosofie hier niet opgaat.
- Grenzen: kopiëren en niet verplaatsen, geen secrets in het project, geen `git add -A`, de werking van het project niet veranderen, maximaal één vraag, en "klein en afgemaakt wint van groot en half".

## Verwant
- [[discipline-systemen|Discipline Systemen]]
