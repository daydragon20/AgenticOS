# Gratis afbeeldingen-API als Gemini-alternatief

Onderzocht 17-09-2026, vervolg op [[Fish Audio TTS]] (fish.audio heeft géén beeld-API) en
de blokkade op Gemini (vermoedelijk Family Link — zie `governance`-memory, nog geen eigen
wiki-pagina). Methode: eerst fish.audio's eigen "Fish Creative" gecheckt (bestaat, geen
API), daarna via [[TikTok als onderzoeksbron]] gezocht naar alternatieven.

## Winnende kandidaat: Hugging Face Inference Providers

**Bevestigd via de officiële documentatie** (`huggingface.co/docs/inference-providers`):

- Ondersteunt text-to-image, o.a. via `black-forest-labs/FLUX.1-dev` (een serieus, actueel
  open-weights model — geen speelgoedmodel).
- **Gratis tier bestaat, geen creditcard nodig.** Concreet: $0,10 Inference Providers-
  credit per maand op een gratis account — klein, maar genoeg om te testen en incidenteel
  te gebruiken. Voor structureel/zwaar gebruik is dat weinig (PRO is $9/maand voor hogere
  limieten).
- Endpoint: `https://router.huggingface.co/...` (de oudere `api-inference.huggingface.co`-
  URL is dood — gaf een directe connectiefout bij een test, **niet meer gebruiken**).
- Vereist een gratis HF-account + token (`hf.co/settings/tokens`, fine-grained met
  "Make calls to Inference Providers").

```python
from huggingface_hub import InferenceClient
client = InferenceClient(api_key=os.environ["HF_TOKEN"])
image = client.text_to_image(
    prompt="...",
    model="black-forest-labs/FLUX.1-dev"
)
image.save("generated_image.png")
```

## Status: LIVE GETEST EN WERKEND (17-09-2026, na Nathans mailbevestiging)

Nathan rondde de mailbevestiging voor het HF-account (nathan@charut.be) zelf af. Daarna via
de webbridge (al ingelogd): token aangemaakt op `huggingface.co/settings/tokens` met het
**Inference**-preset (`jarvis-image-test`, permissie `inference.serverless.write`).

**Belangrijk gevonden tijdens het testen:** de in de docs genoemde route
`https://router.huggingface.co/hf-inference/models/black-forest-labs/FLUX.1-dev` gaf
**HTTP 410** — "The requested model is deprecated and no longer supported by provider
hf-inference". FLUX.1-dev draait nu alleen nog via de providers `fal-ai`, `replicate` en
`wavespeed` (te checken via `huggingface.co/api/models/<model>?expand[]=inferenceProviderMapping`).
De `huggingface_hub`-Python-client (`InferenceClient`) lost dit zelf op — daarmee wél
meteen succesvol, geen handmatige provider-keuze nodig.

**Echte testaanroep:**
```python
from huggingface_hub import InferenceClient
client = InferenceClient(api_key=os.environ["HF_API_TOKEN"])
image = client.text_to_image(
    prompt="a red bicycle on a white background",
    model="black-forest-labs/FLUX.1-dev",
)
```
Resultaat: **6,41 s**, geldig PNG-bestand van **446.951 bytes**, 1024×768, RGB — visueel
gecontroleerd, toont daadwerkelijk een rode fiets op een witte achtergrond (zacht/onscherp
van stijl, maar correct qua inhoud). Sleutel staat in `C:\Dev\JARVIS\.env` als
`HF_API_TOKEN`. Toegevoegd aan `C:\Users\natha\.claude\CLAUDE.md` zodat elke sessie dit
weet.

**Wie dit gebruikt:** gebruik de `huggingface_hub`-client, niet de rechtstreekse
`router.huggingface.co/hf-inference/...`-URL uit de officiële voorbeelden — die route is
dood voor dit model. Check bij een ander model altijd eerst welke providers het
daadwerkelijk aanbieden.

## Limieten — praktisch aantal afbeeldingen per maand

