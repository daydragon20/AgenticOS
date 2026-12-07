---
bron: claude-code
datum: 2026-08-28
titel: "Je ontwerpt de visuele identiteit voor een kleine web-app genaamd 'Op "
beurten: 29
id: 74472ec1
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Visuele identiteit voor Op Stap, een web-app voor Hilde (70+, Neos Schilde)."
---

# Op Stap: logo en merkgids

> Onderwerp: [[Onderwerp - Websites-en-klanten]] · Project: [[Project - OP_STAP]] — Visuele identiteit voor Op Stap, een web-app voor Hilde (70+, Neos Schilde).

## Kern
- Opdracht (subagent): een origineel merk ontwerpen voor Op Stap, een app voor één gebruiker (Hilde, 70+, bestuurslid van Neos Schilde) op een iPad in Safari.
- Toon: warm, rustig, Vlaams, duidelijk zoals Duolingo maar volwassen; uitdrukkelijk niet het generieke AI-uiterlijk (geen paars-blauwe verlopen, glow, sparkles, roboticonen).
- Eisen: WCAG AA (4,5:1), palet werkt ook in zwart-wit-afdruk, één accent plus één steunkleur, merkteken met betekenis.
- Opgeleverd in `C:\Dev\opstap\merk\`: `logo.svg`, `logo-tekstvrij.svg`, `merkteken.svg`, `merkteken-appicoon.svg`, `MERK.md`, `tokens.css`.

## Uitgewerkt
- **Palet:** accent `#B34A22` (terracotta) en steunkleur `#24473A` (donkergroen); in grijswaarde liggen ze 43 punten uit elkaar. Alle 17 combinaties halen AA.
- **Merkteken:** een weg die slingert door een glooiend landschap naar de horizon, de zon net erboven. Het slingerende lint bleef leesbaar tot 24 px.
- **Bevindingen onderweg:** de S in het woordmerk was kapot (tegengestelde draairichting, nonzero-regel maakte een gat); clipPath-id's moesten uniek zijn; iOS legt zelf een afgerond masker op app-iconen, dus er is ook een vierkante variant.
- **Tekstvrij logo:** woordmerk als 6 echte `<path>`-letters.
- Later (zie het Neos-gesprek) is het merkteken vervangen door een grote rode N en het accent meegeschoven naar een warm Neos-rood.

## Verwant
[[agency-website-business|Agency Website Business]]
