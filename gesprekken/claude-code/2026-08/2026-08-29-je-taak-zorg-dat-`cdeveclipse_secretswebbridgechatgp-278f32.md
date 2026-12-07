---
bron: claude-code
datum: 2026-08-29
titel: "Je taak: zorg dat `C:\Dev\ECLIPSE_SECRETS\webbridge\chatgpt_post.js` w"
beurten: 19
id: 278f3251
project: C--Users-natha
tags: [gesprek, claude-code]
samenvatting: "Webbridge-script chatgpt_post.js herstellen zodat berichten echt naar een ChatGPT-gesprek verstuurd worden."
---

# Webbridge naar ChatGPT hersteld

> Onderwerp: [[Onderwerp - Programmeren-en-tools]] — Webbridge-script chatgpt_post.js herstellen zodat berichten echt naar een ChatGPT-gesprek verstuurd worden.

## Kern
- Het script `chatgpt_post.js` (via CDP op Edge, poort 9222) typte tekst in, maar verstuurde niets: Enter deed niets en er was geen verzendknop.
- Oorzaak: de selector `#prompt-textarea, div[contenteditable="true"]` pakt het eerste element in het document dat op een van beide past. ChatGPT zet "writing blocks" (canvas-documenten) in het gesprek, die ook `contenteditable` zijn en boven de composer staan. Het script typte dus in een canvas.
- Oplossing: de echte composer selecteren; de `send-button` verschijnt pas als de echte `#prompt-textarea` tekst bevat. Twee zusterscripts hadden dezelfde fout en zijn ook gerepareerd.
- Bewijs: het korte proefbericht kwam aan; de composer leegde na verzenden.

## Uitgewerkt
- **Extra bevinding:** het gesprek is gevirtualiseerd (alleen enkele turns zijn gemount), dus de telling van `[data-message-author-role="user"]` geeft valse negatieven. De aankomstcontrole is robuuster gemaakt en de telling blijft erin.
- Behouden eigenschappen: regel voor regel typen met Shift+Enter, wachten op tekststabiliteit, controle dat het aantal gebruikersberichten toeneemt.
- Beperking in de opdracht: alleen één kort proefbericht sturen, want Nathan gebruikt dat gesprek zelf ook; het vervuilde canvas is opgeruimd.

## Verwant
[[jarvis-bouwbijbel|JARVIS Bouwbijbel]]