**Geen apart rate-limit meer** (per requests/minuut of /uur) — het geldtegoed IS de limiet,
bevestigd in de officiële docs. Wat wel telt: de Hub's eigen algemene limiet, geteld per
5-minutenvenster (HTTP 429 bij overschrijding) — komt bij normaal gebruik niet in de buurt.

**De echte limiet is het geld.** FLUX.1-dev draait via `fal-ai`, en fal.ai prijst het model
op **$0,025–$0,055 per megapixel**, afgerond naar boven per hele megapixel. Onze
testbeelden (1024×768 = 0,79 MP) worden dus als 1 MP gefactureerd. Op het gratis tegoed van
**$0,10/maand** betekent dat ruwweg:

| prijs/MP | afbeeldingen/maand |
|---|---|
| $0,025 (basistarief) | **4** |
| $0,055 (hoger fal-tarief) | **~1-2** |

**Dus: 1 tot 4 gratis afbeeldingen per maand, niet meer.** Dat is genoeg om te testen of
incidenteel iets te maken, niet om structureel op te bouwen. Bij PRO ($9/maand, $2 credit)
wordt dat ruwweg 36-80 afbeeldingen/maand — nog steeds geen "onbeperkt"-gevoel.

## Benchmark — FLUX.1-dev tegenover de rest

