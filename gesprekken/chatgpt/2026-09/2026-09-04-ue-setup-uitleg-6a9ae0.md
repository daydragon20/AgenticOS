---
bron: chatgpt
datum: 2026-09-04
titel: "UE Setup Uitleg"
beurten: 26
id: 6a9ae0f0-6e5c-83eb-a4d3-5fabab6dd1d2
tags: [gesprek, chatgpt]
samenvatting: "Wil AI-kwaliteit in Unreal Engine tot Borderlands-niveau halen; setup en PCG"
---

# Unreal Engine: wat AI kan maken en hoe de setup eruitziet

> Onderwerp: [[Onderwerp - Games]] · Project: [[Project - ECLIPSE]] — Wil AI-kwaliteit in Unreal Engine tot Borderlands-niveau halen; setup en PCG

## Kern
- Nathan vroeg waarom een AI in Unreal Engine niet op Borderlands-niveau uitkomt, en wat de setup daarvoor is.
- De assistent: de AI is het brein boven een bestaande high-end Unreal-stack (Nanite, Lumen, PCG, World Partition, MetaHuman). Die stack levert de kwaliteit, niet de AI zelf.
- PCG is een officiële UE-plugin. Volgens de assistent heeft UE 5.8 een officiële Unreal MCP-server die in de editor draait, zodat Claude Code de editor kan aansturen.
- Advies: MCP-first. Eerst kijken wat Unreal al kan, bestaande PCG-graphs hergebruiken, en pas buiten Unreal gaan als dat echt nodig is.
- Nathan voelde zich traag en gefrustreerd: veel bezig, weinig af. De assistent adviseerde één klein, aantoonbaar resultaat, zoals één scène met een bos, één huisje, drie NPC's en een mini-quest.
- Het gesprek noemt ook een mogelijk mentor: de assistent dacht dat Nathan Hendrik van Hove van Conveo bedoelde.

## Over Nathan
- Hij voelt dat hij achterloopt op het nieuwste en wil iets kleins kunnen laten zien.

## Uitgewerkt
Architectuur-lagen die de assistent voorstelde:
- Identity: hoe de agent redeneert, principes, wanneer welke tool.
- Project bible per project.
- Retrievable library: de agent haalt alleen op wat nodig is.
- Task context: precies wat een taak laadt, bijvoorbeeld voor een PCG-systeem.

Daarna een autonome prompt, "MASTER CONTEXT REFACTOR", om de bestaande kennisbibliotheek te condenseren zodat builders weinig hoeven te lezen.

## Verwant
- [[eclipse-webgame|ECLIPSE webgame]]
- [[controletoren-eclipse|Controletoren ECLIPSE]]
