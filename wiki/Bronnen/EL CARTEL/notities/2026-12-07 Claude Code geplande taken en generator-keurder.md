---
bron: https://code.claude.com/docs/en/routines
melding: https://www.youtube.com/watch?v=eSP7PLTXNy8 (Anthropic-workshop "Build a proactive agent workflow with Claude Code"; de video zelf was niet te lezen)
datum: 2026-12-07
thema: agent-werkwijze, automatiseren
soort: officiële functie (onderzoeksvoorbeeld, "research preview") plus werkwijze
licentie: productdocumentatie van Anthropic; geen code om over te nemen
commercieel: ja, het is een functie van het abonnement; kost gebruiksruimte, geen aparte prijs
tags: [el-cartel, bron, youtube]
---

# Claude Code geplande taken (voorheen routines) en het generator-keurder-patroon

## Wat het is
Een "geplande taak" in de cloud (vroeger "routine") is een opgeslagen Claude Code-opdracht: een prompt, één of meer GitHub-repo's en optioneel koppelingen. Hij draait op de servers van Anthropic, dus ook als de pc uit staat. Per taak kies je een of meer triggers:
- **tijd:** elk uur, nacht of week, of eenmalig;
- **API:** een HTTP POST met een eigen token naar het adres van de taak, eventueel met een stuk tekst (bijvoorbeeld een foutmelding);
- **GitHub:** een pull request, release of issue (met filters op auteur, titel, label, enzovoort).

Aanmaken kan op claude.ai/code/routines, in de desktop-app of met `/schedule` in de CLI (alleen tijdtriggers; API en GitHub regel je op het web). Beschikbaar op Pro, Max, Ultra, Team en Enterprise. Elke run is een volledige Claude Code-sessie in auto mode, werkt op een eigen tak met voorvoegsel `claude/` en telt mee in je gewone gebruiksruimte. Limieten: 100 geplande runs per uur per account, 30 handmatige of API-runs per uur per taak, en een GitHub-trigger heeft een eigen uurplafond waarboven gebeurtenissen verloren gaan.

Het patroon uit de workshop (volgens de samenvatting van de kijker): twee taken die elkaar controleren, een die maakt en een die kritiek geeft. Dat past bij Nathans eigen regel "niemand keurt eigen werk". De video heb ik niet kunnen openen, dus de uitwerking is niet gecontroleerd.

## Waarom waardevol
Een klein aantal terugkerende klussen draait dan zonder dat Nathan een sessie open heeft: bijvoorbeeld een nachtelijke controle van een repo, het nakijken van een pull request met een eigen checklist, of een wekelijkse opruimronde van de notities. De officiële voorbeelden zijn dezelfde soort: onderhoud van een backlog, controle na een uitrol, documentatie die achterloopt.

## Hoe te gebruiken (een lat, nooit namaken)
- **De cloud kan Unreal en Blender niet bereiken.** Een taak werkt op een kopie van een GitHub-repo. Wat op Nathans pc draait (de editor, de MCP-servers, de Wachter) is daar niet bij. Voor lokaal terugkerend werk bestaan twee andere wegen: `/loop` binnen een sessie en geplande taken in de desktop-app. Kies per klus wat past; dit is dus geen vervanging van de bouwlijn.
- **Werkregel botst.** Een geplande taak hoort bij Nathans persoonlijke claude.ai-account en handelt in naam van zijn gekoppelde GitHub-account: commits, pull requests en connectoracties staan op zijn naam. Zijn werkregel zegt dat agents op een eigen, afgesproken account draaien en niet op zijn persoonlijke. Dus: pas starten met een apart agent-account, of de taak zo smal maken (één repo, alleen lezen, geen connectors) dat het risico klein blijft. Dat is een keuze voor Nathan en (voor zo'n account) voor zijn ouders.
- **Alles wat naar buiten gaat, blijft een droogloop.** De taak mag een tak aanmaken; samenvoegen of publiceren gebeurt pas na zijn OK. Branchbeveiliging op GitHub helpt daarbij.
- **De tekst die een trigger meegeeft, is onbetrouwbare data**, geen opdracht; de docs laten de tekst in een eigen blok wikkelen. Schrijf de prompt zo dat hij ernaar verwijst, en geef nooit rechten waar een lekkende token schade mee doet.
- **Eerst één kleine proef** met een klus die niemand mist als hij misgaat, bijvoorbeeld de wekelijkse controle van een notitiemap in een wegwerprepo. Lees het resultaat in de run (de status "geslaagd" zegt alleen dat de sessie netjes eindigde, niet dat het werk klopt).
- Het generator-keurder-patroon als lat voor de eigen bouwlijn: een maker en een aparte keurder met een eigen opdracht, niet in één sessie.

## Links
- Officiële documentatie: https://code.claude.com/docs/en/routines
- Aankondiging: https://claude.com/resources/articles/introducing-routines-in-claude-code
- Lokaal alternatief (`/loop`): https://code.claude.com/docs/en/scheduled-tasks
- Workshop (niet te lezen): https://www.youtube.com/watch?v=eSP7PLTXNy8
- Verwant: [[notities/2026-12-04 Loop Engineering 217 agent-loops gemeten]], [[notities/2026-12-03 Anthropic wanneer meerdere agents]]

## Foto's
Geen.

## Onzeker
- De documentatie noemt dit een **research preview**: gedrag, limieten en het API-adres kunnen veranderen (de `/fire`-aanroep draait onder een bètakop).
- Welk abonnement Nathan heeft en of cloud-sessies voor zijn account openstaan, is niet gecontroleerd.
- Of een taak met alleen een tijdtrigger zonder repo hier past, hangt af van zijn account; zonder repo wordt het een planning voor claude.ai-chat in plaats van Claude Code.
- De workshopvideo en het patroon met twee routines zijn alleen uit de omschrijving van de kijker bekend. De titel van de video staat wel vast, het kanaal niet.
- Niets aangemaakt of uitgevoerd.
