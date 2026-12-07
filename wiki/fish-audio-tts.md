# Fish Audio TTS

Onderzocht op 17 september 2026 als mogelijk gratis alternatief voor ElevenLabs, met de vraag:
is dit sneller/beter dan de lokale stem die [[JARVIS]] nu gebruikt? Getest met een echte
API-aanroep, geen giswerk uit marketingteksten.

## Wat het is

Fish Audio (fish.audio) is een commercieel TTS-platform gebouwd rond hun eigen open-source
model `fish-speech` / OpenAudio S1 (github.com/fishaudio/fish-speech). Naast de webapp bieden
ze een REST API voor developers.

- **Talen:** het `s2.1-pro`-model dekt 83 talen, **inclusief Nederlands**, met één en hetzelfde
  model voor alle talen (geen apart NL-model nodig).
- **Gratis laag (webapp):** 8.000 credits/maand ≈ 7 minuten audio, alleen persoonlijk gebruik,
  geen commerciële rechten.
- **Gratis laag (API):** `s2.1-pro-free` — $0,00 / miljoen UTF-8 bytes, geen creditcard, geen
  wachtlijst, "fair use"-beleid i.p.v. een harde cap, gratis tot en met 30 november 2026. Het
  betaalde model (`s2.1-pro`) kost $15 / miljoen bytes (~11x goedkoper dan ElevenLabs volgens
  hun eigen vergelijking).
- **Belangrijk:** hun officiële "MCP server" (`claude mcp add --transport http fish-audio ...`)
  geeft alleen **documentatie-toegang** aan een coding agent — het genereert zelf geen audio.
  Voor echte TTS-generatie via MCP bestaan wel losse, community-onderhouden servers
  (`da-okazaki/mcp-fish-audio-server`, `demon24ru/fish-speech-mcp`, `AceDataCloud/FishMCP`) —
  ongeverifieerd qua onderhoud/kwaliteit. De directe, betrouwbare route is de kale REST API:
  `POST https://api.fish.audio/v1/tts` met header `Authorization: Bearer <key>` en JSON-body
  `{text, format, reference_id?}`.

## Test: account + echte Nederlandse aanroep

Account aangemaakt via "Continue with Google" (Nathans ingelogde Google-sessie
nathan.charita@gmail.com) — **geen betaalgegevens ooit ingevuld**, Free-plan actief direct na
inloggen. Eén API-key aangemaakt (`jarvis-nl-test`) via de dashboard-UI.

Testzin: *"De ijskoude ui rolde over de stoep terwijl de kip driftig kakelde."* — drie keer
aangeroepen met `model: s2.1-pro-free`, formaat mp3.

| run | TTFB | totale tijd | grootte | audioduur |
|---|---|---|---|---|
| 1 | 11,97 s | 16,16 s | 70 KB | ~4,3 s |
| 2 | 6,07 s | 10,26 s | 69 KB | ~4,3 s |
| 3 | 7,85 s | 11,70 s | 66 KB | ~4,3 s |

Response-headers tonen `x-fishaudio-datacenter: hongkong` — de aanroep gaat van België naar
Hongkong en terug, wat de latency grotendeels verklaart.

**Verstaanbaarheid** (geen oren beschikbaar om zelf te "luisteren" — dit is een objectieve proxy,
geen oordeel over klankkleur/natuurlijkheid): de mp3 omgezet naar 16 kHz mono wav en door JARVIS'
eigen lokale Nederlandse STT (Parakeet-TDT, `Tools/oren.py`) gehaald. Resultaat:

> "De ijskoude **oei** rolde over de stoep terwijl de kip driftig kakelde."

8 van de 9 woorden exact goed; alleen "ui" → "oei" (een klassieke Nederlandse ASR-verwarring
tussen twee bijna identieke tweeklanken, eerder een STT-eigenaardigheid dan een TTS-fout). Dat
is een sterk signaal dat de uitspraak verstaanbaar en correct is — over subjectieve
natuurlijkheid/klankkleur kan hier geen uitspraak gedaan worden.

## Vergelijking met de huidige lokale JARVIS-stem

JARVIS gebruikt nu **Piper VITS**, lokaal, CPU, 0 VRAM (`C:\Dev\JARVIS\Tools\stemmen.py`) — drie
Nederlandse stemmen (`rdh` Vlaamse man **actief**, `miro` Nederlandse man high-quality,
`nathalie` Vlaamse vrouw). Gemeten in `JARVIS_MASTER_STATE.md`: **47 ms tot eerste geluid.**

| | Piper (lokaal, huidig) | Fish Audio `s2.1-pro-free` (cloud) |
|---|---|---|
| Tijd tot eerste geluid | 47 ms (gemeten) | 6.070–11.970 ms (gemeten, 3x) |
| Kosten | 0 (lokaal) | 0 tot 30 nov 2026, daarna fair-use/betaald |
| VRAM/hardware | 0 VRAM, CPU | geen — draait op Fish Audio's servers |
| Netwerkafhankelijk | nee | ja (Hongkong-datacenter) |
| Nederlandse stemkeuze | 3 vaste stemmen | groot, vrij te kiezen (mét voice cloning) |

