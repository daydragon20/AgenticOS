---
bron: claude-ai
datum: 2026-05-01
titel: "Instagram-berichten en bestanden bulk exporteren"
beurten: 14
id: eaf3eae5-51a7-4430-8f88-15f687068c43
tags: [gesprek, claude-ai]
samenvatting: "Exporteert Instagram-berichten en bestanden bulk om AI met alles over hem te vullen"
---

# Instagram-berichten en bestanden bulk exporteren

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - AGENTICOS]] — Exporteert Instagram-berichten en bestanden bulk om AI met alles over hem te vullen

## Kern
- Nathan wilde de gedeelde bestanden en links uit ongeveer 50 Instagram-chats (vooral Notion-bestanden en websites) in één keer uithalen, om ze in zijn AI-geheugen en wiki te zetten.
- Een Chrome-extensie gaf alleen `[placeholder]` voor de gedeelde inhoud, dus geen links.
- Nathan had de officiële Instagram-export aangevraagd; die zou vier dagen duren. Hij had het ZIP-bestand al op zijn pc.
- Claude gaf een prompt voor Claude Code: lees de message_1.json-bestanden in de inbox-map en schrijf alle links naar één tekstbestand, met naam van de chat, datum en URL.

## Over Nathan
- Bouwt een AI-systeem dat alles over hem onthoudt, met informatie die hij over zijn leven verzamelt.

## Uitgewerkt
- Prompt-opzet: loop door de submappen van `messages/inbox`, lees per map het message_1.json-bestand (en message_2 als die bestaat), zoek naar share-, link-, uri- en url-velden, en schrijf per link de chatnaam, datum en volledige URL naar `alle_links.txt`.

## Verwant
- [[Nathan - wie ik ben]]
