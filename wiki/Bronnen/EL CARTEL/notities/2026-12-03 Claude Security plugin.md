---
bron: https://code.claude.com/docs/en/claude-security
datum: 2026-12-03
thema: 6 AI-agents die games bouwen
soort: plugin (officieel, Anthropic; beveiligingsscan in Claude Code, beta)
licentie: eigen Anthropic-licentie ("All rights reserved"; beperkt intern gebruik, alleen met Anthropic-producten, niet verspreiden)
commercieel: gebruik op eigen code mag; de plugin zelf niet herverdelen of aanpassen voor andere tools
tags: [el-cartel, bron]
---

## Wat het is
Een officiële Anthropic-plugin (`claude-security@claude-plugins-official`, beta) die in een Claude Code-sessie een kwetsbaarhedenscan doet met meerdere agents: eerst de architectuur in kaart, dan zoeken, dan laat een **onafhankelijke** agent elke vondst nakijken voor die in het rapport komt. Kan de hele repo of alleen een diff, een branch of een commit scannen. Uitvoer in een map `CLAUDE-SECURITY-<tijd>/` met een Markdown-rapport, JSONL, SARIF en een revisiestempel (welke commit, welke inspanning). Patches komen in een `patches/`-map en worden **nooit** vanzelf toegepast; een aparte agent moet garanderen dat de patch één vondst oplost, niets nieuws openzet en verder niets verandert, anders komt er een uitleg in plaats van een patch. Werkt op Windows in een sessie; vereist een betaald abonnement of API en Python 3.9+.

Los daarvan bestaat het beheerde product Claude Security (Enterprise-abonnement) dat repos continu volgt; dat is voor Nathan niet beschikbaar.

## Waarom waardevol
Twee dingen. Ten eerste praktisch: Nathans projecten met sleutels (JARVIS, n8n-workflows, websites, een eventuele server voor EL CARTEL) krijgen een gratis diepe scan binnen zijn eigen abonnement. Ten tweede als lat voor zijn eigen agentwerk: het is precies "niemand keurt eigen werk" (aparte verificatie-agent), "nooit een stille fout" (rapport zegt wat wel en niet bekeken is) en "de AI stelt voor, de mens beslist" (patch als bestand, nooit automatisch toegepast).

## Hoe te gebruiken
Op een branch-diff met inspanning `low` of `medium` om de kosten te beperken; een volledige scan van een grote repo kost veel tokens. Patches één voor één lezen en elk in een eigen PR toepassen. Voor EL CARTEL zelf vooral relevant zodra er een server, accounts of opgeslagen spelersdata bij komen; een statische browsergame heeft weinig aanvalsoppervlak. De ontwerpkeuzes (verificatie-agent, revisiestempel, patch nooit automatisch) zijn bruikbaar als vorm voor eigen keurstappen.

## Links
- Documentatie: https://code.claude.com/docs/en/claude-security
- Productpagina: https://claude.com/product/claude-security
- Plugin-licentie: https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/LICENSE
- Gemelde video: https://www.tiktok.com/@sadie.ontech/video/7697561993997225249

## Foto's
Geen.

## Onzeker
- Scans zijn niet deterministisch: twee scans van dezelfde code kunnen andere vondsten geven (zegt de documentatie zelf).
- De opdrachtregel-versie draait op Windows alleen met `--no-sandbox`, dus in auto mode met de rechten van de gebruiker, en zonder de deny-regels uit `.claude/`; dat afraden, scan in een sessie.
- Tokenkosten per scan niet gemeten; de documentatie zegt alleen "kan veel tokens kosten".
- Op een Pro-abonnement moeten "dynamic workflows" eerst aan in `/config`.
