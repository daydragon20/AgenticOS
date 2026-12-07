---
bron: claude-code
datum: 2026-09-02
titel: "waarom werkt het start script niet goed alleen visual studio venster s"
beurten: 92
id: a83e0fe7
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Nathan: startscript voor autonome ECLIPSE-sessie werkt niet goed; modelkeuze 5.1 blijft staan."
---

# Startscript van de autonome sessie gerepareerd, Fable 5.1 vastgezet

> Onderwerp: [[Onderwerp - Programmeren-en-tools]] · Project: [[Project - ECLIPSE]] — Nathan: startscript voor autonome ECLIPSE-sessie werkt niet goed; modelkeuze 5.1 blijft staan.

## Kern
- Nathan meldde dat het startscript alleen een Visual Studio-venster opende; er startte geen builder of Unreal-venster. Hij wilde ook Fable 5.1 beschikbaar en dat daarna alles correct doorloopt (eerder was ineens alle Claude-configuratie weg).
- Oorzaak: `sessie_binnen.ps1` riep de MCP aan via `& ue mcp | Out-Host`; de editor erfde de schrijfkant van de pijplijn en bleef met opzet draaien, dus kwam het script nooit bij `& claude`. Het script draaide 26 minuten op 0,75 CPU-seconden. Gerepareerd in `ue.ps1` (1,3 s in plaats van eindeloos hangen). Het venster dat opsprong was een hangende VS Code-installer, weggehaald.
- Fable 5.1 (`claude-fable-5-1`) bestaat alleen in build 2.1.258; de actieve exe viel steeds terug naar 2.1.236 (API-fout 400: versie 2.1.251 of nieuwer nodig). Na `claude install 2.1.258 --force` bleef de build stabiel en antwoordde 5.1 met GOED.
- Nathan: opus blijft de bouwer, Fable wordt de elite-agent (op 5.1 vastgezet), met `--effort ultracode` in de startvlaggen en een agent-eerst-opdracht bij de start.

## Over Nathan
- Wil dat gereedschap zelf herstelt, herlaadt en updatet en dat het werk daarna gewoon doorgaat.

## Uitgewerkt
- De alias `fable` geeft `claude-fable-5`, niet 5.1; de elite-agent moet 5.1 expliciet noemen.
- Een nieuwe vlag brak de handtekening van de Stop-hook (`--fallback-model sonnet --permission-mode bypassPermissions` als aaneengesloten tekst); opgelost door de vlag erachter te zetten. De builder had de poort intussen zelf versterkt.
- Nieuwe startvlaggen werken pas bij een nieuwe lus (`-VervangOude`), niet bij een herstart binnen de lus.
- Open punt: de builder werd 49 seconden na verbinden met de MCP gedood (`ConsoleCtrl RequestExit`); de oorzaak bleef onbewezen.
- Beeldbudget stond op 2 van 20, dus daar lag het niet aan.

## Verwant
[[controletoren-eclipse|Controletoren ECLIPSE]] [[eclipse-webgame|ECLIPSE webgame]] [[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
