---
bron: https://code.claude.com/docs/en/workflows
video: https://www.youtube.com/watch?v=S-sYlFiGFv8
datum: 2026-12-08
thema: werken met veel agents tegelijk, orkestratie als code, keuren
soort: video (Claude-kanaal, kon ik niet lezen) + officiële documentatie (wel gelezen)
licentie: video standaard YouTube; de documentatie is publiek; Claude Code is een betaald product van Anthropic
commercieel: ja (gebruik); het kost tokens uit het abonnement of de api
tags: [el-cartel, bron]
---

# Dynamic workflows: een script dat veel agents aanstuurt en elkaars werk tegenspreekt

## Wat het is
De video "How the Claude Code team uses Claude Code" staat op het kanaal Claude (titel en kanaal bevestigd, ook via de oEmbed-gegevens). De inhoud van de video kon ik niet lezen: de YouTube-pagina geeft alleen titel en menu. Wat de dirigent noemt (veel agents tegelijk, per bevinding een tegenspraak-controle, orkestratie als code, doelen geven, onderdelen van het harnas schrappen) heb ik daarom tegen de officiële documentatie gelegd. Die dekt de kern.

**Wat de documentatie zegt (gelezen 8 december):**
- Een dynamic workflow is een JavaScript-script dat Claude voor jouw taak schrijft en dat op de achtergrond draait. Het script houdt de lus, de vertakkingen en de tussenresultaten vast; in Claudes eigen context komt alleen het eindantwoord. Je kunt het script lezen, opslaan als eigen commando (`.claude/workflows/`) en opnieuw draaien.
- Bouwstenen: `agent()` (één subagent), `pipeline()` (één per item in een lijst), `parallel()` (een reeks tegelijk).
- Kwaliteitspatroon: onafhankelijke agents laten elkaars bevindingen tegenspreken voor ze gerapporteerd worden, of een plan vanuit meerdere hoeken opstellen en afwegen. Het meegeleverde `/deep-research` doet dat voor onderzoek: zoeken vanuit meerdere hoeken, bronnen controleren, per bewering stemmen, en wat de controle niet haalt eruit laten. Kan een controleur iets niet nagaan (bijvoorbeeld door een limiet), dan staat de bewering als "niet geverifieerd" in het rapport en niet als weerlegd.
- Grenzen: standaard 16 agents tegelijk, 1.000 `agent()`-aanroepen per run, 4.096 items in één `parallel()` of `pipeline()`; geen invoer van de gebruiker midden in de run. Een run is te hervatten; bij het bereiken van een gebruikslimiet pauzeert hij.
- Kosten: een run kan "aanzienlijk meer tokens" gebruiken. Boven 25 agents of 1,5 miljoen verwachte tokens verschijnt een waarschuwing. Een groottewens (`small` onder 5 agents, `medium` onder 10, `large` onder 50) stuurt de omvang. `/effort ultracode` zet het voor elke taak aan en hoort dus niet in een zuinige sessie.
- Modelkeuze: tenzij het script of jij iets anders zegt, draaien de workflow-agents op het model van de sessie.
- Beschikbaarheid: de docs zeggen alle betaalde plannen (Pro via `/config`); de changelog sprak van een research preview voor Max, Team en Enterprise. Die twee komen niet overeen; of Nathans plan het heeft, is niet nagekeken. De functie is aangekondigd op 28 mei 2026.

**Alleen de video, niet teruggevonden in de docs:** "drie perspectieven per bevinding", "doelen in plaats van taken", "harnasonderdelen weghalen als het model ze niet meer nodig heeft". Het laatste staat wel in Nathans eigen werkregels (bij een nieuw model de regels nakijken en schrappen). Het getal drie is dus ONBEVESTIGD.

## Waarom waardevol
Het is Nathans eigen bouwlijn (regisseur, verse blinde keurder, "onbeslist is een geldig oordeel") in een officiële vorm: de orkestratie is code die je kunt lezen en herhalen, en tegenspraak is ingebouwd. De les voor de keurstap: laat elke bevinding eerst door een onafhankelijke agent proberen te weerleggen, en schrijf wat niet na te gaan was als ONBEVESTIGD op, zoals de docs dat doen.

## Hoe te gebruiken (een lat, nooit namaken)
- Lat voor Nathans eigen runner en keuring: lus en tussenresultaten buiten de chat, een controleur per bevinding, een apart label voor "niet na te gaan".
- Als Nathan het wil proberen: alleen na zijn OK, eerst op een klein stuk (één map, één vraag), met `small`, en met het model per fase genoemd. Zonder die vermelding draait alles op het sessiemodel, en volgens zijn regels hoort lezen en keuren op sonnet of haiku, niet op opus (alles op opus kostte eerder de helft van een weeklimiet in een dag).
- Het vervangt zijn eigen aanpak niet: het script heeft geen werkboom per schrijver; parallelle schrijvers blijven een eigen werkboom nodig hebben.

## Links
- Documentatie: https://code.claude.com/docs/en/workflows
- Aankondiging: https://claude.com/resources/articles/introducing-dynamic-workflows-in-claude-code
- Video: https://www.youtube.com/watch?v=S-sYlFiGFv8
- Verwant: [[Meten wat er echt gebeurt]]

## Foto's
Geen.

## Onzeker
- De video zelf niet gezien en niet gelezen; alleen de documentatie.
- In de aankondiging staat als voorbeeld dat Bun met workflows van Zig naar Rust is geport (ongeveer 750.000 regels, 99,8 procent van de testsuite slaagt, nog niet in productie). Dat is een bewering in de aankondiging van Anthropic, niet door mij nagegaan.
- Of workflows beter keuren dan Nathans eigen blinde keuring, is niet gemeten.
- Niets uitgevoerd.