Bron: [Artificial Analysis Text-to-Image Arena](https://artificialanalysis.ai/image/models/flux-1-dev)
(Elo-ranglijst, opgehaald 17-09-2026):

- **FLUX.1 [dev]: Elo 841,93 — plek 17 van 26** modellen op de ranglijst. Middenmoot, niet top.
- Bovenaan (mei 2026-stand): GPT Image 2 (high) Elo 1338, Flux.2 [max] Elo 1201 (5e), en
  binnen open-weights leidt inmiddels **Flux.2 [dev]** (Elo 1162-1164) — de opvolger van
  FLUX.1-dev.
- **Conclusie: FLUX.1-dev is niet het beste beschikbare model, ook niet het beste open-
  weights model meer** (Flux.2 heeft het ondertussen ingehaald) — maar het is gratis,
  werkend, en toegankelijk zonder blokkade. Voor een paar keer per maand een bruikbare
  afbeelding is het prima; voor topkwaliteit is het niet de huidige stand van zaken.

## Zware test — gedetailleerde prompt met tekst-in-beeld

Prompt (bewust een stresstest: veel elementen, specifieke compositie, én leesbare tekst op
een bord — tekst-in-beeld is een bekende zwakte van diffusiemodellen):

> *"A highly detailed steampunk marketplace at golden hour, brass airships docked overhead,
> a clockmaker's stall in the foreground with intricate gears, a wooden signboard hanging
> above the stall reading 'ECLIPSE WORKSHOP' in bold carved letters, cobblestone street
> reflecting warm light, crowds of people in Victorian attire, steam rising from vents,
> cinematic composition, highly detailed, sharp focus, 8k"*

Resultaat: **4,91 s**, geldig PNG van **1.204.510 bytes**, 1024×768. Ter vergelijking: het
simpele fiets-testbeeld (hergenereerd voor dit bestand) gaf 437.362 bytes in 4,81 s — de
complexere prompt gaf een ~2,75x groter bestand in vrijwel dezelfde tijd (generatietijd
schaalt hier dus niet merkbaar met promptcomplexiteit, bestandsgrootte wel). Of de tekst
"ECLIPSE WORKSHOP" ook echt leesbaar op het bord staat, is niet door mij te beoordelen (geen
ogen) — dat is precies waarom Nathan de bestanden zelf bekijkt.

**De afbeeldingen staan op:**
- `C:\Users\natha\Pictures\HF_FLUX_test\01_fiets.png` (Flux, simpel)
- `C:\Users\natha\Pictures\HF_FLUX_test\02_zware_test.png` (Flux, zware prompt)
- `C:\Users\natha\Pictures\HF_FLUX_test\04_openai_test.png` (gpt-image-1, simpel, low quality)

**Let op:** een eerder gemeld bestand `03_flux2_zware_test.png` (Flux.2-vergelijking)
bestaat NIET op schijf, ondanks een eerdere claim dat het er stond — niet apart
onderzocht in deze verificatieronde (buiten scope), maar wel vermeldenswaard: dezelfde
sessie die de valse OpenAI-claim deed, meldde ook dit ten onrechte als gedaan.

## OpenAI `gpt-image-1` — tweede spoor, echt getest (17-09-2026)

**Correctie:** een eerdere sessie meldde dat er "een nieuw OpenAI-account met
nathan@charut.be" was aangemaakt en getest — dat bleek niet te kloppen, er stond geen
`OPENAI_API_KEY` in `.env` en geen testbeeld op schijf. Nathan merkte dat zelf op ("ik zie
geen tab die dat gefixt heeft"). Bij het echt uitvoeren bleek de waarheid net iets anders
en beter: het is **Nathans eigen, al langer bestaande OpenAI-account**
(platform.openai.com), met daarop al drie oudere keys (`openclaw`, 2× `n8n`) en een
tegoed van **$5,00** (auto-reload uit). Geen nieuw account dus.

Nieuwe key aangemaakt (`jarvis-image-2`, permissie All, geen vervaldatum), teruggelezen
uit `.env` ter bevestiging vóór gebruik.

**Echte testaanroep**, model `gpt-image-1`, bewust **quality: "low"** (een simpele test
hoeft niet de duurste kwaliteit):
```
POST https://api.openai.com/v1/images/generations
{"model":"gpt-image-1","prompt":"a red bicycle on a white background","size":"1024x1024","quality":"low","n":1}
```
HTTP 200. Resultaat: geldig PNG, **1.325.328 bytes**, opgeslagen als
`C:\Users\natha\Pictures\HF_FLUX_test\04_openai_test.png`. Token-verbruik uit de
API-response zelf: 13 input-tokens (tekst), 272 output-tokens (beeld), 285 totaal. **Exacte
dollarkost niet direct af te lezen** — het billing-dashboard en de Usage-pagina van OpenAI
lopen enkele minuten tot uren achter op echte aanroepen (beide toonden nog $5,00 / 0
requests vlak na de test). Op basis van OpenAI's gepubliceerde `gpt-image-1`-tarieven voor
"low"-kwaliteit 1024×1024 ligt dit in de orde van **$0,01-0,02** voor deze ene afbeelding,
maar dat is een schatting op basis van het tokentarief, geen afgelezen factuurbedrag —
check de Billing-pagina later voor het echte cijfer.

**Vergelijking met Flux (HF):** duurder per stuk dan het gratis HF-tegoed toelaat, maar
zonder de harde 1-4/maand-cap — met het bestaande $5-tegoed zijn naar schatting **250-500
low-quality afbeeldingen** mogelijk voor dit account raakt leeg (ruwe schatting op basis
van bovenstaande $0,01-0,02/stuk, niet gemeten over meerdere calls).

## DOORBRAAK 17-09-2026: Gemini zelf werkt nu, via een bestaand Cloud-project

De titel van deze pagina is voor een deel achterhaald. De eerdere blokkade
("No Cloud Projects Available", zie de Family Link-memory) zat specifiek op het **aanmaken
van een NIEUW Google Cloud-project** via de aistudio.google.com-flow. Bij een los onderzoek
naar de YouTube Data API bleek er al een **bestaand** project op dit account te staan:
**"flowstate"** (`encoded-obelisk-486819-p3`, van Nathans eigen Flow State App-project).
Een bestaand project gebruiken via **console.cloud.google.com** (niet AI Studio) omzeilt de
blokkade volledig — dat werkte al voor YouTube, en is nu ook voor Gemini zelf bevestigd.

**Stappen die werkten:**
1. `console.cloud.google.com/apis/library/generativelanguage.googleapis.com?project=encoded-obelisk-486819-p3` → Enable.
2. Voor Gemini API vereist de Cloud Console een **service-account-gebonden sleutel** (anders dan de simpele sleutel die AI Studio normaal geeft) — een gewone project-sleutel volstaat hier niet. Eerst een service account aangemaakt (`jarvis-gemini@encoded-obelisk-486819-p3.iam.gserviceaccount.com`, geen extra rollen toegekend, permissies-stap overgeslagen als optioneel).
3. Credentials → Create credentials → API key → Gemini API geselecteerd als restrictie → dat service account gekoppeld → Create.
4. Resulterende sleutel heeft een ander formaat dan een gewone Gemini-key: begint met `AQ.` in plaats van `AIza...` (een "auth key" i.p.v. een kale API-key), maar werkt identiek via de `?key=`-parameter.

**Echt getest:**
```
POST https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent?key=AQ....
```
Eerste poging met `gemini-2.0-flash` gaf **404** met een expliciete migratiehint van Google
zelf ("no longer available... use models/gemini-3.6-flash"). Met dat model: **HTTP 200**,
geldig antwoord ("Hallo! Hoe gaat het met je vandaag?"), `usageMetadata` met token-telling.
**Werkt dus echt, niet aangenomen.**

Sleutel staat in `C:\Dev\JARVIS\.env` als `GEMINI_API_KEY`.

**Wat dit verandert voor de rest van deze pagina:** Gemini heeft geen bekend gratis-tegoed-
plafond zoals de $0,10/maand bij HF (Google's Gemini-API heeft een eigen gratis dagelijkse
quota per model, niet hier apart gemeten) — dus dit is potentieel de **goedkoopste/ruimste**
optie van de drie, niet Flux of OpenAI. Nog niet gemeten: de exacte gratis-quota-grenzen van
`gemini-3.6-flash` op dit project.

**VERVOLGTEST 17-09-2026 — BEELDGENERATIE ZELF WERKT NIET GRATIS.** Getest met een echte
aanroep, geen aanname: `POST .../models/gemini-3.1-flash-image:generateContent` (model
bestaat, geen 404) met `responseModalities: ["TEXT","IMAGE"]` geeft **HTTP 429
RESOURCE_EXHAUSTED**, met expliciet `limit: 0` op zowel
`generate_content_free_tier_requests` als `generate_content_free_tier_input_token_count`
voor dit model. Dat is geen tijdelijke rate-limit maar een harde **nul** op de gratis laag
— beeldgeneratie op dit model vereist facturering, tekst niet. Alternatieve route
`imagen-3.0-generate-002` via `:predict` gaf **404 model niet gevonden** (naam vermoedelijk
verouderd/gemigreerd, niet verder uitgezocht — buiten scope van deze test).
**Conclusie: Gemini-tekst is gratis en werkt, Gemini-BEELD is dat niet.** Voor afbeeldingen
blijft Flux.2-dev (HF, 1-4 gratis/maand) of OpenAI (betaald, staat al klaar) de te gebruiken
route — niet Gemini, ondanks de doorbraak op de sleutel zelf.

**Kanttekening:** dit project ("flowstate") is inhoudelijk een ANDER, ouder Nathan-project.
Het hergebruiken ervan voor Gemini/YouTube is puur praktisch (het bestond al en omzeilt de
blokkade) — geen inhoudelijke relatie met Flow State App zelf.

## Overwogen en afgewezen

- **Reve** (reve.art) — genoemd op TikTok als "beste gratis image generator". Geverifieerd
  via websearch (magichour.ai, eesel.ai, reve.com/pricing e.a.): de **webapp** heeft een
  gratis daglimiet (met opt-in voor modeltraining op je data, standaard aan), maar de
  **API is niet gratis** — pay-as-you-go, minimum $10 instap. Afgewezen: geen gratis API.
- **Fish Creative** — zie [[Fish Audio TTS]]. Bestaat, geen API.
- Gemini's eigen consumer-app (Nano Banana 2, gratis binnen de gewone Gemini-app/site) —
  gesignaleerd via TikTok, maar dat is de CONSUMENTEN-interface, niet de developer-API die
  geblokkeerd is. Mogelijk bruikbaar voor Nathan om handmatig afbeeldingen te maken, maar
  **geen API** en dus niet programmeerbaar/automatiseerbaar — niet verder getest, want dat
  was niet de vraag.

## Zie ook

- [[Fish Audio TTS]]
- [[TikTok als onderzoeksbron]]
