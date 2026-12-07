---
date: 2026-10-01
tags: [examencommissie, lokale-modellen, nachtwerk, sqlite, meten]
---

# Examencommissie Lokale Modellen

Welke lokale modellen de studie-app van [[Examencommissie Strategie]] gebruikt, waar ze
draaien, en wat er op 01-10-2026 misliep en hersteld werd (O-65). Naast
[[Examencommissie Videopijplijn]], die de video's maakt.

## Wie doet wat

| Werk | Model | Waar |
|---|---|---|
| tekst (uitwerken, prenten, tutor) | Qwen3.5-9B, llama-server 8081 (van JARVIS) | videokaart |
| zwaarder denkwerk | Qwen3.6-35B-A3B, 8082 (van JARVIS) | processor |
| boekbladzijden lezen | Qwen3.5-9B + beeldprojector (mmproj), `llama-mtmd-cli` | processor |
| juist/fout bij open vragen | Laya typed-decisions, 8094 | processor |
| stem | fish.audio (over het net), Piper als terugval | — |

De videokaart is van JARVIS: één ding tegelijk, en zijn GPU-bewaker schiet elke tweede
`llama-server` af, ook een die geen videogeheugen gebruikt. Daarom leest de app bladzijden
met één kortlevend CLI-proces per bladzijde, op de processor, met lagere voorrang.

## Wat 01-10 misliep

- Codex herstartte de server vanuit zijn sandbox: 28 uur lang geen enkele schrijfactie naar
  de databank, zonder foutmelding.
- De app hing in blokken van 1 tot 3 minuten: in `media.db` stonden de metadata NA de grote
  blob, en `exercises.theorie_id` had geen index. Twee indexen: opstart 167 s -> 20 s,
  mediaan antwoord 5 ms.
- De beeldbrug van Codex (PyTorch fp16 op een Pascal-kaart) las in twee dagen nul
  bladzijden. Met llama.cpp op de processor: 3,5 tokens/s, een volle oefenbladzijde
  ±14 min, een theoriebladzijde 3-4 min; 27 bladzijden in de eerste 3,5 uur.
- Eén stemstuk van 8.438 tekens faalde vier dagen lang op een vaste limiet van 120 s.

## Wat nog zwak is

Het tekstmodel geeft bij `uitwerken` soms ongeldige JSON (een vergeten haakje) of herhaalt
een zin tot de tokengrens. De rest van de bladzijde wordt bewaard, maar die ene oefening
valt weg. Een JSON-schema afdwingen bij die aanroep is de logische volgende stap.

## 04-10 (O-67): alle boeken lezen

Alle schoolboeken staan nu als pdf in `boeken-pdf/` en worden bladzijde voor bladzijde gelezen door
`boekenlezer.js` (nachtwerktaak `boeklezen`), daarna levert `boekoefeningen.js` oefeningen aan de app
(antwoord uit het boek, of twee onafhankelijke oplossingen die overeenkomen). Gemeten: een bladzijde met
echte tekst 43 s (snelle model), een bladzijde als beeld 3-14 min (processor). Een "Qwen 27B Q4" staat niet
op schijf; op de processor zou een dichte 27B nog trager zijn dan de 9B, de 35B-A3B (3B actief) is de logische
kandidaat maar heeft nog geen beeldprojector.

## 04-10 (O-68): regie, rustknop en beeld op de videokaart

De 9B-server van JARVIS draait nu met beeldprojector: een bladzijde lezen duurt ±14 s (was 3-14 min op de processor).
Alle modelvragen gaan door een wachtrij (`regie.js`, één tegelijk); een altijd-aan bewaker bewaakt geheugen, modellen en
Edge-tabs. De rustknop (Modellen-tab) legt de modellen gecontroleerd stil en maakt ze in ±25 s weer wakker; het werk
blijft in de rij. Geheugenregel: ingrijpen alleen bij weinig beschikbaar én weinig commit-ruimte (JARVIS' N107).
