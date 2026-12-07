---
tags: [jarvis, nachtklus, lokale-modellen]
---

# Nachtklus lokale modellen

De eigen modellen van JARVIS werken zelf door, zonder chat — ook 's nachts. Nathan,
25-09-2026: *"zorg dat dit door een shell ofzo wordt gedaan want dat kan ook in de nacht
zijn [...] het moet autonoom zijn"*, en: *"niet iets laten doen dat je ze niet voor hebt
getest of niet kababel voor zijn"*.

## Wat hij doet, in Nathans volgorde

1. **Eerst de examencommissie.** Zolang die lus bezig is, doet de nachtklus niets.
2. **De gesprekken in deze vault ordenen** — per project, onderwerp en waarde. Uitkomst:
   [[Gesprekken per onderwerp]] en tags in elke gespreksnotitie (`onderwerp/…`, `project/…`).
3. **TikTok**: Nathans likes en favorieten binnenhalen en verwerken tot twee pagina's —
   gevonden technieken en wat het over hem zegt (zie [[TikTok als onderzoeksbron]]).
4. **JARVIS-projecten van anderen** (repos, sites): nog niet gebouwd.

## De regels waaraan hij zich houdt

- **Elke stap alleen na een proef die slaagt**, op een set die de bouwer zelf indeelde
  voordat het model ze zag. Stand 26-09: vault-indeling geslaagd op een verse set (project
  19/20, onderwerp 17/20, waarde 18/20, geen enkel idee verloren); TikTok geslaagd op een
  verse set (soort 22/24, beide techniekvideo's gevonden, niets verzonnen).
- **Wijken voor Nathan**: praatte hij net met JARVIS, of zit hij overdag aan de computer,
  dan wacht de klus. 's Nachts (00–07 u) werkt hij altijd. Reden, gemeten: het snelle
  model heeft één geheugen, en de klus duwt JARVIS' systeemprompt eruit — dan kost Nathans
  eerste vraag ~6 s extra. Na elke beurt warmt hij JARVIS weer op.
- **Wat opgeslagen is, is context, geen feit.** Oude gesprekken en TikTok-beweringen zijn
  leads die nog gecontroleerd moeten worden.

## Wat er nog niet is

- Beelden bij TikTok-video's (het beeldmodel is nog niet getest).
- De stap "JARVIS-projecten van anderen".
- Het "wat zegt dit over Nathan"-deel van TikTok wordt ondergeteld (2 van 2 in de verse
  proef werden "niets").

Technisch: `C:\Dev\JARVIS\Tools\nachtklus.py`, geplande taak `JARVIS-nachtklus` (elke 30
minuten). Zie ook [[JARVIS Bouwbijbel]] en [[Meten wat er echt gebeurt]].
