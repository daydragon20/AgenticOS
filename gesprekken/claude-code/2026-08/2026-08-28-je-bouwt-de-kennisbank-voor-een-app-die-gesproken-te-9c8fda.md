---
bron: claude-code
datum: 2026-08-28
titel: "Je bouwt de 'kennisbank' voor een app die gesproken tekst omzet in een"
beurten: 11
id: 9c8fda4a
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Kennisbank voor Op Stap: app die gesproken tekst omzet in een PDF-programma voor een Neos-daguitstap."
---

# Op Stap: stijlgids en schema voor het programma

> Onderwerp: [[Onderwerp - Websites-en-klanten]] · Project: [[Project - OP_STAP]] — Kennisbank voor Op Stap: app die gesproken tekst omzet in een PDF-programma voor een Neos-daguitstap.

## Kern
- Opdracht (subagent): de kennisbank bouwen voor een app die een ingesproken verhaal omzet in een net PDF-programma voor een daguitstap van een Vlaamse seniorenvereniging (Neos).
- Twee bestanden opgeleverd in `C:\Dev\opstap\lib\`: `schema.ts` en `stijlgids.ts`. `npx tsc --noEmit` is schoon.
- Bronnen: echte Neos-mails en Word-documenten (Singelberg/Kallo, Gallo-Romeins Museum, KMSKA). Een oud Portugal-document in .doc-formaat is gevonden.

## Uitgewerkt
- **`schema.ts`:** types `Programmapunt`, `Menugang`, `Vervoer`, `Contact`, `Programma`; een gewoon JS-object `PROGRAMMA_SCHEMA` (bruikbaar voor structured output bij Groq, Gemini of Anthropic); `legeProgramma()`. Alle velden zijn verplicht en leeg als `""` of `[]`, omdat modellen optionele velden overslaan en dan iets verzinnen.
- **`stijlgids.ts`:** `SYSTEEM_PROMPT` (10 rubrieken, geen uitroeptekens) en 3 voorbeeldparen (rommelig transcript naar correct resultaat), elk met 4 echte gaten in `ontbreekt`.
- **Conventies uit de documenten:** één uurformaat, volledige adressen, noodnummer onderaan, terugkerende onderdelen (vertrek, ontvangst, gidsen, lunch met menukeuze, drankje, terugrit), rubriek "meebrengen", eigen en openbaar vervoer, nooit feiten verzinnen, toon zakelijk-warm en Vlaams.
- **Les uit de bronnen:** de bestandsnaam van het Word-document klopt niet met de inhoud, omdat de opstelster telkens hetzelfde sjabloon overschrijft.

## Verwant
[[agency-website-business|Agency Website Business]]
