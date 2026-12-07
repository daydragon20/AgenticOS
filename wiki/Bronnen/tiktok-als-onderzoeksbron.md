# TikTok als onderzoeksbron

Eerste echte test 17-09-2026 (via de webbridge, `C:\Dev\ECLIPSE_SECRETS\webbridge`, Edge/CDP
9222 — ~~dat profiel bleek al ingelogd op TikTok, dus geen apart inlogprobleem~~).

> **Gecorrigeerd 25-09-2026:** gemeten met `C:\Dev\JARVIS\Tools\tiktok_sessie.js` had het
> webbridge-profiel **0 TikTok-cookies** — niet (meer) ingelogd. Voor zoekresultaten is dat
> genoeg (zonder login ~6–8 video's), maar Nathans favorieten en likes vragen een login.
> Die staat als menselijke stap op zijn pagina (http://127.0.0.1:8391/). Zie [[Nachtklus lokale modellen]]. Doel: zoeken
naar een gratis alternatief voor Gemini's beeld-API. Resultaat van die zoektocht staat in
[[Gratis afbeeldingen-API als Gemini-alternatief]] — dit hier is wat er over de METHODE zelf
geleerd is.

## Hoe het werkt, technisch

`node bridge.js goto "https://www.tiktok.com/search?q=<zoekterm>"` gevolgd door
`node bridge.js text` geeft de zichtbare paginatekst terug — **inclusief de volledige
video-captions van alle zoekresultaten**, zonder dat je een video hoeft te openen of te
transcriberen. Dat is de snelste laag: veel bruikbare info (productnamen, claims) staat al
gewoon in de caption. Pas als een specifieke video meer detail moet geven (uitleg, stappen)
zou je 'm moeten openen en het transcript/de audio apart moeten pakken — dat is in deze
sessie niet nodig gebleken.

## Wat wél werkte

- Zoeken op een **specifieke, technische term** ("free image generation api no credit card
  developer") gaf betere signaal-ruisverhouding dan een brede term ("free ai image
  generator").
- Concrete, met naam genoemde tools/platformen in captions zijn een prima startpunt —
  **maar altijd apart verifiëren via een primaire bron** (officiële docs/site), nooit de
  TikTok-claim zelf als waarheid nemen. Voorbeeld: "Reve" werd genoemd als "beste gratis
  image generator" — bleek bij verificatie een gratis WEBAPP te zijn met een BETAALDE API
  (minimum $10). De TikTok-claim ("gratis") was dus misleidend voor het developer-gebruik
  waar het hier om ging.
- Herhaalde onafhankelijke vermeldingen van hetzelfde ding door verschillende, ongerelateerde
  accounts (hier: Hugging Face, door minstens 3 losse accounts genoemd) is een sterkere
  indicator dan één enkele video.

## Wat NIET werkte / valkuilen

- **De meeste zoekresultaten voor dit soort vragen zijn engagement-bait**, geen bruikbare
  technische info: "Comment X and I'll send you the link", "DM us AI for the free GitHub
  repo" — dat soort posts geeft nooit direct de naam/link prijs in de caption zelf en is
  niet te verifiëren zonder met de maker te interacteren (niet gedaan, en dat hoort ook niet
  — dat soort accounts zijn vaak lead-gen/spam).
- Brede, hype-achtige claims ("400.000+ gratis AI-apps", "unlimited free generation") zijn
  vrijwel altijd overdreven of slaan op een andere laag dan een developer-API (vaak een
  consumenten-webapp met een laag daglimiet, geen API).
- Eén hit ging over Gemini's eigen CONSUMENTEN-app (Nano Banana 2, "gratis, geen limiet")
  — belangrijk om te onderscheiden van de developer-API die hier geblokkeerd is. TikTok
  maakt dat onderscheid zelf niet; dat moet je er zelf uithalen.

## Vergelijking met fish.audio-onderzoek (officiële docs/websearch, zelfde dag)

De TikTok-weg leverde hier per saldo minder direct-bruikbare, verifieerbare leads op dan
een gerichte websearch + officiële documentatie (zoals bij [[Fish Audio TTS]]) — TikTok was
vooral nuttig om te weten WELKE naam je daarna serieus moet opzoeken (bv. "Hugging Face
Inference Providers"), niet als eindstation. **Werkwijze die hieruit volgt: gebruik TikTok
voor discovery (welke namen bestaan er), verifieer daarna altijd bij de bron.**

## Zie ook

- [[Gratis afbeeldingen-API als Gemini-alternatief]]
- [[Fish Audio TTS]]