Fish Audio claimt zelf ~90 ms "time-to-first-audio" in hun marketing — dat cijfer is **niet
gehaald** in deze meting vanuit België; vermoedelijk slaat dat op server-interne
generatietijd zonder intercontinentale netwerklatency, of op een gestreamde websocket-client
i.p.v. een simpele REST-POST.

## Conclusie & aanbeveling

**Niet sneller, niet geschikt als vervanging voor JARVIS' live spraak.** 6-12 seconden versus
47 ms is een factor 130-250x trager — voor een realtime gesprek (JARVIS' hele bestaansreden,
zie fysieke ondergrens van ~360-800 ms in `JARVIS_MASTER_STATE.md`) is dat gediskwalificeerd.
Piper blijft de juiste keuze voor JARVIS' live stem.

**Wél interessant elders:** voor **niet-realtime, vooraf gegenereerde** Nederlandse audio — denk
aan ECLIPSE-personagelijnen, die nu via betaalde ElevenLabs-credits lopen die maandelijks
vervallen (zie stemcredits-note) — is de gratis `s2.1-pro-free`-laag een kandidaat om te
proberen: geen creditcard, geen maandelijkse vervaldatum tot 30 nov 2026, en objectief
verstaanbaar Nederlands. Kwaliteit/expressiviteit t.o.v. ElevenLabs is met deze test niet
beoordeeld (geen oren) — dat vraagt een menselijke beluistering naast elkaar.

## Vervolgonderzoek: afbeeldingen en overige features (17-09-2026)

Vraag: kan fish.audio ook afbeeldingen genereren, als alternatief voor Gemini (dat
geblokkeerd is door vermoedelijk Family Link op Nathans account)?

**Nee — geen bruikbare afbeeldings-API.** Gecontroleerd via twee onafhankelijke bronnen:

1. De officiële developer-pagina (fish.audio/developers) somt alle producten op:
   Text-to-Speech, Speech-to-Text (ASR, $0,36/uur), Voice Cloning (instant + professioneel),
   Voice Changer, Story Studio, Audio Separation, Audio Translation, Sound Effects, AI Voice
   Generator. **Geen enkele daarvan is beeldgeneratie.**
2. Het officiële OpenAPI-schema (`api.fish.audio/openapi.json`) bevat alleen endpoints voor
   wallet, voice-agent-sessies, agent-beheer, kennisbronnen, tools en telefoonnummers — ook
   hier geen `image`/`picture`-endpoint.

Eén losse websearch-samenvatting beweerde dat er via een overname ("Fish Creative": beeld,
video, lip-sync) wél beeldgeneratie zou zijn toegevoegd. Dat kon met bovenstaande twee
bronnen **niet bevestigd** worden — als het bestaat, is het hoogstens een browser-only
webapp-feature zonder API-toegang (zoals Voice Changer en Story Studio dat ook zijn: wel in
de webapp, niet in de developer-API). **Conclusie: fish.audio kan Gemini niet vervangen voor
afbeeldingen.** Voor dat probleem blijft een ander alternatief nodig (bv. een gratis
image-API die geen leeftijdsgebonden Cloud-project vereist — nog niet onderzocht).

> **Update 17-09-2026, later op de dag: "Fish Creative" bestaat wél degelijk.** TechCrunch
> (bericht over de $52M seed-ronde) bevestigt: Fish Audio nam "Thank You AI" over en vouwde
> dat in een nieuwe suite **Fish Creative** — zelfde dashboard, zelfde account, met
> beeldgeneratie, videogeneratie, lip-sync en sound effects bovenop TTS/voice cloning. Maar
> de conclusie blijft ongewijzigd: `docs.fish.audio/llms.txt` (de volledige documentatie-
> index) bevat **geen enkele** pagina over beeld/video/Fish Creative — het is bevestigd een
> product, maar zonder gedocumenteerde publieke API. Zie [[Gratis afbeeldingen-API als Gemini-alternatief]]
> voor wat wél een werkend spoor opleverde.

**Wel nuttig om te onthouden voor later:**
- **Speech-to-Text (ASR)** — apart van TTS, $0,36/uur, met per-segment timestamps. Kan
  relevant zijn als JARVIS' lokale STT (Parakeet-TDT) ooit tekortschiet.
- **Voice Cloning** (instant, 30s audio, of professioneel) — kan interessant zijn voor
  ECLIPSE-personagestemmen als alternatief voor ElevenLabs' cloning, al is de eerder
  gemeten cloud-latency (6-12s) sowieso al een showstopper voor live gebruik, niet voor
  vooraf gegenereerde lijnen.
- **Audio Translation** en **Sound Effects** — ongetest, maar bestaan als aparte features,
  mogelijk bruikbaar voor ECLIPSE-audiowerk.
- Dit alles loopt over dezelfde gratis API-key (`FISH_AUDIO_API_KEY` in
  `C:\Dev\JARVIS\.env`) — geen nieuw account nodig.

## Zie ook

- [[JARVIS]]
- [[Controletoren ECLIPSE]]
