---
bron: chatgpt
datum: 2026-08-16
titel: "Claude Unreal Engine Skill"
beurten: 10
id: 6a81f231-6184-83eb-a35a-16606c24345a
tags: [gesprek, chatgpt]
samenvatting: "Zoekt skills en werkwijze zodat Claude in Unreal Engine bouwt; prompt met commands"
---

# Claude in Unreal Engine: skill en setup (UE 5.8)

> Onderwerp: [[Onderwerp - Ai-en-agents]] · Project: [[Project - ECLIPSE]] — Zoekt skills en werkwijze zodat Claude in Unreal Engine bouwt; prompt met commands

## Kern
- Nathan vroeg of er een skill of GitHub-repo is die Claude helpt in Unreal Engine te bouwen, en hoe hij daarmee het beste resultaat haalt.
- Advies: Epics officiële "Unreal Engine Skills for Claude Code"-plugin als basis, met ibrews/ue5-mcp als aanvullende kennislaag.
- Nathan gebruikt UE 5.8. De AI paste het advies daarop aan: de officiële MCP zit in UE 5.8 als experimentele plugin, en de beschikbare toolsets verschillen per versie.
- Het gesprek eindigde bij een vervolgprompt die de resterende onderdelen van de setup toevoegt, bedoeld om direct na de eerdere prompt te geven. De bron is daar afgekapt.

## Over Nathan
- Bouwt het ECLIPSE-project in Unreal Engine 5.8.

## Uitgewerkt
- Eerst de engineversie detecteren (5.8.x) en die bovenaan de prompt zetten.
- Niet zomaar met `--dangerously-skip-permissions` werken: MCP-tools kunnen live Unreal-state wijzigen of verwijderen, dus eerst committen of opslaan.
- Epic-plugin primair; ibrews/ue5-mcp alleen als extra kennislaag.
- Voor een vervolg: één samengevoegde prompt, geen twee losse, met een controle van wat al geïnstalleerd is voordat er iets wordt herhaald.

## Verwant
- [[eclipse-webgame|ECLIPSE webgame]]
- [[controletoren-eclipse|Controletoren ECLIPSE]]
