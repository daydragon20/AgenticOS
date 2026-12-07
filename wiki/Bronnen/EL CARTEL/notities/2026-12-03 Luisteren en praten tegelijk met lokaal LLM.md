---
bron: https://www.youtube.com/watch?v=shJLycXjhVY
datum: 2026-12-03
bron-datum: 2026-10-12 (video); paper 2026-03-10
thema: JARVIS, stem, full-duplex
soort: video + model (LoRA op Hugging Face) + paper
licentie: LoRA Apache-2.0 (volgens de modelkaart, "zelfde als het basismodel"); paper DuplexCascade CC BY 4.0; de video standaard YouTube
commercieel: ja (Apache-2.0 en CC BY 4.0, met bronvermelding bij de paper)
tags: [el-cartel, bron, youtube]
---

# Een gewoon lokaal LLM dat tegelijk luistert en praat

## Wat het is
Codacus laat zien hoe een gewoon tekstmodel (Qwen3.6-35B-A3B) bijna tegelijk kan luisteren en praten, zonder aparte stiltedetector (VAD) en zonder nieuw spraakmodel. Het idee komt uit de paper DuplexCascade (Yang, Fujita, Sudo, arXiv 2603.09180, 10-03-2026).
- **Microbeurten**: een streaming spraak-naar-tekst geeft het model elke 0,6 seconde de paar woorden die net gezegd zijn. Het model antwoordt met een paar woorden voor de stem, of met het ene teken `<listen>`.
- **Stilte is een keuze van het model**: niemand beslist dat jouw beurt voorbij is. Wie "wacht even" zegt, wordt binnen een tik gehoord en het model stopt.
- **Alleen een prompt werkt niet**: een chatmodel is getraind om altijd te antwoorden, en zijn eigen geschiedenis vol `listen` leert het nog meer zwijgen. Na ongeveer 30 beurten antwoordde het niet meer. Daarom een LoRA op de laatste 4 van 40 lagen (3,8 miljoen parameters) met enkele honderden door een ander model geschreven gesprekken.
- **De drempel zit buiten het model**: het model gaf `listen` soms 27 % kans en koos het toch, omdat de andere 73 % over veel woorden verdeeld was. De oplossing: lees de kans op `listen` en laat het alleen kiezen als die minstens 30 % is. Met 50 % maakte het zinnen van de gebruiker af.
- **Gebouwd op gewone hardware**: de eerste 36 lagen blijven gelijk, dus hun uitvoer is eenmaal op schijf gezet en alleen de bovenste lagen zijn getraind. Ongeveer 3 uur op twee RTX 3060 van 12 GB.

Gecontroleerd tegen het transcript en de modelkaart (codacus/Qwen3.6-35B-A3B-MicroTurn-Duplex-LoRA): lagen 36 tot 39, rank 32, 3,83 miljoen parameters, 564 nagebootste gesprekken, 282 stappen, ongeveer 230 ms per tik op een RTX 3060.

## Waarom waardevol
Voor JARVIS is dit een kant-en-klare werkwijze om van een beurtelings gesprek naar een natuurlijk gesprek te gaan, op het model dat hij toch al draait. De stap "het model beslist zelf wanneer het spreekt" is bruikbaar, ook zonder deze LoRA. De les over de geschiedenis geldt breder: wat het model eerder deed, blijft het doen.

## Hoe te gebruiken (een lat, nooit namaken)
- Neem als lat: tikken van 0,6 s, een enkel `listen`-teken, een drempel op de kans buiten het model, en een meting van drie dingen (eerste woord, juiste interrupties, afgebroken zinnen). Meet JARVIS eerst op zijn huidige beurt-voor-beurt-lus en dan op een microbeurten-proef.
- Een proefopzet bij Nathan: eerst alleen de tekstclient (`microturn_client.py`) lokaal proberen, zonder microfoon, om te zien of de aanpak bij zijn eigen model en kwantisatie standhoudt. De LoRA is alleen getraind op de Q4_K_M-versie van dat ene model; andere versies zijn niet getest.
- Past het model niet in zijn VRAM, meld de klus aan bij de Wachter met `klasse` zelf opgegeven. Weet eerst welke kaart JARVIS echt heeft; dat is hier niet gemeten.

## Links
- Video: https://www.youtube.com/watch?v=shJLycXjhVY
- Model en client (Apache-2.0): https://huggingface.co/codacus/Qwen3.6-35B-A3B-MicroTurn-Duplex-LoRA
- Paper (CC BY 4.0): https://arxiv.org/abs/2603.09180

## Onzeker
- De paper geeft op de arXiv-pagina geen code. De repo van Codacus is een navolging van de aanpak, geen officiele code van de auteurs.
- Het is een proef, geen product: ongeveer 3 seconden tot het eerste hoorbare woord, en alle cijfers komen van zijn eigen machine en nagebootste gesprekken, zonder echte opnames.
- Let op bij de uitspraak "gevaarlijke plannen onderbreken 6 van de 10 keer": op de modelkaart is dat 6/10 bij lange gesprekken, maar 6/17 bij korte. In de video blijft het tweede cijfer onvermeld.
- De vergelijking met Moshi en VoiceBench (ongeveer 30 tegen ongeveer 70) en de prijs van GPT-Live (5 cent per minuut) komen uit de video en de paper en zijn niet nagerekend. Ik heb alleen de samenvatting van de paper gelezen, niet de tabellen.
- Het transcript schrijft op een plek "Qwen 3.8 Flash"; dat is verhoring, de modelkaart zegt Qwen3.6.
- Geheugen: een model van 35 miljard parameters is zwaar; een bron van een derde (llmrun.dev) noemt ongeveer 23 GB bij Q4_K_M, niet nagemeten.
